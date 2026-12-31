/* Exact finite constructions and conditional supply-cost model.
 * Shared renderer: Node produces SVG fallbacks; browser enhances two plates.
 * Reproduction: node plates.js; Wolfram oracle: ../../wolfram/oai26_f379_geometry.wl
 */
(() => {
"use strict";
const blue="#36678b", green="#287c72", gold="#ae6e26", ink="#263443", pale="#f9f6ed", gray="#a6adb2";
const graphs=[
 {name:"PATH",p:Array.from({length:7},(_,i)=>[70+i*90,120]),e:Array.from({length:6},(_,i)=>[i,i+1])},
 {name:"BINARY TREE",p:[[340,32],[190,102],[490,102],[115,178],[265,178],[415,178],[565,178]],e:Array.from({length:6},(_,i)=>[Math.floor((i+1)/2),i+1])},
 {name:"GRID",p:Array.from({length:9},(_,i)=>[230+(i%3)*110,35+Math.floor(i/3)*78]),e:Array.from({length:9},(_,i)=>[...(i%3<2?[[i,i+1]]:[]),...(i<6?[[i,i+3]]:[])]).flat()}
];
// For a 0-based binary heap, parent of vertex i is floor((i-1)/2).
graphs[1].e=Array.from({length:6},(_,i)=>[Math.floor(i/2),i+1]);
const count=(g,s)=>g.e.filter(([a,b])=>s.includes(a)!==s.includes(b)).length;
function optimum(g,k) {
 let best=null;
 for(let mask=1;mask<(1<<g.p.length)-1;mask++){
  const s=g.p.map((_,i)=>i).filter(i=>mask&(1<<i));
  if(s.length===k && (!best||count(g,s)<best.b)) best={s,b:count(g,s)};
 } return best;
}
const cost=(x,r)=>2+2*Math.sqrt(1-Math.SQRT2*x+x*x)+x*Math.log2(r);
const minima=[[1,.7071067811865475,3.414213562373095],[2,.2988584907226845,3.931851652578137],[4,0,4]];
const svg=(h,title,body)=>'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 '+h+'" role="img" aria-label="'+title+'" font-family="Georgia, serif"><title>'+title+'</title><rect width="680" height="'+h+'" rx="6" fill="'+pale+'"/>'+body+'</svg>';
const txt=(x,y,t,size=15,color=ink,anchor="middle")=>'<text x="'+x+'" y="'+y+'" text-anchor="'+anchor+'" fill="'+color+'" font-size="'+size+'">'+t+'</text>';
const line=(a,b,c,dash="")=>'<line x1="'+a[0]+'" y1="'+a[1]+'" x2="'+b[0]+'" y2="'+b[1]+'" stroke="'+c+'" stroke-width="'+(c===gold?4:2)+'" '+(dash?'stroke-dasharray="6 5"':'')+'/>';
function graphPlate(g,k,q) {
 const {s,b}=optimum(g,k);
 const body=g.e.map(([a,c])=>line(g.p[a],g.p[c],s.includes(a)!==s.includes(c)?gold:gray)).join("")+
 g.p.map(([x,y],i)=>'<circle cx="'+x+'" cy="'+y+'" r="15" fill="'+(s.includes(i)?blue:"#d3d8d8")+'"/>'+txt(x,y+5,i+1,13,s.includes(i)?"white":ink)).join("")+
 txt(340,220,g.name+"  /  "+b+" crossing edge"+(b===1?"":"s")+"  /  rank "+q**b,19)+txt(340,244,"Blue: selected vertices   •   Ochre: boundary edges",13);
 return svg(260,g.name+" minimum boundary "+b+" at cardinality "+k+", rank "+q**b,body);
}
function profilesPlate() {
 let body="";
 for(let j=0;j<=4;j++){let y=220-j*42;body+=line([70,y],[620,y],"#d5d7d3")+txt(51,y+5,j,13);}
 [1,2,3,4].forEach((k,i)=>body+=txt(125+i*145,245,k,13));
 graphs.forEach((g,i)=>{
  const c=[blue,green,gold][i], points=Array.from({length:Math.floor(g.p.length/2)},(_,j)=>[125+145*j,220-42*optimum(g,j+1).b]);
  body+='<polyline points="'+points.map(p=>p.join(",")).join(" ")+'" stroke="'+c+'" stroke-width="3" fill="none"/>';
  points.forEach(([x,y])=>body+='<circle cx="'+x+'" cy="'+y+'" r="5" fill="'+c+'"/>');
  body+=txt(140+i*200,28,g.name,14,c);
 });
 return svg(275,"Exact minimum boundaries by cardinality: path 1 1 1; tree 1 2 1; grid 2 3 3 4",body+txt(340,265,"Number of selected vertices",14)+txt(19,108,"b",15));
}
function ranksPlate(){
 const arr=[[1,2,2],[2,2,1],[2,3,2]];
 let body=txt(340,29,"The rank-one direction disappears in the sum",20);
 ["A","B","A + B"].forEach((t,j)=>body+=txt(250+j*150,66,t,17));
 ["Left","Middle","Right"].forEach((t,i)=>{body+=txt(130,111+52*i,t+" cut",15,ink,"end");arr.forEach((r,j)=>{
  let x=211+j*150,y=83+52*i;
  body+='<rect x="'+x+'" y="'+y+'" width="78" height="38" rx="3" fill="'+(r[i]===1?green:r[i]===3?gold:blue)+'"/>'+txt(x+39,y+26,r[i],20,"white");
 });});
 return svg(255,"Ranks of A: 1 2 2; B: 2 2 1; A plus B: 2 3 2",body+txt(340,241,"Green: rank one   •   Blue: rank two   •   Ochre: rank three",13));
}
function supplyPlate(x,r){
 const o=[340,150], z=[340+100*x/Math.SQRT2,150-100*x/Math.SQRT2], ends=[[240,150],[440,150],[340,50],[340,250]];
 let body=line([200,150],[480,150],"#d5d7d3",true)+line([340,22],[340,265],"#d5d7d3",true);
 ends.forEach((p,i)=>{body+=line(i===0||i===3?o:z,p,i===0||i===3?gray:blue);body+='<circle cx="'+p[0]+'" cy="'+p[1]+'" r="5" fill="'+blue+'"/>';});
 body+=line(o,z,gold,true)+'<circle cx="340" cy="150" r="5" fill="'+gray+'"/><circle cx="'+z[0]+'" cy="'+z[1]+'" r="6" fill="'+gold+'"/>';
 body+=txt(225,155,"−e₁",16,ink,"end")+txt(454,155,"+e₁",16,ink,"start")+txt(340,35,"+e₂",16)+txt(340,269,"−e₂",16)+txt(322,172,"0",13)+txt(z[0]+10,z[1]-10,"z",14,gold,"start");
 const wires=2+2*Math.sqrt(1-Math.SQRT2*x+x*x),share=x*Math.log2(r);
 body+=txt(340,302,"Output "+wires.toFixed(3)+"  +  rank wire "+share.toFixed(3)+"  =  "+cost(x,r).toFixed(3),18)+txt(340,325,"Original price 4  |  R = "+r+"  |  displacement "+x.toFixed(2),14);
 return svg(345,"Fixed terminals; moved source at displacement "+x.toFixed(2)+", alternative price "+cost(x,r).toFixed(3),body);
}
function curvesPlate(){
 const X=x=>70+560*x,Y=y=>262-100*(y-3.25);
 let body="";
 [3.5,4,4.5,5,5.5].forEach(y=>body+=line([70,Y(y)],[630,Y(y)],y===4?gray:"#dadbd5",y===4)+txt(55,Y(y)+5,y.toFixed(1),13,ink,"end"));
 [0,.25,.5,.75,1].forEach(x=>body+=txt(X(x),284,x,13));
 minima.forEach(([r,x,y],i)=>{const c=[green,blue,gold][i];body+='<polyline points="'+Array.from({length:101},(_,j)=>X(j/100)+","+Y(cost(j/100,r))).join(" ")+'" stroke="'+c+'" stroke-width="3" fill="none"/><circle cx="'+X(x)+'" cy="'+Y(y)+'" r="6" fill="'+c+'"/>'+txt(140+i*190,22,"R = "+r,14,c);});
 return svg(312,"Supply-cost curves: rank one minimum 3.414214; rank two 3.931852; rank four 4",body+txt(350,304,"Displacement",14));
}
if(typeof module!=="undefined" && module.exports){module.exports={graphs,optimum,cost,graphPlate,profilesPlate,ranksPlate,supplyPlate,curvesPlate,minima};return;}
function init(){
 const set=(root,markup)=>{const el=root.querySelector("[data-picture]");el.replaceChildren(new DOMParser().parseFromString(markup,"image/svg+xml").documentElement);};
 const g=document.querySelector("#f379-cuts");
 if(g&&!g.dataset.ready){g.dataset.ready="1";const form=g.querySelector("form");const update=()=>{const graph=graphs[+form.elements.graph.value];form.elements.k.max=Math.floor(graph.p.length/2);set(g,graphPlate(graph,+form.elements.k.value,+form.elements.q.value));g.querySelector("output").textContent="Selected "+form.elements.k.value+" vertices; minimum boundary "+optimum(graph,+form.elements.k.value).b;};form.hidden=false;form.addEventListener("input",update);update();}
 const s=document.querySelector("#f379-supply");
 if(s&&!s.dataset.ready){s.dataset.ready="1";const form=s.querySelector("form");const update=()=>{const x=+form.elements.displacement.value,r=+form.elements.rank.value;set(s,supplyPlate(x,r));s.querySelector("output").textContent="Alternative price "+cost(x,r).toFixed(3)+"; saving "+(4-cost(x,r)).toFixed(3);};form.hidden=false;form.addEventListener("input",update);update();}
}
if(typeof document$!=="undefined") document$.subscribe(init);
else if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",init);
else init();
})();
