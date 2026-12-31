"""CM illustrations. Run with Python 3, matplotlib 3.10 and Pillow."""
from pathlib import Path
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, FancyArrowPatch
from PIL import Image

OUT = Path("docs/assets/cm")
OUT.mkdir(parents=True, exist_ok=True)
ink, teal, faint, pale, paper = "#16272c", "#00695f", "#b5c4c2", "#d5eeea", "#fbfbf8"
mpl.rcParams.update({"font.family":"DejaVu Sans","mathtext.fontset":"dejavuserif"})
def start(h):
    global ax,fig
    fig = plt.figure(figsize=(6,h/100),dpi=300,facecolor=paper)
    ax = fig.add_axes([0,0,1,1],xlim=(0,600),ylim=(h,0))
    ax.axis("off")
def t(x,y,s,size=21,c=ink,align="center",bold=False):
    ax.text(x,y,s,fontsize=size*.72,color=c,va="center",ha=align,
            fontweight="bold" if bold else "normal",zorder=6)
def rule(x,y,u,v,c=faint,w=1.3,ls="-"):
    ax.plot([x,u],[y,v],color=c,lw=w,ls=ls,zorder=2)
def box(x,y,w,h,c=pale,edge="none"):
    ax.add_patch(Rectangle((x,y),w,h,facecolor=c,edgecolor=edge,lw=1,zorder=1))
def dot(x,y,r=6,c=ink,e="none"):
    ax.add_patch(Circle((x,y),r,facecolor=c,edgecolor=e,lw=1.4,zorder=4))
def arrow(x,y,u,v,c=teal,rad=0):
    ax.add_patch(FancyArrowPatch((x,y),(u,v),connectionstyle=f"arc3,rad={rad}",
                 arrowstyle="-|>",mutation_scale=13,color=c,lw=1.5,zorder=3))
def save(name):
    path=OUT/(name+".png")
    fig.savefig(path)
    plt.close(fig)
    with Image.open(path) as im:
        im.convert("RGB").quantize(128,dither=Image.Dither.NONE).save(path,optimize=True)

# Same coordinates on both lines. Open right end of the first neighbourhood.
start(344)
for row,y in enumerate([100,260]):
    t(24,y-68,["Usual topology","Discrete topology"][row],23,ink,"left",True)
    t(572,y-68,[r"$|x|<1/4$",r"$x=0$"][row],24,teal,"right")
    if not row:
        box(22,y-25,162,50)
        rule(184,y-30,184,y+28,teal,1.1,"--")
    else:
        dot(64,y,8,pale,teal)
    rule(22,y,565,y,ink)
    for n in range(40,0,-1):
        dot(64+480/n,y,4 if n>7 else 6,teal if n>4 and not row else ink)
    dot(64,y,6,teal)
    for x,label in [(64,"0"),(184,"¼"),(304,"½"),(544,"1")]:
        t(x,y+44,label,23)
    if not row:
        arrow(235,57,165,87)
        t(242,56,"1/5",20,teal,"left")
rule(25,166,575,166)
save("neighbourhoods")

# The wedges show which cells descend from each cell of the preceding row.
start(353)
t(24,29,"Isolated points",22,ink,"left",True)
t(570,29,"Remaining tail",22,teal,"right",True)
for n in range(1,5):
    y=75+(n-1)*77
    t(23,y,rf"$E_{n}$",23,ink,"left")
    for j in range(n):
        x=89+j*87
        if j<n-1:rule(x+40,y-56,x+40,y-21)
        box(x,y-21,80,42,ink)
        t(x+40,y,"+1",22,paper)
    x=89+n*87
    box(x,y-21,571-x,42,pale,teal)
    t((x+571)/2,y,"−"+str(n),23,teal,bold=True)
    if n<4:
        for u in [x+40,(x+87+571)/2]:
            rule((x+571)/2,y+21,u,y+56,teal,1.5)
save("refinement")

