import json,os,pathlib,signal,subprocess,sys,tempfile,time,unittest
import arena_campaign as c
import arena_engine as a
P=pathlib.Path(__file__).parent
class CampaignTest(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.root=self.tmp.name;self.c=c.Campaign(self.root)
  self.ids=[self.c.l.submit(P/f"seat_{k}.py") for k in ("safe","balanced","random")]
  self.spec=dict(game="hanabi",agents=self.ids,seeds=[991001],episodes=2,seconds=20.,actions=2000,bytes=2000000)
 def tearDown(self):
  self.c.db.close();self.tmp.cleanup()
 def test_resume_and_ranking(self):
  cid=self.c.plan(self.spec)
  self.assertEqual(cid,self.c.plan(self.spec))
  self.assertEqual(self.c.drain(cid,2),[[0,"complete"],[1,"complete"]])
  self.assertEqual(self.c.report(cid)["scores"],{})
  other=c.Campaign(self.root)
  self.assertEqual(len(other.drain(cid,4)),4)
  r=other.report(cid);self.assertTrue(r["complete"])
  self.assertEqual(r["counts"]["complete"],6)
  self.assertTrue(all(x["episodes"]==8 for x in r["scores"].values()))
  self.assertEqual(other.drain(cid,5),[]);other.db.close()
 def test_kill_recover_fence(self):
  # Child uses real custody transaction and holds exclusive lock before stop.
  # SIGKILL interrupts the durable running attempt; no forged result.
  cid=self.c.plan(self.spec)
  src="import arena_campaign as c,sys,time; x=c.Campaign(sys.argv[1]);\nwith x.lock():\n x.claim(sys.argv[2]);print('claimed',flush=True);time.sleep(60)"
  p=subprocess.Popen([sys.executable,"-c",src,self.root,cid],cwd=P,stdout=subprocess.PIPE,text=True)
  try:
   self.assertEqual(p.stdout.readline().strip(),"claimed")
   with self.assertRaisesRegex(a.ArenaError,"active campaign executor"):self.c.recover(cid,0,1,"premature")
   p.kill();p.wait(timeout=5)
  finally:
   if p.poll() is None:p.kill();p.wait()
   p.stdout.close()
  with self.assertRaisesRegex(a.ArenaError,"interrupted attempt"):self.c.drain(cid,1)
  self.c.recover(cid,0,1,"operator verified killed executor")
  with self.assertRaisesRegex(a.ArenaError,"not current"):self.c.recover(cid,0,1,"duplicate")
  self.assertEqual(self.c.drain(cid,1),[[0,"complete"]])
  with self.assertRaisesRegex(a.ArenaError,"stale attempt"):self.c.finish(cid,0,1,"complete",{})
  r=self.c.report(cid);self.assertEqual([(x["epoch"],x["state"]) for x in r["attempts"]],[(1,"interrupted"),(2,"complete")])
 def test_failed_not_ranked(self):
  bad=self.c.l.submit(P/"seat_bad.py")
  cid=self.c.plan(dict(self.spec,agents=[bad,self.ids[0]]))
  self.c.drain(cid,2)
  r=self.c.report(cid);self.assertFalse(r["complete"]);self.assertEqual(r["counts"]["failed"],2);self.assertEqual(r["scores"],{})
if __name__=="__main__":unittest.main()
