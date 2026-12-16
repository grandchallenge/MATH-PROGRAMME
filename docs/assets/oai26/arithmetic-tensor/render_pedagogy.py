"""Deterministic geometry plates; examples, not source theorem verification."""
from pathlib import Path
from html import escape
from math import sqrt,log2,cos,sin,pi
import xml.etree.ElementTree as ET
ROOT=Path(__file__).parent
INK="#252525"; MUTED="#b2b2ad"; ACC="#946b38"
def line(a,b,stroke=INK,w=1.5,dash=""):
    return f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{stroke}" stroke-width="{w}" {dash}/>'
def dot(p,r=4,fill=INK):
    return f'<circle cx="{p[0]}" cy="{p[1]}" r="{r}" fill="{fill}"/>'
def label(p,s,size=15):
    return f'<text x="{p[0]}" y="{p[1]}" text-anchor="middle" font-size="{size}">{escape(s)}</text>'
def save(name,title,desc,body,w=280,h=200):
    out=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc"><title id="title">{escape(title)}</title><desc id="desc">{escape(desc)}</desc><rect width="{w}" height="{h}" fill="#fcfcfa"/><g font-family="system-ui,sans-serif" fill="{INK}">{body}</g></svg>\n'
    ET.fromstring(out);(ROOT/name).write_text(out)
def grid(x,y,n=3,step=24):
    return "".join(line((x+i*step,y),(x+i*step,y+n*step),MUTED,1)+line((x,y+i*step),(x+n*step,y+i*step),MUTED,1) for i in range(n+1))
# Matrix and slices: selected entry (2,2), then (2,2,2).
b=grid(96,50)+f'<rect x="120" y="74" width="24" height="24" fill="{ACC}" opacity=".8"/>'+label((132,38),"column j")+label((47,93),"row i")+label((132,155),"A₂₂")
save("03-matrix.svg","Two indices","A three by three array with entry at row two, column two highlighted.",b,264,170)
b=""
for k in (1,2,3):
    x=13+86*(k-1);y=48;step=22
    b+=grid(x,y,3,step)+label((x+33,35),f"k={k}",14)
    if k==2:b+=f'<rect x="{x+22}" y="{y+22}" width="22" height="22" fill="{ACC}" opacity=".8"/>'
b+=label((132,155),"T₂₂₂ : third index selects slice",14)
save("04-slices.svg","Three indices","Three side-by-side matrix slices; row two, column two in slice two is highlighted.",b,264,170)
# A single hyperedge is shown with a hub, not three independent wires.
v=[(140,27),(48,27+92*sqrt(3)),(232,27+92*sqrt(3))]
edges=[(0,1),(1,2),(2,0)]
for name,mode in [("05-edge.svg",0),("06-common.svg",1),("07-independent.svg",2)]:
    b="".join(line(v[i],v[j],MUTED,1,'stroke-dasharray="4 5"') for i,j in edges)
    if mode==0:b+=line(v[1],v[2],ACC,3)+label((140,170),"a",17)
    if mode==1:
        hub=(140,27+184*sqrt(3)/3)
        b+="".join(line(hub,p,ACC,2.5) for p in v)+dot(hub,11,ACC)+label((140,hub[1]+5),"a",15).replace('font-size="15"','font-size="15" fill="white"')
    if mode==2:
        b+="".join(line(v[i],v[j],ACC,3) for i,j in edges)+label((75,101),"a")+label((140,170),"b")+label((205,101),"c")
    b+="".join(dot(p,5) for p in v)
    save(name,["One edge label","One common label","Independent edge labels"][mode],"Dotted triangle is placement. Solid links indicate shared labels; central hub indicates one common label, not a wire network.",b,280,200)
# Exact supports for d=4, as four slices of the 3-index arrays.
for name,mode in [("08-diagonal.svg",0),("09-wire-sum.svg",1)]:
    d=4;b=""
    for k in range(d):
        x=16+(k%2)*134;y=22+(k//2)*112;step=19
        b+=grid(x,y,d,step)+label((x+38,y-6),f"k = {k+1}",12)
        for i in range(d):
            for j in range(d):
                hit=(i==j==k) if mode==0 else ((i==0 and j==k and j>0) or (j==0 and i==k and i>0) or (k==0 and i==j and i>0))
                if hit:b+=f'<rect x="{x+i*step+2}" y="{y+j*step+2}" width="{step-4}" height="{step-4}" fill="{ACC}"/>'
    save(name,["Three-site diagonal","Sum of three wires"][mode],"Four slices of an exact dimension-four support array; ochre squares are unit entries, all others zero.",b,280,224)
# Abstract orbit is schematic, not a computed group.
b='<ellipse cx="150" cy="98" rx="131" ry="78" fill="#eeeae3" stroke="#888" stroke-dasharray="5 4"/><ellipse cx="150" cy="100" rx="91" ry="39" transform="rotate(-18 150 100)" fill="none" stroke="#946b38" stroke-width="3"/>'
theta=-18*pi/180
def orbit_point(t):
    x,y=91*cos(t),39*sin(t)
    return (150+x*cos(theta)-y*sin(theta),100+x*sin(theta)+y*cos(theta))
p,q=orbit_point(0),orbit_point(pi)
b+=dot(p,5)+label((p[0]+14,p[1]-12),"M")+dot(q,4)+label((q[0]-12,q[1]+19),"gM")+label((150,22),"Algebraic locus")+label((150,104),"orbit G·M",15)
save("10-orbit.svg","Orbit containment","Schematic algebraic locus containing an orbit and two marked orbit points. Not a dimension drawing.",b,300,190)
assert 255**2*3**3<256**3
print("PASS: 8 vector assets; conditional price comparison",log2(255)+1.5*log2(3))

# Mobile-sized exact exhibits: avoid reducing 840-unit plates to a narrow column.
from math import log, log1p
b=label((210,26),"Local deficit",20)
def X(m):return 62+326*m/12
def Y(g):return 245-176*g/log(2)
for frac,txt in [(0,"0"),(0.5,"½ log 2"),(1,"log 2")]:
    y=Y(frac*log(2))
    b+=line((62,y),(388,y),MUTED,1,'stroke-dasharray="4 4"')+label((31,y+5),txt,13)
b+=line((62,69),(62,245))+line((62,245),(388,245))
values=[log(2)-log1p(2.0**(-m)) for m in range(13)]
b+=f'<polyline points="{" ".join(f"{X(m):.3f},{Y(g):.3f}" for m,g in enumerate(values))}" fill="none" stroke="{ACC}" stroke-width="3"/>'
for m,g in enumerate(values):
    b+=dot((X(m),Y(g)),3.5,ACC)
    if m%3==0:b+=label((X(m),265),str(m),14)
b+=label((225,291),"Dyadic exponent m",17)
save("11-deficit-compact.svg","Local deficit","Deficit increases towards log two; exponent zero through twelve.",b,420,310)
groups=[[(i,0) for i in range(8)],[(0,i) for i in range(8)],[(i,i) for i in range(8)]]
for name,group,title,counts in zip(["12-horizontal.svg","13-vertical.svg","14-diagonal.svg"],groups,["A","B","C"],["(8, 1)","(1, 8)","(8, 8)"]):
    assert len(set(group))==8
    b=grid(49,19,7,25)
    b+="".join(dot((49+25*x,19+25*(7-y)),5,ACC) for x,y in group)
    b+=label((136,219),counts,17)
    save(name,title,"Eight exact subgroup points; coordinate image cardinalities "+counts,b,272,236)
print("PASS: compact deficit and three subgroup plates")