start(340)
t(25,32,"Tail",22,teal,"left",True)
t(280,32,"Isolated points",21,ink,"left",True)
t(548,32,"Cost",21,ink,"center",True)
rule(250,60,250,311,ink)
for n in range(1,5):
    y=92+(n-1)*66
    box(250-49*n,y-21,49*n,42,pale,teal)
    t(250-24.5*n,y,"−"+str(n),21,teal,bold=True)
    for j in range(n):
        box(252+49*j,y-21,47,42,ink)
        t(275+49*j,y,"1",21,paper)
    t(548,y,str(2*n),24,ink,bold=True)
    t(479,y,"→",23,teal)
save("cost")

start(342)
t(25,30,"Before merging",22,ink,"left",True)
t(572,30,"After merging",22,teal,"right",True)
for x,l in zip([55,145,235,424,542],["a","b","c","a + b","c"]):
    t(x,78,l,22,ink if x<300 else teal)
for i,weights in enumerate([(2,-3,1),(0,-1,1)]):
    y=139+i*106
    for x,z in zip([55,145,235],weights):
        dot(x,y,28,ink)
        t(x,y,str(z).replace("-","−"),23,paper)
    box(19,y-37,162,74,pale,teal)
    arrow(281,y,358,y)
    for x,z in zip([424,542],[sum(weights[:2]),weights[2]]):
        dot(x,y,29,pale,teal)
        t(x,y,str(z).replace("-","−"),23,teal,bold=True)
t(301,312,"Both rows give the same pair.",22,ink)
save("merge")

start(362)
t(23,30,"Which weights enter the sum?",23,ink,"left",True)
for x,l in zip([243,324,405,535],["a","b","c","Sum"]):
    t(x,80,l,21,teal,bold=True)
for i,(name,row) in enumerate([("Whole space",[2,-3,1]),("First pair",[2,-3]),("First point",[2])]):
    y=135+i*84
    t(23,y,name,21,ink,"left")
    for j,x in enumerate([243,324,405]):
        if j<len(row):
            dot(x,y,27,ink)
            t(x,y,str(row[j]).replace("-","−"),22,paper)
        else:dot(x,y,26,paper,faint)
    t(469,y,"=",23)
    t(535,y,str(sum(row)).replace("-","−"),24,teal,bold=True)
save("recover")

# Compare translation by a lift of the nonzero parity class.
start(444)
t(24,32,"Integers",23,ink,"left",True)
t(574,32,"Lift by 1",21,teal,"right")
for x in [100,300,500]:
    dot(x,109,23,ink if x!=300 else teal)
    t(x,109,str((x-100)//200),22,paper)
for x in [100,300]:
    arrow(x+28,109,x+172,109)
    t(x+100,85,"+1",21,teal)
for x,l in [(100,"even"),(300,"odd"),(500,"even")]:t(x,161,l,20)
rule(25,202,575,202)
t(24,238,"Direct sum",23,ink,"left",True)
t(574,238,r"Lift by $(0,\overline{1})$",22,teal,"right")
for x,z in [(130,0),(470,1)]:
    dot(x,339,14,ink if not z else teal)
    t(x,393,rf"$(0,\overline{{{z}}})$",24)
arrow(149,331,451,331,teal,-.25)
arrow(451,347,149,347,teal,-.25)
t(300,269,r"$+(0,\overline{1})$",20,teal)
t(300,414,r"$+(0,\overline{1})$",20,teal)
save("parity")

# Each dot denotes a cohomology slot, regardless of whether the group vanishes.
start(392)
t(25,31,"Cohomological degree",22,ink,"left",True)
xs=[187+60*i for i in range(7)]
for x,j in zip(xs,range(-2,5)):
    t(x,84,str(j).replace("-","−"),21)
box(xs[4]-24,60,48,305,pale)
for n,y in enumerate([145,209,273,337]):
    t(21,y,rf"$\tau_{{\leq {n}}} X$",25,ink,"left")
    t(128,y,"…",22)
    rule(150,y,xs[n+2],y,ink)
    for x,j in zip(xs,range(-2,5)):
        if j<=n:dot(x,y,9,teal if j==2 else ink)
        else:t(x,y,"0",21,teal if j==2 else "#6c7979")
    t(571,y,"…",20)
    if n<3:arrow(62,y+18,62,y+47)
save("truncations")
