#!/usr/bin/env python3
"""Deterministic, dependency-free exact and schematic SCC teaching plates."""
from pathlib import Path
from html import escape
from xml.etree import ElementTree as ET
from itertools import product
from math import comb

OUT = Path(__file__).resolve().parents[1] / "docs/assets/scc"
OUT.mkdir(parents=True, exist_ok=True)
PAPER="#faf7ee"; INK="#142941"; MUTED="#4d6072"; RULE="#c7c6b9"; TEAL="#276c70"; PALE="#d6e5df"; GOLD="#966a28"; WARM="#f1e4cc"; WHITE="#fffdf7"
def txt(x,y,s,size=20,fill=INK,anchor="start",weight="400",serif=False):
    return f'<text x="{x}" y="{y}" font-family="{ "Georgia, serif" if serif else "Arial, sans-serif"}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{escape(str(s))}</text>'
def rect(x,y,w,h,fill=WHITE,stroke=RULE,rx=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}"/>'
def line(x,y,x2,y2,c=RULE,w=1,arrow=False,dash=False):
    return f'<path d="M{x} {y} L{x2} {y2}" fill="none" stroke="{c}" stroke-width="{w}"'+(' marker-end="url(#arrow)"' if arrow else '')+(' stroke-dasharray="5 5"' if dash else '')+'/>'
def circle(x,y,r,fill=PALE,stroke=TEAL):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}"/>'
def write(name,num,label,h,desc,parts):
    title=f"Plate {num} — {label}"
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 {h}" role="img" aria-labelledby="title description"><title id="title">{escape(title)}</title><desc id="description">{escape(desc)}</desc><defs><marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10Z" fill="{TEAL}"/></marker></defs><rect width="760" height="{h}" fill="{PAPER}"/>'+txt(24,30,f"SCC  /  {num}     {label.upper()}",15,GOLD,weight="700")+line(24,44,736,44)+''.join(parts)+'</svg>\n'
    ET.fromstring(svg)
    (OUT/f"{name}.svg").write_text(svg,encoding="utf-8")
# I: literal coefficient matrices and exact costs, with sparse annotation.
p=[]
for x,title,sub,dense,cost in [(48,"Shared structure","All cross-pairings",True,1),(416,"Independent structure","Matched pairings only",False,8)]:
    p += [txt(x,82,title,27,serif=True),txt(x,108,sub,17,MUTED)]
    for i in range(8):
        p += [txt(x+45+i*29+13,140,f"y{i+1}",13,MUTED,"middle"),txt(x+30,164+i*29,f"x{i+1}",13,MUTED,"end")]
        for j in range(8):
            p += [rect(x+45+j*29,146+i*29,26,26,TEAL if dense or i==j else WHITE,TEAL if dense or i==j else RULE,2)]
    p += [txt(x+45,404,"64 nonzero entries" if dense else "8 nonzero entries",18,MUTED),txt(x+45,441,str(cost),36,INK,weight="700",serif=True),txt(x+83,439,"multiplication" if dense else "multiplications",19,INK)]
