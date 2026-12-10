# -*- coding: utf-8 -*-
"""figs_chem1.py — 化学卷上《钻石为什么能划玻璃？》全部插图（f1101—f1136）"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import svgkit as _sk
from svgkit import (svg, T, line, arrow, curve, box, chip, dot, title, sub, wrap,
                    axis, axisv, grid, bracket, badge)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "chem1-kids", "assets")
os.makedirs(A, exist_ok=True)

PAPER = "#f4f1ea"
INK = "#1c1a22"; INK2 = "#47414f"; INK3 = "#8a8490"
RED = "#4b3a63"; TEAL = "#2f6357"; GOLD = "#a8781f"
LINE = "#d8d2c4"; CARD = "#fcfaf5"; SOFT = "#eae4d3"

_sk.PAPER, _sk.INK, _sk.INK2, _sk.INK3 = PAPER, INK, INK2, INK3
_sk.RED, _sk.TEAL, _sk.GOLD, _sk.LINE, _sk.CARD = RED, TEAL, GOLD, LINE, CARD
_sk.STYLE = ('<style>text{font-family:"PingFang SC","Noto Sans SC",system-ui,sans-serif;fill:%s}'
             '.serif{font-family:"Songti SC","Noto Serif SC",serif}'
             '.h{font-weight:600;fill:%s}.m{fill:%s}.f{fill:%s}'
             '.r{fill:%s}.t{fill:%s}.g{fill:%s}</style>'
             % (INK2, INK, INK3, INK3, RED, TEAL, GOLD))


def out(name, w, h, body):
    open(os.path.join(A, name + ".svg"), "w", encoding="utf-8").write(svg(w, h, body, bg=PAPER))
    print(" ", name, w, "x", h)


def rect(x, y, w, h, fill=None, stroke=None, rx=2, wd=1.2):
    return ('<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s" stroke="%s" stroke-width="%s"/>'
            % (x, y, w, h, rx, fill or "none", stroke or LINE, wd))


def poly(pts, fill=None, stroke=None, w=1.6, dash=None):
    a = ' fill="%s" stroke="%s" stroke-width="%s"' % (fill or "none", stroke or INK2, w)
    if dash: a += ' stroke-dasharray="%s"' % dash
    return '<polygon points="%s"%s/>' % (" ".join("%s,%s" % p for p in pts), a)


def ellipse(cx, cy, rx, ry, fill=None, stroke=None, w=1.4, dash=None):
    a = ' fill="%s" stroke="%s" stroke-width="%s"' % (fill or "none", stroke or INK2, w)
    if dash: a += ' stroke-dasharray="%s"' % dash
    return '<ellipse cx="%s" cy="%s" rx="%s" ry="%s"%s/>' % (cx, cy, rx, ry, a)


def alabel(x1, y1, x2, y2, col=None, w=2.2, label=None):
    o = [arrow(x1, y1, x2, y2, col or RED, w)]
    if label:
        o.append(T((x1 + x2) / 2, (y1 + y2) / 2 - 12, label, 11.5, col or RED, "middle", "h"))
    return "\n".join(o)


def polyline(pts, col=None, w=2.2, dash=None):
    a = ' fill="none" stroke="%s" stroke-width="%s"' % (col or RED, w)
    if dash: a += ' stroke-dasharray="%s"' % dash
    return '<polyline points="%s"%s/>' % (" ".join("%d,%d" % p for p in pts), a)


def atom(cx, cy, label, col=None, r=26):
    """一个原子：圆圈 + 元素符号。"""
    col = col or RED
    return ellipse(cx, cy, r, r, CARD, col, 2.2) + "\n" + T(cx, cy + 5, label, 13, col, "middle", "h")


# ---------------- 序 ----------------
def f1101_diamond():
    b=[title(70,52,"同一个原子，两种连法",19),sub(70,74,"全书图腾：钻石和铅笔芯都是碳——一个能划玻璃，一擦就掉。差别不在成分，在连法。")]
    # 钻石：四面体网
    b.append(T(290,110,"钻石：每个碳连四个",13,RED,"middle","h"))
    pts=[(290,160),(230,235),(350,235),(290,310)]
    for p in pts: b.append(dot(*p,10,RED))
    for a in [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]:
        b.append(line(pts[a[0]][0],pts[a[0]][1],pts[a[1]][0],pts[a[1]][1],RED,2))
    b.append(T(290,350,"立体网状 → 最硬",12,RED,"middle"))
    # 石墨：层
    b.append(T(770,110,"石墨：每个碳连三个，成层",13,TEAL,"middle","h"))
    for layer in [160,240,320]:
        for i in range(4):
            x=650+i*80
            b.append(dot(x,layer,9,TEAL))
            if i<3: b.append(line(x,layer,x+80,layer,TEAL,2))
    b.append(T(770,375,"层间易滑 → 很软",12,TEAL,"middle"))
    b.append(box(70,410,920,80,["同一种原子，连法不同，性质天差地别——这本书讲的就是「连法」。"],
                 accent=GOLD,tsize=13,bsize=11.5,align="start"))
    out("f1101_diamond",1060,500,b)

# ---------------- 一 原子与元素 ----------------
def f1102_atoms():
    b=[title(70,52,"一百一十八个格子",19),sub(70,74,"元素周期表全图——只有 12 格被着色（这本书讲的），其余别背，附录有表。")]
    cols=18; cw=50; ch=42; x0=80; y0=110
    # 画 7 行 18 列的简化表格
    colored={"H":(0,0),"He":(17,0),"C":(5,1),"N":(6,1),"O":(7,1),"Na":(0,2),
             "Mg":(1,2),"Al":(12,2),"Si":(13,2),"Cl":(16,2),"Fe":(7,3),"Cu":(10,3)}
    syms=["H","","","","","","","","","","","","","","","","","He",
          "Li","Be","","","","","","","","","","","B","C","N","O","F","Ne",
          "Na","Mg","","","","","","","","","","","Al","Si","P","S","Cl","Ar"]
    for i in range(7):
        for j in range(cols):
            x=x0+j*cw; y=y0+i*ch
            b.append(rect(x,y,cw-4,ch-4,CARD,LINE,2,0.8))
    for sym,(j,i) in colored.items():
        x=x0+j*cw; y=y0+i*ch
        b.append(rect(x,y,cw-4,ch-4,"#e8dfef",RED,2,1.8))
        b.append(T(x+(cw-4)/2,y+ch/2+4,sym,12,RED,"middle","h"))
    b.append(box(70,430,920,80,["紫色的 12 种是这本书要讲的；剩下的一百多种，你这辈子大概只会用到十几次。",
                                   "主动免除背诵，是这本书最重要的姿态。"],accent=GOLD,tsize=12.5,bsize=11.5,align="start"))
    out("f1102_atoms",1060,520,b)

def f1103_floors():
    b=[title(70,52,"电子住在几层楼",19),sub(70,74,"第一层最多 2 个，第二层 8 个，第三层 18 个——周期表的形状由此而来。")]
    b.append(ellipse(530,270,50,50,"none",INK2,2))
    b.append(T(530,276,"核",12,INK2,"middle","h"))
    for r,cap,col in [(95,2,RED),(150,8,TEAL),(205,18,GOLD)]:
        b.append(ellipse(530,270,r,r*0.62,"none",col,2))
    b.append(box(70,410,920,90,["电子先住满低层，再往高层走；最外层几个电子，决定了这个元素爱不爱跟别人连。",
                                   "周期表一行行往下，就是电子一层层往上住。"],accent=RED,tsize=12.5,bsize=11.5,align="start"))
    out("f1103_floors",1060,510,b)

def f1112_atomtheory():
    b=[title(70,52,"原子论立起来",19),sub(70,74,"道尔顿说元素是同一种原子，化合物是不同原子按固定比组合——化学有了地基。")]
    b.append(box(70,120,450,180,["同一种元素","原子完全一样","质量相同","——所以有固定原子量"],accent=RED,tsize=12.5,bsize=11,align="start"))
    b.append(box(550,120,440,180,["化合物","不同原子按整数比组合","水总是氢二氧一","——所以有倍比定律"],accent=TEAL,tsize=12.5,bsize=11,align="start"))
    b.append(T(70,350,"德谟克利特两千年前就猜有原子；道尔顿给了它可核对的规则——猜和科学的差别就在这里。",12.5,INK2,"start"))
    b.append(T(70,384,"但「原子能不能再分」，还要再等一百年（物理下第五章）。",12.5,INK2,"start"))
    out("f1112_atomtheory",1060,430,b)

def f1113_symbols():
    b=[title(70,52,"给元素起个写法",19),sub(70,74,"贝采利乌斯定下规矩：一个字母或俩字母——大写开头，第二个小写。")]
    items=[("H","氢"),("O","氧"),("C","碳"),("Fe","铁"),("Na","钠"),("Cu","铜"),("Cl","氯"),("Au","金")]
    for i,(s,nm) in enumerate(items):
        x=90+i*120
        b.append(ellipse(x,200,40,40,CARD,RED,2))
        b.append(T(x,207,s,18,RED,"middle","h"))
        b.append(T(x,270,nm,12,INK2,"middle","h"))
    b.append(box(70,330,920,110,["注意大小写：Co 是钴，CO 是一氧化碳——差一个字母，差一种东西。",
                                   "这套写法让全世界的化学家说同一种话。"],accent=GOLD,tsize=13,bsize=11.5,align="start"))
    out("f1113_symbols",1060,450,b)

def f1114_atomweight():
    b=[title(70,52,"原子量怎么定",19),sub(70,74,"坎尼扎罗用气体密度，把各家吵成一团的原子量定了下来。")]
    b.append(box(70,120,450,180,["之前：各说各话","同一元素有好几个原子量","公式写不出来","——会议吵成一团"],accent=RED,tsize=12.5,bsize=11,align="start"))
    b.append(box(550,120,440,180,["他的办法","同温同压同体积气体","分子数一样（阿伏伽德罗）","比密度就比出了分子量"],accent=TEAL,tsize=12.5,bsize=11,align="start"))
    b.append(T(70,350,"一条简单的规则，把混乱变成秩序——这是化学第一次统一了度量衡。",12.5,INK2,"start"))
    b.append(T(70,384,"后来莫塞莱发现，周期表该按核电荷数（原子序数）排，比原子量更准。",12.5,INK2,"start"))
    out("f1114_atomweight",1060,430,b)

# ---------------- 二 周期律 ----------------
def f1104_period():
    b=[title(70,52,"性质会重复",19),sub(70,74,"门捷列夫把元素按原子量排队，发现性质隔一段就重复一次——周期律。")]
    b.append(axis(120,340,920,stroke=INK2))
    for i in range(12):
        x=170+i*70
        y=340-120*abs(math.sin(i*0.9))
        b.append(dot(x,y,6,[RED,TEAL,GOLD][i%3]))
    b.append(T(520,370,"原子量从小到大 →",12,INK3,"middle"))
    b.append(box(70,390,920,90,["重复的不是「长相」，是「脾气」：几个原子爱丢电子、几个爱抢、几个不爱搭理人。",
                                   "门捷列夫还留了三个空位，预言那里有没发现的元素——后来真找到了。"],accent=RED,tsize=12.5,bsize=11.5,align="start"))
    out("f1104_period",1060,490,b)

def f1115_gaps():
    b=[title(70,52,"三个空格",19),sub(70,74,"周期表里有几个位置空着——门捷列夫说：不是表错了，是元素还没被发现。")]
    b.append(box(70,120,450,180,["别人看到空格","以为门捷列夫排错了","或者干脆删掉空格"],accent=RED,tsize=12.5,bsize=11,align="start"))
    b.append(box(550,120,440,180,["门捷列夫看到空格","预言它的原子量","甚至预言它的性质","——后来一一应验"],accent=TEAL,tsize=12.5,bsize=11,align="start"))
    b.append(T(70,350,"一个理论敢预言「现在还没有的东西」，才显出它的力量。",12.5,INK2,"start"))
    b.append(T(70,384,"镓、锗、钪相继被发现，性质和他算的几乎一样。",12.5,INK2,"start"))
    out("f1115_gaps",1060,430,b)

def f1116_moseley():
    b=[title(70,52,"换个排法更准",19),sub(70,74,"莫塞莱用 X 射线测出核电荷数——周期表该按原子序数排，不是原子量。")]
    b.append(box(70,120,450,180,["按原子量排","有个别地方要倒过来","原因说不清","——总有点勉强"],accent=RED,tsize=12.5,bsize=11,align="start"))
    b.append(box(550,120,440,180,["按核电荷数排","一个整数，清清楚楚","周期律自然就顺了","——原子序数"],accent=TEAL,tsize=12.5,bsize=11,align="start"))
    b.append(T(70,350,"莫塞莱 29 岁死在一战战场上。他留下的排法，成了今天周期表的基础。",12.5,INK2,"start"))
    b.append(T(70,384,"科学有时靠一个人的短促一生，改变了后面所有课本。",12.5,INK2,"start"))
    out("f1116_moseley",1060,430,b)

def f1117_valence():
    b=[title(70,52,"最外层最关键",19),sub(70,74,"同一族元素最外层电子数相同——所以脾气相似。")]
    b.append(box(70,120,450,180,["第一族（如钠）","最外层 1 个","爱丢掉它","——活泼的金属"],accent=RED,tsize=12.5,bsize=11,align="start"))
    b.append(box(550,120,440,180,["第十七族（如氯）","最外层 7 个","爱抢 1 个","——活泼的非金属"],accent=TEAL,tsize=12.5,bsize=11,align="start"))
    b.append(box(70,340,920,110,["周期表为什么长那个形状？因为电子按 2 / 8 / 18 住层，最外层数决定它怎么连、连几个。",
                                   "不用背表——理解了「住几层」，表的形状是你自己推出来的。"],accent=GOLD,tsize=12.5,bsize=11.5,align="start"))
    out("f1117_valence",1060,460,b)

# ---------------- 三 化学键 ----------------
def f1105_threebonds():
    b=[title(70,52,"三种连法",19),sub(70,74,"原子连在一起，电子有三种处理方式：抢过来、让出去、或者共用。")]
    b.append(box(70,120,300,180,["离子键","一个全抢走","一个全给出","如盐（氯化钠）"],accent=RED,tsize=13,bsize=11,align="start"))
    b.append(box(385,120,290,180,["共价键","两个共用一对","谁也不全拿","如水、甲烷"],accent=TEAL,tsize=13,bsize=11,align="start"))
    b.append(box(700,120,290,180,["金属键","电子集体共享","在原子间流动","如铜、铁"],accent=GOLD,tsize=13,bsize=11,align="start"))
    b.append(T(70,350,"化学键的本质，是电子怎么安排——不是「小钩子」把球钩在一起。",12.5,INK2,"start"))
    b.append(T(70,384,"路易斯和朗缪尔把它说清：共价键就是共用一对电子。",12.5,INK2,"start"))
    out("f1105_threebonds",1060,430,b)

def f1118_ionic():
    b=[title(70,52,"盐：一个抢，一个让",19),sub(70,74,"钠把最外层那个电子给了氯，两个都变成稳定的壳层，靠电荷吸在一起。")]
    b.append(atom(250,210,"Na",RED,34))
    b.append(atom(810,210,"Cl",TEAL,34))
    b.append(arrow(300,210,750,210,GOLD,2.8))
    b.append(T(525,190,"一个电子",12,GOLD,"middle"))
    b.append(T(250,275,"Na⁺（少了电子，带正电）",11.5,RED,"middle"))
    b.append(T(810,275,"Cl⁻（多了电子，带负电）",11.5,TEAL,"middle"))
    b.append(box(70,330,920,110,["正负电荷互相吸引，这就是离子键。","盐扔进水里看不见了，但水导电——因为离子散开、能带着电荷跑。"],accent=GOLD,tsize=12.5,bsize=11.5,align="start"))
    out("f1118_ionic",1060,450,b)

def f1119_covalent():
    b=[title(70,52,"水：两个人共用",19),sub(70,74,"氧和氢谁都不肯全让，就共用一对电子——共价键。")]
    b.append(atom(530,200,"O",RED,40))
    b.append(atom(330,310,"H",TEAL,30))
    b.append(atom(730,310,"H",TEAL,30))
    b.append(line(500,230,360,290,RED,2.6)); b.append(line(560,230,700,290,RED,2.6))
    b.append(T(530,270,"两对共用电子",11.5,RED,"middle"))
    b.append(box(70,380,920,90,["共用不等于平分：氧抢得更狠，电子偏向它——这个「偏心」让水分子一头正、一头负。"],accent=TEAL,tsize=12.5,bsize=11.5,align="start"))
    out("f1119_covalent",1060,480,b)

def f1120_metal():
    b=[title(70,52,"金属：电子集体所有制",19),sub(70,74,"金属原子把最外层电子交给「大家」，电子在整个金属里流动——所以导电、导热。")]
    for i in range(6):
        for j in range(3):
            x=150+i*130; y=180+j*90
            b.append(dot(x,y,20,RED))
    for i in range(16):
        import random
        random.seed(i+3)
        x=140+random.random()*780; y=160+random.random()*200
        b.append(dot(x,y,4,TEAL))
    b.append(box(70,410,920,80,["那些乱跑的小点就是「自由电子」——它们带着电荷和热，跑遍整块金属。"],accent=GOLD,tsize=12.5,bsize=11.5,align="start"))
    out("f1120_metal",1060,500,b)

def f1121_nelectroneg():
    b=[title(70,52,"谁抢得更狠",19),sub(70,74,"电负性：原子抢电子的能力。差得多就离子键，差得少就共价键。")]
    b.append(axis(120,340,920,stroke=INK2))
    els=[("Na",0.9,RED),("H",2.1,TEAL),("C",2.5,TEAL),("O",3.5,GOLD),("Cl",3.0,GOLD),("F",4.0,RED)]
    for i,(nm,v,c) in enumerate(els):
        x=180+i*140; y=340-v*70
        b.append(dot(x,y,7,c)); b.append(T(x,y-16,nm,11.5,c,"middle","h"))
        b.append(T(x,365,nm+" "+str(v),10,INK3,"middle"))
    b.append(T(530,400,"电负性越大，抢电子越狠（氟最狠）",12,INK2,"middle"))
    b.append(box(70,430,920,70,["鲍林造了这把尺子——用它就能判断一根键是谁抢、谁让、还是平分。"],accent=RED,tsize=12,bsize=11,align="start"))
    out("f1121_nelectroneg",1060,510,b)

def f1122_vdw():
    b=[title(70,52,"分子之间也有点力",19),sub(70,74,"范德华力：分子间微弱的吸引——气体不完全理想，靠它解释。")]
    b.append(ellipse(300,230,50,36,"none",RED,2)); b.append(T(300,236,"分子 A",11,RED,"middle","h"))
    b.append(ellipse(760,230,50,36,"none",TEAL,2)); b.append(T(760,236,"分子 B",11,TEAL,"middle","h"))
    b.append(alabel(360,230,690,230,GOLD,2.2,"微弱的吸引"))
    b.append(box(70,340,920,120,["它比化学键弱得多，但足以让气体分子「互相拉一把」，于是真实气体和理想气体有偏差。",
                                   "也是它让很多分子能凝成液体、固体。"],accent=GOLD,tsize=12.5,bsize=11.5,align="start"))
    out("f1122_vdw",1060,470,b)

# ---------------- 四 分子形状 ----------------
def f1106_bent():
    b=[title(70,52,"水为什么是弯的",19),sub(70,74,"氧周围有两对孤对电子，把两个氢推开——键角 104.5°，不是直线。")]
    b.append(atom(500,180,"O",RED,38))
    b.append(atom(340,300,"H",TEAL,28)); b.append(atom(660,300,"H",TEAL,28))
    b.append(line(475,210,360,280,RED,2.6)); b.append(line(525,210,640,280,RED,2.6))
    b.append(ellipse(455,120,18,14,"none",GOLD,2)); b.append(ellipse(545,120,18,14,"none",GOLD,2))
    b.append(T(500,95,"两对孤对电子",11,GOLD,"middle"))
    b.append(T(500,340,"104.5°（不是 180°）",12,RED,"middle","h"))
    b.append(box(70,390,920,90,["键有方向，所以分子有确定的形状——形状又决定了它怎么和别的东西打交道。"],accent=GOLD,tsize=12.5,bsize=11.5,align="start"))
    out("f1106_bent",1060,490,b)

def f1123_shapes():
    b=[title(70,52,"几个常见形状",19),sub(70,74,"碳连四个就是四面体，连三个是平面三角，连两个是直线——形状由连法定。")]
    shapes=[("直线 · CO₂",[(200,200),(300,200),(400,200)],TEAL),
            ("平面三角 · BF₃",[(600,210),(700,160),(700,260),(500,210)],GOLD),
            ("四面体 · CH₄",[(880,200),(820,150),(940,150),(820,250),(940,250)],RED)]
    for name,pts,col in shapes:
        cx=sum(p[0] for p in pts)/len(pts); cy=sum(p[1] for p in pts)/len(pts)
        for p in pts: b.append(dot(*p,8,col))
        if len(pts)==3:
            b.append(line(pts[0][0],pts[0][1],pts[1][0],pts[1][1],col,2))
            b.append(line(pts[0][0],pts[0][1],pts[2][0],pts[2][1],col,2))
        b.append(T(cx,300,name,11.5,col,"middle"))
    b.append(box(70,360,920,110,["范特霍夫和勒贝尔在一百多年前提出：碳的四个键指向四面体四个角——分子是立体的。",
                                   "这一步把化学从「平面式子」带进了「立体结构」。"],accent=RED,tsize=12.5,bsize=11.5,align="start"))
    out("f1123_shapes",1060,480,b)

def f1107_polar():
    b=[title(70,52,"带电的尺子",19),sub(70,74,"摩擦过的塑料尺靠近细水流，水流拐弯——因为水分子有正负极，会转向。")]
    b.append(rect(180,130,30,220,GOLD,INK2,3))
    b.append(T(195,120,"摩擦过的尺子",11,INK3,"middle"))
    b.append(line(600,120,600,380,TEAL,4))
    for i,(x,y,ang) in enumerate([(620,160,1),(660,220,-1),(620,280,1),(660,340,-1)]):
        b.append(ellipse(x,y,14,9,"none",RED,2))
        b.append(T(x,y-16,"δ−" if ang>0 else "δ+",10,RED,"middle"))
    b.append(box(70,410,920,80,["水分子「一头正、一头负」，在电场里会排好队——整股水流就被拉偏了。"],accent=RED,tsize=12.5,bsize=11.5,align="start"))
    out("f1107_polar",1060,500,b)

def f1124_charge():
    b=[title(70,52,"水的不均匀",19),sub(70,74,"氧抢电子更狠，电子偏向氧那一头——于是氢端略正、氧端略负。")]
    b.append(atom(530,190,"O",RED,40))
    b.append(atom(350,300,"H",TEAL,28)); b.append(atom(710,300,"H",TEAL,28))
    b.append(line(505,220,370,280,RED,2.6)); b.append(line(555,220,690,280,RED,2.6))
    b.append(T(530,110,"氧端：略负 δ−",12,RED,"middle","h"))
    b.append(T(530,355,"氢端：略正 δ+",12,TEAL,"middle","h"))
    b.append(box(70,400,920,90,["这种「不均匀」叫极性——它让水能溶解很多东西，也让水分子彼此吸引。"],accent=GOLD,tsize=12.5,bsize=11.5,align="start"))
    out("f1124_charge",1060,500,b)

# ---------------- 五 手性 ----------------
def f1108_hands():
    b=[title(70,52,"左手和右手",19),sub(70,74,"一对镜像分子，同一个受体只认其中一只——形状对了还不够，方向也要对。")]
    # 左手分子
    b.append(atom(230,180,"C",RED,28))
    for dx,dy,sym,col in [(-70,-50,"A",TEAL),(70,-50,"B",GOLD),(-60,70,"C",TEAL),(70,70,"D",GOLD)]:
        b.append(atom(230+dx,180+dy,sym,col,20)); b.append(line(230,180,230+dx,180+dy,INK2,1.8))
    b.append(T(230,300,"左手型",12,RED,"middle","h"))
    # 右手分子（镜像）
    b.append(atom(830,180,"C",RED,28))
    for dx,dy,sym,col in [(70,-50,"A",TEAL),(-70,-50,"B",GOLD),(60,70,"C",TEAL),(-70,70,"D",GOLD)]:
        b.append(atom(830+dx,180+dy,sym,col,20)); b.append(line(830,180,830+dx,180+dy,INK2,1.8))
    b.append(T(830,300,"右手型（镜像）",12,RED,"middle","h"))
    b.append(box(70,350,920,130,["它们成分一模一样，却像左手和右手——戴不上同一只手套。",
                                   "1957 年一种止吐药就是这样的两种镜像：一种止吐，一种影响胎儿发育。",
                                   "落点不是恐怖故事，是「镜像不是细节」。不写剂量、不写结构式。"],accent=GOLD,tsize=12,bsize=10.8,align="start"))
    out("f1108_hands",1060,490,b)

def f1125_mirror():
    b=[title(70,52,"镜像不等于相同",19),sub(70,74,"你的左右手互为镜像，却叠不到一起——有些分子也是这样。")]
    b.append(line(530,110,530,390,INK3,1.5,dash="5 5"))
    b.append(poly([(300,160),(260,250),(340,250)],fill="#e8dfef",stroke=RED,w=2))
    b.append(poly([(760,160),(720,250),(800,250)],fill="#e3eef0",stroke=TEAL,w=2))
    b.append(T(300,290,"左",13,RED,"middle","h")); b.append(T(760,290,"右",13,TEAL,"middle","h"))
    b.append(T(530,70,"镜面",11,INK3,"middle"))
    b.append(box(70,410,920,80,["在三维空间里转来转去，也叠不到一起——这种分子叫「手性分子」。",],accent=RED,tsize=12.5,bsize=11.5,align="start"))
    out("f1125_mirror",1060,500,b)

def f1126_threeid():
    b=[title(70,52,"一样的东西，不一样的效果",19),sub(70,74,"手性那一课：成分相同、镜像不同，身体的受体却能分得清清楚楚。")]
    b.append(box(70,120,450,180,["镜像之一","能止吐","和受体形状对上"],accent=TEAL,tsize=12.5,bsize=11,align="start"))
    b.append(box(550,120,440,180,["镜像之二","影响胎儿发育","和另一个受体对上"],accent=RED,tsize=12.5,bsize=11,align="start"))
    b.append(box(70,340,920,110,["当年的检测分不出这两种镜像——这是惨痛的一课。",
                                   "只讲结论：镜像不是细节。不写剂量、不写用法、不写结构式。"],accent=GOLD,tsize=12.5,bsize=11.5,align="start"))
    out("f1126_threeid",1060,460,b)

# ---------------- 六 识别 ----------------
def f1109_lock():
    b=[title(70,52,"锁和钥匙",19),sub(70,74,"酶只认一种反应：形状匹配 + 化学基团匹配，两道关都过才行。")]
    b.append(poly([(200,140),(360,140),(360,300),(200,300)],fill="none",stroke=RED,w=3))
    b.append(poly([(250,190),(310,190),(310,250),(250,250)],fill="none",stroke=RED,w=2))
    b.append(T(280,330,"酶（锁）",12,RED,"middle","h"))
    b.append(poly([(640,190),(700,190),(700,250),(640,250)],fill="#e6eef0",stroke=TEAL,w=2.4))
    b.append(T(670,330,"底物（钥匙）",12,TEAL,"middle","h"))
    b.append(arrow(700,220,390,220,GOLD,2.4))
    b.append(box(70,380,920,100,["第一关：形状能不能对上。第二关：表面的基团能不能互相抓住。",
                                   "两关都过，反应才发生——这就是酶「专一」的秘密。"],accent=GOLD,tsize=12.5,bsize=11.5,align="start"))
    out("f1109_lock",1060,490,b)

def f1127_twokeys():
    b=[title(70,52,"两道关",19),sub(70,74,"分子认分子：先看形状对不对，再看基团配不配。")]
    b.append(box(70,120,450,180,["形状匹配","像钥匙插锁","凹凸对得上","——但还不够"],accent=TEAL,tsize=12.5,bsize=11,align="start"))
    b.append(box(550,120,440,180,["基团匹配","表面的化学基团","能互相抓住","——两关都过才认"],accent=RED,tsize=12.5,bsize=11,align="start"))
    b.append(T(70,350,"抗体认抗原、酶认底物，用的都是这两条——化学只问「为什么只认这一种」。",12.5,INK2,"start"))
    b.append(T(70,384,"生物卷会接着讲「认上之后机器怎么工作」——两卷分工，不重复。",12.5,INK2,"start"))
    out("f1127_twokeys",1060,430,b)

def f1128_lockfig():
    b=[title(70,52,"同一把锁，两种画法",19),sub(70,74,"化学卷讲「为什么只认一种」；生物卷讲「认上之后怎么动」——同一比喻，两张不同的图。")]
    b.append(box(70,120,450,190,["化学卷的图","两道关：形状 + 基团","重点在「配对」","谁认谁"],accent=RED,tsize=12.5,bsize=11,align="start"))
    b.append(box(550,120,440,190,["生物卷的图","认上之后的构象变化","重点在「机器运转」","怎么催化"],accent=TEAL,tsize=12.5,bsize=11,align="start"))
    b.append(T(70,360,"跨卷一致性：同一个「锁和钥匙」比喻，两卷各用一次，但图不画成同一张。",12.5,INK2,"start"))
    b.append(T(70,394,"这样读起来才不像重复购买——每卷只讲自己该讲的那一截。",12.5,INK2,"start"))
    out("f1128_lockfig",1060,440,b)

# ---------------- 七 同素异形体 ----------------
def f1110_allotropes():
    b=[title(70,52,"碳的四种活法",19),sub(70,74,"石墨、钻石、石墨烯、富勒烯——同一种碳，不同的连法。")]
    items=[("石墨","层状，软",RED),("钻石","立体网，硬",TEAL),("石墨烯","单层，强",GOLD),("富勒烯","足球，C60",RED)]
    for i,(nm,note,c) in enumerate(items):
        x=70+i*250
        b.append(box(x,130,230,180,[nm,note],accent=c,tsize=14,bsize=11.5,align="start"))
        if i==0:
            for k in range(3): b.append(line(x+40,250+k*20,x+190,250+k*20,c,2))
        elif i==1:
            for p in [(115,220),(80,270),(150,270)]: b.append(dot(x+p[0],p[1],8,c))
        elif i==2:
            for k in range(4): b.append(line(x+40,230+k*15,x+190,230+k*15,c,2))
        else:
            b.append(ellipse(x+115,255,55,55,"none",c,2)); b.append(ellipse(x+115,255,25,55,"none",c,1.6))
    b.append(box(70,350,920,120,["2004 年，盖姆和诺沃肖洛夫用胶带从石墨上撕下一层，只有原子厚——石墨烯。",
                                   "它导电、结实、透明：同一元素，换个连法，又是一种新材料。"],accent=GOLD,tsize=12.5,bsize=11.5,align="start"))
    out("f1110_allotropes",1060,480,b)

def f1129_tape():
    b=[title(70,52,"一层原子",19),sub(70,74,"胶带撕石墨：一次撕下一层，薄到只有一个原子——三维变二维。")]
    b.append(rect(200,140,660,90,"#d9d4c8",INK2,3))
    for k in range(3): b.append(line(230,160+k*25,830,160+k*25,INK3,1.6))
    b.append(arrow(520,250,520,320,GOLD,2.6))
    b.append(rect(380,340,300,12,TEAL,INK2,2))
    b.append(T(530,390,"单层石墨烯（一个原子厚）",12,TEAL,"middle","h"))
    b.append(box(70,430,920,70,["2004 年的这个「笨办法」，打开了二维材料的大门——有时最简单的工具最有效。"],accent=RED,tsize=12.5,bsize=11.5,align="start"))
    out("f1129_tape",1060,510,b)

def f1130_benzene():
    b=[title(70,52,"六个碳的环",19),sub(70,74,"苯是六个碳围成的环——注意：这个结构的证据，比那个著名的梦可靠得多。")]
    cx,cy,r=530,240,90
    ring=[]
    for i in range(6):
        a=i*math.pi/3
        ring.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    for i in range(6):
        b.append(dot(ring[i][0],ring[i][1],12,RED))
        j=(i+1)%6
        b.append(line(ring[i][0],ring[i][1],ring[j][0],ring[j][1],RED,2.6))
    b.append(ellipse(cx,cy,r*0.62,r*0.62,"none",TEAL,2))
    b.append(T(cx,cy+4,"环",14,TEAL,"middle","h"))
    b.append(box(70,380,920,110,["凯库勒「梦见蛇咬尾巴想到苯环」——这是他自己晚年的讲述，不是可靠史料，不能当结论。",
                                   "真正硬的证据是朗斯代尔 1929 年用 X 射线量出：六氯乙烷里的碳是平面的。"],accent=GOLD,tsize=12,bsize=10.8,align="start"))
    out("f1130_benzene",1060,500,b)

def f1131_lonsdale():
    b=[title(70,52,"证据比理论先到",19),sub(70,74,"朗斯代尔 1929 年量出碳是平面的——直接支持了苯环的平面六边形。")]
    b.append(box(70,120,450,180,["理论这边","凯库勒提出苯环","但平面吗？","——说法不一"],accent=RED,tsize=12.5,bsize=11,align="start"))
    b.append(box(550,120,440,180,["实验那边","朗斯代尔用 X 射线","量出碳是平面的","——证据来了"],accent=TEAL,tsize=12.5,bsize=11,align="start"))
    b.append(T(70,350,"她是「证据比理论先到」的最好例子——不是靠故事，是靠测出来的数。",12.5,INK2,"start"))
    b.append(T(70,384,"这本书把她写进人物卡，就是要记住：一个漂亮的猜想，需要硬的证据撑。",12.5,INK2,"start"))
    out("f1131_lonsdale",1060,430,b)

# ---------------- 八 从分子到材料 ----------------
def f1111_chain():
    b=[title(70,52,"长链与支链",19),sub(70,74,"聚乙烯：链排得整齐就硬，支链多、排不整齐就软。")]
    b.append(T(290,120,"直链：排得整齐",12,RED,"middle","h"))
    for k in range(5):
        y=160+k*30
        for i in range(6): b.append(dot(150+i*55,y,6,RED))
    b.append(T(770,120,"支链：排不整齐",12,TEAL,"middle","h"))
    for k in range(5):
        y=160+k*30
        for i in range(6):
            b.append(dot(630+i*50,y,6,TEAL))
            if i%2==0: b.append(line(630+i*50,y,630+i*50,y-18,TEAL,1.6)); b.append(dot(630+i*50,y-18,4,TEAL))
    b.append(box(70,340,920,120,["同一种分子式，链的形状不同，材料的软硬就不同。",
                                   "塑料、橡胶、纤维的差别，很大一部分就在「链怎么排」。"],accent=GOLD,tsize=12.5,bsize=11.5,align="start"))
    out("f1111_chain",1060,470,b)

def f1132_scale():
    b=[title(70,52,"从一颗原子到一块材料",19),sub(70,74,"中间有几次「变了」：原子→分子→链→聚集态→材料。")]
    steps=[("原子","碳、氢",RED),("分子","乙烯",TEAL),("长链","聚乙烯",GOLD),("材料","塑料",RED)]
    for i,(nm,note,c) in enumerate(steps):
        x=70+i*250
        b.append(box(x,140,230,140,[nm,note],accent=c,tsize=14,bsize=11.5,align="start"))
        if i<3: b.append(arrow(x+232,210,x+247,210,INK3,1.6))
    b.append(box(70,330,920,120,["每上一层，就冒出下一层没有的性质——这就是「涌现」。",
                                   "材料的软硬、透明度、导电性，都是大量分子凑齐后才有的。"],accent=TEAL,tsize=12.5,bsize=11.5,align="start"))
    out("f1132_scale",1060,470,b)

def f1133_natural():
    b=[title(70,52,"天然 vs 合成",19),sub(70,74,"「天然的就是好的」站不住——化学只问纯度和结构，不问来路。")]
    b.append(box(70,120,450,180,["天然提取","从植物里分离","结构是一个分子","→ 可以是药"],accent=TEAL,tsize=12.5,bsize=11,align="start"))
    b.append(box(550,120,440,180,["人工合成","在实验室造","结构是同一个分子","→ 也是同一个东西"],accent=RED,tsize=12.5,bsize=11,align="start"))
    b.append(box(70,340,920,110,["判据只有一条：纯度和结构——不问它是从地里长出来的，还是在瓶子里造出来的。",
                                   "屠呦呦从青蒿里提取青蒿素，后来也能合成——关键在于结构确定、纯度够。"],accent=GOLD,tsize=12,bsize=11,align="start"))
    out("f1133_natural",1060,460,b)

def f1134_nochemical():
    b=[title(70,52,"「不含化学物质」",19),sub(70,74,"这句话在逻辑上等于「不含物质」——空气、水、你自己，都是化学物质。")]
    b.append(box(70,120,450,180,["广告说法","「不含化学物质」","「纯天然」","听着很安全"],accent=RED,tsize=12.5,bsize=11,align="start"))
    b.append(box(550,120,440,180,["逻辑一查","水 = 化学物质","空气 = 化学物质","——那句话等于「不含物质」"],accent=TEAL,tsize=12.5,bsize=11,align="start"))
    b.append(T(70,350,"凡是「看起来很化学」的日用品说法，这本书都要拆一次。",12.5,INK2,"start"))
    b.append(T(70,384,"拆的法子还是那一条：让它给出能测的数——测不出，就是话术。",12.5,INK2,"start"))
    out("f1134_nochemical",1060,430,b)

# ---------------- 尾 / 附 ----------------
def f1135_timeline():
    b=[title(70,52,"两百年的一条线",19),sub(70,74,"从原子论到一层石墨烯——「连法」是怎么被一层层看清的。")]
    nodes=[(1808,"道尔顿原子论",RED),(1869,"门捷列夫周期律",TEAL),(1874,"碳是立体的",GOLD),
           (1916,"共价键",RED),(1929,"朗斯代尔量平面",TEAL),(1965,"苯环与合成",GOLD),
           (1985,"富勒烯",RED),(2004,"石墨烯",TEAL)]
    axis(80,220,1000,stroke=INK2)
    for i,(yr,nm,c) in enumerate(nodes):
        x=100+i*122
        b.append(dot(x,220,5,c)); b.append(T(x,192,str(yr),10,INK3,"middle")); b.append(T(x,252,nm[:7],9.5,c,"middle"))
    b.append(box(70,320,920,150,["一条贯穿的线：","先认清「有什么元素」→ 再搞清「电子怎么安排」→",
                                   "然后明白「连法决定形状」→ 最后做到「形状决定材料」。","这本书回答的始终是同一个问题：东西为什么长成它那个样子。"],accent=TEAL,tsize=12.5,bsize=11.5,align="start"))
    out("f1135_timeline",1060,480,b)

def f1136_reading():
    b=[title(70,52,"读完以后读什么",19),sub(70,74,"八本延伸读物：两本随手翻，几本要动笔，最后两本补结构。")]
    books=[("《元素的故事》","","故事最好读"),("《化学的秘密》","","挑着读"),
           ("《普通化学原理》","华彤文","正式教材"),("《结构化学基础》","周公度","要动笔"),
           ("《有机化学》","","连法那一套"),("《无机化学》","","周期表往下"),
           ("《可视化有机化学》","","看图入门"),("《材料化学导论》","","连法到材料")]
    for i,(nm,au,note) in enumerate(books):
        x=70+(i%2)*500; y=112+(i//2)*84
        b.append(box(x,y,470,72,[nm+((" · "+au) if au else ""),note],accent=[RED,TEAL,GOLD][i%3],tsize=12.5,bsize=11,align="start"))
    out("f1136_reading",1060,480,b)

ALL=[f1101_diamond,f1102_atoms,f1103_floors,f1112_atomtheory,f1113_symbols,f1114_atomweight,
     f1104_period,f1115_gaps,f1116_moseley,f1117_valence,
     f1105_threebonds,f1118_ionic,f1119_covalent,f1120_metal,f1121_nelectroneg,f1122_vdw,
     f1106_bent,f1123_shapes,f1107_polar,f1124_charge,
     f1108_hands,f1125_mirror,f1126_threeid,
     f1109_lock,f1127_twokeys,f1128_lockfig,
     f1110_allotropes,f1129_tape,f1130_benzene,f1131_lonsdale,
     f1111_chain,f1132_scale,f1133_natural,f1134_nochemical,
     f1135_timeline,f1136_reading]

if __name__ == "__main__":
    print("化学卷上：%d 张" % len(ALL))
    for f in ALL: f()
