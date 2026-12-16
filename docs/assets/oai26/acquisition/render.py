"""Deterministic mathematical plates; integer histograms independently recomputed."""
from pathlib import Path
from itertools import product
from collections import Counter
here=Path(__file__).resolve().parent
blue='#36678b'; green='#287c72'; gold='#ae6e26'; ink='#263443'; gray='#adb6ba'
def svg(h,title,b):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 {h}" role="img" aria-label="{title}" font-family="Georgia,serif"><title>{title}</title><rect width="680" height="{h}" rx="5" fill="#f9f6ed"/>{b}</svg>\n'
def t(x,y,s,size=16,c=ink):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-size="{size}" fill="{c}">{s}</text>'
def line(x,y,a,b,c=gray,w=1.5):
    return f'<line x1="{x}" y1="{y}" x2="{a}" y2="{b}" stroke="{c}" stroke-width="{w}"/>'
def dot(x,y,c=blue,r=4):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
xs=list(product(range(2),repeat=4))
A=Counter((x*y,x*z) for x,y,z,w in xs)
B=Counter((x*y,z*w) for x,y,z,w in xs)
labels=list(product(range(2),repeat=2))
counts=[[C[q] for q in labels] for C in (A,B)]
assert counts==[[10,2,2,2],[9,3,3,1]]
b=t(170,28,'One common operand',20)+t(510,28,'Independent operands',20)
b+=t(170,53,'(xy, xz)',17,blue)+t(510,53,'(xy, zw)',17,gold)
for j,vals in enumerate(counts):
    for k,v in enumerate(vals):
        x=62+340*j+61*k; y=232-13*v
        b+=f'<rect x="{x-21}" y="{y}" width="42" height="{13*v}" fill="{[blue,gold][j]}"/>'
        b+=t(x,y-8,v,16)+t(x,253,''.join(map(str,labels[k])),14)
    b+=line(34+340*j,232,305+340*j,232)
    b+=t(170+340*j,280,'Each output is 1 on 4 of 16 inputs.',13)
b+=t(340,317,'Both outputs are 1:  2 of 16  versus  1 of 16.',18)
(here/'01-joint-counts.svg').write_text(svg(337,'Exact joint counts 10 2 2 2 compared with 9 3 3 1; marginals equal',b))
b=t(340,26,'Four 8 × 8 grids, one scalar response each',20)
for k in range(4):
    x0=31+166*k; y0=45
    for i in range(8):
        for j in range(8):
            x=x0+16*j; y=y0+16*i
            if j<7:b+=line(x,y,x+16,y)
            if i<7:b+=line(x,y,x,y+16)
            b+=dot(x,y,blue,2.6)
    x=x0+56
    b+=line(x,160,x,191,green,2)+t(x,210,'q'+str(k+1),15,green)
    b+=t(x,228,'64 inputs · 112 ANDs',11)
for a,c,x,y in [(87,253,170,264),(419,585,502,264)]:
    b+=line(a,235,x,y,green,2)+line(c,235,x,y,green,2)+dot(x,y,gold,7)
b+=line(170,271,340,303,green,2)+line(502,271,340,303,green,2)+dot(340,303,gold,7)
b+=t(340,331,'256 inputs · 451 ANDs · reduced boundary width 3',19)
b+=t(340,353,'32 count Gauss sums + 38 joins; one witness reconstructed separately',13)
(here/'02-region-reduction.svg').write_text(svg(370,'Four 8 by 8 grids of edge products, each summarized by parity, feeding a three gate tree',b))
print('PASS exact joint counts and literal grid-bank construction')
