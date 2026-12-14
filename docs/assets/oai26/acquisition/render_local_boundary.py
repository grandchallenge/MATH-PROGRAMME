"""Deterministic schematic of exact local live interfaces (not measured timing)."""
from pathlib import Path
from html import escape
p=Path(__file__).resolve().parent
blue='#36678b'; gold='#ae6e26'; green='#287c72'; ink='#263443'; gray='#b9bdbb'
def t(x,y,s,size=16,c=ink):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" text-anchor="middle">{escape(s)}</text>'
def l(x,y,a,b,c=gray,w=2,d=''):
    return f'<line x1="{x}" y1="{y}" x2="{a}" y2="{b}" stroke="{c}" stroke-width="{w}"'+(' stroke-dasharray="5 4"' if d else '')+'/>'
def rect(x,y,w,h,c,fill):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" stroke="{c}" fill="{fill}"/>'
b=t(340,25,'A chain remembers only what the future can use',20)
b+=t(171,54,'Completed banks',16,blue)+t(507,54,'Future banks',16,green)
for i in range(6):
    x=30+i*110
    b+=rect(x,103,70,54,blue if i<3 else green,'#e7edf0' if i<3 else '#e4efeb')
    b+=t(x+35,125,'Bank '+str(i+1),14)+t(x+35,144,'private',12)
    if i<5:
        c=gold if i==2 else gray
        b+=l(x+70,130,x+110,130,c,4 if i==2 else 2)+t(x+90,119,'s'+str(i+1),13,c)
# The exact live obligations in the skip-reference variant.
b+=l(320,65,320,216,gold,2,'d')
b+=t(320,81,'cut',13,gold)
for a,y,label in [(175,174,'g2'),(285,197,'g3')]:
    b+=l(a,157,a,y,blue,1.5)+l(a,y,395,y,blue,2)+l(395,y,395,157,blue,1.5)
    b+=t(345,y-4,label,13,blue)
b+=t(340,242,'Retain s3 and two live gate summaries; forget completed private histories.',15)
b+=l(30,257,650,257,gray,1)
b+=t(340,282,'32-layer adjacent-only control',19)
b+=t(169,310,'Global shared rank 31',16,gold)+t(510,310,'Local raw rank 1 + gate rank 1',16,green)
b+=t(169,342,'2,147,483,648 conditions',23,gold)+t(510,342,'At most 4 states per cut',23,green)
b+=t(340,371,'Different work units; local algorithm also charges character compilation, transitions and witnesses.',12)
s='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 389" role="img" aria-label="Six-layer path with one shared raw bit and two live gate summaries crossing a cut; 32-layer adjacent-only rank comparison" font-family="Georgia,serif"><rect width="680" height="389" rx="5" fill="#f9f6ed"/>'+b+'</svg>\n'
(p/'03-local-live-boundary.svg').write_text(s)
print('PASS local boundary schematic')
