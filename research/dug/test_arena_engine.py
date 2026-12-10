import json,pathlib,tempfile,unittest
import arena_engine as a
P=pathlib.Path(__file__).parent
class Engine(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.l=a.Ledger(self.tmp.name)
  self.ids=[self.l.submit(P/f"seat_{k}.py") for k in ("safe","balanced","random","bad")]
  self.spec=dict(game="hanabi",agents=self.ids[:2],seed=990101,episodes=4,seconds=20.,actions=1000,bytes=1000000,**a.identity())
 def tearDown(self):
  self.l.db.close();self.tmp.cleanup()
 def test_replay_custody(self):
  i=self.l.enqueue(self.spec);z=self.l.run(i)
  self.assertEqual(self.l.enqueue(self.spec),i)
  l2=a.Ledger(self.tmp.name)
  self.assertEqual(l2.run(i),z)
  self.assertEqual([x["event"] for x in l2.export() if x["match_id"]==i],["ready","running","complete"])
  self.assertEqual(len(l2.scoreboard()),1);l2.db.close()
  with tempfile.TemporaryDirectory() as root:
   other=a.Ledger(root)
   self.assertEqual([other.submit(P/f"seat_{k}.py") for k in ("safe","balanced")],self.ids[:2])
   z2=other.run(other.enqueue(self.spec))
   for k in ("returns","actions","trace_sha256","workers"):self.assertEqual(z[k],z2[k])
   other.db.close()
 def test_invalid_and_limits(self):
  for spec,error in [(dict(self.spec,agents=[self.ids[0],self.ids[3]]),"illegal action"),(dict(self.spec,actions=1),"action budget"),(dict(self.spec,bytes=1),"wire budget")]:
   i=self.l.enqueue(spec)
   with self.assertRaisesRegex(a.ArenaError,error):self.l.run(i)
   self.assertEqual(self.l.db.execute("SELECT status FROM matches WHERE id=?",(i,)).fetchone()[0],"failed")
  self.assertEqual(self.l.scoreboard(),[])
 def test_fenced(self):
  i=self.l.enqueue(self.spec);self.l.transition(i,"ready","running")
  with self.assertRaisesRegex(a.ArenaError,"state conflict"):self.l.run(i)
  self.assertEqual(self.l.scoreboard(),[])
 def test_namespace(self):
  src=b'import json,os,sys\nfor line in sys.stdin:\n m=json.loads(line)\n assert not os.path.exists("/home/jim") and not os.path.exists("/mnt/c")\n assert os.listdir("/sys")==[] if os.path.exists("/sys") else True\n print(json.dumps({"ok":True}),flush=True)\n'
  import time
  w=a.Worker(src,time.monotonic()+5,1)
  try:self.assertEqual(w.ask({"type":"begin"}),{"ok":True})
  finally:w.close()
if __name__=="__main__":unittest.main()
