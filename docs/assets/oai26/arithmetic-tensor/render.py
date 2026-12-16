"""Reproduce the two elementary exposition plates; no theorem replay."""
from pathlib import Path
from math import log, log1p
from fractions import Fraction
import xml.etree.ElementTree as ET

ROOT = Path(__file__).parent

def save(name, title, desc, body, height):
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 {height}" role="img" aria-labelledby="title desc"><title id="title">{title}</title><desc id="desc">{desc}</desc><rect width="840" height="{height}" fill="#fcfcfa"/><g font-family="system-ui,sans-serif" fill="#252525">{body}</g></svg>\n'
    ET.fromstring(svg)
    (ROOT / name).write_text(svg, encoding="utf-8")

def text(x, y, s, size=17, anchor="middle"):
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}">{s}</text>'

def line(x1,y1,x2,y2,stroke="#888",dash=""):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="1.5" {dash}/>'

def circle(x,y,r=5,fill="#93632d"):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"/>'

gaps = [log(2)-log1p(2.0**(-m)) for m in range(13)]
ratios = [Fraction(2,1)/(1+Fraction(1,2**m)) for m in range(13)]
assert ratios[0] == 1 and ratios[-1] < 2
assert all(a < b for a,b in zip(ratios,ratios[1:]))
X = lambda m: 90 + 660*m/12
Y = lambda g: 344 - 280*g/log(2)
b = text(420,30,"Local deficit of diag(1, 2^m)",23)
for frac,label in [(0,"0"),(.5,"½ log 2"),(1,"log 2")]:
    y=Y(frac*log(2)); b+=line(90,y,750,y,"#bbb",'stroke-dasharray="5 5"')+text(78,y+6,label,14,"end")
b+=line(90,64,90,344)+line(90,344,750,344)
b+=f'<polyline points="{" ".join(f"{X(m):.2f},{Y(g):.2f}" for m,g in enumerate(gaps))}" fill="none" stroke="#93632d" stroke-width="3"/>'
for m,g in enumerate(gaps):
    b+=circle(X(m),Y(g),4)
    if m%2==0: b+=text(X(m),369,str(m),14)
b+=text(420,399,"Dyadic exponent m")
save("01-deficit.svg","Arithmetic deficit","The deficit increases to log 2.",b,420)

groups = [[(i,0) for i in range(8)],[(0,i) for i in range(8)],[(i,i) for i in range(8)]]
assert [(len(set(x for x,y in G)),len(set(y for x,y in G))) for G in groups]==[(8,1),(1,8),(8,8)]
for G in groups:
    assert len(set(G))==8 and (0,0) in G
    assert all(((x+u)%8,(y+v)%8) in G for x,y in G for u,v in G)
    assert len(G)<=len({x for x,y in G})*len({y for x,y in G})
b=text(420,30,"Coordinate images of subgroups modulo eight",22)
for j,(G,label,counts) in enumerate(zip(groups,["A: horizontal","B: vertical","C: diagonal"],["(8, 1)","(1, 8)","(8, 8)"])):
    x0=57+280*j;y0=69;step=25
    for i in range(8):
        b+=line(x0+i*step,y0,x0+i*step,y0+7*step,"#e1e0dc")
        b+=line(x0,y0+i*step,x0+7*step,y0+i*step,"#e1e0dc")
    for x,y in G: b+=circle(x0+x*step,y0+(7-y)*step,5)
    b+=text(x0+87.5,277,label,17)+text(x0+87.5,304,counts,16)
b+=text(420,343,"Each subgroup has eight elements; marginal sizes need not multiply to the joint size.",15)
save("02-joint.svg","One subgroup, two tests","Three exact subgroups of (Z/8Z)^2.",b,362)
print("PASS: 13 deficit values, three groups, exact image cardinalities and closure")
