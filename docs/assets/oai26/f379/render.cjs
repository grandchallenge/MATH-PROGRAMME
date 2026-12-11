/* Rebuild all five static, accessible fallback plates. */
const fs=require("node:fs"), assert=require("node:assert/strict"), path=require("node:path");
const p=require("./plates.js"), expected=require("./exhibits.json");
const actual=p.graphs.map(g=>Array.from({length:Math.floor(g.p.length/2)},(_,j)=>p.optimum(g,j+1).b));
assert.deepEqual(actual,Object.values(expected.profiles));
for(const m of expected.minima)assert.ok(Math.abs(p.cost(m.lambda,m.rank)-m.cost)<1e-12);
const files={"01-dependence.svg":p.graphPlate(p.graphs[2],3,2),"02-profiles.svg":p.profilesPlate(),"03-ranks.svg":p.ranksPlate(),"04-supply.svg":p.supplyPlate(.3,2),"05-price-curves.svg":p.curvesPlate()};
for(const [name,svg] of Object.entries(files))fs.writeFileSync(path.join(__dirname,name),svg+"\n");
console.log("PASS: five plates regenerated, boundary profiles and price minima match Wolfram");
