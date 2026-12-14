/* Geometry of information: deterministic SVG construction and browser controls. */
(()=>{
"use strict";
const ink="#263443",blue="#36678b",gold="#ae6e26",green="#287c72",gray="#a6adb2";
const text=(x,y,s,size=16,color=ink)=>'<text x="'+x+'" y="'+y+'" text-anchor="middle" font-size="'+size+'" fill="'+color+'">'+s+'</text>';
const line=(a,b,c=blue,w=2,d="")=>'<line x1="'+a[0]+'" y1="'+a[1]+'" x2="'+b[0]+'" y2="'+b[1]+'" stroke="'+c+'" stroke-width="'+w+'" '+(d?'stroke-dasharray="5 5"':'')+'/>';
const dot=(p,c=blue)=>'<circle cx="'+p[0]+'" cy="'+p[1]+'" r="6" fill="'+c+'"/>';
const svg=(h,t,b)=>'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 '+h+'" role="img" aria-label="'+t+'" font-family="Georgia,serif"><title>'+t+'</title><rect width="680" height="'+h+'" rx="4" fill="#f9f6ed"/>'+b+'</svg>';
function triangle(){
 let b="";for(let i=0;i<2;i++){
  let o=40+340*i,P=[[o+30,180],[o+190,180],[o+30,60]];
  b+=P.map((p,j)=>line(p,P[(j+1)%3],i===0?gray:blue,2)).join("");
  b+=P.map(p=>dot(p,i===0?green:blue)).join("");
  b+=text(o+110,199,"4",15)+text(o+15,122,"3",15)+text(o+130,108,"5",15);
  b+=text(o+110,26,i===0?"One common bit":"Three independent bits",18);
  if(i===0)P.forEach(p=>b+=text(p[0]+16,p[1]-11,"i",16,green));
  else b+=text(o+110,165,"i",16,blue)+text(o+48,100,"j",16,blue)+text(o+122,137,"k",16,blue);
  b+=text(o+110,238,i===0?"Price = 6":"Price = 12",24);
 }return svg(258,"Same triangle, common binary label price six, three independent wire labels price twelve",b);
}
const points=[[0,0],[4,0],[0,3]];
function projection(deg){
 const t=deg*Math.PI/180,u=[Math.cos(t),Math.sin(t)],p=points.map(([x,y])=>x*u[0]+y*u[1]),lo=Math.min(...p),hi=Math.max(...p);
 const O=[220,175],s=32,to=([x,y])=>[O[0]+s*x,O[1]-s*y],proj=a=>to([a*u[0],a*u[1]]);
 let b=points.map((a,j)=>line(to(a),to(points[(j+1)%3]),gray)).join("");
 b+=line(proj(-5),proj(5),gray,1,"dash")+line(proj(lo),proj(hi),gold,5);
 points.forEach((a,j)=>{b+=line(to(a),proj(p[j]),gray,1,"dash")+dot(to(a))+dot(proj(p[j]),gold);});
 b+=text(500,65,"Direction: "+deg+"°",18)+text(500,101,"Projection length",16)+text(500,135,(hi-lo).toFixed(3),25,gold)+text(500,182,"Mean over directions",15)+text(500,207,"× π/2 = 6",21);
 return svg(355,"Triangle projected at "+deg+" degrees; length "+(hi-lo).toFixed(3),b);
}
function increment(x,y){
 const w=2+(Math.hypot(x+2,y)+Math.hypot(x-2,y))/2, p=[340+64*x,232-64*y];
 let b=line([212,232],[468,232],blue,5)+line([212,232],p,gold)+line([468,232],p,gold)+dot([212,232])+dot([468,232])+dot(p,gold);
 b+=text(212,254,"−2",14)+text(468,254,"2",14)+text(p[0],p[1]-12,"new copy",15,gold)+text(340,294,"Old price 4  /  New price "+w.toFixed(3)+"  /  Increment "+(w-4).toFixed(3),18);
 return svg(318,"New copy at "+x+","+y+"; price increment "+(w-4).toFixed(3),b);
}
function cuts(){
 const rows=[["Horizontal wire",2,1],["Vertical wire",1,2],["Direct sum",3,3]];
 let b=text(330,30,"Two legitimate cuts; one illegitimate average",20);
 b+=text(326,72,"Vertical cut",16)+text(468,72,"Horizontal cut",16)+text(595,72,"Geometric mean",14);
 rows.forEach(([l,a,c],i)=>{let y=115+i*50;b+=text(132,y,l,17)+text(326,y,a,23,blue)+text(468,y,c,23,blue)+text(595,y,Math.sqrt(a*c).toFixed(3),20,gold);});
 b+=text(340,280,"Additivity would require 2√2 ≈ 2.828, not 3.",19);
 return svg(302,"Horizontal and vertical ranks 2,1 and 1,2; direct sum 3,3; geometric mean not additive",b);
}
function census(){
 const a=[4,36,0,24],n=[0,48,144,0];let b="";
 [0,40,80,120,160].forEach(v=>{let y=265-v*1.25;b+=line([65,y],[630,y],"#d9dcd6",1)+text(43,y+4,v,12);});
 a.forEach((v,i)=>{const x=125+i*140;[[v,blue,x-30],[n[i],gold,x+8]].forEach(([h,c,z])=>{b+='<rect x="'+z+'" y="'+(265-h*1.25)+'" width="30" height="'+h*1.25+'" fill="'+c+'"/>'+text(z+15,Math.min(253,257-h*1.25),h,13,c);});b+=text(x+4,286,i+1,15);});
 b+=text(210,24,"Affine: 64 maps",16,blue)+text(475,24,"Nonaffine: 192 maps",16,gold)+text(340,310,"Rank of response matrix",16);
 return svg(325,"Rank census of all 256 Boolean maps: affine counts 4,36,0,24; nonaffine counts 0,48,144,0",b);
}
if(typeof module!=="undefined"&&module.exports){module.exports={triangle,projection,increment,cuts,census};return;}
function init(){
 const bind=(id,render)=>{const root=document.getElementById(id);if(!root||root.dataset.ready)return;root.dataset.ready="1";const f=root.querySelector("form");const update=()=>{const s=render(f.elements);root.querySelector("[data-picture]").replaceChildren(new DOMParser().parseFromString(s,"image/svg+xml").documentElement);root.querySelector("output").textContent=root.querySelector("svg").getAttribute("aria-label");};f.hidden=false;f.addEventListener("input",update);update();};
 bind("info-projection",e=>projection(+e.angle.value));bind("info-copy",e=>increment(+e.x.value,+e.y.value));
}
if(typeof document$!=="undefined")document$.subscribe(init);else if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",init);else init();
})();