p += [line(380,65,380,449,RULE),line(24,459,736,459),txt(380,489,"Coefficient count grows; independent rank determines this cost.",19,INK,"middle",serif=True)]
write("01-compression","01","The cost of independent relations",510,"Two literal 8 by 8 coefficient matrices over F2. All 64 entries of the first are one; only 8 diagonal entries of the second are one. Their exact multiplicative complexities are one and eight.",p)
# II: exact 16 monomials grouped by factor choices; exact three-gate factorization.
p=[txt(32,77,"Four pairs, sixteen terms",26,serif=True),txt(32,101,"Choose one symbol from each pair.",17,MUTED)]
terms=[''.join(t) for t in product("ab","cd","ef","gh")]
for i,t in enumerate(terms):
    x=32+(i%4)*88;y=126+(i//4)*42
    p += [rect(x,y,76,32,WHITE,RULE,3),txt(x+38,y+22,t,18,INK,"middle",serif=True)]
p += [line(400,63,400,338),txt(420,77,"Three products",26,serif=True),txt(420,101,"Reuse the factors.",17,MUTED)]
for i,s in enumerate(["a+b","c+d","e+f","g+h"]):
    x=416+i*81;p += [rect(x,128,72,35,WHITE,RULE,3),txt(x+36,151,s,17,INK,"middle"),line(x+36,163,492+(i//2)*162,204,TEAL,1.6)]
for x in [492,654]:
    p += [circle(x,218,17),txt(x,224,"×",23,TEAL,"middle",weight="700"),line(x,235,573,265,TEAL,1.6)]
p += [circle(573,280,17),txt(573,286,"×",23,TEAL,"middle",weight="700"),line(573,298,573,322,TEAL,1.6,True),txt(573,345,"F",23,INK,"middle",serif=True),txt(32,323,"2⁴ terms",23,INK,serif=True),line(24,363,736,363),txt(380,393,"The expanded expression and the small circuit compute the same function.",18,INK,"middle",serif=True)]
write("02-factorization","02","Compression through composition",416,"All sixteen terms of (a+b)(c+d)(e+f)(g+h), and a binary multiplication tree using exactly three products.",p)
# III: literal degree histogram and promoted monomial list for four variables.
before=[comb(4,r) for r in range(5)]
R=[comb(2,r) if 0<=r<=2 else 0 for r in range(5)]
after=[before[r]+(R[r-1] if r>=1 else 0)-(R[r-2] if r>=2 else 0) for r in range(5)]
assert after==[1,5,7,3,0] and sum(before)==sum(after)==16
p=[txt(28,78,"Before: affine primitives",23,serif=True),txt(28,104,"After: one new primitive y = ab",19,TEAL,weight="700"),txt(45,142,"Degree",16,MUTED),txt(151,142,"Before",16,MUTED),txt(385,142,"After",16,TEAL)]
for r in range(5):
    y=158+r*45
    p += [txt(74,y+24,r,20,INK,"middle"),line(29,y+39,731,y+39,RULE)]
    for j in range(before[r]):p += [rect(153+j*27,y+3,22,27,WHITE,MUTED,2)]
    for j in range(after[r]):p += [rect(385+j*27,y+3,22,27,PALE,TEAL,2)]
    p += [txt(347,y+24,before[r],18,MUTED,"end"),txt(607,y+24,after[r],18,TEAL,"end")]
p += [txt(651,142,"Change",16,MUTED,"middle")]
for r in range(5):
    diff=after[r]-before[r];p += [txt(651,182+r*45,("+" if diff>0 else "")+str(diff),20,TEAL if diff>0 else INK,"middle")]
p += [line(24,388,736,388),txt(28,420,"The four promotions",23,serif=True)]
for i,(s,t) in enumerate([("ab","y"),("abc","yc"),("abd","yd"),("abcd","ycd")]):
    x=28+i*180;p += [txt(x,455,s,20,INK,serif=True),line(x+65,448,x+104,448,TEAL,2,True),txt(x+114,455,t,20,TEAL,serif=True)]
p += [txt(28,489,"Each named direction falls by exactly one degree; all share y.",19,MUTED)]
write("03-promotion","03","The graded promotion law",512,"Exact graded dimensions on four input bits before and after computing ab: before 1,4,6,4,1; after 1,5,7,3,0. The four directions ab, abc, abd, abcd drop one degree.",p)

# IV: exact four operand-value cells for g=ab, on n=4 inputs.
p=[txt(28,79,"Four possible joint values",27,serif=True),txt(28,104,"Each cell has four assignments of the remaining bits c,d.",18,MUTED)]
for i,(a,b) in enumerate(product(range(2),repeat=2)):
    x=30+i*179;fill=PALE if a*b else WHITE
    p += [rect(x,132,166,164,fill,TEAL if a*b else RULE,3),txt(x+83,160,f"a={a}    b={b}",20,INK,"middle",weight="700"),txt(x+83,184,f"g = {a*b}",18,TEAL if a*b else MUTED,"middle")]
    for j,(c,d) in enumerate(product(range(2),repeat=2)):
        dx=x+25+(j%2)*65;dy=199+(j//2)*40
        p += [rect(dx,dy,51,28,PAPER,RULE,3),txt(dx+25.5,dy+19,f"{a}{b}{c}{d}",15,INK,"middle")]
p += [line(24,317,736,317),txt(28,349,"Why the smallest cell controls the rank",22,serif=True),txt(28,378,"Complement either operand: the old degree-two symbol stays the same.",18,INK),txt(28,404,"Its rank is bounded by the support of each of the four indicators.",18,INK),txt(28,447,"Four cells  →  capacity at most 2ⁿ⁻²",25,TEAL,serif=True)]
write("04-cell-ceiling","04","A sharp one-gate ceiling",470,"Exact four-cell partition of the sixteen assignments of a,b,c,d. The indicator ab is one on four assignments. Complementing operands keeps the degree-two symbol unchanged, so the smallest cell bounds the graded rank.",p)
# V: literal equality of two evaluation paths and schematic successor construction.
p=[txt(28,78,"Two ways to compute the same product",26,serif=True),txt(28,104,"Work over the binary field. One old gate, one new gate.",18,MUTED)]
for x,s in [(172,"a"),(380,"b"),(588,"c")]:
    p += [circle(x,144,22,WHITE,MUTED),txt(x,152,s,25,INK,"middle",serif=True)]
for x,x1,x2,s,c in [(250,172,380,"y = ab",MUTED),(510,172,588,"t = ac",TEAL)]:
    p += [line(x1,166,x-45,207,c,1.6),line(x2,166,x+45,207,c,1.6),rect(x-67,207,134,45,PALE if x==510 else WHITE,c,4),txt(x,236,s,22,c,"middle",serif=True)]
p += [line(250,252,250,292,MUTED,2,True),line(510,252,510,292,TEAL,2,True),txt(250,321,"cy",30,INK,"middle",serif=True),txt(510,321,"bt",30,TEAL,"middle",serif=True),txt(380,321,"=",32,INK,"middle",serif=True),line(250,334,380,369,MUTED,1.8),line(510,334,380,369,TEAL,1.8),rect(296,369,168,51,WARM,GOLD,4),txt(380,401,"abc",27,INK,"middle",serif=True),txt(380,449,"A new symbol; an old dependency.",21,INK,"middle",serif=True)]
write("05-syzygy","05","The relation between relationships",475,"The exact Boolean products y=ab and t=ac obey cy=bt=abc. The geometry and edge placement are schematic, while the equations are literal.",p)
# VI: schematic algebra presentation with explicit relation text.
p=[txt(28,78,"A complete one-step presentation",26,serif=True),txt(28,104,"Three mathematical operations, not three computational gates.",18,MUTED)]
for i,(head,formula,caption) in enumerate([("I. Inherit","C = A/(q)","Forget the old grade-two symbol."),("II. Adjoin","C[t]/(t²)","Introduce its new grade-one symbol."),("III. Relate","ta = δ(a)","For each a in the residual module H.")]):
    y=132+i*97
    p += [rect(28,y,704,76,WHITE,RULE,3),txt(46,y+25,head,16,GOLD,weight="700"),txt(214,y+33,formula,27,INK,serif=True),txt(214,y+59,caption,17,MUTED)]
    if i<2:p += [line(380,y+76,380,y+94,TEAL,1.8,True)]
p += [line(24,427,736,427),txt(380,459,"A′ = C[t] / (t², ta + δ(a) : a ∈ H)",26,INK,"middle",serif=True),txt(380,486,"The inherited quotient alone does not determine the correction.",17,MUTED,"middle")]
write("06-quotient","06","Quotient, primitive, cross-relations",510,"Schematic dependency sequence for the exact presentation of the successor algebra: quotient A by q, adjoin the square-zero t, and impose ta=delta(a) for every residual relation a.",p)
# VII: literal 16 spectator monomials.
p=[txt(28,78,"One correction direction, many consequences",26,serif=True),txt(28,104,"Append four unused independent switches p,q,r,s.",18,MUTED)]
p += [rect(28,208,181,90,PALE,TEAL,4),txt(118.5,239,"One direction",16,TEAL,"middle",weight="700"),txt(118.5,274,"b → cy",29,INK,"middle",serif=True)]
vars_="pqrs"; monomials=[''.join(c for j,c in enumerate(vars_) if (m>>j)&1) or '1' for m in range(16)]
for i,m in enumerate(monomials):
    x=306+(i%4)*105;y=145+(i//4)*61
    p += [line(209,253,x,y+22,TEAL,0.9)]
for i,m in enumerate(monomials):
    x=306+(i%4)*105;y=145+(i//4)*61
    p += [rect(x,y,94,45,WHITE,TEAL,3),txt(x+47,y+28,m,20,INK,"middle",serif=True)]
p += [txt(518,407,"16 independent directions",21,TEAL,"middle",weight="700"),line(24,427,736,427),txt(380,456,"Still two gates in total: y = ab, then t = ac.",21,INK,"middle",serif=True)]
write("07-spectators","07","The spectator obstruction",479,"Four spectator coordinates yield sixteen square-free monomials, listed literally. Tensoring the one correction direction with these monomials amplifies its rank to sixteen without further multiplication gates.",p)
# VIII: literal assignment support, schematic split of cohomology without dimension claim.
p=[txt(28,78,"Complementary support regions",26,serif=True),txt(28,103,"Example: g = ac on three input bits.",18,MUTED)]
for i,g in enumerate([1,0]):
    x=28 if i==0 else 270;w=220 if i==0 else 462
    p += [rect(x,130,w,161,PALE if g else WHITE,TEAL if g else RULE,4),txt(x+20,160,f"g = {g}",23,TEAL if g else INK,weight="700")]
    vals=[f"{a}{b}{c}" for a,b,c in product(range(2),repeat=3) if a*c==g]
    for j,s in enumerate(vals):
        dx=x+20+(j%3)*77;dy=180+(j//3)*42
        p += [rect(dx,dy,66,32,PAPER,RULE,3),txt(dx+33,dy+22,s,17,INK,"middle")]
    p += [txt(x+20,272,f"{len(vals)} input assignments",17,MUTED)]
p += [line(138,291,138,325,TEAL,1.8,True),line(501,291,501,325,TEAL,1.8,True),txt(138,352,"im P",24,TEAL,"middle",serif=True),txt(501,352,"im (1+P)",24,INK,"middle",serif=True),txt(380,398,"L = im P  ⊕  im (1+P)",26,INK,"middle",serif=True),txt(380,425,"Cell sizes are literal; the cohomology dimensions are not depicted.",17,MUTED,"middle")]
write("08-projections","08","Complementary projections",450,"Exact assignment sets for ac=1 and ac=0 on three variables (two and six respectively). Arrows schematically indicate that the cohomology projections admit representatives supported in these sets; no equality of set size and dimension is claimed.",p)

# IX: exact gluing dimensions for f=a before and after g=bc.
p=[txt(28,78,"The target is already known: f = a",26,serif=True),txt(28,105,"Three input bits; compare independent and joint expressions.",18,MUTED)]
for x,head,vals,classes in [(28,"Before the gate",(3,3,4,2),"ab, ac"),(396,"After computing bc",(4,4,5,3),"ab, ac, abc")]:
    p += [rect(x,126,336,268,WHITE,RULE,4),txt(x+16,155,head,23,serif=True)]
    for j,(label,value) in enumerate(zip(("On a = 0","On a = 1","Joint space","Gluing gap"),vals)):
        y=171+j*38
        p += [txt(x+16,y+22,label,18,INK),txt(x+305,y+22,value,23,TEAL if j==3 else INK,"end",weight="700")]
        for k in range(value):
            p += [rect(x+167+k*20,y+4,16,19,PALE if j==3 else PAPER,TEAL if j==3 else RULE,2)]
    p += [line(x+16,321,x+320,321),txt(x+16,350,"Independent gap classes",16,MUTED),txt(x+16,377,classes,23,INK,serif=True)]
p += [txt(380,425,"Gluing dimension rises from 2 to 3.",23,TEAL,"middle",serif=True),txt(380,453,"The cost of computing a is still zero multiplications.",18,MUTED,"middle")]
write("09-target-gluing","09","The target-relative gluing obstruction",480,"Exact dimensions of the two target-region restrictions and the joint degree-one space for target a, before and after computing bc. The gluing quotient dimensions are 3+3-4=2 and 4+4-5=3. In each panel the named classes form a basis of the quotient. The target a is an input and costs zero multiplications.",p)

# X: exact tensor-indexed generator basis at m=3; one degree-one generator.
p=[txt(28,78,"One gate, eight high-grade generators",26,serif=True),txt(28,105,"Three relevant pairs; f = ab(1+x₁y₁)(1+x₂y₂)(1+x₃y₃).",17,MUTED)]
for i in range(3):
    x=32+240*i;p += [rect(x,128,216,88,WHITE,RULE,4),txt(x+108,151,f"Pair {i+1}",16,MUTED,"middle",weight="700"),txt(x+108,182,f"U{i+1}  or  V{i+1}",24,INK,"middle",serif=True),txt(x+108,202,"Two choices",15,TEAL,"middle")]
p += [txt(380,245,"Tensor all choices",20,TEAL,"middle",serif=True),line(380,252,380,270,TEAL,2,True)]
for i,choice in enumerate(product("UV",repeat=3)):
    x=30+(i%4)*180;y=280+(i//4)*50
    label="z "+" ".join(f"{c}{j+1}" for j,c in enumerate(choice))
    p += [rect(x,y,170,38,PALE,TEAL,3),txt(x+85,y+25,label,19,INK,"middle",serif=True)]
p += [line(24,388,736,388),txt(28,421,"Grade 1",17,MUTED),txt(28,451,"1 generator: t+z",23,INK,serif=True),txt(390,421,"Grade 4",17,MUTED),txt(390,451,"8 independent generators",23,TEAL,serif=True),txt(380,487,"The target itself needs just seven multiplications.",20,INK,"middle",serif=True)]
write("10-generator-birth","10","Minimality is not computational independence",510,"Exact basis indexing for m=3: eight products of z and one of U_i or V_i from each of three essential pairs. There is also one degree-one generator t+z. The target requires exactly seven multiplication gates. The boxes show tensor choices, not a circuit.",p)

# XI: exact frequency-slice comparison for the parity geometry theorem.
p=[txt(28,78,"Same number of odd coefficients; different geometry",25,serif=True),txt(28,106,"A slice at any fixed v, using three binary coordinates of u.",17,MUTED)]
for x,head,marked in [(30,"Affine reference",{0,1,2,3}),(398,"Actual target",{0,1,2,4})]:
    p += [rect(x,130,332,247,WHITE,RULE,4),txt(x+166,161,head,23,INK,"middle",serif=True)]
    for j in range(8):
        dx=x+29+(j%4)*72;dy=181+(j//4)*72;on=j in marked
        p += [rect(dx,dy,62,55,PALE if on else PAPER,TEAL if on else RULE,3),txt(dx+31,dy+33,format(j,'03b'),20,TEAL if on else MUTED,"middle",weight="700" if on else "400")]
    p += [txt(x+166,347,"000 + 001 + 010 = 011",17,INK,"middle")]
    p += [txt(x+166,368,"011 is present" if 3 in marked else "011 is absent",16,TEAL if 3 in marked else GOLD,"middle",weight="700")]
p += [line(24,394,736,394),txt(380,427,"Both patterns have four points.",21,INK,"middle",serif=True),txt(380,455,"Only the reference is closed under affine combinations.",19,INK,"middle"),txt(380,485,"The actual target cannot attain zero spectral slack.",20,TEAL,"middle",serif=True)]
write("11-spectral-parity","11","Joint spectral coherence",510,"Exact three-coordinate slice of odd Walsh numerator support for the constructed target, contrasted with an affine reference of equal size. The actual marked frequencies are 000,001,010,100 and lack 011; the affine reference contains 000,001,010,011. All other u coordinates are zero and v is fixed.",p)

# XII: exact one-gate matrix and its local residue capacity.
p=[txt(28,78,"One gate acts on four related spectra",26,serif=True),txt(28,104,"The same signed integer map is used at every frequency.",18,MUTED)]
H=((1,1,1,-1),(1,1,-1,1),(1,-1,1,1),(-1,1,1,1))
for i,row in enumerate(H):
    for j,val in enumerate(row):
        x=265+j*51;y=134+i*46
        p += [rect(x,y,44,39,WARM if val<0 else PALE,GOLD if val<0 else TEAL,3),txt(x+22,y+26,str(val),20,INK,"middle")]
p += [txt(127,136,"Old quartet",17,MUTED,"middle"),txt(127,183,"1, 0, 0, 0",24,INK,"middle",serif=True),line(201,192,252,192,TEAL,2,True),line(478,192,529,192,TEAL,2,True),txt(635,136,"New quartet",17,MUTED,"middle"),txt(635,183,"1, 1, 1, −1",24,INK,"middle",serif=True),txt(635,222,"Modulo four:",17,MUTED,"middle"),txt(635,249,"1, 1, 1, 3",23,INK,"middle",serif=True),line(24,329,736,329),txt(28,363,"The local image modulo four",23,serif=True)]
for i in range(256):
    x=34+(i%32)*21;y=385+(i//32)*17
    p += [rect(x,y,17,13,TEAL if i<16 else WHITE,TEAL if i<16 else RULE,1)]
p += [txt(380,551,"16 admissible integer-image quartets out of 256.",20,INK,"middle",serif=True),txt(380,577,"Four bits of local congruence deficit; not a circuit count.",17,MUTED,"middle")]
write("12-gate-carry","12","Exact shared carry transport",598,"The literal four by four signed gate matrix maps the old quartet 1,0,0,0 to 1,1,1,-1, or 1,1,1,3 modulo four. The count grid marks exactly 16 of 256 cells; its positions are not actual tuple identities.",p)
# XIII: exact common-gauge bit planes of a six-bit cubic bent specimen.
p=[txt(28,78,"One quadratic gauge; four numerator planes",26,serif=True),txt(28,104,"f(x,y) = x·y + y₁y₂y₃; five gates; scaled residue modulo 16.",17,MUTED)]
for a in range(8):
    x=177+a*69
    p += [txt(x+29,143,format(a,'03b'),16,INK,"middle")]
p += [txt(28,143,"Frequency a",17,MUTED),txt(28,181,"Residue",17,INK)]
values=[4 if a!=7 else 12 for a in range(8)]
for a,val in enumerate(values):
    x=177+a*69
    p += [rect(x,154,58,39,WHITE,RULE,3),txt(x+29,180,val,20,INK,"middle",weight="700")]
for row,j in enumerate((3,2,1,0)):
    y=209+row*48;p += [txt(28,y+27,f"Bit {j}",18,INK)]
    for a,val in enumerate(values):
        bit=(val>>j)&1;x=177+a*69
        p += [rect(x,y,58,38,PALE if bit else WHITE,TEAL if bit else RULE,3),txt(x+29,y+25,bit,20,TEAL if bit else MUTED,"middle",weight="700" if bit else "400")]
p += [line(24,412,736,412),txt(28,445,"All eight choices of b give this same table.",22,INK,serif=True),txt(28,475,"Removing the common sign (−1)^(a·b) leaves the cubic sign.",18,MUTED),txt(28,503,"The whole residue factors through a; its planes are not fitted separately.",17,TEAL,weight="700")]
write("13-common-gauge","13","Simultaneous numerator planes",528,"Exact residues of 2^5 times the normalized Walsh spectrum of x dot y plus y1 y2 y3, after removing the quadratic sign (-1)^(a dot b). The residue modulo sixteen is four for seven a values and twelve for a=111. Every b gives the same table.",p)

# XIV: literal three-bit truth table, one omitted value, and one-gate completion.
p=[txt(28,78,"Every seven-point test passes; the eighth matters",25,serif=True),
   txt(28,105,"Three bits, with ab, ac and bc already available.",18,MUTED)]
for i in range(8):
    x=181+i*67
    p += [txt(x+29,144,format(i,'03b'),16,INK,"middle")]
p += [txt(28,144,"Input abc",17,MUTED)]
rows=[("Target f", [0]*7+[1]),("Example test", [0]*7+[None]),("Quadratic fit",[0]*8)]
for r,(label,bits) in enumerate(rows):
    y=158+r*51
    p += [txt(28,y+25,label,18,INK)]
    for i,b in enumerate(bits):
        x=181+i*67
        p += [rect(x,y,58,39,PALE if b==1 else WARM if b is None else WHITE,TEAL if b==1 else GOLD if b is None else RULE,3),
              txt(x+29,y+26,"?" if b is None else b,20,TEAL if b==1 else GOLD if b is None else MUTED,"middle",weight="700" if b==1 or b is None else "400")]
p += [line(24,319,736,319),txt(28,349,"Before: seven independent directions",23,serif=True),
      txt(28,375,"All 128 even-parity tables are available.",17,MUTED),
      txt(28,400,"The full target has odd parity.",17,GOLD,weight="700"),
      rect(545,343,178,60,WHITE,RULE,4),
      txt(634,368,"Seven-point tests",16,MUTED,"middle"),
      txt(634,390,"all pass",21,TEAL,"middle",weight="700"),
      line(28,421,732,421),txt(28,453,"One new product: (ab)c",23,serif=True),
      txt(28,480,"All 256 tables now lie in the available span.",17,MUTED),
      txt(28,506,"Eight points exposed the conflict; one gate removed it.",19,TEAL,weight="700")]
write("14-joint-interpolation","14","Local success and global compatibility",531,"Exact truth values of abc on eight inputs. Omitting 111 gives a seven-point request satisfied by the zero quadratic. Every other seven-point restriction is also satisfiable because every even-parity truth table is quadratic on three bits. The complete cubic has odd parity; adding (ab)c extends the dimension from seven to eight.",p)

# XV: exact signed term word and reuse of a common pair of acquired functions.
p=[txt(28,78,"Acquire the term once; reuse its bits",26,serif=True),txt(28,105,"At inactive weight i = 1, the integer contribution is 2(A − 2B).",18,MUTED)]
for x,w,label in [(28,115,"Validity A"),(148,115,"Negative B"),(268,118,"Integer"),(391,70,"Bit 3"),(466,70,"Bit 2"),(541,70,"Bit 1"),(616,70,"Bit 0")]:
    p += [rect(x,130,w,38,PALE,RULE,3),txt(x+w/2,154,label,16,INK,"middle",weight="700")]
for row,(a,b,value) in enumerate([(0,0,0),(1,0,2),(1,1,-2)]):
    y=179+row*53
    for x,w,label in [(28,115,str(a)),(148,115,str(b)),(268,118,str(value))]:
        p += [rect(x,y,w,44,WHITE,RULE,3),txt(x+w/2,y+28,label,22,INK,"middle")]
    for j in range(4):
        bit=(value>>(3-j))&1;x=391+j*75
        p += [rect(x,y,70,44,PALE if bit else WHITE,TEAL if bit else RULE,3),txt(x+35,y+28,bit,22,TEAL if bit else MUTED,"middle")]
p += [line(24,349,736,349),txt(28,383,"A is the first potentially nonzero bit.",22,INK,serif=True),txt(28,412,"B is reused at every higher bit. Lower bits are zero.",19,MUTED),txt(28,453,"A carry is ab + (a + b)c: two ANDs per column.",22,TEAL,serif=True),txt(28,479,"The arithmetic uses a fixed term order and stored carries.",18,MUTED)]
write("15-residue-acquisition","15","One bank, many residue levels",505,"Exact two's-complement words modulo sixteen for one admissibility/sign pair at weight one: zero, positive two and negative two. Negative is represented by 1110. All higher bits reuse the same sign function; the carry formula is over F2.",p)
# XVI: exact coefficient divisibility region.
p=[txt(28,78,"Divisibility restricts interaction order",26,serif=True),txt(28,105,"Integer multilinear coefficients on one common syndrome slice.",18,MUTED)]
for d in range(9):
    x=166+d*60
    p += [txt(x+25,387,d,19,INK,"middle")]
    for v in range(5):
        y=324-v*48;ok=v>=(d+1)//2
        p += [rect(x,y,51,42,PALE if ok else WHITE,TEAL if ok else RULE,3),txt(x+25,y+27,"✓" if ok else "×",20,TEAL if ok else MUTED,"middle")]
for v in range(5):
    p += [txt(143,351-v*48,v,19,INK,"end")]
p += [txt(28,145,"Valuation",18,MUTED),txt(435,414,"Monomial degree",18,MUTED,"middle"),line(24,433,736,433),txt(28,465,"Admissible only when valuation ≥ ceiling(degree / 2).",20,TEAL,serif=True),txt(28,491,"For example, a degree-five coefficient must be divisible by eight.",17,INK)]
write("16-coefficient-lattice","16","The common integer lattice",516,"Exact admissibility diagram for degrees zero through eight and valuations zero through four. Each checkmark represents the necessary inequality v2(c) >= ceil(d/2); crosses are excluded, not empirical data.",p)
# XVII: literal inverse-chain expansion, ell=3, seven-bit permutation.
p=[txt(28,78,"A cubic decision can have a high-degree dual",25,serif=True),txt(28,105,"Three triangular updates; w₁,w₂,w₃ remain unchanged.",18,MUTED)]
for i,(label,value) in enumerate([("z₀","a₀"),("z₁","a₁ + w₁a₀"),("z₂","a₂ + w₂a₁ + w₂w₁a₀"),("z₃","a₃ + w₃a₂ + w₃w₂a₁ + w₃w₂w₁a₀")]):
    y=132+i*65
    p += [rect(28,y,704,52,PALE if i==3 else WHITE,TEAL if i==3 else RULE,4),txt(46,y+33,label+" =",22,INK,serif=True),txt(140,y+33,value,22,INK,serif=True)]
p += [line(24,406,736,406),txt(28,441,"Original decision: degree 3",21,INK,serif=True),txt(28,471,"Dual: degree 5, from b₃w₃w₂w₁a₀",22,TEAL,serif=True),txt(28,503,"14 inputs: at least 8 ANDs; an explicit construction uses 10.",18,MUTED)]
write("17-inverse-chain","17","Dual complexity from a cheap forward map",528,"Literal expansion of the inverse permutation for ell=3. The forward decision is cubic, while the dual contains the degree-five monomial b3 w3 w2 w1 a0. The lower and upper gate bounds are eight and ten respectively.",p)

# XVIII: literal count recovery in an eight-witness example.
p=[txt(28,78,"One gate reveals a count already present",26,serif=True),txt(28,106,"Eight possible witnesses; three accept. All values are exact.",18,MUTED)]
for i in range(8):
    x=32+i*89;yes=i<3
    p += [rect(x,130,79,52,PALE if yes else WHITE,TEAL if yes else RULE,4),txt(x+39.5,151,format(i,'03b'),17,INK,"middle"),txt(x+39.5,173,"accept" if yes else "reject",14,TEAL if yes else MUTED,"middle")]
for i,(label,value) in enumerate([("F₀",0),("F₀ + α",8),("F₀ + β",0),("F₀ + α + β",2)]):
    y=208+i*48
    p += [rect(28,y,292,42,PALE if i==3 else WHITE,TEAL if i==3 else RULE,3),txt(45,y+27,label,21,INK,serif=True),txt(290,y+27,value,21,INK,"end")]
p += [line(320,302,392,302,TEAL,2,True),rect(405,247,325,112,PALE,TEAL,4),txt(567,274,"New output: F₀ + αβ",21,INK,"middle",serif=True),txt(567,309,"(0 + 8 + 0 − 2) / 2",23,INK,"middle",serif=True),txt(567,341,"= 3",26,TEAL,"middle",weight="700"),line(24,413,736,413),txt(28,446,"The fourth old mask already encodes the count.",22,INK,serif=True),txt(28,475,"The final gate changes which consequence is visible.",18,MUTED)]
write("18-counting-revelation","18","Acquisition is not contraction",500,"Exact illustrative eight-witness instance with three accepting witnesses, old quartet 0,8,0,2 and new count 3. The witness labels are illustrative, with the displayed acceptance pattern; the arithmetic is literal.",p)

# XIX: literal equality matrix and costs for distinct acquisition tasks.
p=[txt(28,78,"One decision, eight independent residuals",26,serif=True),
   txt(28,105,"Equality on two three-bit strings; all displayed counts are exact.",18,MUTED)]
for i in range(8):
    p += [txt(98+i*37,140,format(i,'03b'),12,MUTED,"middle"),
          txt(65,164+i*37,format(i,'03b'),12,MUTED,"end")]
    for j in range(8):
        x=80+j*37;y=146+i*37
        p += [rect(x,y,32,32,PALE if i==j else WHITE,TEAL if i==j else RULE,2),
              txt(x+16,y+21,1 if i==j else 0,16,TEAL if i==j else MUTED,"middle")]
p += [txt(28,458,"Binary rank = 8",23,INK,serif=True),line(397,130,397,466),
      txt(419,156,"Selected decision",22,INK,serif=True),
      txt(419,183,"Three affine equality bits",16,MUTED),
      txt(419,215,"2 ANDs",30,TEAL,weight="700"),
      line(419,237,730,237),txt(419,270,"Materialized bank",22,INK,serif=True),
      txt(419,298,"Three quadratic products",16,MUTED),
      txt(419,322,"and one cubic product",16,MUTED),
      txt(419,357,"4 ANDs",30,TEAL,weight="700"),
      txt(419,395,"At n bits:",16,MUTED),
      txt(419,422,"n − 1 versus 2ⁿ − n − 1",21,INK,serif=True),
      line(24,479,736,479),txt(28,513,"Independent residuals need not be independently acquired.",22,INK,serif=True)]
write("19-contextual-acquisition","19","Decision versus materialization",540,
      "Literal identity truth table for equality on two three-bit strings, with eight independent residuals. The selected decision costs two ANDs; a materialized basis costs four. The general counts are n minus one and two to the n minus n minus one.",p)

# XX: exact integer size-depth intervals, not fitted curves.
p=[txt(28,78,"The cost of shallow interaction",26,serif=True),
   txt(28,105,"Equality of two 16-bit strings; local functions are free.",18,MUTED)]
p += [txt(28,145,"Mixed depth",17,MUTED),
      txt(292,145,"Necessary",17,MUTED,"end"),
      txt(471,145,"Sufficient",17,MUTED,"end"),
      txt(704,145,"Status",17,MUTED,"end")]
for d,lo,hi in [(1,32767,32767),(2,181,255),(3,18,31),(4,8,15)]:
    y=161+(d-1)*61
    p += [rect(24,y,712,52,PALE if d==1 else WHITE,RULE,3),
          txt(48,y+33,d,23,INK),
          txt(292,y+33,f"{lo:,}",23,INK,"end"),
          txt(471,y+33,f"{hi:,}",23,TEAL,"end"),
          txt(704,y+32,"Exact optimum" if d==1 else "Bounded interval",17,TEAL if d==1 else MUTED,"end")]
p += [line(24,416,736,416),
      txt(28,452,"The target has not changed.",25,INK,serif=True),
      txt(28,483,"Greater depth permits more reuse of acquired relationships.",19,MUTED),
      txt(28,512,"Without the depth restriction, equality needs only 15 ANDs.",18,TEAL)]
write("20-mixed-depth-capacity","20","Size versus mixed depth",540,
      "Exact integer lower and constructive upper bounds for equality of two sixteen-bit strings at mixed depths one through four: 32767 to 32767, 181 to 255, 18 to 31, and 8 to 15. The depth-one interval is exact; the other optima are not determined. Local functions are free.",p)

# XXI: exact three-bit interfaces; intersection need not carry an exact proof.
p=[txt(28,78,"Two valid certificates, one invalid exact intersection",24,serif=True),txt(28,104,"Three input bits; V₀ contains 1, a, b, c.",18,MUTED)]
p += [rect(254,127,252,48,WHITE,RULE,4),txt(380,158,"V₀  (dimension 4)",22,INK,"middle",serif=True)]
for x,label,term in [(28,"Acquire ab","ab, abc"),(420,"Acquire ac","ac, abc")]:
    p += [line(380,175,x+156,207,TEAL,1.7,True),rect(x,207,312,45,WHITE,RULE,3),txt(x+156,236,label,21,INK,"middle",serif=True),line(x+156,252,x+156,277,TEAL,1.7,True),rect(x,277,312,63,PALE,TEAL,4),txt(x+156,301,"Acquire abc",20,INK,"middle"),txt(x+156,325,"V₀ + span("+term+")",19,INK,"middle",serif=True)]
p += [line(184,340,380,374,TEAL,1.7,True),line(576,340,380,374,TEAL,1.7,True),rect(150,374,460,59,WARM,GOLD,4),txt(380,397,"Ordinary intersection: V₀ + span(abc)",20,INK,"middle",serif=True),txt(380,420,"No legal nonredundant first gate stays here.",17,GOLD,"middle",weight="700"),line(24,450,736,450),txt(28,481,"Either route costs 2; acquiring both banks costs 3.",21,INK,serif=True),txt(28,508,"The common output alone hides an indispensable intermediate.",18,MUTED)]
write("21-certificate-hiding","21","Composition and private realization",532,"Exact three-bit example. Both endpoints contain the affine space and two independent monomials. Their intersection adds only abc, not exactly attainable from the affine space. Their join adds ab,ac,abc and costs three products.",p)
# XXII: four local banks, two pairwise merges, one final merge.
p=[txt(28,78,"Certify the family without listing the gates",26,serif=True),txt(28,104,"Four one-bit banks; each has basis 1 and its coordinate.",18,MUTED)]
for i,label in enumerate(("a","b","c","d")):
    x=28+i*180;p += [rect(x,128,164,54,WHITE,RULE,4),txt(x+82,151,"Bank "+label,19,INK,"middle"),txt(x+82,172,"Dimension 2",16,MUTED,"middle"),line(x+82,182,200+(i//2)*360,220,TEAL,1.6,True)]
for x,l in [(42,"Bank ab"),(402,"Bank cd")]:
    p += [rect(x,220,316,75,PALE,TEAL,4),txt(x+158,247,l+" · dimension 4",22,INK,"middle",serif=True),txt(x+158,278,"1 new product",18,TEAL,"middle",weight="700"),line(x+158,295,380,334,TEAL,1.7,True)]
p += [rect(154,334,452,78,PALE,TEAL,4),txt(380,362,"Joint bank · dimension 16",23,INK,"middle",serif=True),txt(380,390,"9 new products",20,TEAL,"middle",weight="700"),line(24,434,736,434),txt(380,466,"Total: 1 + 1 + 9 = 11 = 16 − 5",24,INK,"middle",serif=True),txt(380,494,"The same merge rule works for arbitrary block sizes.",18,MUTED,"middle")]
write("22-tensor-certificate","22","A parameterized tensor-fold certificate",518,"Exact four-variable example. Four local banks of dimension two merge into two banks of dimension four with one multiplication each, then into a bank of dimension sixteen with nine further multiplications. The initial affine dimension is five and total cost eleven.",p)


# XXIII: exact necessary integer region, q=2, not a sufficiency claim.
p=[txt(28,78,"A necessary continuation budget",26,serif=True),txt(28,105,"Two blocks: at least four data-bearing gates, with 2s + j ≥ 10.",18,MUTED)]
for j in range(5):
    y=340-j*47
    p += [txt(60,y+23,j,18,INK,"end")]
    for k,s in enumerate(range(3,8)):
        x=84+k*82;ok=s>=4 and 2*s+j>=10;witness=s==4 and j==2
        p += [rect(x,y,72,38,TEAL if witness else (PALE if ok else WHITE),TEAL if ok else RULE,3),txt(x+36,y+25,"✓" if witness else ("?" if ok else "×"),21,WHITE if witness else (TEAL if ok else MUTED),"middle",weight="700")]
for k,s in enumerate(range(3,8)):
    p += [txt(120+k*82,401,s,18,INK,"middle")]
p += [txt(28,146,"Context",16,MUTED),txt(28,165,"gates j",16,MUTED),txt(284,428,"Data-bearing gates s",18,MUTED,"middle"),txt(520,170,"×  Excluded",18,INK),txt(520,206,"?  Not excluded",18,INK),txt(520,242,"✓  Attained",18,TEAL,weight="700"),txt(520,275,"At s = 4:",18,MUTED),txt(520,302,"j ≥ 2",25,TEAL,serif=True),line(24,451,736,451),txt(28,484,"One actual history must satisfy both inequalities.",22,INK,serif=True),txt(28,510,"Passing a necessary bound does not certify a circuit.",17,MUTED)]
write("23-necessary-continuation","23","Joint private acquisition",533,"Integer budget grid for two blocks. Necessary s>=4 and 2s+j>=10. The point s=4,j=2 is realized; other nonexcluded points are not claimed attainable.",p)

# XXIV: literal row Gram incidence from the two exact indexed tables.
A=[i|(g<<2)|(d<<3)|((i^j)<<4) for d,g,ii,jj in [(0,0,range(3),range(3)),(1,0,range(2),range(3)),(1,1,[0],[0])] for i in ii for j in jj]
B=[(x&3)|(x&12)|((x&3)<<4 if x&4 else 0) for x in range(16)]
def k2(z):
    u,v,p,q=(z>>i&1 for i in range(4));return ((u&v)^p)&q
T0=[sum(k2(x^y)<<y for y in range(16)) for x in range(16)]
T1=[sum(((a&b).bit_count()&1)<<j for j,b in enumerate(B)) for a in A]
p=[txt(28,78,"Same ranks, different acquisition",26,serif=True),txt(28,105,"Both: real rank 10 · centered binary rank 6",18,MUTED)]
for ox,label,rows,cost,count in [(36,"Canonical T₀",T0,2,48),(414,"Obstructed T₁",T1,3,30)]:
    p += [txt(ox+144,144,label,22,INK,"middle",serif=True)]
    actual=0
    for i in range(16):
        for j in range(16):
            on=i!=j and (rows[i]^rows[j]).bit_count()!=8
            actual+=on and i<j
            p += [rect(ox+j*18,160+i*18,16,16,RULE if i==j else (TEAL if on else WHITE),TEAL if on else RULE,1)]
    assert actual==count
    p += [txt(ox+144,479,f"{count} correlated pairs",20,INK,"middle"),txt(ox+144,512,f"Exact cost: {cost} mixed gates",20,TEAL,"middle",weight="700")]
p += [line(380,130,380,524),line(24,535,736,535),rect(28,550,16,16,TEAL,TEAL,1),txt(53,563,"Nonzero inner product",16,MUTED),rect(280,550,16,16,WHITE,RULE,1),txt(305,563,"Orthogonal",16,MUTED),rect(530,550,16,16,RULE,RULE,1),txt(555,563,"Diagonal",16,MUTED)]
write("24-indexed-rigidity","24","Indexed relationship geometry",586,"Literal sign-row Gram incidence. Canonical has 48 correlated unordered distinct pairs; obstructed has 30. Both have real rank ten and binary centered rank six; exact mixed costs two and three.",p)

# XXV: exact pair packing, with a distinct conditional localization schematic.
p=[txt(28,78,"Independent obstructions can share a gate",25,serif=True),txt(28,105,"Two copies of G₁: exact individual cost 2 each.",18,MUTED)]
for x,label in [(28,"First target"),(400,"Second target")]:
    p += [rect(x,127,332,78,WHITE,RULE,4),txt(x+166,154,label,20,INK,"middle",serif=True),txt(x+166,182,"1 baseline + 1 extra mixed gate",17,MUTED,"middle")]
p += [line(194,205,380,246,TEAL,1.6,True),line(566,205,380,246,TEAL,1.6,True),rect(133,246,494,99,PALE,TEAL,4),txt(380,272,"Pack the two extra products",23,INK,"middle",serif=True),txt(380,305,"ab + cd = (a+d)(c+b) + ac + bd",22,INK,"middle",serif=True),txt(380,330,"Two baseline gates + one shared gate = 3",18,TEAL,"middle",weight="700"),line(24,366,736,366),txt(28,400,"A different contract can force additivity",24,INK,serif=True)]
for x,label in [(28,"Block A"),(407,"Block B")]:
    p += [rect(x,420,325,76,WHITE,RULE,4),txt(x+162,446,label,20,INK,"middle"),txt(x+162,476,"Independent local feature bank",16,MUTED,"middle")]
p += [txt(380,531,"If u, q, uq are retained and u, q are independent,",19,INK,"middle"),txt(380,558,"they must lie in the same block.",22,TEAL,"middle",serif=True),txt(380,590,"Rank-tight selector kernels only; arbitrary feedback remains open.",17,MUTED,"middle")]
write("25-direct-sum-packing","25","Packing versus localization",614,"Exact cost example: two independent G1 targets each need two mixed gates, while their sum needs three. A separate schematic illustrates the product-localization condition for rank-tight selector kernels. Local products are uncharged.",p)

# XXVI: two literal dependency trees, identical layer and feedback-rank profiles.
p=[txt(28,78,"Same layers, different dependency capacity",25,serif=True),
   txt(28,105,"Seven gates; depth profile (1, 2, 3, 1); feedback rank 4.",18,MUTED)]
for ox,parents,cap,label in [(28,(-1,0,0,1,1,2,4),2560,"Tree A"),
                              (400,(-1,0,0,1,1,2,5),2848,"Tree B")]:
    xs=[ox+160,ox+82,ox+246,ox+38,ox+126,ox+246,ox+(126 if parents[6]==4 else 246)]
    ys=[173,235,235,297,297,297,359]
    p += [txt(ox+160,139,label,23,INK,"middle",serif=True)]
    for i,par in enumerate(parents):
        if par>=0:p += [line(xs[par],ys[par]+17,xs[i],ys[i]-17,TEAL,1.7,True)]
    for i,(x,y) in enumerate(zip(xs,ys)):
        p += [circle(x,y,17,PALE if i in parents else WHITE,TEAL),
              txt(x,y+6,i,17,INK,"middle",weight="700")]
    p += [txt(ox+160,411,"Maximum Walsh support",16,MUTED,"middle"),
          txt(ox+160,448,f"{cap:,}",34,TEAL,"middle",weight="700")]
p += [line(380,128,380,461),line(24,475,736,475),
      txt(28,507,"Only the attachment of the deepest gate differs.",21,INK,serif=True),
      txt(28,538,"The same depth and feedback rank do not determine capacity.",18,MUTED)]
write("26-dependency-forest","26","Actual dependency geometry",565,
      "Literal rooted dependency trees on seven vertices, with parent lists -1,0,0,1,1,2,4 and -1,0,0,1,1,2,5. Both have depth counts 1,2,3,1 and feedback rank four. The exact all-mask formal Walsh support maxima are 2560 and 2848.",p)

# XXVII: a schematic shared quotient and the complete balanced split profiles.
p=[txt(28,78,"Hidden directions can be reused",26,serif=True),
   txt(28,105,"Independent coefficient slots need not remain independent in a quotient.",17,MUTED)]
for i,x in enumerate((44,286,528)):
    p += [rect(x,131,188,57,WHITE,RULE,4),txt(x+94,165,f"Branch {i+1}",21,INK,"middle"),
          line(x+94,188,380,231,TEAL,1.5,True)]
p += [rect(199,231,362,70,PALE,TEAL,4),txt(380,259,"One hidden quotient direction",20,INK,"middle"),
      txt(380,284,"Separate ranks: 3 · Joint rank: 1 · Overlap: 2",16,TEAL,"middle",weight="700"),
      line(24,321,736,321),txt(28,353,"Obstructed base: exact balanced split profiles",23,INK,serif=True),
      txt(28,388,"Branch dimensions",17,MUTED),
      txt(456,388,"Row masks",17,MUTED,"end"),txt(706,388,"Column masks",17,MUTED,"end")]
for i,(a,b,row,col) in enumerate(((2,2,8,48),(2,3,0,2),(3,2,0,2))):
    y=403+46*i
    p += [rect(24,y,712,40,PALE if i==0 else WHITE,RULE,3),
          txt(48,y+27,f"({a}, {b})",21,INK),
          txt(456,y+27,row,21,INK,"end"),txt(706,y+27,col,21,TEAL,"end")]
p += [txt(28,571,"Both column branches nonzero: total dimension at most five.",18,MUTED)]
write("27-hidden-selector","27","Quotient reuse and split rigidity",600,
      "Schematic of three independent branch directions projecting onto one common quotient direction, so overlap is two. Literal balanced split profiles for the obstructed base: row counts 8,0,0 and column counts 48,2,2 at dimension pairs (2,2),(2,3),(3,2).",p)

# XXVIII: exact rank-two counts, with no claim of realized embeddings.
p=[txt(28,78,"Four interaction sectors survive",26,serif=True),
   txt(28,105,"Five-gate descriptions at feedback rank two.",18,MUTED),
   txt(28,148,"Interaction",17,MUTED),
   txt(474,148,"Live",17,MUTED,"end"),
   txt(706,148,"Pass spectral tests",17,MUTED,"end")]
for i,(label,live,remaining) in enumerate((
    ("Neither",13752,13752),("Output product only",17352,16560),
    ("Earlier-to-later only",77976,69876),("Both",77976,68976))):
    y=161+i*66
    p += [rect(24,y,712,58,WHITE,RULE,3),
          txt(40,y+24,label,19,INK),
          rect(40,y+35,280,10,PALE,PALE,2),
          rect(40,y+35,280*remaining/live,10,TEAL,TEAL,2),
          txt(474,y+34,f"{live:,}",21,INK,"end"),
          txt(706,y+34,f"{remaining:,}",21,TEAL,"end")]
p += [line(24,438,736,438),txt(28,472,"Necessary tests are not realizations.",23,INK,serif=True),
      txt(28,503,"The unrestricted five-versus-six question remains open.",18,MUTED)]
write("28-five-gate-sectors","28","Five-gate spectral screening",532,
      "Exact rank-two counts: neither interaction 13752 live and surviving; output product only 17352 live and 16560 surviving; earlier-to-later only 77976 live and 69876 surviving; both 77976 live and 68976 surviving. Bars show surviving proportions, not probabilities of realizability.",p)

# XXIX: complete finite fibre certificate and a schematic odd-component argument.
p=[txt(28,78,"The same selector must fit the whole fibre",25,serif=True),txt(28,105,"Exact exhaustive tests on the sixteen-point base tables.",18,MUTED)]
p += [txt(38,142,"Bank",17,MUTED),txt(410,142,"Triples",17,MUTED,"end"),txt(550,142,"Fibres",17,MUTED,"end"),txt(714,142,"Pass all",17,MUTED,"end")]
for i,(label,triples,fibres,ok) in enumerate([("Obstructed row",36,144,0),("Obstructed column",216,828,0),("Canonical control",216,648,216)]):
    y=158+i*48;p += [rect(28,y,704,40,PALE if ok else WHITE,RULE,3),txt(42,y+26,label,20,INK),txt(410,y+26,triples,20,INK,"end"),txt(550,y+26,fibres,20,INK,"end"),txt(714,y+26,ok,20,TEAL if ok else GOLD,"end",weight="700")]
p += [line(24,317,736,317),txt(28,353,"A different constraint on both signature maps",24,serif=True),txt(28,380,"Connected components of the two-block row Gram graph.",18,MUTED)]
for i,(n,label) in enumerate([(81,"Unique largest"),(63,"Component"),(63,"Component"),(49,"Component")]):
    x=28+180*i;p += [rect(x,403,164,94,PALE if i==0 else WHITE,TEAL if i==0 else RULE,4),txt(x+82,444,n,33,TEAL if i==0 else INK,"middle",weight="700",serif=True),txt(x+82,474,label,16,MUTED,"middle")]
p += [txt(380,531,"81 is odd: no fixed-point-free involution on that component.",19,INK,"middle"),txt(380,560,"Therefore no nonzero translation period is shared by both images.",17,TEAL,"middle"),line(24,580,736,580),txt(28,610,"Five versus six remains open for general hidden embeddings.",19,MUTED)]
write("29-indexed-fibres","29","Fibre and period rigidity",635,"Exact counts of rank-four selector triples and opposite fibres, with a schematic display of the four exact connected component sizes 81,63,63,49. The unique odd largest component excludes simultaneous nonzero translation periods. No claim that five gates are impossible in the unrestricted model.",p)

# XXX: sharp pair-incidence example, with explicit scope of the theorem.
p=[txt(28,78,"Hidden products can serve two blocks",25,serif=True),txt(28,105,"Two independent hidden directions, four block incidences.",18,MUTED)]
for x,y,label in [(28,136,"Block 1"),(544,136,"Block 2"),(28,300,"Block 3"),(544,300,"Block 4")]:
    p += [rect(x,y,188,65,WHITE,RULE,4),txt(x+94,y+40,label,22,INK,"middle",serif=True)]
p += [line(216,168,544,168,TEAL,2),line(122,201,122,300,TEAL,2),rect(303,147,154,42,PALE,TEAL,3),txt(380,174,"q₁ q₂",23,INK,"middle",serif=True),rect(53,230,138,42,PALE,TEAL,3),txt(122,257,"q₁ q₃",23,INK,"middle",serif=True),txt(380,241,"H has dimension 2",20,TEAL,"middle",weight="700"),txt(380,269,"Sum of block dimensions = 4",18,MUTED,"middle"),line(24,392,736,392),txt(28,425,"What this excludes at five gates",23,serif=True),txt(28,458,"Row rank 13, two independent singleton selectors:",18,INK),txt(28,486,"visible raw sources and selectors cannot realize the target.",18,TEAL,weight="700"),txt(28,525,"Hidden raw inputs and interacting kernels remain open.",18,MUTED)]
write("30-hidden-incidence","30","Hidden product incidence",550,"Schematic equality example: two hidden products on distinct edges give four block incidences. The bound concerns actual visible-source product classes. The rank-thirteen raw-visible two-selector sector is excluded, not general five-gate histories.",p)

# XXXI: literal incompatible cycles, with their common label-parity vector.
p=[txt(28,78,"The same labels demand opposite values",25,serif=True),
   txt(28,105,"Two exact cycles in a five-row/five-column T1 restriction.",18,MUTED)]
for nodes,ids,labels,positions,title,x in [
    ([(192,162),(292,235),(254,332),(130,332),(92,235)],[0,3,1,2,4],[3,6,10,6,9],[(256,187),(290,289),(192,357),(91,289),(126,187)],"Row cycle",192),
    ([(568,162),(674,332),(462,332)],[0,2,3],[3,10,9],[(639,241),(568,357),(497,241)],"Column cycle",568)]:
    p += [txt(x,137,title,23,INK,"middle",serif=True)]
    for i,(xx,yy) in enumerate(nodes):
        nx,ny=nodes[(i+1)%len(nodes)]
        p += [line(xx,yy,nx,ny,TEAL,2)]
    for (xx,yy),i in zip(nodes,ids):
        p += [circle(xx,yy,17,PALE,TEAL),txt(xx,yy+6,i,18,INK,"middle")]
    for (xx,yy),v in zip(positions,labels):p += [txt(xx,yy,v,20,MUTED,"middle")]
p += [line(380,120,380,405),
      txt(192,392,"t₃ + t₉ + t₁₀ = 1",24,INK,"middle"),
      txt(568,392,"t₃ + t₉ + t₁₀ = 0",24,INK,"middle"),
      line(24,423,736,423),txt(28,460,"Both cannot hold in one computation.",24,serif=True),
      txt(28,489,"Every individual displacement test passes.",18,MUTED),
      txt(28,520,"Global cycle consistency fails, even with an arbitrary kernel.",18,TEAL)]
write("31-common-cycles","31","Global cycle compatibility",550,
      "Literal row and column cycles in the second T1 restriction. Their label parities agree but their offset sums are respectively one and zero; the embedding cannot be realized by any common kernel.",p)

# XXXII: exact order-four class counts and schematic all-cut signature ceiling.
p=[txt(28,78,"Distinguishing every context is not computing",25,serif=True),txt(28,105,"Binary determinant of order four, with two context rows.",18,MUTED)]
p += [rect(28,132,704,53,WHITE,RULE,4),txt(46,165,"256 context matrices",24,INK,serif=True)]
for i in range(35):
    x=30+(i%7)*69;y=208+(i//7)*35
    p += [rect(x,y,60,27,PALE,TEAL,2),txt(x+30,y+19,"6",15,TEAL,"middle")]
p += [rect(528,208,204,167,WARM,GOLD,4),txt(630,257,"Zero class",21,INK,"middle",serif=True),txt(630,289,"46",36,GOLD,"middle",weight="700"),txt(630,318,"rank-deficient",16,MUTED,"middle"),txt(630,340,"matrices",16,MUTED,"middle")]
p += [txt(30,399,"35 row spaces × 6 frames = 210",20,INK,serif=True),line(24,418,736,418),rect(28,439,704,59,PALE,TEAL,4),txt(380,464,"Eight quadratic gates: all 16 raw coordinates retained",20,INK,"middle",serif=True),txt(380,486,"Every row cut passes its signature test.",16,TEAL,"middle"),txt(28,533,"But a quadratic bank cannot output a quartic determinant.",20,INK,serif=True)]
write("32-determinant-continuation","32","The all-cut signature ceiling",560,"Exact counts for the two-row context of a four-by-four determinant: 35 classes of six full-rank frames and one class of 46 deficient matrices. The eight-gate bank is a schematic description of the proved existence theorem, not a determinant circuit.",p)

# XXXIII: schematic two rare features and exact minimum-weight obstruction.
p=[txt(28,78,"Two acquired relationships isolate one row",25,serif=True),
   txt(28,105,"Target support sizes are exact; the diagram is schematic.",17,MUTED),
   circle(310,220,96,PALE,TEAL),circle(450,220,96,"#e9d8b2",GOLD),
   txt(262,200,"Feature 1",20,INK,"middle"),txt(262,228,"16 rows",21,TEAL,"middle",weight="700"),
   txt(498,200,"Feature 2",20,INK,"middle"),txt(498,228,"16 rows",21,INK,"middle",weight="700"),
   circle(380,220,10,TEAL,TEAL),txt(380,343,"Intersection: 1 distinguished row",21,TEAL,"middle",weight="700"),
   line(24,365,736,365),txt(28,400,"A common degree-six extension needs more support",21,serif=True),
   txt(40,438,"Affine flat",17,MUTED),txt(448,438,"Minimum support",17,MUTED,"end"),txt(714,438,"Required omissions",17,MUTED,"end")]
for i,(d,w,miss) in enumerate([(7,2,1),(8,4,3),(9,8,7),(10,16,15)]):
    y=452+43*i
    p += [rect(28,y,704,37,PALE if i==1 else WHITE,RULE,3),
          txt(44,y+25,f"Dimension {d}",19,INK),txt(448,y+25,w,20,INK,"end"),
          txt(714,y+25,miss,20,TEAL,"end",weight="700")]
p += [txt(28,649,"Each flat contains the distinguished signature.",17,MUTED),
      txt(28,676,"The remaining support points cannot be actual row signatures.",17,MUTED)]
write("33-derivative-products","33","Common derivative-product capacity",704,
      "Schematic two sixteen-point supports intersecting at a single distinguished row. For a degree-six extension on flats of dimensions seven, eight, nine and ten through that signature, exact minimum support sizes are two, four, eight and sixteen, requiring at least one, three, seven and fifteen omitted signatures respectively.",p)

# XXXIV: literal weighted substitution bounds for a shared gate pair.
p=[txt(28,78,"One shared gate, one weighted increase",25,serif=True),
   txt(28,105,"Original gate bits have weight one; difference bits have weight zero.",17,MUTED),
   txt(40,149,"Formal factor",17,MUTED),
   txt(430,149,"Before",17,MUTED,"end"),txt(590,149,"After ≤",17,MUTED,"end"),
   txt(716,149,"Increase",17,MUTED,"end")]
for i,(name,before,after,inc) in enumerate([("1",0,0,0),("g",1,2,1),("d",0,1,1),("gd",1,2,1)]):
    y=165+58*i
    p += [rect(24,y,712,50,PALE if i==3 else WHITE,RULE,3),
          txt(45,y+32,name,24,INK,serif=True),
          txt(430,y+32,before,23,INK,"end"),txt(590,y+32,after,23,INK,"end"),
          txt(716,y+32,inc,23,TEAL,"end",weight="700")]
p += [line(24,406,736,406),txt(28,443,"The joint product is the decisive identity.",22,serif=True),
      txt(380,485,"gd = pq(A + B + AB)",28,TEAL,"middle",serif=True),
      txt(28,527,"Eliminate the pair together: idempotence removes the extra cost.",17,MUTED),
      txt(28,557,"After t gates, an initial weight k gives degree at most t + k.",17,MUTED)]
write("34-paired-elimination","34","Shared derivative elimination",585,
      "Literal weighted-degree bounds for eliminating one original gate and its translated difference. Before and after bounds for 1, g, d, gd are respectively (0,0), (1,2), (0,1), (1,2). The shared product identity ensures a maximum increase of one.",p)

# XXXV: actual degree-three row expansion; schematic hidden quotient.
p=[txt(28,78,"Three acquisitions, two hidden directions",25,serif=True),
   txt(28,105,"Order three: g₁ = a₁₁C₁, g₂ = a₁₂C₂, g₃ = a₁₃C₃.",18,MUTED)]
for i,lab in enumerate(["g₁","g₂","g₃"]):
    x=28+236*i
    p += [rect(x,132,222,51,WHITE,RULE,4),txt(x+111,163,lab,25,INK,"middle",serif=True)]
    p += [line(x+111,183,x+111,225,TEAL,1.7,True)]
for i,lab in enumerate(["p","q","p + q"]):
    x=28+236*i
    p += [rect(x,225,222,55,PALE,TEAL,4),txt(x+111,259,lab,25,TEAL,"middle",serif=True)]
p += [txt(380,313,"Hidden quotient: dimension 2",23,INK,"middle",serif=True),
      txt(380,343,"Every proper subset remains independent.",18,MUTED,"middle"),
      line(24,366,736,366),rect(28,385,704,84,WARM,GOLD,4),
      txt(380,416,"g₁ + g₂ + g₃ = determinant",25,INK,"middle",serif=True),
      txt(380,447,"p + q + (p + q) = 0",24,GOLD,"middle",serif=True),
      txt(28,505,"Two controls: indicator degree 2 < 3; no visible collapse.",17,INK),
      txt(28,536,"All three controls: degree 3; the determinant can collapse.",17,INK),
      txt(28,570,"Cofactor acquisition is not included in the top-layer count.",17,MUTED)]
write("35-control-coalitions","35","Compatible cancellation coalitions",596,"Exact order-three row-expansion quotient relations. Three independent top-degree products have images p,q,p+q. Every pair is independent, while the full sum is determinant, so the images cancel. The cofactor costs are not included.",p)
# XXXVI: literal necessary interaction counts, not circuit constructions.
p=[txt(28,78,"A target forces hidden interactions",25,serif=True),
   txt(28,105,"Four switched bent blocks, five pairs per block.",18,MUTED),
   txt(28,145,"Single-shift lower bound: 25 gates",20,INK,weight="700"),
   txt(28,175,"Each of 16 response classes has the same joint demand.",17,MUTED),
   txt(40,217,"Hypothetical gate budget",17,MUTED),
   txt(714,217,"Required rank-two events",17,MUTED,"end")]
for i,(t,r) in enumerate([(25,3),(26,2),(27,1),(28,0)]):
    y=233+55*i
    p += [rect(24,y,712,47,PALE if i==0 else WHITE,RULE,3),
          txt(42,y+31,t,23,INK),txt(714,y+31,r,23,TEAL,"end",weight="700")]
    for j in range(r):
        p += [rect(286+48*j,y+12,34,23,TEAL,TEAL,3)]
p += [line(24,466,736,466),
      txt(28,501,"The final output is affine along the chosen shifts.",21,serif=True),
      txt(28,532,"A rank-two gate consumes or produces a nonaffine profile.",17,MUTED),
      txt(28,559,"These inequalities are necessary; no listed budget is asserted attainable.",16,MUTED)]
write("36-multishift-demand","36","Target-forced interaction demand",590,
      "Exact required rank-two counts for the four hypothetical budgets 25, 26, 27 and 28 are 3, 2, 1 and 0 respectively in each of sixteen response classes of four five-pair switched bent blocks. Final shift profiles are affine. These necessary counts do not assert circuit existence.",p)

# XXXVII: optimal cancellation at four charged products.
p=[txt(28,78,"Cancellation need not cost another gate",25,serif=True),
   txt(28,105,"Four independent products, one common shift term.",18,MUTED)]
for j in range(4):
    x=28+178*j
    p += [rect(x,143,168,76,WHITE,RULE,4),
          txt(x+84,171,f"Gate {j+1}",20,INK,"middle"),
          txt(x+84,200,"sr + other terms",17,GOLD,"middle"),
          line(x+84,219,380,281,TEAL,1.5,True)]
p += [rect(116,281,528,81,PALE,TEAL,4),
      txt(380,313,"Free XOR",22,INK,"middle",weight="700"),
      txt(380,344,"sr + sr + sr + sr = 0",24,TEAL,"middle",serif=True),
      line(380,362,380,397,TEAL,2,True),
      rect(116,397,528,66,WHITE,RULE,4),
      txt(380,424,"Affine final shift profile",23,INK,"middle",serif=True),
      txt(380,450,"Four gates used; four necessary.",19,TEAL,"middle"),
      line(24,490,736,490),
      txt(28,525,"First gate: two new directions lost. Others: none.",18,MUTED),
      txt(28,555,"A universal cancellation tax would overcharge this optimal circuit.",17,MUTED)]
write("37-orbit-cancellation","37","Optimal free cancellation",584,
      "Literal four-gate example. Four independent products contain the same quadratic shift term sr; XOR cancels it for free. The final profile is affine and the Fourier lower bound proves the circuit optimal.",p)

# XXXVIII: observable parity at two different output projections.
p=[txt(28,78,"Fine capacity must survive projection",25,serif=True),
   txt(28,105,"Four switched-bent blocks of five pairs each.",18,MUTED),
   rect(28,130,704,83,PALE,TEAL,4),
   txt(380,163,"16 response classes on every affine graph",22,INK,"middle"),
   txt(380,194,"At least 272 fine-supported cosets in each",21,TEAL,"middle",weight="700")]
for x,lab in [(28,"Positive sign subset"),(398,"Negative sign subset")]:
    p += [rect(x,245,334,67,WHITE,RULE,4),txt(x+167,272,lab,20,INK,"middle"),
          txt(x+167,298,"Odd numerator at 2²⁹",19,TEAL,"middle")]
for x in (195,565):
    for y in (195,565):
        p += [line(x,312,y,372,TEAL,1.2,True)]
p += [rect(28,372,334,82,PALE,TEAL,4),rect(398,372,334,82,WHITE,RULE,4),
      txt(195,399,"Unsigned sum",22,INK,"middle",serif=True),
      txt(195,426,"Odd numerator at 2²⁸",19,TEAL,"middle"),
      txt(565,399,"Signed difference",22,INK,"middle",serif=True),
      txt(565,426,"Denominator at most 2²⁷",18,MUTED,"middle"),
      line(24,480,736,480),
      txt(28,516,"The same orbit union supplies both projections.",21,INK,serif=True),
      txt(28,549,"Necessary response support is not a count of new gates.",17,MUTED)]
write("38-observable-residues","38","Observable signed residues",580,
      "Exact necessary support and residue constraints for four switched-bent blocks with five pairs each. Every affine graph has sixteen classes with at least 272 fine-supported cosets per class. Each sign subset has odd Fourier numerators at denominator 2 to the 29; unsigned and signed projections differ in granularity.",p)

# XXXIX: common affine directions and literal conditional incidence count.
p=[txt(28,78,"One common geometry, many necessary directions",25,serif=True),
   txt(28,105,"The same feedback matrix controls signed and unsigned masks.",17,MUTED),
   rect(28,135,334,130,WHITE,RULE,4),rect(398,135,334,130,WHITE,RULE,4),
   txt(195,162,"Unsigned top mask",20,INK,"middle",serif=True),
   txt(565,162,"Signed top mask",20,INK,"middle",serif=True)]
for x,dx in [(195,0),(565,20)]:
    p += [line(x-85+dx,235,x+65+dx,182,TEAL,4),
          line(x-70+dx,247,x+80+dx,194,TEAL,1,dash=True)]
p += [txt(380,294,"Same direction when both masks are nonempty",19,TEAL,"middle",weight="700"),
      line(24,320,736,320),txt(28,355,"Conditional incidence: four blocks of five pairs",21,INK,serif=True),
      rect(28,375,704,118,PALE,TEAL,4),
      txt(48,409,"Target frequency plane",19,INK),txt(711,409,"2³² points",23,INK,"end",weight="700"),
      txt(48,443,"Intersection per constrained direction",19,INK),txt(711,443,"2²⁴ points",23,INK,"end"),
      txt(48,477,"Required distinct directions per class",19,INK),txt(711,477,"256",25,TEAL,"end",weight="700"),
      txt(28,529,"Assumes every orbit is at or below threshold,",18,MUTED),
      txt(28,555,"and every fine orbit has no unconstrained plane gates.",18,MUTED),
      txt(28,583,"Direction diversity is not an independent gate count.",17,MUTED)]
write("39-common-orbit-packets","39","Common orbit packet geometry",612,
      "Schematic parallel affine masks and exact conditional incidence count. For four five-pair blocks the target plane has 2 to the 32 points, and each constrained saturated direction intersects it in 2 to the 24 points, so at least 256 distinct directions are necessary in each response class.",p)

# XL: the literal three-prefix-gate example.
p=[txt(28,78,"One multiplication can expose seven directions",25,serif=True),
   txt(28,106,"Exact instance with three previously acquired products.",18,MUTED),
   rect(28,135,704,79,PALE,TEAL,4),
   txt(380,166,"Eight prefix transcript fibres; one visible direction Z",22,INK,"middle"),
   txt(380,193,"The label c already distinguishes the latent constraints.",17,MUTED,"middle"),
   line(380,214,380,254,TEAL,2,True),
   rect(182,254,396,53,WHITE,RULE,4),
   txt(380,287,"One final multiplication",23,INK,"middle",serif=True)]
for i,c in enumerate(range(1,8)):
    x=28+(i%4)*178;y=353+(i//4)*77
    p += [rect(x,y,168,60,WHITE,RULE,4),
          txt(x+84,y+24,f"c = {c:03b}",18,INK,"middle"),
          txt(x+84,y+47,"Z plus c · x*",18,TEAL,"middle",weight="700")]
p += [txt(28,522,"Seven distinct new directions; four gates are necessary.",21,INK,serif=True),
      txt(28,550,"The latent antecedents were acquired before the last product.",18,MUTED),
      txt(28,580,"In general: 2^m − 1 directions exposed by one final gate.",18,TEAL)]
write("40-family-geometry","40","Latent geometry and optimal reuse",610,
      "Exact three-prefix-gate example. Eight fibres share one direction Z before the final product. Each of seven nonzero three-bit labels c adds a distinct x functional. The four-gate circuit is optimal.",p)

# XLI: the incompatible necessary conditions at nine gates.
p=[txt(28,78,"Nine gates cannot realize this target",26,serif=True),
   txt(28,105,"Two switched-bent blocks on sixteen independent bits.",18,MUTED),
   rect(28,140,334,147,WHITE,RULE,4),rect(398,140,334,147,WHITE,RULE,4),
   txt(195,173,"Flat Walsh spectrum",22,INK,"middle",serif=True),
   txt(195,204,"Common triangular flag incidence",17,MUTED,"middle"),
   txt(195,248,"Feedback rank ≤ 2",26,TEAL,"middle",weight="700"),
   txt(565,173,"Pure-block quartic",22,INK,"middle",serif=True),
   txt(565,204,"No common quadratic divisor",17,MUTED,"middle"),
   txt(565,248,"Feedback rank ≥ 3",26,TEAL,"middle",weight="700"),
   line(195,287,380,342,TEAL,2,True),line(565,287,380,342,TEAL,2,True),
   rect(130,342,500,66,PALE,TEAL,4),
   txt(380,371,"No common nine-gate history",24,INK,"middle",serif=True),
   txt(380,396,"Unrestricted feedback and reuse allowed.",17,MUTED,"middle"),
   line(24,439,736,439),txt(28,474,"Current exact bounds",22,INK,serif=True)]
for i,g in enumerate(range(9,19)):
    x=36+i*69
    p += [rect(x,495,59,44,PALE if g>=10 else WHITE,TEAL if g>=10 else RULE,3),
          txt(x+29.5,524,g,20,INK,"middle",weight="700" if g in (10,18) else "400")]
p += [txt(65,567,"Excluded",15,MUTED,"middle"),
      txt(134,567,"Lower",15,TEAL,"middle"),
      txt(686,567,"Witness",15,TEAL,"middle"),
      txt(28,603,"Ten to eighteen: the exact optimum is not yet known.",17,MUTED)]
write("41-nine-gate-exclusion","41","Unrestricted nine-gate exclusion",632,
      "The flat spectrum forces common feedback rank at most two at nine gates. The quartic pure-block symbol requires rank at least three. The incompatible obligations exclude all nine-gate circuits; ten is the lower bound and eighteen the verified upper witness.",p)

# XLII: literal maxima of the two-slack mass envelopes.
p=[txt(28,78,"Weighted incidence excludes three ranks",26,serif=True),
   txt(28,105,"Two gates above the elementary bent bound; all histories allowed.",17,MUTED),
   txt(38,152,"Rank",18,MUTED),txt(286,152,"Maximum mass",18,MUTED,"middle"),
   txt(650,152,"Required",18,MUTED,"middle")]
for i,(rank,a,b,need) in enumerate([(7,117/16,113/16,8),(8,151/16,37/4,16),(9,95/8,87/8,32)]):
    y=175+i*92
    p += [txt(65,y+32,rank,25,INK,"middle",weight="700"),
          rect(123,y,425*a/need,22,TEAL,TEAL,2),
          rect(123,y+28,425*b/need,22,PALE,TEAL,2),
          line(548,y-5,548,y+55,GOLD,2),
          txt(650,y+32,str(need),25,GOLD,"middle",weight="700")]
p += [rect(32,468,20,14,TEAL,TEAL,2),txt(62,480,"Zero flag present",16,MUTED),
      rect(362,468,20,14,PALE,TEAL,2),txt(392,480,"Zero flag absent",16,MUTED),
      line(24,505,736,505),txt(28,544,"Two-slack feedback rank at most six",24,INK,serif=True),
      txt(28,573,"Target: 10 ≤ multiplicative complexity ≤ 16.",22,TEAL,weight="700"),
      txt(28,601,"Ranks three through six are not excluded; ten-gate feasibility is open.",17,MUTED)]
write("42-two-slack-rigidity","42","Two-slack weighted flag rigidity",630,
      "Literal proportional mass-envelope bars for ranks seven, eight and nine. Their maxima are below the required mass in both flag cases. Two-slack feedback rank is at most six. A verified sixteen-gate witness improves the switched-bent upper bound; ten-gate feasibility remains open.",p)

# XLIII: same information row, incompatible saturation constraints.
p=[txt(28,79,"One row, two incompatible demands",26,serif=True),
   txt(28,108,"Both edges require more than half their mass bounds.",17,MUTED)]
for x,label in [(150,"Pair j"),(380,"Pair i"),(610,"Pair l")]:
    p += [rect(x-70,190,140,76,WHITE,TEAL,6),txt(x,232,label,22,INK,"middle")]
p += [line(150,171,380,171,TEAL,3),line(380,285,610,285,GOLD,3),
      txt(265,153,"Support of first edge",17,TEAL,"middle"),
      txt(495,312,"Support of second edge",17,GOLD,"middle"),
      line(380,323,380,362,TEAL,2,True),
      rect(158,372,444,84,PALE,TEAL,5),
      txt(380,402,"Same selected row supported only on pair i",18,INK,"middle",weight="700"),
      txt(380,432,"A nonzero relation forces kernel rank at most one.",17,MUTED,"middle"),
      line(24,478,736,478),txt(28,515,"930 surviving envelopes; zero compatible",24,INK,serif=True),
      txt(28,544,"Rank six at two slack cannot have kernel dimension two.",17,MUTED),
      txt(28,573,"Ten-gate feasibility is still open.",17,MUTED)]
write("43-common-row-conflict","43","Common-row support conflict",604,
      "Two full-mass edge obligations share one selected pair. Their common information row must be supported on that pair, contradicting full kernel restriction rank. All 930 remaining envelopes have this conflict.",p)

# XLIV: literal mass bars for the final common phase deficit.
p=[txt(28,78,"One common phase leaves a one-unit deficit",25,serif=True),
   txt(28,106,"The final nine profiles all have this same obstruction.",17,MUTED)]
for i,(name,v) in enumerate([("All-active packet",2),("First singleton",2),("Second singleton",2),("Their edge",1)]):
    y=142+60*i
    p += [txt(28,y+24,name,18,INK),rect(310,y,46*v,30,TEAL,TEAL,2),
          txt(310+46*v+16,y+23,str(v),19,TEAL,weight="700")]
p += [line(24,389,736,389),txt(28,430,"Total available",20,INK,weight="700"),
      rect(310,406,322,32,TEAL,TEAL,2),rect(632,406,46,32,WARM,GOLD,2),
      txt(655,397,"Missing 1",15,GOLD,"middle"),
      txt(310,465,"7 units available; 8 required",19,INK),
      line(24,486,736,486),txt(28,525,"Ten-gate bent feedback rank ≤ 5",26,INK,serif=True),
      txt(28,554,"Switched-bent ranks 3, 4 and 5 still open.",18,MUTED),
      txt(28,583,"Numerical gate interval remains [10, 16].",18,MUTED)]
write("44-rank-six-parity-deficit","44","Common phase mass deficit",614,
      "Literal bars for the four upper masses two, two, two and one. Their sum is seven; the required total is eight. The shared polar row obstruction forces the first packet to half its cell, excluding the final rank-six sector.",p)

# XLV: shared primal and spectral feedback directions.
p=[txt(28,78,"The target demands the same feedback directions",25,serif=True),
   txt(28,106,"A primal restriction limits available spectral mass.",17,MUTED)]
for y,a,b in [(133,"All 65,535 hyperplane slopes","Nonzero quartic; no quadratic divisor"),
              (228,"Eliminate an affine-controlled gate","Feedback rank three cannot fall"),
              (323,"One unit flag requires two earlier directions","Earlier edges lose no feedback rank")]:
    p += [rect(42,y,676,72,PALE,TEAL,5),txt(380,y+27,a,21,INK,"middle",weight="700"),
          txt(380,y+52,b,17,MUTED,"middle")]
    if y<323:p.append(line(380,y+73,380,y+93,TEAL,2,True))
p += [line(24,420,736,420),txt(28,456,"Two earlier directions + one unit flag",22,INK,serif=True),
      rect(28,475,438,35,TEAL,TEAL,3),rect(470,475,219,35,WARM,GOLD,3),
      txt(247,498,"Earlier feedback space",17,WHITE,"middle"),
      txt(579,498,"Unit flag",17,INK,"middle"),
      txt(28,550,"Only one-kernel, touched, aligned case survives.",18,INK),
      txt(28,577,"Ten-gate feasibility remains open.",17,MUTED)]
write("45-hereditary-quartic","45","Primal restriction and spectral capacity",606,
      "Every hyperplane retains the nondivisible quartic. Deleting an affine-controlled gate cannot reduce rank three. A coordinate flag requires two earlier feedback directions, leaving earlier edges without row amplification.",p)

# XLVI: the same feedback space cannot support both demands.
p=[txt(28,78,"The two requirements contradict each other",26,serif=True),
   txt(28,106,"Rank three, zero flag present, one unit flag.",17,MUTED)]
for x,a,b in [(28,"Spectral necessity","Deletion loss = 1"),
              (394,"Primal necessity","Deletion loss = 0")]:
    p += [rect(x,137,338,84,PALE,TEAL,5),
          txt(x+169,169,a,22,INK,"middle",weight="700"),
          txt(x+169,197,b,20,TEAL,"middle")]
p += [line(197,222,197,252,TEAL,2),line(563,222,563,252,TEAL,2),
      line(197,252,563,252,TEAL,2),line(380,252,380,280,TEAL,2,True),
      rect(65,282,630,90,WARM,GOLD,5),
      txt(380,314,"A shared chronological Boolean normal form",21,INK,"middle",weight="700"),
      txt(380,343,"Affine specialization forces a forbidden quartic factor.",18,INK,"middle"),
      line(24,398,736,398),txt(28,437,"No compatible history in this sector",26,INK,serif=True),
      txt(28,468,"Zero-absent and no-unit rank-three cases remain open.",17,MUTED),
      txt(28,497,"The numerical interval is still [10, 16].",17,MUTED)]
write("46-spectral-primal-factor","46","Spectral and primal deletion-loss conflict",530,
      "The same gate must have deletion loss one for spectral compatibility and loss zero to preserve hereditary quartic nondivisibility. The exact chronological normal form proves the incompatibility.",p)

# XLVII: graph components of the common weight-two flag space.
import math
p=[txt(28,78,"One clique geometry survives",26,serif=True),
   txt(28,106,"All six nonempty rank-three edge patterns.",17,MUTED)]
for row,(sizes,name,n) in enumerate([([2],"K2",0),([3],"K3",0),([2,2],"K2 + K2",0),
                                    ([4],"K4",168),([3,2],"K3 + K2",0),([2,2,2],"K2 + K2 + K2",0)]):
    y=155+57*row
    p += [txt(28,y+5,name,19,INK,weight="700")]
    for j,size in enumerate(sizes):
        cx=290+65*j
        pts=[(cx+17*math.cos(2*math.pi*i/size-math.pi/2),y+17*math.sin(2*math.pi*i/size-math.pi/2)) for i in range(size)]
        for i,(x1,y1) in enumerate(pts):
            for x2,y2 in pts[i+1:]:p.append(line(x1,y1,x2,y2,GOLD if n else MUTED,1.5))
        for x,y0 in pts:p.append(circle(x,y0,3.5,GOLD if n else TEAL,GOLD if n else TEAL))
    p.append(txt(725,y+5,"168 envelopes" if n else "Excluded",18,GOLD if n else TEAL,"end"))
p += [line(24,486,736,486),txt(28,521,"Common kernel dimension two or three.",21,INK,serif=True),
      txt(28,550,"The ten-gate question is still open.",17,MUTED)]
write("47-rank-three-cliques","47","Rank-three flag clique reduction",580,
      "Six possible nonempty weight-two flag clique patterns. All except the four-vertex clique are excluded; 168 necessary envelopes remain, not circuits.",p)

# XLVIII: a common input space, not independent packet directions.
p=[txt(28,78,"The shared input space is too small",26,serif=True),
   txt(28,106,"Four feedback positions, rank three.",17,MUTED)]
for i in range(4):
    x=35+173*i
    p += [rect(x,143,158,66,PALE,TEAL,5),txt(x+79,169,"Gate "+str(i+1),19,INK,"middle"),
          txt(x+79,193,"2 affine controls",16,MUTED,"middle")]
p += [txt(380,244,"At most 8 independent source directions",20,INK,"middle",weight="700"),
      txt(380,275,"+ at most 3 readout slopes",19,INK,"middle"),
      line(24,298,736,298),txt(28,332,"Available",18,INK)]
for i in range(14):
    p.append(rect(166+38*i,311,32,29,TEAL if i<11 else PALE,TEAL if i<11 else MUTED,3))
p += [txt(28,385,"Required",18,INK)]
for i in range(14):
    p.append(rect(166+38*i,364,32,29,GOLD,GOLD,3))
p += [txt(380,431,"11 < 14",30,INK,"middle",weight="700"),
      txt(380,461,"All 168 remaining envelopes excluded.",19,INK,"middle"),
      line(24,482,736,482),txt(28,518,"Rank-three zero-present sector closed.",21,INK,serif=True),
      txt(28,545,"Ten-gate feasibility remains open.",17,MUTED)]
write("48-feedback-support-dimension","48","Essential dimension obstruction",575,
      "Four gate positions give at most eight source slopes and three readout slopes. The resulting eleven-dimensional common space cannot contain the target's fourteen-dimensional leading symbol.",p)

# XLIX: support and saturation force a common polar conflict.
p=[txt(28,78,"Extensive support limits spectral coverage",25,serif=True),
   txt(28,107,"At least six varying positions; at most five low flags.",17,MUTED)]
for i in range(8):
    p.append(rect(32+87*i,132,77,32,TEAL if i<5 else PALE,TEAL if i<5 else MUTED,3))
p += [txt(28,191,"Eight cells at kernel dimension four: insufficient packets.",18,INK),
      line(24,210,736,210),txt(28,242,"Kernel dimension three: four saturated packets",21,INK,serif=True)]
for i,(name,desc) in enumerate([("Singleton i","Phase agrees"),("Singleton j","Phase agrees"),
                                ("Required edge","Must vanish"),("Other edge","Required")]):
    x=28+178*i
    p += [rect(x,263,166,75,WARM if i==2 else PALE,GOLD if i==2 else TEAL,5),
          txt(x+83,290,name,17,INK,"middle",weight="700"),
          txt(x+83,315,desc,16,MUTED,"middle")]
p += [line(111,339,111,369,TEAL,2),line(289,339,289,369,TEAL,2),line(111,369,289,369,TEAL,2),
      rect(58,385,285,58,PALE,TEAL,4),txt(200,409,"One common polar direction",18,INK,"middle"),
      txt(200,430,"Annihilates singleton difference",15,MUTED,"middle"),
      line(344,414,467,414,TEAL,2),line(467,414,467,340,TEAL,2,True),
      line(24,465,736,465),txt(28,502,"1,056 saturated extensions; zero survive.",23,INK,serif=True),
      txt(28,530,"Rank three now requires kernel dimension one or two.",17,MUTED),
      txt(28,558,"Numerical gate interval remains [10, 16].",17,MUTED)]
write("49-affine-support-polar-conflict","49","Support and shared polar conflict",588,
      "Six varying positions allow at most five low flags. At kernel dimension three, saturated singleton phase agreement on one common direction annihilates a required edge; all remaining envelopes are excluded by this or the primal unit condition.",p)
