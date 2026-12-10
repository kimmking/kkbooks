# -*- coding: utf-8 -*-
"""figs_phys3.py — 物理卷下《看一眼，它就变了？》全部插图（f1001—f1036）"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import svgkit as _sk
from svgkit import (svg, T, line, arrow, curve, box, chip, dot, title, sub, wrap,
                    axis, axisv, grid, bracket, badge)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "phys3-kids", "assets")
os.makedirs(A, exist_ok=True)

PAPER = "#eeeff2"
INK = "#1a1c27"; INK2 = "#454a58"; INK3 = "#8a8d99"
RED = "#22364d"; TEAL = "#9a5327"; GOLD = "#4c4f57"
LINE = "#d3d6de"; CARD = "#fbfbfd"; SOFT = "#e4e6ee"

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


# ---------------- 序 / 一 黑体与量子化 ----------------
def f1001_blackbody():
    b=[title(70,52,"越算越大",19),sub(70,74,"全书地图：经典公式在紫端发散，普朗克曲线把它收住——量子从这里被逼出来。")]
    b.append(axis(120,340,900,stroke=INK2))
    b.append(axisv(120,340,110,stroke=INK2))
    # 经典瑞利-金斯曲线：紫端翘上天
    cls=[(140,330),(220,320),(320,290),(420,235),(520,160),(620,80),(700,40)]
    b.append(polyline(cls,RED,2.6))
    b.append(T(700,55,"经典：越算越大 ↑",11.5,RED,"start","h"))
    # 普朗克曲线：先升后降
    pk=[(140,330),(220,300),(300,225),(400,165),(500,190),(600,265),(700,315),(820,332)]
    b.append(polyline(pk,TEAL,3))
    b.append(T(560,150,"普朗克：收住",12,TEAL,"start","h"))
    b.append(T(500,375,"波长：红 → 紫",12,INK3,"middle"))
    b.append(box(70,410,920,80,["1900 年，一个公式必须对上整条曲线；","为了对上紫端，普朗克不得不假设能量是一小块一小块的。"],accent=GOLD,tsize=12.5,bsize=11.5,align="start"))
    out("f1001_blackbody",1060,500,b)

def f1012_uvcat():
    b=[title(70,52,"紫外灾难",19),sub(70,74,"经典公式预言：波长越短，辐射能量越大，趋于无穷——可实验曲线在紫端掉头向下。")]
    b.append(box(70,120,450,180,["经典公式说","短波辐射越来越强","强到无穷大","——可炉子没炸"],accent=RED,tsize=13,bsize=11.5,align="start"))
    b.append(box(550,120,440,180,["实验曲线说","到某个波长最强","再短反而变弱","曲线是座小山"],accent=TEAL,tsize=13,bsize=11.5,align="start"))
    b.append(T(70,350,"一个公式如果和实验只差一点，可能是测量误差；如果整条曲线都不对，那就是地基有问题。",12.5,INK2,"start"))
    b.append(T(70,384,"普朗克要修的，是整条曲线——不是一个小补丁。",12.5,INK2,"start"))
    out("f1012_uvcat",1060,430,b)

def f1013_planckcut():
    b=[title(70,52,"把能量切成小块",19),sub(70,74,"普朗克的孤注一掷：能量不能随便连续变化，只能一份一份地交换。")]
    b.append(T(100,140,"连续：想要多少给多少",13,INK2,"start","h"))
    b.append(line(100,190,960,190,RED,3))
    b.append(T(100,240,"一份一份：只能整块拿",13,INK2,"start","h"))
    for i in range(12):
        x=110+i*72
        b.append(rect(x,268,52,34,TEAL,INK2,3))
    b.append(T(100,340,"每一小块的大小 = h × 频率",14,RED,"start","h"))
    b.append(box(70,382,920,90,["频率越高，每一块越大；","高频要凑齐一大块能量太难，于是紫端被压住——曲线收住了。"],accent=GOLD,tsize=12.5,bsize=11.5,align="start"))
    out("f1013_planckcut",1060,480,b)

def f1014_hconst():
    b=[title(70,52,"h 有多小",19),sub(70,74,"普朗克常数 h ≈ 6.63 × 10⁻³⁴ 焦耳·秒——小到日常看不见，所以世界看起来是连续的。")]
    b.append(box(70,120,920,110,["h = 6.626 × 10⁻³⁴ J·s　（一个极小的数）"],accent=RED,tsize=17,bsize=13))
    b.append(box(70,270,450,180,["为什么平时看不出","一份能量太小","大到一勺水里","台阶密得像斜坡","——所以经典物理够用"],accent=TEAL,tsize=12.5,bsize=11,align="start"))
    b.append(box(550,270,440,180,["什么时候藏不住","频率高（紫外、X 光）","或者在原子尺度","一份就变得可观","——量子效应冒出来"],accent=GOLD,tsize=12.5,bsize=11,align="start"))
    out("f1014_hconst",1060,470,b)

def f1015_steps():
    b=[title(70,52,"原子里的台阶",19),sub(70,74,"玻尔接着说：原子里的电子也只能待在特定的能级上，跳级才发光。")]
    b.append(axisv(200,380,110,stroke=INK2))
    for i,y in enumerate([340,285,225,160,110]):
        b.append(line(200,y,760,y,[RED,TEAL,GOLD][i%3],3))
        b.append(T(775,y+4,"能级 "+str(i+1),11,INK3,"start"))
    b.append(arrow(420,340,420,285,GOLD,2.2))
    b.append(T(440,320,"向下跳 → 放出一个光子",11.5,GOLD,"start"))
    b.append(box(70,410,920,80,["光的频率由「跨了多大一级」决定——这就是为什么原子发光是一根根谱线，不是连续的一片。"],accent=RED,tsize=12.5,bsize=11.5,align="start"))
    out("f1015_steps",1060,500,b)

def f1003_photoelectric():
    b=[title(70,52,"频率的门槛",19),sub(70,74,"再强的红光也打不出电子；换成紫光，弱一点也行——关键不是强度，是频率。")]
    b.append(box(70,120,450,180,["强度加倍","光子数量加倍","但每个光子的能量没变","红光：怎么照都不出电子"],accent=RED,tsize=12.5,bsize=11,align="start"))
    b.append(box(550,120,440,180,["频率提高","每个光子能量变大","越过门槛那一下","电子立刻被打出来"],accent=TEAL,tsize=12.5,bsize=11,align="start"))
    b.append(T(70,350,"1902 年赫兹的装置上，紫外一照就有火花，可见光却没用——门槛就在那里。",12.5,INK2,"start"))
    b.append(T(70,384,"爱因斯坦 1905 年解释：一个光子撞一个电子，能量 E = h × 频率。",12.5,INK2,"start"))
    out("f1003_photoelectric",1060,430,b)

def f1016_photonenergy():
    b=[title(70,52,"一个光子有多少钱",19),sub(70,74,"光子的能量只由频率定：E = hν。颜色变了，钱包就变了。")]
    b.append(box(70,120,300,150,["红光","频率低","能量小"],accent=RED,tsize=13,bsize=12,align="start"))
    b.append(T(385,190,"<",26,INK,"middle","h"))
    b.append(box(430,120,300,150,["蓝光","频率高","能量大"],accent=TEAL,tsize=13,bsize=12,align="start"))
    b.append(T(745,190,"<",26,INK,"middle","h"))
    b.append(box(790,120,200,150,["X 光","能量更大"],accent=GOLD,tsize=13,bsize=12,align="start"))
    b.append(T(70,330,"E = h × ν　（ν 是频率）",18,RED,"start","h"))
    b.append(box(70,382,920,90,["这条式子小得只有四个符号，却解释了光电效应、谱线，后来还解释了激光和太阳电池。"],accent=GOLD,tsize=12.5,bsize=11.5,align="start"))
    out("f1016_photonenergy",1060,480,b)

def f1017_compton():
    b=[title(70,52,"光子撞上电子",19),sub(70,74,"康普顿散射：X 光撞电子后波长变长——像台球对撞，说明光子有动量。")]
    b.append(line(120,230,430,230,TEAL,3))
    b.append(arrow(300,230,400,230,TEAL,2.6))
    b.append(T(140,210,"入射 X 光",12,TEAL,"start"))
    b.append(dot(470,230,16,RED))
    b.append(T(470,272,"电子",11,RED,"middle","h"))
    b.append(arrow(500,230,700,150,RED,2.6))
    b.append(T(650,135,"散射光（波长变长）",11,RED,"start"))
    b.append(arrow(500,250,660,320,GOLD,2.4))
    b.append(T(560,345,"电子被撞飞",11,GOLD,"start"))
    b.append(box(70,400,920,90,["如果光只是波，不该出现这种「碰撞」式的波长变化。","光子有能量也有动量——它的粒子性，这里第一次露出来。"],accent=GOLD,tsize=12.5,bsize=11.5,align="start"))
    out("f1017_compton",1060,500,b)

def f1018_intensity():
    b=[title(70,52,"强度不是频率",19),sub(70,74,"两个旋钮别拧混：强度管「多少个光子」，频率管「每个光子多强」。")]
    b.append(box(70,120,450,180,["旋钮一：强度","调的是光子数量","亮一点 = 光子多","——但每个还是老样子"],accent=TEAL,tsize=12.5,bsize=11,align="start"))
    b.append(box(550,120,440,180,["旋钮二：频率","调的是每个光子的能量","紫光光子比红光「贵」","——决定能不能打出电子"],accent=RED,tsize=12.5,bsize=11,align="start"))
    b.append(T(70,350,"经典物理以为强度管一切；光电效应说：不对，得看频率。",12.5,INK2,"start"))
    b.append(T(70,384,"这条区别后来贯穿整册：光、电子、原子，全是「一份一份」的账。",12.5,INK2,"start"))
    out("f1018_intensity",1060,430,b)

def f1002_doubleslit():
    b=[title(70,52,"一颗一颗打过去",19),sub(70,74,"把光子一个一个发射，屏幕上一个个亮点慢慢攒出干涉条纹——粒子自己和自己干涉。")]
    b.append(rect(120,170,24,180,CARD,INK2,2))
    b.append(rect(170,150,22,55,CARD,INK2,2)); b.append(rect(170,265,22,55,CARD,INK2,2))
    b.append(T(181,140,"双缝",11,INK3,"middle"))
    b.append(arrow(200,177,560,177,TEAL,1.8)); b.append(arrow(200,292,560,292,TEAL,1.8))
    b.append(rect(600,140,16,220,INK2,INK2,2))
    b.append(T(608,130,"屏幕",11,INK3,"middle"))
    for i in range(11):
        y=150+i*20
        r=4+10*abs(math.cos(i*0.9))
        b.append(dot(660,y,r,RED))
    b.append(T(660,400,"亮点一颗颗来，条纹慢慢显出来",12,INK2,"middle"))
    out("f1002_doubleslit",1060,430,b)

# ---------------- 二 电子也是波 ----------------
def f1004_davisson():
    b=[title(70,52,"镍片上的环",19),sub(70,74,"1927 年，镍片被意外加热，电子打出一圈圈衍射环——电子居然是波。")]
    b.append(arrow(140,250,420,250,TEAL,2.6))
    b.append(T(150,230,"电子束",12,TEAL,"start"))
    b.append(ellipse(470,250,40,90,"none",INK2,2))
    b.append(T(470,370,"镍晶体",11,INK3,"middle"))
    for i in range(4):
        b.append(ellipse(740,250,50+i*38,50+i*38,"none",[RED,TEAL,GOLD,INK3][i],2))
    b.append(box(70,410,920,80,["衍射环是波的特征。电子有波长，λ = h / 动量——德布罗意那篇「一页纸」的猜想，被实验证实了。"],accent=RED,tsize=12.5,bsize=11.5,align="start"))
    out("f1004_davisson",1060,500,b)

def f1019_debroglie():
    b=[title(70,52,"万物都有波长",19),sub(70,74,"德布罗意的大胆推广：不只是光，所有运动的东西都带一个波长。")]
    b.append(box(70,120,920,100,["λ = h / p　（p 是动量：东西越重、越快，波长越短）"],accent=TEAL,tsize=16,bsize=13))
    b.append(box(70,250,450,180,["电子","质量极小","波长和原子间距差不多","——所以能被晶体衍射出来"],accent=RED,tsize=12.5,bsize=11,align="start"))
    b.append(box(550,250,440,180,["棒球","质量太大","波长短到无法测量","——所以看不见它的波动"],accent=GOLD,tsize=12.5,bsize=11,align="start"))
    out("f1019_debroglie",1060,450,b)

def f1020_edoubleslit():
    b=[title(70,52,"电子也走双缝",19),sub(70,74,"电子一颗颗过双缝，也攒出干涉条纹——这次连「粒子」都要重新想。")]
    b.append(rect(130,170,22,180,CARD,INK2,2))
    b.append(rect(180,150,20,55,CARD,INK2,2)); b.append(rect(180,265,20,55,CARD,INK2,2))
    b.append(arrow(210,177,580,177,RED,1.8)); b.append(arrow(210,292,580,292,RED,1.8))
    b.append(rect(620,140,16,220,INK2,INK2,2))
    for i in range(11):
        y=150+i*20
        b.append(dot(680,y,4+10*abs(math.cos(i*0.9)),TEAL))
    b.append(box(70,400,920,90,["注意：这里没有任何「观察者睁眼」的戏码。","条纹来自波动；一旦你去查它走了哪条缝，条纹就没了——那是「信息」的事。"],accent=GOLD,tsize=12.5,bsize=11.5,align="start"))
    out("f1020_edoubleslit",1060,500,b)

# ---------------- 三 不确定性 ----------------
def f1005_uncertainty():
    b=[title(70,52,"两个饼图",19),sub(70,74,"位置越窄，动量越宽；此消彼长——不是尺子不够好，是它俩本来就不能同时很窄。")]
    b.append(T(120,120,"位置很确定",13,RED,"middle","h"))
    b.append(ellipse(220,210,26,80,"none",RED,2.4))
    b.append(T(120,320,"动量很分散",12,INK3,"middle"))
    b.append(ellipse(220,250,100,30,"none",TEAL,2.4))
    b.append(T(700,120,"动量很确定",13,TEAL,"middle","h"))
    b.append(ellipse(800,210,100,26,"none",TEAL,2.4))
    b.append(T(700,320,"位置很分散",12,INK3,"middle"))
    b.append(ellipse(800,250,30,80,"none",RED,2.4))
    b.append(T(510,230,"此消彼长",15,INK,"middle","h"))
    b.append(arrow(380,230,450,230,INK3,2)); b.append(arrow(640,230,570,230,INK3,2))
    b.append(box(70,410,920,80,["位置的不确定 × 动量的不确定 ≥ 一个下限（h 那一档）。","两个都不是零——粒子没有「又在哪儿、又多快」的精确答案。"],accent=GOLD,tsize=12.5,bsize=11.5,align="start"))
    out("f1005_uncertainty",1060,500,b)

def f1021_photonhit():
    b=[title(70,52,"看一眼，就撞了一下",19),sub(70,74,"想看清电子在哪儿，就得用光去照——光子撞上去，动量被搅乱了。")]
    b.append(dot(300,240,18,RED))
    b.append(T(300,285,"电子",11,RED,"middle","h"))
    b.append(arrow(120,240,270,240,TEAL,2.6))
    b.append(T(130,220,"用光照它",12,TEAL,"start"))
    b.append(arrow(330,240,520,190,GOLD,2.4))
    b.append(T(470,175,"撞完动量变了",11,GOLD,"start"))
    b.append(box(70,330,920,140,["海森堡最早的讲法：测量会扰动。","但更深的讲法是：就算不测，粒子也没有同时精确的位置和动量——",
                                   "这不是「测不准」，是「本来就没有」。后者是现代的理解。"],accent=RED,tsize=12.5,bsize=11.5,align="start"))
    out("f1021_photonhit",1060,480,b)

def f1022_notmeasure():
    b=[title(70,52,"不是测不准，是本来就没有",19),sub(70,74,"不确定性不是仪器的毛病，是量子世界的一条规矩。")]
    b.append(box(70,120,450,180,["旧说法：测不准","粒子本来有精确值","只是我们测不出来","——像戴了坏眼镜"],accent=RED,tsize=12.5,bsize=11,align="start"))
    b.append(box(550,120,440,180,["新说法：本来没有","粒子不同时具有","精确位置与动量","——不是眼镜坏了"],accent=TEAL,tsize=12.5,bsize=11,align="start"))
    b.append(T(70,350,"怎么判断谁对？贝尔不等式和后来的实验给出了答案（第六章）。",12.5,INK2,"start"))
    b.append(T(70,384,"实验结果站在「本来就没有」这一边——这是量子力学最反直觉的一处。",12.5,INK2,"start"))
    out("f1022_notmeasure",1060,430,b)

# ---------------- 四 叠加与测量 ----------------
def f1006_cat():
    b=[title(70,52,"一只猫，两支笔",19),sub(70,74,"薛定谔 1935 年写信编的猫，本是想指出问题——叠加态在说概率，不是说猫真的一半死一半活。")]
    b.append(rect(390,170,280,150,CARD,INK2,4))
    b.append(ellipse(530,220,60,34,"none",INK2,2))
    b.append(T(530,270,"（一只猫）",12,INK3,"middle"))
    b.append(T(200,180,"叠加态",13,TEAL,"middle","h"))
    b.append(arrow(300,190,395,210,TEAL,2))
    b.append(T(850,180,"测量后",13,RED,"middle","h"))
    b.append(arrow(680,210,790,190,RED,2))
    b.append(box(700,120,300,60,["概率幅：活 + 死"],accent=TEAL,tsize=12,bsize=11))
    b.append(box(700,230,300,60,["只剩一支笔落下"],accent=RED,tsize=12,bsize=11))
    b.append(box(70,410,920,90,["这是思想实验，不是真的猫。","它逼出的问题是：什么时候「概率」变成「一个结果」——这就是测量问题。"],accent=GOLD,tsize=12.5,bsize=11.5,align="start"))
    out("f1006_cat",1060,510,b)

def f1023_superpose():
    b=[title(70,52,"叠加不是「同时在两个地方」",19),sub(70,74,"叠加态是一组概率幅；它能干涉，但你不测量时不能说它在哪个位置。")]
    b.append(box(70,120,450,180,["常被误传成","粒子同时穿过两条缝","一半在这、一半在那","——像把一个人劈成两半"],accent=RED,tsize=12.5,bsize=11,align="start"))
    b.append(box(550,120,440,180,["更准确的说法","态里含两种可能","它们会互相干涉","但「在哪儿」这个问题","此时没有答案"],accent=TEAL,tsize=12.5,bsize=11,align="start"))
    b.append(T(70,350,"语言不够用，就用数学：态是向量，位置是问它的一种方式。",12.5,INK2,"start"))
    b.append(T(70,384,"这不是文字游戏——不同的说法会给出不同的实验预言（见贝尔）。",12.5,INK2,"start"))
    out("f1023_superpose",1060,430,b)

def f1024_whichway():
    b=[title(70,52,"知道走了哪条缝，条纹就没了",19),sub(70,74,"只要「哪条缝」的信息原则上可知，干涉条纹就消失——关键是信息，不是意识。")]
    b.append(box(70,120,450,170,["不查路线","两条路都开着","分不清走哪条","→ 干涉条纹出现"],accent=TEAL,tsize=12.5,bsize=11.5,align="start"))
    b.append(box(550,120,440,170,["装个探测器","哪条缝被记下来","哪怕没人去看记录","→ 条纹消失"],accent=RED,tsize=12.5,bsize=11.5,align="start"))
    b.append(box(70,330,920,130,["注意两件事：","① 起作用的不是「有人睁眼看」，是「信息被记录」——插上探测器、没人读，条纹照样没。",
                                   "② 也不会有「一睁眼条纹消失」的戏剧场景。把意识拉进来，是讲烂了的版本。"],accent=GOLD,tsize=12.5,bsize=11,align="start"))
    out("f1024_whichway",1060,470,b)

def f1025_interpret():
    b=[title(70,52,"三种诠释，都不是定理",19),sub(70,74,"哥本哈根、多世界、退相干——都是解释框架，实验预言一样，谁也没被证明。")]
    b.append(box(70,120,290,180,["哥本哈根","测量时概率","「塌缩」成结果","（主流课本说法）"],accent=RED,tsize=12.5,bsize=11))
    b.append(box(385,120,290,180,["多世界","所有结果都发生","我们只在其中一个分支","（分支互不通信）"],accent=TEAL,tsize=12.5,bsize=11))
    b.append(box(700,120,290,180,["退相干","和环境纠缠","干涉迅速消失","解释「为何看不到叠加」"],accent=GOLD,tsize=12.5,bsize=11))
    b.append(box(70,340,920,120,["必须标清：这些是诠释，不是定理。","量子力学不许说「证明了意识参与现实」——那不是物理结论。"],accent=RED,tsize=12.5,bsize=11.5,align="start"))
    out("f1025_interpret",1060,470,b)

# ---------------- 五 隧穿 ----------------
def f1007_tunnel():
    b=[title(70,52,"墙那边",19),sub(70,74,"经典粒子翻不过的墙，量子粒子有一定概率直接穿过去——隧穿。")]
    b.append(polyline([(120,300),(120,150),(380,150),(380,300)],INK2,3))
    b.append(T(250,135,"势垒（它「不该」进去）",12,INK2,"middle"))
    b.append(arrow(80,260,150,260,TEAL,2.6))
    b.append(T(85,240,"入射粒子",11,TEAL,"start"))
    b.append(arrow(350,260,430,260,RED,2.6))
    b.append(T(395,240,"穿透出去",11,RED,"start"))
    b.append(box(70,350,920,130,["穿墙概率随「墙有多高、多厚」指数下降——墙越厚，概率小得越快。","这不是科幻：太阳发光、闪存存储，都靠它。"],accent=GOLD,tsize=12.5,bsize=11.5,align="start"))
    out("f1007_tunnel",1060,490,b)

def f1026_sun():
    b=[title(70,52,"太阳为什么还没烧完",19),sub(70,74,"太阳核心的质子互相排斥，靠经典物理根本靠不到一起——隧穿让它们「漏」过去。")]
    b.append(dot(200,230,20,RED)); b.append(dot(820,230,20,TEAL))
    b.append(T(200,275,"质子",11,RED,"middle","h")); b.append(T(820,275,"质子",11,TEAL,"middle","h"))
    b.append(T(510,180,"库仑排斥这道墙",12,INK2,"middle"))
    b.append(arrow(240,230,360,230,GOLD,2.2))
    b.append(T(300,210,"偶尔穿过去",11,GOLD,"middle"))
    b.append(box(70,330,920,140,["按经典算法，太阳核心温度还不够点燃聚变。","正是隧穿让质子能越过排斥，太阳才稳定地烧了几十亿年、还会继续烧。",
                                   "你手上的计算器、手机里的闪存，用的是同一条规矩。"],accent=RED,tsize=12.5,bsize=11.5,align="start"))
    out("f1026_sun",1060,480,b)

def f1027_flash():
    b=[title(70,52,"闪存怎么记住一位",19),sub(70,74,"U 盘和固态硬盘靠隧穿把电子关进「浮栅」——关进去，就记住一位 1。")]
    b.append(rect(300,140,460,60,CARD,INK2,3)); b.append(T(530,176,"控制栅",12,INK2,"middle","h"))
    b.append(rect(360,220,340,50,"none",TEAL,4,2.4)); b.append(T(530,252,"浮栅（关住电子）",12,TEAL,"middle"))
    b.append(rect(300,300,460,60,CARD,INK2,3)); b.append(T(530,336,"硅衬底",12,INK2,"middle","h"))
    b.append(arrow(600,300,600,270,RED,2.4))
    b.append(T(640,286,"隧穿：电子漏进浮栅",11,RED,"start"))
    b.append(box(70,400,920,90,["断电后电子还在浮栅里——数据就存住了。","你每存一次文件，都在用量子力学。"],accent=GOLD,tsize=12.5,bsize=11.5,align="start"))
    out("f1027_flash",1060,500,b)

# ---------------- 六 纠缠与贝尔 ----------------
def f1008_entangle():
    b=[title(70,52,"一对粒子，一件事",19),sub(70,74,"两个粒子纠缠后，无论分多远，测一个的结果和另一个严格相关。")]
    b.append(dot(300,220,18,RED)); b.append(dot(760,760//2-160,18,TEAL))
    b.append(arrow(320,220,720,220,INK3,1.6))
    b.append(T(300,265,"粒子 A",11,RED,"middle","h")); b.append(T(760,205,"粒子 B",11,TEAL,"middle","h"))
    b.append(box(70,300,450,100,["测 A：竖直偏振","B 立刻也是竖直"],accent=RED,tsize=12,bsize=11.5,align="start"))
    b.append(box(550,300,440,100,["测 A：水平偏振","B 立刻也是水平"],accent=TEAL,tsize=12,bsize=11.5,align="start"))
    b.append(box(70,430,920,70,["爱因斯坦叫它「鬼魅般的超距作用」，觉得这只是「还没发现的隐变量」。","贝尔后来给出了判别办法。"],accent=GOLD,tsize=12,bsize=11,align="start"))
    out("f1008_entangle",1060,510,b)

def f1009_bell():
    b=[title(70,52,"2 和 2.83",19),sub(70,74,"贝尔不等式给隐变量世界划了上限 2；量子力学预言 2√2 ≈ 2.83——实验站在哪边？")]
    b.append(axisv(160,360,120,ticks=[120,200,280,360],labels=["3","2","1","0"]))
    b.append(rect(240,120,150,240,"#e3e8ef",None,2))
    b.append(T(315,110,"量子上限 2.83",11,TEAL,"middle"))
    b.append(rect(470,200,150,160,"#e8d9d3",None,2))
    b.append(T(545,190,"经典上限 2",11,RED,"middle"))
    b.append(dot(700,140,9,GOLD)); b.append(T(715,140,"实验点 ≈ 2.8",12,GOLD,"start"))
    b.append(box(70,390,920,100,["实验结果突破 2，逼近 2.83——定域隐变量被排除。","世界要么不「定域」，要么不「实在」，至少得放弃一个。"],accent=RED,tsize=12.5,bsize=11.5,align="start"))
    out("f1009_bell",1060,500,b)

def f1028_aspect():
    b=[title(70,52,"把实验做到没有漏洞",19),sub(70,74,"1982 年巴黎，阿斯佩在粒子飞行途中随机改偏振片方向——堵住「事先串通」的漏洞。")]
    b.append(dot(200,230,16,RED)); b.append(T(200,270,"纠缠源",11,RED,"middle","h"))
    b.append(arrow(230,215,470,150,TEAL,2)); b.append(arrow(230,245,470,310,TEAL,2))
    b.append(rect(470,120,120,50,"none",TEAL,3)); b.append(T(530,152,"随机偏振片 A",10.5,TEAL,"middle"))
    b.append(rect(470,290,120,50,"none",TEAL,3)); b.append(T(530,322,"随机偏振片 B",10.5,TEAL,"middle"))
    b.append(box(70,390,920,100,["测量设置「临时随机」决定，两个粒子来不及互通消息。","结果仍突破经典上限——这是贝尔实验最干净的一版。"],accent=GOLD,tsize=12.5,bsize=11.5,align="start"))
    out("f1028_aspect",1060,500,b)

def f1029_nosignal():
    b=[title(70,52,"纠缠不能用来超光速传信",19),sub(70,74,"两边的结果各自都像抛硬币——只有事后对照，才看出相关。所以传不了消息。")]
    b.append(box(70,120,450,180,["A 这边看到","一串随机的 + − + −","看不出任何规律","——没法编码成消息"],accent=RED,tsize=12.5,bsize=11,align="start"))
    b.append(box(550,120,440,180,["B 那边看到","也是一串随机的 + − − +","单独看也是随机","——同样传不了信"],accent=TEAL,tsize=12.5,bsize=11,align="start"))
    b.append(box(70,340,920,120,["只有把两份记录放到一起比，才发现它们严格相关。","比记录得靠普通通信——受光速限制。","所以「鬼魅作用」不违反相对论：相关性超距，信号不超距。"],accent=GOLD,tsize=12.5,bsize=11,align="start"))
    out("f1029_nosignal",1060,470,b)

# ---------------- 七 你手机里的量子力学 ----------------
def f1010_qubit():
    b=[title(70,52,"一个开关，一个叠加",19),sub(70,74,"经典位只能是 0 或 1；量子位可以是两者的叠加——但读出时只给一个答案。")]
    b.append(box(70,120,450,180,["经典位","开关：断 / 通","要么是 0，要么是 1","一排位 = 一个确定的数"],accent=RED,tsize=12.5,bsize=11,align="start"))
    b.append(box(550,120,440,180,["量子位","态：a|0⟩ + b|1⟩","读出时按 |a|²、|b|² 概率","n 个位能同时表示 2ⁿ 种态"],accent=TEAL,tsize=12.5,bsize=11,align="start"))
    b.append(box(70,340,920,120,["别吹过头：叠加不是「同时算完 2ⁿ 个答案」。","要设计巧妙的算法，让错误答案互相抵消、正确答案留下——只有少数问题有这种算法。"],accent=GOLD,tsize=12.5,bsize=11,align="start"))
    out("f1010_qubit",1060,470,b)

def f1011_chip():
    b=[title(70,52,"几十亿个开关",19),sub(70,74,"从真空管到 3 纳米：手机芯片里几十亿个晶体管，每个都靠量子力学才能工作。")]
    steps=[("真空管","1940s","一个房间一台机器",RED),("晶体管","1947","指甲盖大小",TEAL),
           ("集成电路","1959","几百个元件",GOLD),("现代芯片","今天","几十亿个开关",RED)]
    for i,(nm,yr,note,c) in enumerate(steps):
        x=70+i*250
        b.append(box(x,130,230,130,[nm+" · "+yr,note],accent=c,tsize=12.5,bsize=10.5,align="start"))
        if i<3: b.append(arrow(x+232,195,x+247,195,INK3,1.6))
    b.append(box(70,310,920,150,["这些开关能这么小，是因为电子「穿得过」某些很薄的势垒，也因为能带结构来自量子力学。",
                                   "没有量子力学，就没有手机、电脑、LED、激光——它早就在你口袋里了。"],accent=TEAL,tsize=12.5,bsize=11.5,align="start"))
    out("f1011_chip",1060,470,b)

def f1030_clock():
    b=[title(70,52,"最准的钟靠原子",19),sub(70,74,"原子钟用原子跃迁的固定频率计时——GPS 导航背后就是它。")]
    b.append(box(70,120,450,170,["原子跃迁","两个能级之间","跳一次的频率","极其稳定、不受环境影响"],accent=RED,tsize=12.5,bsize=11,align="start"))
    b.append(box(550,120,440,170,["拿它当摆","数跃迁次数 = 数秒","几千万年才差一秒","——目前最准的钟"],accent=TEAL,tsize=12.5,bsize=11,align="start"))
    b.append(box(70,330,920,120,["叠加态还被用来做更准的原子钟和干涉仪。","量子力学不只是「奇怪」，它是当代测量技术的地基。"],accent=GOLD,tsize=12.5,bsize=11.5,align="start"))
    out("f1030_clock",1060,470,b)

def f1031_qkd():
    b=[title(70,52,"量子密钥",19),sub(70,74,"窃听会扰动量子态，留下痕迹——这是量子通信的本事。")]
    b.append(arrow(120,230,360,230,TEAL,2.6)); b.append(T(150,210,"发一串偏振光子",11.5,TEAL,"start"))
    b.append(arrow(400,230,620,230,RED,2.6)); b.append(T(430,210,"有人偷看？",11.5,RED,"start"))
    b.append(arrow(660,230,900,230,TEAL,2.6)); b.append(T(700,210,"收到密钥",11.5,TEAL,"start"))
    b.append(dot(510,230,14,RED))
    b.append(box(70,320,920,140,["原理：测量会改变被测的态。","有人中途偷看，接收端的错误率就会升高——双方一比对，发现异常就丢掉这把钥匙。",
                                   "潘建伟团队用「墨子号」卫星把纠缠分发到上千公里。"],accent=GOLD,tsize=12.5,bsize=11.5,align="start"))
    out("f1031_qkd",1060,470,b)

# ---------------- 八 还没接上的那一截 ----------------
def f1032_gravity():
    b=[title(70,52,"两个理论都想要它",19),sub(70,74,"黑洞表面这样的地方，量子力学和广义相对论都说话，却对不上。")]
    b.append(box(70,120,450,180,["量子力学","管得很小、很快","概率、一份一份","——擅长微观"],accent=TEAL,tsize=12.5,bsize=11,align="start"))
    b.append(box(550,120,440,180,["广义相对论","管得很重、很大","时空弯曲、决定论","——擅长引力"],accent=RED,tsize=12.5,bsize=11,align="start"))
    b.append(ellipse(530,370,110,34,"none",GOLD,2.4))
    b.append(T(530,415,"黑洞表面 / 宇宙大爆炸：两边都想要，还没接上",12,INK2,"middle"))
    out("f1032_gravity",1060,450,b)

def f1033_misuse():
    b=[title(70,52,"「量子」两个字被用坏了",19),sub(70,74,"量子养生、量子波动速读——把「量子」当形容词，就是拿术语当招牌。")]
    b.append(box(70,120,450,180,["正经的量子","有可测的效应","有能核对的数","能用实验判对错"],accent=TEAL,tsize=12.5,bsize=11,align="start"))
    b.append(box(550,120,440,180,["滥用版量子","说不出测了什么","给不出数","——只是个好听的前缀"],accent=RED,tsize=12.5,bsize=11,align="start"))
    b.append(T(70,350,"一个实用的辨别法：让他给出「测到了什么数、误差多少」。给不出，就不是物理。",12.5,INK2,"start"))
    b.append(T(70,384,"这本书的每一反直觉都配了数或器件——那正是防忽悠的办法。",12.5,INK2,"start"))
    out("f1033_misuse",1060,430,b)

# ---------------- 尾 / 附 ----------------
def f1034_timeline():
    b=[title(70,52,"一百年的一条线",19),sub(70,74,"从一炉烧红的铁，到一台量子计算机——「奇怪」是怎么变成「有用」的。")]
    nodes=[(1900,"普朗克切能量",RED),(1905,"光电效应",TEAL),(1911,"发现原子核",GOLD),
           (1927,"电子衍射 + 不确定性",RED),(1935,"那只猫",TEAL),(1964,"贝尔不等式",GOLD),
           (1982,"阿斯佩实验",RED),(1997,"量子传态",TEAL),(2017,"墨子号卫星",GOLD)]
    axis(80,220,1000,stroke=INK2)
    for i,(yr,nm,c) in enumerate(nodes):
        x=95+i*105
        b.append(dot(x,220,5,c)); b.append(T(x,192,str(yr),9.5,INK3,"middle"))
        b.append(T(x,252,nm[:6],9,c,"middle"))
    b.append(box(70,320,920,150,["一条贯穿的线：","先是实验对不上 → 再逼出「一份一份」 → 接着发现概率是根本 →",
                                   "最后把「奇怪」做成器件：闪存、激光、原子钟、量子通信。","先让它有用，再让它奇怪——这是这本书讲量子的顺序。"],accent=TEAL,tsize=12.5,bsize=11.5,align="start"))
    out("f1034_timeline",1060,480,b)

def f1035_reading():
    b=[title(70,52,"读完以后读什么",19),sub(70,74,"八本延伸读物：两本随手翻，几本要动笔，最后两本讲「怎么用」。")]
    books=[("《上帝掷骰子吗》","曹天元","故事最好读"),("《量子物理史话》","","挑着读"),
           ("《费曼物理学讲义》第三卷","费曼","讲量子最会"),("《量子力学概论》","格里菲斯","正式教材"),
           ("《量子计算与量子信息》","","要动笔"),("《物理学中的数学方法》","","补数学"),
           ("《新量子世界》","","概念清"),("《量子传》","","人物与现场")]
    for i,(nm,au,note) in enumerate(books):
        x=70+(i%2)*500; y=112+(i//2)*84
        b.append(box(x,y,470,72,[nm+((" · "+au) if au else ""),note],accent=[RED,TEAL,GOLD][i%3],tsize=12.5,bsize=11,align="start"))
    out("f1035_reading",1060,480,b)

def f1036_reality():
    b=[title(70,52,"算得对，够不够",19),sub(70,74,"量子力学不告诉你「世界本来是什么」；它保证算出来的数对得上测量。")]
    b.append(box(70,120,450,180,["它保证的","每次测量的概率","和实验统计对得上","——精确到许多位小数"],accent=TEAL,tsize=12.5,bsize=11,align="start"))
    b.append(box(550,120,440,180,["它不保证的","「不看时它到底是什么」","一个统一的直观图像","——诠释仍在争"],accent=RED,tsize=12.5,bsize=11,align="start"))
    b.append(box(70,340,920,120,["有人觉得这不够，有人觉得这正是成熟理论的样子的。","物理的承诺一直很克制：把能核对的数算对，并说清算不出的地方在哪。"],accent=GOLD,tsize=12.5,bsize=11.5,align="start"))
    out("f1036_reality",1060,470,b)

ALL=[f1001_blackbody,f1012_uvcat,f1013_planckcut,f1014_hconst,f1015_steps,
     f1003_photoelectric,f1016_photonenergy,f1017_compton,f1018_intensity,f1002_doubleslit,
     f1004_davisson,f1019_debroglie,f1020_edoubleslit,
     f1005_uncertainty,f1021_photonhit,f1022_notmeasure,
     f1006_cat,f1023_superpose,f1024_whichway,f1025_interpret,
     f1007_tunnel,f1026_sun,f1027_flash,
     f1008_entangle,f1009_bell,f1028_aspect,f1029_nosignal,
     f1010_qubit,f1011_chip,f1030_clock,f1031_qkd,
     f1032_gravity,f1033_misuse,
     f1034_timeline,f1035_reading,f1036_reality]

if __name__ == "__main__":
    print("物理卷下：%d 张" % len(ALL))
    for f in ALL: f()
