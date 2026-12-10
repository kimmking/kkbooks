# -*- coding: utf-8 -*-
"""figs_chem2.py — 化学卷下《铁锈是从哪儿长出来的？》全部插图（f1201—f1236）"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import svgkit as _sk
from svgkit import (svg, T, line, arrow, curve, box, chip, dot, title, sub, wrap,
                    axis, axisv, grid, bracket, badge)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "chem2-kids", "assets")
os.makedirs(A, exist_ok=True)

PAPER = "#f3f0e7"
INK = "#1b1a17"; INK2 = "#463f38"; INK3 = "#8a8273"
RED = "#4b3a63"; TEAL = "#2f6357"; GOLD = "#a8781f"
LINE = "#d6d0bd"; CARD = "#fbf9f2"; SOFT = "#e9e3d2"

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


# ---------------- 序 ----------------
def f1201_rust():
    b=[title(70,52,"铁锈比铁重",19),sub(70,74,"全书地图：铁 + 氧 + 水 → 铁锈，多出来的重量来自空气里的氧。")]
    b.append(rect(120,160,180,120,"#c9c2b4",INK2,4)); b.append(T(210,226,"铁钉（新）",13,INK2,"middle","h"))
    b.append(T(210,140,"100 克",14,RED,"middle","h"))
    b.append(arrow(320,220,430,220,GOLD,2.8))
    b.append(T(375,200,"+ 氧 + 水",12,GOLD,"middle"))
    b.append(rect(460,160,200,120,"#b58a6a",INK2,4)); b.append(T(560,226,"铁锈",13,INK2,"middle","h"))
    b.append(T(560,140,"比 100 克重",14,RED,"middle","h"))
    b.append(box(70,330,920,130,["「烂掉了」反而变重——因为氧加进来了。",
                                   "化学反应不是「弄脏」，是把东西变成别的东西，质量一分不少。",
                                   "这一册讲：东西会变成什么。"],accent=RED,tsize=12.5,bsize=11.5,align="start"))
    out("f1201_rust",1060,480,b)

# ---------------- 一 反应与质量 ----------------
def f1202_lavoisier():
    b=[title(70,52,"密封瓶里的锡",19),sub(70,74,"1774 年：在密封瓶里烧锡，总质量一点没变——燃素说倒下的那一刻。")]
    b.append(rect(360,130,340,200,CARD,INK2,8,2.4))
    b.append(T(530,160,"密封的瓶子",13,INK2,"middle","h"))
    b.append(ellipse(530,250,70,40,"none",RED,2.4)); b.append(T(530,256,"锡 + 空气",12,RED,"middle","h"))
    b.append(T(210,300,"烧之前：总重 ✓",12,TEAL,"middle"))
    b.append(T(850,300,"烧之后：总重 ✓",12,TEAL,"middle"))
    b.append(box(70,370,920,110,["如果「燃素」跑掉了，瓶子应该变轻。可总重不变——说明没有东西跑出去。",
                                   "火不是什么神秘的东西溜走，是物质重新组合。质量守恒站住了。"],accent=RED,tsize=12.5,bsize=11.5,align="start"))
    out("f1202_lavoisier",1060,490,b)

def f1212_phlogiston():
    b=[title(70,52,"燃素说错在哪",19),sub(70,74,"旧说法：燃烧是「燃素」跑掉。可金属烧完反而变重——跑掉了怎么变重？")]
    b.append(box(70,120,450,180,["燃素说","燃烧 = 放出燃素","东西该变轻","——可金属烧完变重"],accent=RED,tsize=12.5,bsize=11,align="start"))
    b.append(box(550,120,440,180,["拉瓦锡说","燃烧 = 和氧结合","氧加进来 → 变重","——质量还守恒"],accent=TEAL,tsize=12.5,bsize=11,align="start"))
    b.append(T(70,350,"一个理论解释不了「变重」这么直白的事实，就该换了。",12.5,INK2,"start"))
    b.append(T(70,384,"舍勒、普里斯特利都制出了氧气，却抱着旧说不放；拉瓦锡换了解释。",12.5,INK2,"start"))
    out("f1212_phlogiston",1060,430,b)

def f1213_mass():
    b=[title(70,52,"质量一分不少",19),sub(70,74,"反应前各物质质量之和 = 反应后各物质质量之和——原子只是重新排队。")]
    b.append(box(70,120,920,90,["反应前总质量  =  反应后总质量"],accent=RED,tsize=17,bsize=13))
    b.append(box(70,240,450,170,["为什么会守恒","原子既没消失","也没凭空出现","只是重新连线"],accent=TEAL,tsize=12.5,bsize=11,align="start"))
    b.append(box(550,240,440,170,["看起来不守恒？","通常是漏算了气体","或没在密封体系里称","——称全了就平"],accent=GOLD,tsize=12.5,bsize=11,align="start"))
    out("f1213_mass",1060,430,b)

def f1214_water():
    b=[title(70,52,"水不是元素",19),sub(70,74,"卡文迪什把「可燃空气」烧掉，只得到水——水原来是氢和氧的化合物。")]
    b.append(box(70,120,450,180,["氢（可燃空气）","一种气体","烧起来生成水"],accent=RED,tsize=13,bsize=11.5,align="start"))
    b.append(box(550,120,440,180,["氧（助燃空气）","另一种气体","和氢结合"],accent=TEAL,tsize=13,bsize=11.5,align="start"))
    b.append(T(530,340,"两种气体 → 水（H₂O）",15,INK,"middle","h"))
    b.append(box(70,390,920,80,["从古希腊到十八世纪，水一直被当作「元素」——拆开它，是化学的一大步。"],accent=GOLD,tsize=12.5,bsize=11.5,align="start"))
    out("f1214_water",1060,480,b)

# ---------------- 二 能量与活化能 ----------------
def f1203_match():
    b=[title(70,52,"火柴和一封信",19),sub(70,74,"火柴一划就着，信放十年也不烂——差别在「起步的那道坎」。")]
    b.append(axis(120,360,940,stroke=INK2))
    b.append(axisv(120,360,120,stroke=INK2))
    # 低坎（火柴）
    b.append(polyline([(160,340),(240,300),(300,200),(420,180),(560,170)],TEAL,2.8))
    b.append(T(300,150,"火柴：坎低，一划就过",12,TEAL,"start"))
    # 高坎（信）
    b.append(polyline([(160,340),(260,250),(360,130),(520,120),(700,115)],RED,2.8))
    b.append(T(430,165,"信：坎高，常温过不去",12,RED,"start"))
    b.append(T(540,390,"反应进程 →",12,INK3,"middle"))
    b.append(box(70,420,920,70,["活化能 = 起步要跨的坎。坎低的反应容易发生，坎高的要加热、加压才走得动。"],accent=GOLD,tsize=12,bsize=11,align="start"))
    out("f1203_match",1060,500,b)

def f1215_energy():
    b=[title(70,52,"往低处走",19),sub(70,74,"很多反应会自发地往「能量更低」的方向走——像水往低处流。")]
    b.append(axis(120,360,940,stroke=INK2))
    b.append(axisv(120,360,120,stroke=INK2))
    b.append(polyline([(180,150),(320,210),(500,280),(700,310),(880,320)],RED,3))
    b.append(T(250,130,"高处：能量高，不稳",12,RED,"start"))
    b.append(T(700,290,"低处：能量低，更稳",12,TEAL,"start"))
    b.append(box(70,410,920,80,["注意：这里只用「往低处走」一个比方，不展开热力学第二定律——那件事在物理中有完整的一章。"],accent=GOLD,tsize=12,bsize=11,align="start"))
    out("f1215_energy",1060,500,b)

def f1216_collision():
    b=[title(70,52,"撞对了才反应",19),sub(70,74,"反应要发生，分子得撞上、方向对、能量够——三个条件缺一不可。")]
    b.append(box(70,120,300,180,["① 撞上","分子要碰到一起","——浓度高碰得多"],accent=RED,tsize=12.5,bsize=11,align="start"))
    b.append(box(385,120,290,180,["② 方向对","撞的角度要对","——不是随便碰"],accent=TEAL,tsize=12.5,bsize=11,align="start"))
    b.append(box(700,120,290,180,["③ 能量够","要跨过活化能","——加热有用"],accent=GOLD,tsize=12.5,bsize=11,align="start"))
    b.append(T(70,350,"三条一起决定反应有多快——这就是「速率」这件事的分子图景。",12.5,INK2,"start"))
    b.append(T(70,384,"升温为什么快？因为够能量的分子变多了，撞得也更猛。",12.5,INK2,"start"))
    out("f1216_collision",1060,430,b)

def f1217_profile():
    b=[title(70,52,"能量账怎么走",19),sub(70,74,"一条反应的能量曲线：先爬坡（活化能），再落到一个新高度。")]
    b.append(axis(120,370,940,stroke=INK2))
    b.append(axisv(120,370,120,stroke=INK2))
    b.append(polyline([(160,300),(300,150),(460,130),(620,240),(800,230)],RED,3))
    b.append(line(160,300,800,300,INK3,1.4,dash="5 5"))
    b.append(T(300,115,"峰值 = 活化能",11.5,RED,"start"))
    b.append(T(640,265,"落点比起点低 → 放热",11.5,TEAL,"start"))
    b.append(T(700,400,"反应进程 →",12,INK3,"middle"))
    out("f1217_profile",1060,440,b)

def f1218_temp():
    b=[title(70,52,"温度一升，快多少",19),sub(70,74,"温度升高，够格的分子比例大幅上升——反应速率跟着涨。")]
    b.append(axis(140,350,900,ticks=[200,340,480,620,760],labels=["低","","","","高"]))
    b.append(axisv(140,350,120,ticks=[150,220,290,350],labels=["多","","少","0"]))
    pts=[(200,300),(340,275),(480,230),(620,175),(760,130)]
    b.append(polyline(pts,RED,3))
    b.append(T(520,380,"温度 →",12,INK3,"middle"))
    b.append(box(70,410,920,80,["阿伦尼乌斯给出了这层关系的式子；这本书只要记住结论：升温通常让反应变快。"],accent=GOLD,tsize=12,bsize=11,align="start"))
    out("f1218_temp",1060,500,b)

# ---------------- 三 速率与催化 ----------------
def f1204_catalyst():
    b=[title(70,52,"降低的坡",19),sub(70,74,"催化剂把能垒压低，让更多分子过得去——而它自己不被消耗。")]
    b.append(axis(120,370,940,stroke=INK2))
    b.append(axisv(120,370,120,stroke=INK2))
    b.append(polyline([(160,320),(320,130),(520,120),(760,120)],RED,2.8))
    b.append(polyline([(160,320),(300,240),(500,235),(760,235)],TEAL,2.8))
    b.append(T(340,110,"没催化剂：坡高",11.5,RED,"start"))
    b.append(T(340,222,"有催化剂：坡低",11.5,TEAL,"start"))
    b.append(box(70,410,920,80,["催化剂只改路、不改终点：反应前后它的量没变，能跨过去的分子却多了。"],accent=GOLD,tsize=12,bsize=11,align="start"))
    out("f1204_catalyst",1060,500,b)

def f1219_cycle():
    b=[title(70,52,"催化剂为什么自己不消耗",19),sub(70,74,"它参与反应、又再生出来——转了一圈，回到原样。")]
    steps=[("① 接住反应物","催化剂和分子结合",RED),("② 帮它变身","在催化剂表面重排",TEAL),("③ 放开产物","催化剂恢复原样",GOLD)]
    for i,(nm,note,c) in enumerate(steps):
        x=70+i*330
        b.append(box(x,130,310,150,[nm,note],accent=c,tsize=13,bsize=11,align="start"))
        if i<2: b.append(arrow(x+312,205,x+327,205,INK3,1.8))
    b.append(arrow(880,300,180,300,INK3,1.8,dash="5 5"))
    b.append(T(530,330,"转完一圈，催化剂还是它自己 →",12,INK2,"middle"))
    b.append(box(70,380,920,90,["铂网能把氨变成一氧化氮，自己不消耗——它是化肥工业里最贵也最不可或缺的一环。"],accent=RED,tsize=12.5,bsize=11.5,align="start"))
    out("f1219_cycle",1060,480,b)

def f1220_surface():
    b=[title(70,52,"表面上的功夫",19),sub(70,74,"很多催化剂靠「表面」工作：反应物贴上去、键被拉松、更容易重排。")]
    b.append(rect(120,320,820,40,"#c9c2b4",INK2,3))
    b.append(T(530,385,"催化剂表面",11.5,INK3,"middle","h"))
    for i in range(4):
        x=220+i*180
        b.append(dot(x,300,10,RED)); b.append(T(x,270,"反应物",10,RED,"middle"))
        b.append(line(x,310,x,320,GOLD,1.8))
    b.append(box(70,420,920,70,["表面把分子「摆好姿势」，省了它们乱撞找方向的功夫——所以催化这么管用。"],accent=TEAL,tsize=12,bsize=11,align="start"))
    out("f1220_surface",1060,500,b)

# ---------------- 四 平衡 ----------------
def f1205_balance():
    b=[title(70,52,"不是停住",19),sub(70,74,"平衡时正逆两个方向都还在跑，只是速度一样——「停」的是净变化。")]
    b.append(axis(120,360,940,stroke=INK2))
    b.append(axisv(120,360,120,stroke=INK2))
    # 正反应下降，逆反应上升，交叉
    b.append(polyline([(160,140),(300,190),(500,250),(700,280),(880,290)],RED,2.8))
    b.append(polyline([(160,330),(300,300),(500,250),(700,220),(880,215)],TEAL,2.8))
    b.append(dot(500,250,8,GOLD))
    b.append(T(500,225,"交叉点：两边一样快",11.5,GOLD,"middle"))
    b.append(T(200,160,"正反应速率",11,RED,"start"))
    b.append(T(720,215,"逆反应速率",11,TEAL,"start"))
    b.append(box(70,410,920,80,["交叉之后，两个方向的反应都没停——只是互相抵消，宏观上看起来「不动了」。"],accent=GOLD,tsize=12,bsize=11,align="start"))
    out("f1205_balance",1060,500,b)

def f1221_sugar():
    b=[title(70,52,"那瓶糖水",19),sub(70,74,"底下沉着糖、上面还在溶——小时候埋的伏笔，到这一章揭晓。")]
    b.append(rect(400,130,260,220,CARD,INK2,6,2))
    b.append(rect(405,290,250,55,"#e0d4b4",GOLD,2))
    b.append(T(530,320,"没溶的糖",12,GOLD,"middle","h"))
    b.append(T(530,180,"糖水",14,TEAL,"middle","h"))
    b.append(arrow(470,255,470,205,TEAL,2.2))
    b.append(arrow(590,205,590,255,TEAL,2.2))
    b.append(T(530,245,"溶 ↔ 析，都在跑",11,INK2,"middle"))
    b.append(box(70,390,920,90,["看起来「糖不再溶了」，其实是溶解和析出速度一样——这就是动态平衡。"],accent=RED,tsize=12.5,bsize=11.5,align="start"))
    out("f1221_sugar",1060,490,b)

def f1206_lerate():
    b=[title(70,52,"往哪边挪",19),sub(70,74,"扰动平衡，它就往抵消扰动的方向挪——勒夏特列原理。")]
    items=[("加浓度","往消耗它的方向挪",RED),("改温度","往吸热/放热的方向挪",TEAL),("改压强","往气体分子数少的一边挪",GOLD)]
    for i,(nm,note,c) in enumerate(items):
        y=120+i*90
        b.append(box(70,y,240,72,[nm],accent=c,tsize=13,bsize=11))
        b.append(arrow(320,y+36,430,y+36,INK3,2))
        b.append(T(450,y+42,note,12.5,c,"start"))
    b.append(box(70,410,920,80,["一句话：你推它一下，它往「抵消你这一推」的方向挪——不是反抗，是重新找平衡。"],accent=RED,tsize=12,bsize=11,align="start"))
    out("f1206_lerate",1060,500,b)

def f1222_reversible():
    b=[title(70,52,"可逆与不完全",19),sub(70,74,"很多反应不会「走到底」——正逆同时跑，最后停在一个比例上。")]
    b.append(box(70,120,450,180,["不可逆（近似）","产物跑掉/沉淀","逆反应难发生","——看起来走到底"],accent=RED,tsize=12.5,bsize=11,align="start"))
    b.append(box(550,120,440,180,["可逆","正逆同时跑","最后比例稳定","——平衡状态"],accent=TEAL,tsize=12.5,bsize=11,align="start"))
    b.append(T(70,350,"「平衡」不等于「各一半」——停在哪个比例，由条件决定。",12.5,INK2,"start"))
    b.append(T(70,384,"这本书不算平衡常数，只用「两边一样快」这一句话讲清它。",12.5,INK2,"start"))
    out("f1222_reversible",1060,430,b)

def f1223_haberbal():
    b=[title(70,52,"高压为什么有用",19),sub(70,74,"合成氨：氮气 + 氢气 → 氨，气体分子数变少——加压把它往产物这边推。")]
    b.append(box(70,120,920,100,["N₂ + 3H₂  →  2NH₃　（4 份气体变 2 份）"],accent=RED,tsize=16,bsize=13))
    b.append(box(70,250,450,170,["加压","往分子数少的一边挪","——也就是往氨这边","所以工业上用高压"],accent=TEAL,tsize=12.5,bsize=11,align="start"))
    b.append(box(550,250,440,170,["降温度？","放热方向有利","但太慢——要催化剂帮忙","于是高压 + 中温 + 催化剂"],accent=GOLD,tsize=12.5,bsize=11,align="start"))
    out("f1223_haberbal",1060,440,b)

# ---------------- 五 酸碱 ----------------
def f1207_cabbage():
    b=[title(70,52,"紫甘蓝的颜色带",19),sub(70,74,"紫甘蓝煮出的水遇酸遇碱变不同颜色——pH 从 1 到 14 的一条颜色带。")]
    cols=["#a03a5b","#c25a6a","#d98b8b","#e0b0a0","#e8d4a8","#d8d98f","#a8c98a","#7fb890"]
    labels=["1","2","3","4","5","6","7","8"]
    for i in range(8):
        x=90+i*115
        b.append(rect(x,150,110,70,cols[i],LINE,2))
        b.append(T(x+55,245,labels[i],11,INK2,"middle"))
    b.append(T(90,120,"酸性 ←",12,RED,"start")); b.append(T(900,120,"→ 碱性",12,TEAL,"end"))
    b.append(box(70,290,920,130,["pH 量的是溶液里氢离子的多少——数字越小越酸，越大越碱，7 附近中性。",
                                   "只讲现象与判据，不给配方、不给用量。"],accent=GOLD,tsize=12.5,bsize=11.5,align="start"))
    out("f1207_cabbage",1060,430,b)

def f1224_proton():
    b=[title(70,52,"抢质子的比赛",19),sub(70,74,"酸碱只用一个模型：酸给出质子（H⁺），碱抢走质子——一场抢来抢去。")]
    b.append(box(70,120,450,180,["酸","质子给得出去","——它是「给」的一方"],accent=RED,tsize=13,bsize=12,align="start"))
    b.append(box(550,120,440,180,["碱","质子抢得过来","——它是「收」的一方"],accent=TEAL,tsize=13,bsize=12,align="start"))
    b.append(T(530,350,"酸 + 碱 → 把质子交出去、接过来",14,INK,"middle","h"))
    b.append(box(70,400,920,80,["这一册只用这一个模型讲酸碱——更细的「共轭酸碱对」放到深水区，正文不展开。"],accent=GOLD,tsize=12,bsize=11,align="start"))
    out("f1224_proton",1060,490,b)

def f1225_neutral():
    b=[title(70,52,"中和：质子换了个主人",19),sub(70,74,"酸和碱碰到一起，质子从酸手里转到碱手里——两边都变得温和了。")]
    b.append(box(70,120,300,170,["酸","拿着 H⁺"],accent=RED,tsize=13,bsize=12,align="start"))
    b.append(arrow(380,205,660,205,GOLD,2.8))
    b.append(T(520,185,"H⁺ 转移",11.5,GOLD,"middle"))
    b.append(box(680,120,300,170,["碱","接走 H⁺"],accent=TEAL,tsize=13,bsize=12,align="start"))
    b.append(box(70,330,920,100,["中和的产物常常是盐和水。厨房里的小苏打、胃里的酸碱，都是这套「抢质子」的账。"],accent=RED,tsize=12.5,bsize=11.5,align="start"))
    out("f1225_neutral",1060,450,b)

def f1226_phscale():
    b=[title(70,52,"pH 的刻度",19),sub(70,74,"pH 每差 1，氢离子浓度差 10 倍——这是个「10 倍一跳」的尺子。")]
    b.append(axis(140,340,940,ticks=[200,340,480,620,760,900],labels=["1","3","5","7","9","11"]))
    b.append(T(540,390,"pH →（每格 10 倍）",12,INK3,"middle"))
    b.append(box(70,420,920,70,["所以 pH 3 比 pH 5 酸 100 倍——不是「多一点」，是两个 10 倍。"],accent=RED,tsize=12,bsize=11,align="start"))
    out("f1226_phscale",1060,500,b)

# ---------------- 六 氧化还原 / 电池 ----------------
def f1208_lemon():
    b=[title(70,52,"一个柠檬电池",19),sub(70,74,"锌和铜插进柠檬，电子从锌流向铜——小灯泡亮了。")]
    b.append(ellipse(530,250,150,90,"#e0d98a",INK2,2))
    b.append(T(530,250,"柠檬（电解质）",12,INK2,"middle","h"))
    b.append(rect(470,150,26,110,"#b9bcc4",INK2,2)); b.append(T(483,140,"锌",12,RED,"middle","h"))
    b.append(rect(590,150,26,110,"#c98f5a",INK2,2)); b.append(T(603,140,"铜",12,TEAL,"middle","h"))
    b.append(line(483,150,300,110,INK2,2)); b.append(line(603,150,780,110,INK2,2))
    b.append(ellipse(540,100,40,30,"none",GOLD,2)); b.append(T(540,106,"灯泡",11,GOLD,"middle","h"))
    b.append(box(70,390,920,90,["锌更想丢电子，铜更想收——电子从锌经导线跑到铜，这股流动就是电。"],accent=RED,tsize=12.5,bsize=11.5,align="start"))
    out("f1208_lemon",1060,490,b)

def f1227_electrons():
    b=[title(70,52,"电子搬家",19),sub(70,74,"氧化 = 丢电子，还原 = 收电子——两个过程总是成对发生。")]
    b.append(box(70,120,450,180,["氧化","丢掉电子","——锌：Zn → Zn²⁺"],accent=RED,tsize=13,bsize=11.5,align="start"))
    b.append(box(550,120,440,180,["还原","收下电子","——铜离子变铜"],accent=TEAL,tsize=13,bsize=11.5,align="start"))
    b.append(T(530,350,"有丢就有收，电子不会凭空消失",14,INK,"middle","h"))
    b.append(box(70,400,920,80,["「氧化还原」这个名字，说的就是电子从一方搬到另一方。"],accent=GOLD,tsize=12.5,bsize=11.5,align="start"))
    out("f1227_electrons",1060,490,b)

def f1228_rust():
    b=[title(70,52,"铁锈到底怎么长",19),sub(70,74,"铁丢电子、氧收电子——生锈是一场缓慢的电化学。")]
    b.append(ellipse(260,220,70,60,"#c9c2b4",INK2,2)); b.append(T(260,226,"铁",14,RED,"middle","h"))
    b.append(arrow(340,220,520,220,GOLD,2.6)); b.append(T(430,200,"电子",11.5,GOLD,"middle"))
    b.append(ellipse(620,220,70,60,"#d8e0e4",INK2,2)); b.append(T(620,226,"氧 + 水",13,TEAL,"middle","h"))
    b.append(arrow(700,250,820,300,RED,2.4))
    b.append(ellipse(880,320,60,45,"#b58a6a",INK2,2)); b.append(T(880,326,"铁锈",12,RED,"middle","h"))
    b.append(box(70,400,920,90,["铁变成铁离子，和氧、水结合成锈——氧加进来，所以锈比原来的铁重。"],accent=RED,tsize=12.5,bsize=11.5,align="start"))
    out("f1228_rust",1060,500,b)

def f1229_battery():
    b=[title(70,52,"让电子排队走",19),sub(70,74,"电池把氧化和还原分开在两头，逼电子走一条外面能用的路。")]
    b.append(box(70,120,450,180,["一头：氧化","金属丢电子","电子从这里出发"],accent=RED,tsize=12.5,bsize=11,align="start"))
    b.append(box(550,120,440,180,["另一头：还原","另一物质收电子","电子到这里结束"],accent=TEAL,tsize=12.5,bsize=11,align="start"))
    b.append(arrow(520,340,540,340,INK2,2))
    b.append(T(530,375,"中间接上负载，电子的路就能做功",12,INK2,"middle"))
    out("f1229_battery",1060,420,b)

# ---------------- 七 有机 ----------------
def f1209_candle():
    b=[title(70,52,"烧完剩下什么",19),sub(70,74,"一支蜡烛烧完，只剩一点灰和看不见的气——质量去哪了？")]
    b.append(box(70,120,300,160,["蜡烛（石蜡）","碳 + 氢的化合物"],accent=RED,tsize=13,bsize=11.5,align="start"))
    b.append(arrow(390,200,500,200,GOLD,2.6))
    b.append(box(520,110,240,90,["碳 → 二氧化碳"],accent=TEAL,tsize=12,bsize=11,align="start"))
    b.append(box(520,230,240,90,["氢 → 水"],accent=TEAL,tsize=12,bsize=11,align="start"))
    b.append(box(70,330,920,110,["看不见的气不是「没了」，是变成了 CO₂ 和水蒸气飞走了。",
                                   "把生成的气体也算上，质量还是守恒的。蜡烛的灰只是没烧尽的部分。"],accent=GOLD,tsize=12.5,bsize=11.5,align="start"))
    out("f1209_candle",1060,450,b)

def f1210_carbon():
    b=[title(70,52,"碳的骨架",19),sub(70,74,"碳能连成长链、支链、环——几千万种有机物的起点。")]
    def chain(x,y,n,col):
        o=[]
        for i in range(n):
            o.append(dot(x+i*55,y,10,col))
            if i<n-1: o.append(line(x+i*55,y,x+(i+1)*55,y,col,2))
        return "\n".join(o)
    b.append(T(90,140,"直链",11.5,RED,"start"))
    b.append(chain(160,160,7,RED))
    b.append(T(90,240,"支链",11.5,TEAL,"start"))
    b.append(chain(160,260,7,TEAL))
    b.append(line(380,260,380,215,TEAL,2)); b.append(dot(380,210,8,TEAL))
    b.append(T(90,340,"环",11.5,GOLD,"start"))
    pts=[(200+55*math.cos(i*math.pi/3),380+40*math.sin(i*math.pi/3)) for i in range(6)]
    for i in range(6): b.append(dot(pts[i][0],pts[i][1],9,GOLD))
    for i in range(6):
        j=(i+1)%6; b.append(line(pts[i][0],pts[i][1],pts[j][0],pts[j][1],GOLD,2))
    b.append(box(70,440,920,60,["碳能连四个、还能自己连自己——这一个本事，撑起了整个有机化学。"],accent=RED,tsize=12,bsize=11,align="start"))
    out("f1210_carbon",1060,510,b)

def f1230_functional():
    b=[title(70,52,"基团决定脾气",19),sub(70,74,"同样的碳链，挂上不同的基团，性质就完全不同——有机化学靠基团分类。")]
    b.append(box(70,120,450,180,["羟基 —OH","挂在碳链上","让分子能溶于水","——醇类"],accent=TEAL,tsize=12.5,bsize=11,align="start"))
    b.append(box(550,120,440,180,["羧基 —COOH","另一种基团","让分子显酸性","——羧酸"],accent=RED,tsize=12.5,bsize=11,align="start"))
    b.append(T(70,350,"碳链是骨架，基团是性格——这把「骨架 + 基团」的思路，让几千万种有机物变得可整理。",12.5,INK2,"start"))
    out("f1230_functional",1060,400,b)

def f1231_urea():
    b=[title(70,52,"那道界线被凿了个洞",19),sub(70,74,"1828 年维勒用无机物合成尿素——「只有生命才能造有机物」的说法站不住了。")]
    b.append(box(70,120,450,180,["旧观念","有机物有「生命力」","只能来自生物","——无机物造不出"],accent=RED,tsize=12.5,bsize=11,align="start"))
    b.append(box(550,120,440,180,["维勒的做法","用无机物","在实验室合成尿素","——界线被凿开"],accent=TEAL,tsize=12.5,bsize=11,align="start"))
    b.append(box(70,340,920,110,["这是化学与生物卷的分界处：有机物能用化学解释和合成，但「活」不只是一堆分子——那是生物卷的事。"],accent=GOLD,tsize=12.5,bsize=11.5,align="start"))
    out("f1231_urea",1060,460,b)

def f1232_polymer():
    b=[title(70,52,"从小分子到长链",19),sub(70,74,"无数小分子连成长链——塑料、橡胶、纤维都是这样来的。")]
    for i in range(8):
        x=100+i*110
        b.append(ellipse(x,220,32,26,"none",RED,2))
        b.append(T(x,226,"单体",10,RED,"middle"))
        if i<7: b.append(arrow(x+40,220,x+70,220,TEAL,2))
    b.append(T(530,300,"许多单体 → 一条长链（聚合物）",13,INK,"middle","h"))
    b.append(box(70,350,920,100,["塑料、橡胶、纤维的差别，很程度上是链怎么连、怎么排——化学上卷第八章讲过软硬，这里接上了来路。"],accent=GOLD,tsize=12.5,bsize=11.5,align="start"))
    out("f1232_polymer",1060,460,b)

# ---------------- 八 规模 ----------------
def f1211_scale():
    b=[title(70,52,"烧杯与塔",19),sub(70,74,"同一个反应，在烧杯里能做出来，不等于在塔里做得起——规模是另一门学问。")]
    b.append(rect(160,180,140,180,"none",TEAL,4,2)); b.append(T(230,390,"烧杯：几克",12,TEAL,"middle","h"))
    b.append(rect(640,120,220,240,"#d8d2c4",INK2,3)); b.append(T(750,390,"反应塔：几十米高",12,RED,"middle","h"))
    b.append(arrow(320,280,620,280,GOLD,2.8))
    b.append(T(470,255,"放大 ≠ 按比例乘",12,GOLD,"middle"))
    b.append(box(70,430,920,70,["放大之后：散热、传质、搅拌、安全，全变成新问题——「做出来」和「做得起」是两件事。"],accent=RED,tsize=12,bsize=11,align="start"))
    out("f1211_scale",1060,510,b)

def f1233_haber():
    b=[title(70,52,"哈伯法：一个改变世界的反应",19),sub(70,74,"把氮气和氢气变成氨——产率从「几乎为零」提到能养活几十亿人。")]
    b.append(box(70,120,920,100,["N₂ + 3H₂  →  2NH₃　（1909 年，高压 + 催化剂）"],accent=RED,tsize=16,bsize=13))
    b.append(box(70,250,450,170,["收益","氨 → 氮肥 → 粮食","养活了几十亿人","——二十世纪最重要工业反应之一"],accent=TEAL,tsize=12,bsize=10.8,align="start"))
    b.append(box(550,250,440,170,["代价","高温高压、耗氢耗电","能耗占全球百分之几","——数字是量级，随年份变化"],accent=GOLD,tsize=12,bsize=10.8,align="start"))
    b.append(box(70,440,920,60,["给量级 + 年份，不给精确值——这是经济卷的规矩，工业这一章照它办。"],accent=RED,tsize=11.5,bsize=10.5,align="start"))
    out("f1233_haber",1060,510,b)

def f1234_cost():
    b=[title(70,52,"做得起吗",19),sub(70,74,"从烧杯到反应塔，要同时算三笔账：产率、能耗、安全。")]
    b.append(box(70,120,290,180,["产率","能变出多少产物","催化剂让路更短"],accent=RED,tsize=12.5,bsize=11,align="start"))
    b.append(box(385,120,290,180,["能耗","要烧多少能量","高温高压不便宜"],accent=TEAL,tsize=12.5,bsize=11,align="start"))
    b.append(box(700,120,290,180,["安全","会不会失控","放热量怎么带走"],accent=GOLD,tsize=12.5,bsize=11,align="start"))
    b.append(T(70,350,"三笔账一起算，才叫「做得起」——化学的最后一课，是谦虚。",12.5,INK2,"start"))
    out("f1234_cost",1060,400,b)

# ---------------- 尾 / 附 ----------------
def f1235_timeline():
    b=[title(70,52,"两百五十年的一条线",19),sub(70,74,"从密封瓶烧锡，到合成氨养活几十亿人——「东西会变成什么」是怎么被算清的。")]
    nodes=[(1774,"拉瓦锡烧锡",RED),(1808,"道尔顿原子论",TEAL),(1828,"维勒合成尿素",GOLD),
           (1869,"周期律",RED),(1884,"勒夏特列平衡",TEAL),(1909,"哈伯合成氨",GOLD),
           (1972,"多相催化",RED)]
    axis(80,220,1000,stroke=INK2)
    for i,(yr,nm,c) in enumerate(nodes):
        x=100+i*145
        b.append(dot(x,220,5,c)); b.append(T(x,192,str(yr),10,INK3,"middle")); b.append(T(x,252,nm,9.5,c,"middle"))
    b.append(box(70,320,920,150,["一条贯穿的线：","先搞清「反应前后质量怎么算」→ 再问「为什么有的快有的慢」→",
                                   "然后懂「走到哪儿停」→ 最后面对「做出来和做得起的差距」。","这一册回答的始终是：东西会变成什么，以及我们能不能负担它。"],accent=TEAL,tsize=12.5,bsize=11.5,align="start"))
    out("f1235_timeline",1060,480,b)

def f1236_reading():
    b=[title(70,52,"读完以后读什么",19),sub(70,74,"八本延伸读物：两本随手翻，几本要动笔，最后两本讲工业。")]
    books=[("《元素的故事》","","故事最好读"),("《化学的秘密》","","挑着读"),
           ("《普通化学原理》","华彤文","正式教材"),("《物理化学》","","速率与平衡"),
           ("《有机化学》","","连法那一套"),("《电化学基础》","","电池与生锈"),
           ("《化工原理》","","从烧杯到塔"),("《化学史》","","人物与现场")]
    for i,(nm,au,note) in enumerate(books):
        x=70+(i%2)*500; y=112+(i//2)*84
        b.append(box(x,y,470,72,[nm+((" · "+au) if au else ""),note],accent=[RED,TEAL,GOLD][i%3],tsize=12.5,bsize=11,align="start"))
    out("f1236_reading",1060,480,b)

ALL=[f1201_rust,f1202_lavoisier,f1212_phlogiston,f1213_mass,f1214_water,
     f1203_match,f1215_energy,f1216_collision,f1217_profile,f1218_temp,
     f1204_catalyst,f1219_cycle,f1220_surface,
     f1205_balance,f1221_sugar,f1206_lerate,f1222_reversible,f1223_haberbal,
     f1207_cabbage,f1224_proton,f1225_neutral,f1226_phscale,
     f1208_lemon,f1227_electrons,f1228_rust,f1229_battery,
     f1209_candle,f1210_carbon,f1230_functional,f1231_urea,f1232_polymer,
     f1211_scale,f1233_haber,f1234_cost,
     f1235_timeline,f1236_reading]

if __name__ == "__main__":
    print("化学卷下：%d 张" % len(ALL))
    for f in ALL: f()
