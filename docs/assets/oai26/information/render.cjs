const fs=require("node:fs"),path=require("node:path"),p=require("./plates.js");
const images={"01-triangle.svg":p.triangle(),"02-projection.svg":p.projection(25),"03-copy.svg":p.increment(0,1),"04-cut-average.svg":p.cuts(),"05-response-ranks.svg":p.census()};
for(const [f,s] of Object.entries(images))fs.writeFileSync(path.join(__dirname,f),s+"\n");
console.log("PASS five information geometry plates");
