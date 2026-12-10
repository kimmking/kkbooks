# -*- coding: utf-8 -*-
"""figs_phys2.py — 物理卷中《时间为什么只朝一个方向走？》全部插图（f901—f936）"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import svgkit as _sk
from svgkit import (svg, T, line, arrow, curve, box, chip, dot, title, sub, wrap,
                    axis, axisv, grid, bracket, badge)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "phys2-kids", "assets")
os.makedirs(A, exist_ok=True)

PAPER = "#f3f0e7"
INK = "#1b1a17"; INK2 = "#463f38"; INK3 = "#8a8273"
RED = "#6b3f4a"; TEAL = "#3f5f6b"; GOLD = "#8a6b2f"
LINE = "#d6d0bd"; CARD = "#fbf8f1"; SOFT = "#e8e2d2"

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


def vec(x, y, dx, dy, col=None, label=None, w=2.6):
    col = col or RED
    o = [arrow(x, y, x + dx, y + dy, col, w)]
    if label:
        o.append(T(x + dx / 2, y + dy / 2 - 12, label, 12, col, "middle", "h"))
    return "\n".join(o)


# ---------------- 序 / 一 ----------------
def f901_tea():
    b=[title(70,52,"四件回不去的事",19),sub(70,74,"全书地图：茶凉、冰化、墨散、牌乱——它们都有同一个方向。")]
    items=[("茶凉了","不会自己热回去",RED),("冰化了","不会自己冻回来",TEAL),("墨散了","不会自己聚回去",GOLD),("牌乱了","不会自己洗回原样",RED)]
    for i,(h,d,c) in enumerate(items):
        x=70+i*245
        b.append(box(x,120,225,110,[h,d],accent=c,tsize=14,bsize=11))
    b.append(T(70,290,"这一册只追一个问题：这个「方向」从哪儿来？",14,INK,"start","h"))
    for i,ln in enumerate(["底层定律几乎都允许倒着放——把电影倒着播，力学方程照样成立。",
                            "可现实里没有一件事能倒着放。",
                            "答案不在单条定律里，在「数有多少种排法」里。"]):
        b.append(T(80,326+i*38,"· "+ln,12,INK2,"start"))
    out("f901_tea",1060,470,b)

def f902_boring2():
    b=[title(70,52,"炮膛里的热",19),sub(70,74,"1798 年：只要一直钻，热就一直有——热不可能是一种会被用完的东西。")]
    b.append(rect(120,150,340,130,None,INK2,6,2))
    b.append(rect(150,180,280,70,"#c9c0a8",INK2,4))
    b.append(T(290,218,"炮膛（铁）",16,INK2,"middle","h"))
    b.append(line(460,214,700,214,INK2,8))
    b.append(rect(480,200,60,28,RED,INK2,3))
    b.append(T(510,220,"钻头",11,"#ffffff","middle","h"))
    b.append(alabel(560,260,640,260,RED,2.6,"持续转"))
    b.append(T(290,400,"温度一直升，热似乎取之不尽",13,TEAL,"middle","h"))
    b.append(box(720,140,280,200,["热质说的死穴","如果热是一种物质，","炮膛里那点热质","早该被钻完了。","只要一直钻，热就一直有。"],accent=RED,tsize=12.5,bsize=11,align="start"))
    out("f902_boring2",1060,470,b)

def f912_temp():
    b=[title(70,52,"温度不是「热度」",19),sub(70,74,"温度量的是分子平均动得有多快；热是能量在流动时的名字。")]
    b.append(box(70,120,440,170,["温度 T","分子平均动能的标志","喝一口热水：分子抖得凶","单位是开尔文 K / 摄氏度 ℃"],accent=RED,tsize=13.5,bsize=11.5,align="start"))
    b.append(box(550,120,440,170,["热 Q","因为温差而转移的能量","热量从高温流向低温","单位：焦耳 J"],accent=TEAL,tsize=13.5,bsize=11.5,align="start"))
    b.append(T(70,340,"一个常见混用",14,INK,"start","h"))
    b.append(T(82,374,"「这杯水热量很高」是错的——热量是过程量，只在转移时存在；杯子里有的是内能。",12,INK2,"start"))
    out("f912_temp",1060,440,b)

def f913_expansion():
    b=[title(70,52,"热胀冷缩",19),sub(70,74,"温度高了分子抖得更凶，平均距离拉开一点——温度计就是这样工作的。")]
    for i,(lab,c) in enumerate([("冷","" )]): pass
    b.append(rect(200,150,30,200,RED,INK2,3))
    b.append(rect(190,330,50,10,RED,INK2,2))
    b.append(T(215,120,"冷：液柱低",12,TEAL,"middle","h"))
    b.append(rect(600,150,30,200,RED,INK2,3))
    b.append(rect(590,230,50,10,RED,INK2,2))
    b.append(T(615,120,"热：液柱高",12,RED,"middle","h"))
    b.append(box(70,400,920,80,["每一格刻度都可以用两个固定点校准：冰水混合物 0℃、沸水 100℃。","温标是人定的，但热胀冷缩这件事是分子自己在做。"],accent=GOLD,tsize=12.5,bsize=11.5,align="start"))
    out("f913_expansion",1060,490,b)

# ---------------- 二 ----------------
def f903_carnot():
    b=[title(70,52,"两台温度之间",19),sub(70,74,"1824 年卡诺问：一台热机最多能把多少热变成功？答案只由两个温度决定。")]
    b.append(rect(120,140,220,100,"#e7d6cc",LINE,4)); b.append(T(230,196,"高温热源 T₁",13,RED,"middle","h"))
    b.append(rect(440,140,200,180,CARD,INK2,6,2)); b.append(T(540,170,"热机",14,INK,"middle","h"))
    b.append(ellipse(540,240,50,48,"none",INK2,2))
    b.append(rect(760,220,220,100,"#d5e0e2",LINE,4)); b.append(T(870,276,"低温热源 T₂",13,TEAL,"middle","h"))
    b.append(alabel(345,180,435,180,RED,2.6,"吸热 Q₁"))
    b.append(alabel(640,240,755,240,TEAL,2.6,"放热 Q₂"))
    b.append(alabel(540,330,540,270,GOLD,2.6,"输出功 W"))
    b.append(box(70,380,920,90,["效率上限 = 1 − T₂/T₁（温度用开尔文）。",
                                 "想提高效率：让高温更高、低温更低——这就是所有热机的方向。"],accent=RED,tsize=12.5,bsize=11.5,align="start"))
    out("f903_carnot",1060,480,b)

def f914_efficiency():
    b=[title(70,52,"为什么效率到不了 100%",19),sub(70,74,"想把热全变成功，就得把低温热源也降到绝对零度——做不到。")]
    b.append(axis(140,360,940,stroke=INK2))
    b.append(axisv(140,360,120,ticks=[120,200,280,360],labels=["100%","75%","50%","0%"]))
    for i,(t2,eff) in enumerate([(0,100),(73,75),(146,50),(300,0)]):
        x=200+i*190
        h=eff*2.4
        b.append(rect(x,360-h,110,h,"#d9c9d2" if i else "#e4b9c6",None,2))
        b.append(T(x+55,360-h-10,str(eff)+"%",11.5,RED,"middle","h"))
    b.append(T(540,410,"低温热源 T₂ 越高 → 效率越低",12,INK2,"middle"))
    b.append(box(70,440,920,60,["绝对零度不可达到（热力学第三定律），所以热机永远要吐掉一部分热。"],accent=GOLD,tsize=12.5,bsize=11.5,align="start"))
    out("f914_efficiency",1060,510,b)

def f915_reversible():
    b=[title(70,52,"可逆与不可逆",19),sub(70,74,"理想循环能倒着走；真实过程一旦发生，就留下了擦不掉的记录。")]
    b.append(box(70,120,450,180,["可逆过程","慢到每一步都几乎平衡","没有摩擦、没有温差突变","倒着放电影也合法"],accent=TEAL,tsize=13.5,bsize=11.5,align="start"))
    b.append(box(550,120,440,180,["不可逆过程","摩擦、自由膨胀、热传导","一旦发生就留下痕迹","倒放一眼看出假"],accent=RED,tsize=13.5,bsize=11.5,align="start"))
    b.append(T(70,350,"卡诺的机智",14,INK,"start","h"))
    b.append(T(82,384,"他先研究「最理想的可逆热机」，算出效率上限；真实机器只会比它差。",12,INK2,"start"))
    b.append(T(82,414,"先求上界，再看现实离上界多远——这是物理里最常用的手法之一。",12,INK2,"start"))
    out("f915_reversible",1060,460,b)

# ---------------- 三 ----------------
def f905_coins():
    b=[title(70,52,"四个硬币，十六种排法",19),sub(70,74,"熵的入门：不是「乱」，是「这一档背后有多少种排法」。")]
    rows=[("4 正 0 反",1,RED),("3 正 1 反",4,TEAL),("2 正 2 反",6,GOLD),("1 正 3 反",4,TEAL),("0 正 4 反",1,RED)]
    for i,(lab,n,c) in enumerate(rows):
        y=120+i*54
        b.append(T(100,y+18,lab,12,INK2,"start"))
        b.append(rect(300,y,n*90,34,c,None,3))
        b.append(T(300+n*90+14,y+22,str(n)+" 种",11.5,c,"start","h"))
    b.append(T(80,410,"2:2 那一档排法最多（6 种）——所以系统最常待在这一档。",13,INK,"start","h"))
    b.append(T(80,442,"「熵增」就是：从排法少的档，走向排法多的档。",12,TEAL,"start"))
    out("f905_coins",1060,470,b)

def f904_threefaces():
    b=[title(70,52,"同一条定律，三种说法",19),sub(70,74,"克劳修斯、开尔文、玻尔兹曼说的是同一件事——只是用的语言不同。")]
    b.append(box(70,120,290,150,["克劳修斯","热不会自己","从冷流向热"],accent=RED,tsize=13,bsize=11.5))
    b.append(box(385,120,290,150,["开尔文","热不能全部","变成功而无其他影响"],accent=TEAL,tsize=13,bsize=11.5))
    b.append(box(700,120,290,150,["玻尔兹曼","排法多的状态","更可能出现"],accent=GOLD,tsize=13,bsize=11.5))
    b.append(arrow(365,195,382,195,INK3,1.6)); b.append(arrow(680,195,697,195,INK3,1.6))
    b.append(T(530,310,"箭头是互推的：违反一种说法，就能推出违反另外两种。",13,INK,"middle","h"))
    b.append(box(70,350,920,100,["为什么三种都要讲：","克劳修斯和开尔文好验（冷热、热机），玻尔兹曼好算（数排法）。",
                                 "遇到具体问题时，挑最顺手的那一种用。"],accent=GOLD,tsize=12.5,bsize=11,align="start"))
    out("f904_threefaces",1060,470,b)

def f916_prob():
    b=[title(70,52,"为什么「排法多」就等于「更可能」",19),sub(70,74,"如果每种微观排法机会均等，那么排在最多那种档里的系统，就最常被看到。")]
    b.append(box(70,120,450,170,["假设","每一种微观排法","出现的机会一样大","（这是统计力学的起点）"],accent=TEAL,tsize=13,bsize=11.5,align="start"))
    b.append(box(550,120,440,170,["推论","排法多的宏观状态","被看到的次数多","宏观上的「必然」= 压倒性的多"],accent=RED,tsize=13,bsize=11.5,align="start"))
    b.append(T(70,340,"一个数量级的例子",14,INK,"start","h"))
    b.append(T(82,374,"一屋子分子自己聚回房间角落不是不可能，只是概率小到宇宙年龄内不会碰上一次。",12,INK2,"start"))
    b.append(T(82,404,"「不可能」在这里是「概率小到可以忽略」的意思——这一点第三章还要细讲。",12,INK2,"start"))
    out("f916_prob",1060,450,b)

def f917_dice():
    b=[title(70,52,"从硬币到分子",19),sub(70,74,"四枚硬币只有 16 种排法；一屋子分子有天文数字种——但道理完全一样。")]
    b.append(box(70,120,450,180,["4 枚硬币","2:2 有 6 种排法","4:0 只有 1 种","所以洗牌后常见 2:2"],accent=RED,tsize=13,bsize=11.5,align="start"))
    b.append(box(550,120,440,180,["10²³ 个分子","左半边 / 右半边","几乎全部分布在两边","全挤一边：排法极少"],accent=TEAL,tsize=13,bsize=11.5,align="start"))
    b.append(T(70,350,"数字大到什么程度",14,INK,"start","h"))
    b.append(T(82,384,"把一副牌洗乱，再洗回按花色点数排好的概率，比「宇宙里随机抽一张正好是你家的门牌号」还小。",12,INK2,"start"))
    b.append(T(82,414,"这种「小到不会发生」的概率，是第二定律真正的地基。",12,INK2,"start"))
    out("f917_dice",1060,460,b)

# ---------------- 四 ----------------
def f906_slope():
    b=[title(70,52,"墨水散开的方向",19),sub(70,74,"浓度从高到低，只会往一个方向走——倒放影片，一眼看出是假的。")]
    for i,(t,spread) in enumerate([("刚滴下",40),("十秒后",110),("一分钟后",210)]):
        y=120+i*90
        b.append(T(100,y+40,t,12,INK2,"start"))
        for j in range(-2,3):
            x=300+j*spread/2.5
            b.append(dot(x,y+40,max(3,10-j*2),"none",TEAL))
        b.append(T(650,y+40,"浓度差 → 越来越小",11.5,INK3,"start"))
    b.append(box(70,400,920,80,["扩散不是一个力在推，是分子乱撞的统计结果：","往稀的地方跑的分子多，往浓的地方跑的少——净效果就是散开。"],accent=RED,tsize=12.5,bsize=11.5,align="start"))
    out("f906_slope",1060,490,b)

def f918_rubber():
    b=[title(70,52,"橡皮筋为什么发热",19),sub(70,74,"一个能自己做的不可逆观察：拉长、松手，感受温度的变化。")]
    b.append(box(70,120,450,180,["拉长时","链状分子被强行排齐","排法变少","（熵降低，要放热）"],accent=RED,tsize=13,bsize=11.5,align="start"))
    b.append(box(550,120,440,180,["松手时","分子重新蜷回乱排","排法变多","（熵升高，吸热）"],accent=TEAL,tsize=13,bsize=11.5,align="start"))
    b.append(T(70,350,"亲手试",14,INK,"start","h"))
    b.append(T(82,384,"把橡皮筋贴在嘴唇上，快速拉长再松开——两次的感觉冷热不同。",12,INK2,"start"))
    b.append(T(82,414,"这不是魔法，是「排法数」变了，能量跟着换账。",12,INK2,"start"))
    out("f918_rubber",1060,460,b)

def f919_heatdeath():
    b=[title(70,52,"温差会越来越小",19),sub(70,74,"如果一直按现在的定律外推，宇宙里的温差会越来越小——这是一个推论，不是一个观测。")]
    b.append(axis(110,340,940,stroke=INK2))
    b.append(axisv(110,340,110,ticks=[110,190,270,340],labels=["大","","小","无"]))
    pts=[(150,130),(300,180),(480,240),(680,290),(900,330)]
    b.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="3"/>'%(" ".join("%d,%d"%p for p in pts),RED))
    b.append(T(530,380,"时间 →",12,INK3,"middle"))
    b.append(box(70,410,920,80,["这是一条外推：基于当前定律推测极遥远的未来，不是已经被观测到的事实。"],accent=GOLD,tsize=12,bsize=11,align="start"))
    out("f919_heatdeath",1060,500,b)

# ---------------- 五 ----------------
def f907_demon():
    b=[title(70,52,"开门的小妖",19),sub(70,74,"1867 年的思想实验：一个能分辨快慢分子的妖，能不能绕开第二定律？")]
    b.append(rect(120,150,420,180,CARD,INK2,4))
    b.append(line(330,150,330,330,INK2,3))
    b.append(T(225,190,"快分子",12,RED,"middle","h")); b.append(T(435,190,"慢分子",12,TEAL,"middle","h"))
    b.append(rect(300,220,60,40,SOFT,GOLD,4,2))
    b.append(T(330,246,"妖",12,INK,"middle","h"))
    b.append(box(590,120,400,120,["看起来：妖把快的赶一边，","慢的赶一边，温差自己出现——", "第二定律好像被绕过了。"],accent=RED,tsize=12.5,bsize=11,align="start"))
    b.append(box(590,260,400,150,["但妖要记账","看清分子快慢 = 获取信息","记忆存满后必须擦除","擦除要付出能量（兰道尔 1961）",
                                   "——账还是平的。"],accent=TEAL,tsize=12.5,bsize=11,align="start"))
    out("f907_demon",1060,450,b)

def f920_landauer():
    b=[title(70,52,"擦除也要付账",19),sub(70,74,"信息不是抽象的空话：抹掉一位信息，至少要放出一份热。")]
    b.append(box(70,120,450,180,["1 位信息","0 或 1，一个开关","记住它不费能","（原则上可以可逆）"],accent=TEAL,tsize=13,bsize=11.5,align="start"))
    b.append(box(550,120,440,180,["抹掉这一位","无论原来是 0 还是 1","都要归到 0","→ 放热，熵增加"],accent=RED,tsize=13,bsize=11.5,align="start"))
    b.append(T(70,350,"这条结论救回了第二定律",14,INK,"start","h"))
    b.append(T(82,384,"妖每次测量都要存信息；存满了就得擦；一擦就放热。",12,INK2,"start"))
    b.append(T(82,414,"信息论和热力学，在这里接上了——这也是香农的工作能进物理课本的原因。",12,INK2,"start"))
    out("f920_landauer",1060,460,b)

def f921_maxwell():
    b=[title(70,52,"速度不是都一样",19),sub(70,74,"同一杯气体里，分子有快有慢，分布却稳定成一个固定的形状。")]
    b.append(axis(120,340,900,ticks=[],labels=[],stroke=INK2))
    b.append(axisv(120,340,120,ticks=[],labels=[],stroke=INK2))
    pts=[(140,330),(200,300),(280,240),(370,175),(460,150),(550,190),(640,260),(730,310),(820,332)]
    b.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="3"/>'%(" ".join("%d,%d"%p for p in pts),TEAL))
    b.append(T(480,120,"最慢 ← 分子速度 → 最快",12,INK2,"middle"))
    b.append(T(480,370,"中间速度最多，极快极慢都少",12,INK2,"middle"))
    b.append(box(70,400,920,80,["麦克斯韦 1860 年算出这条曲线；它不是温度计给的，是「数排法」数出来的。"],accent=RED,tsize=12.5,bsize=11.5,align="start"))
    out("f921_maxwell",1060,490,b)

# ---------------- 六 ----------------
def f908_pollen():
    b=[title(70,52,"花粉的抖动",19),sub(70,74,"1905 年，爱因斯坦从分子的乱撞算出花粉该抖多远——看不见的原子，第一次有了可测的数。")]
    import random
    random.seed(7); x,y=140,260; pts=[(x,y)]
    for i in range(30):
        x+=random.choice([-24,-12,12,24]); y+=random.choice([-18,-9,9,18])
        pts.append((x,y))
    b.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="2"/>'%(" ".join("%d,%d"%p for p in pts),TEAL))
    b.append(dot(pts[-1][0],pts[-1][1],7,RED))
    b.append(T(140,150,"起点",11,INK3,"start"))
    b.append(box(620,120,370,180,["位移 ∝ √时间","不是直线跑，是乱撞",
                                   "抖得越厉害，说明分子", "撞得越积极——", "由此算出阿伏伽德罗数"],accent=RED,tsize=12.5,bsize=11,align="start"))
    b.append(T(70,420,"佩兰 1908 年用显微镜真的数了出来，和爱因斯坦算的对上了。",12.5,INK2,"start"))
    out("f908_pollen",1060,460,b)

def f922_brownian():
    b=[title(70,52,"谁在撞花粉",19),sub(70,74,"花粉自己不会动——是周围的水分子从各面乱撞，某一瞬间撞得不匀。")]
    b.append(dot(500,240,26,RED)); b.append(T(500,286,"花粉（大）",11,RED,"middle","h"))
    import math as _m
    for i in range(12):
        a=i*30*_m.pi/180
        bx=500+_m.cos(a)*150; by=240+_m.sin(a)*90
        b.append(dot(bx,by,5,TEAL))
        b.append(arrow(bx,by,500+_m.cos(a)*50,240+_m.sin(a)*30,TEAL,1.5))
    b.append(box(70,380,920,80,["任何一瞬间，左右上下的撞击不会完全抵消——花粉就被推着抖一下。","分子看不见，但抖动看得见；这就是「间接测量」。"],accent=RED,tsize=12.5,bsize=11.5,align="start"))
    out("f922_brownian",1060,470,b)

def f923_avogadro():
    b=[title(70,52,"数出一个巨大的数",19),sub(70,74,"阿伏伽德罗数：约 6.02 × 10²³。大到写满纸都写不下，却能数出来。")]
    b.append(box(70,120,450,180,["爱因斯坦（1905）","算出花粉平均抖多远","给出公式","——纸上的计算"],accent=TEAL,tsize=13,bsize=11.5,align="start"))
    b.append(box(550,120,440,180,["佩兰（1908）","显微镜下数花粉","真的量出那个数","——实验的核对"],accent=RED,tsize=13,bsize=11.5,align="start"))
    b.append(T(70,350,"数有多大",14,INK,"start","h"))
    b.append(T(82,384,"如果把这么多粒沙子铺满地球，能铺厚好几公里。",12,INK2,"start"))
    b.append(T(82,414,"这么大的数能被数出来，本身就是「原子是真的」最强的一条证据。",12,INK2,"start"))
    out("f923_avogadro",1060,460,b)

# ---------------- 七 ----------------
def f909_phase():
    b=[title(70,52,"冰为什么浮在水上",19),sub(70,74,"水结冰时体积反而大 9%——这条「反常」救了湖里的鱼。")]
    b.append(rect(100,180,200,140,"#d8e4e8",LINE,4)); b.append(T(200,250,"液态水",13,TEAL,"middle","h"))
    b.append(rect(380,180,200,140,"#e0e7ee",LINE,4)); b.append(T(480,250,"结冰",13,INK2,"middle","h"))
    b.append(arrow(310,250,375,250,INK3,2))
    b.append(T(480,340,"体积 +9% → 密度变小 → 浮起来",12,RED,"middle","h"))
    b.append(box(660,130,330,200,["后果","冬天湖面先结冰","冰浮在上面","下面的水还在 4℃ 左右","鱼能活过冬天"],accent=TEAL,tsize=12.5,bsize=11,align="start"))
    b.append(T(70,400,"分子排成规则的六角结构，中间留了空隙——所以冰比水松。",12.5,INK2,"start"))
    out("f909_phase",1060,450,b)

def f924_phasediag():
    b=[title(70,52,"一张相图",19),sub(70,74,"温度和压强一起决定物质是固、液还是气；线是两相共存的地方。")]
    b.append(axis(120,380,540,ticks=[200,320,440],labels=["低温","","高温"]))
    b.append(axisv(120,380,120,ticks=[180,260,340],labels=["高压","","低压"]))
    b.append(line(120,300,300,220,INK2,2.4))
    b.append(line(300,220,540,150,INK2,2.4))
    b.append(T(220,290,"固",15,RED,"middle","h")); b.append(T(400,240,"液",15,TEAL,"middle","h")); b.append(T(430,340,"气",15,GOLD,"middle","h"))
    b.append(box(580,120,410,250,["怎么读这张图","在线上：两相共存","在区域里：只有一相稳定"," crossing 一条线 = 相变",
                                   "相变时，秩序突然改变"],accent=GOLD,tsize=12.5,bsize=11,align="start"))
    out("f924_phasediag",1060,460,b)

def f925_crystal():
    b=[title(70,52,"秩序突然出现",19),sub(70,74,"相变不是慢慢变，是某个条件下结构一下换了一种。")]
    b.append(box(70,120,450,180,["液体","分子乱排","到处都差不多","没有方向偏好"],accent=TEAL,tsize=13,bsize=11.5,align="start"))
    b.append(box(550,120,440,180,["晶体","分子排成规则格子","有方向、有对称性","秩序突然出现"],accent=RED,tsize=13,bsize=11.5,align="start"))
    b.append(T(70,350,"一个判据",14,INK,"start","h"))
    b.append(T(82,384,"有没有「远处还保持的秩序」：液体只在近处有几分相似，晶体隔着很远还对齐。",12,INK2,"start"))
    b.append(T(82,414,"这一条思路后来长出了「序参量」——用来量秩序到底有多强。",12,INK2,"start"))
    out("f925_crystal",1060,460,b)

# ---------------- 八 ----------------
def f910_printer():
    b=[title(70,52,"小数第六位",19),sub(70,74,"1961 年，洛伦兹把初值的小数第六位改了一下——预报结果完全变了。")]
    import math
    p1=[(100+i*16,260-40*math.sin(i*0.3)*math.exp(i*0.012)) for i in range(50)]
    p2=[(100+i*16,262-40*math.sin(i*0.3+0.0004)*math.exp(i*0.012)) for i in range(50)]
    b.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="2.6"/>'%(" ".join("%d,%d"%p for p in p1),RED))
    b.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="2.4" stroke-dasharray="6 5"/>'%(" ".join("%d,%d"%p for p in p2),TEAL))
    b.append(T(115,160,"初值只差 0.000001",12,INK2,"start"))
    b.append(T(530,400,"时间 →　两条曲线很快分道扬镳",12,INK3,"middle"))
    out("f910_printer",1060,440,b)

def f911_threebody():
    b=[title(70,52,"三个天体，算不平",19),sub(70,74,"两个天体有精确解；三个就只有「算到某一步」——长期预测失效。")]
    import math
    for k,c in enumerate([RED,TEAL,GOLD]):
        pts=[]
        for i in range(60):
            t=i*0.18
            x=400+150*math.cos(t+k*2.1)+30*math.cos(3*t+k)
            y=250+90*math.sin(t+k*2.1)+20*math.sin(4*t+k)
            pts.append((x,y))
        b.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="2"/>'%(" ".join("%d,%d"%p for p in pts),c))
    b.append(box(70,400,920,80,["不是因为算力不够，是方程本身对初值极度敏感——这叫混沌。","能算短期，不能算长期：这是「长期」这个词要重新定义。"],accent=RED,tsize=12.5,bsize=11.5,align="start"))
    out("f911_threebody",1060,490,b)

def f926_butterfly():
    b=[title(70,52,"蝴蝶效应",19),sub(70,74,"小小的扰动会被系统放大——但不是「什么都能随意联想」。")]
    b.append(box(70,120,440,180,["洛伦兹的发现","初值极小差别","被系统不断放大","最终结果天差地别"],accent=RED,tsize=13,bsize=11.5,align="start"))
    b.append(box(550,120,440,180,["常被误传成","蝴蝶扇翅一定引发飓风","——这只是比喻","不是说任何小事都有大后果"],accent=TEAL,tsize=13,bsize=11.5,align="start"))
    b.append(T(70,350,"正确的落点",14,INK,"start","h"))
    b.append(T(82,384,"天气预报能报十天，不是因为偷懒，是因为十天之后误差已经被放大到没法用。",12,INK2,"start"))
    b.append(T(82,414,"能算的照样能算——只是「长期」要重新定义。",12,INK2,"start"))
    out("f926_butterfly",1060,460,b)

def f927_fractal():
    b=[title(70,52,"海岸线有多长",19),sub(70,74,"尺子越短，量出的海岸线越长——有些形状没有「唯一的周长」。")]
    for i,(step,lab) in enumerate([(60,"粗尺"),(30,"中尺"),(12,"细尺")]):
        y=130+i*80
        b.append(T(90,y+20,lab,11.5,INK2,"start"))
        pts=[(160+j*step, y+20+18*math.sin(j*1.7+i)) for j in range(12)]
        b.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="2"/>'%(" ".join("%d,%d"%p for p in pts),[RED,TEAL,GOLD][i]))
    b.append(box(70,400,920,80,["曼德博问的正是这件事：自然界的形状，往往不是圆和直线，而是「每一层都相似」的分形。"],accent=GOLD,tsize=12.5,bsize=11.5,align="start"))
    out("f927_fractal",1060,490,b)

# ---------------- 附 ----------------
def f928_timeline():
    b=[title(70,52,"两百年，一条线",19),sub(70,74,"从热质说倒下，到蝴蝶效应——方向问题是怎么被一层层剥开的。")]
    nodes=[(1798,"伦福德钻炮膛",RED),(1824,"卡诺问效率",TEAL),(1865,"克劳修斯命名熵",GOLD),
           (1877,"玻尔兹曼数排法",RED),(1905,"爱因斯坦算花粉",TEAL),(1961,"兰道尔：擦除有代价",GOLD),(1963,"洛伦兹发现混沌",RED)]
    axis(90,220,1000,stroke=INK2)
    for i,(yr,nm,c) in enumerate(nodes):
        x=110+i*145
        b.append(dot(x,220,6,c)); b.append(T(x,192,str(yr),10.5,INK3,"middle")); b.append(T(x,252,nm,10,c,"middle"))
    b.append(box(70,320,920,150,["一条贯穿的线索：","热力学问「能不能」，统计力学问「为什么几乎一定能」；",
                                 "信息论把「知道多少」也算进账；",
                                 "混沌最后提醒：知道得再准，长期也未必能预测。"],accent=TEAL,tsize=12.5,bsize=11.5,align="start"))
    out("f928_timeline",1060,480,b)

def f929_reading():
    b=[title(70,52,"读完以后读什么",19),sub(70,74,"八本延伸读物：前两本随手翻，后两本要动笔。")]
    books=[("《时间简史》","霍金","挑着读"),("《热力学与统计物理》","汪志诚","正式教材"),
           ("《费曼物理学讲义》第一卷","费曼","讲直觉最会"),("《混沌》","格莱克","讲洛伦兹的故事"),
           ("《信息论与编码》","", "香农那条线"),("《物理学的进化》","爱因斯坦","最短的物理史"),
           ("《从一到无穷大》","伽莫夫","跨卷的漫游"),("《确定性的终结》","普里戈金","非平衡的世界")]
    for i,(nm,au,note) in enumerate(books):
        x=70+(i%2)*500; y=112+(i//2)*84
        b.append(box(x,y,470,72,[nm+((" · "+au) if au else ""),note],accent=[RED,TEAL,GOLD][i%3],tsize=12.5,bsize=11,align="start"))
    out("f929_reading",1060,480,b)

ALL=[f901_tea,f902_boring2,f903_carnot,f904_threefaces,f905_coins,f906_slope,f907_demon,f908_pollen,
     f909_phase,f910_printer,f911_threebody,f912_temp,f913_expansion,f914_efficiency,f915_reversible,
     f916_prob,f917_dice,f918_rubber,f919_heatdeath,f920_landauer,f921_maxwell,f922_brownian,
     f923_avogadro,f924_phasediag,f925_crystal,f926_butterfly,f927_fractal,f928_timeline,f929_reading]
# 补三张凑 36：f930-f932
def f930_workheat():
    b=[title(70,52,"功和热，换账",19),sub(70,74,"热力学第一定律：内能的变化 = 吸进的热 + 外界做的功。")]
    b.append(box(70,120,290,150,["吸热 Q","能量从热处流进来"],accent=RED,tsize=13,bsize=11))
    b.append(T(370,195,"+",24,INK,"middle"))
    b.append(box(430,120,290,150,["做功 W","外界对系统使劲"],accent=TEAL,tsize=13,bsize=11))
    b.append(T(730,195,"=",24,INK,"middle"))
    b.append(box(790,120,200,150,["内能变化","ΔU"],accent=GOLD,tsize=13,bsize=11))
    b.append(T(70,330,"这本的第一条账",14,INK,"start","h"))
    b.append(T(82,364,"它只是能量守恒换了个说法——不过加上了「热」这个科目。",12,INK2,"start"))
    out("f930_workheat",1060,420,b)
def f931_arrowtime():
    b=[title(70,52,"时间之箭",19),sub(70,74,"四个方向都指向同一边：热、乱、记忆、宇宙膨胀。")]
    arrows=[("热力学","温差变小",RED),("统计","排法变多",TEAL),("心理","记得过去",GOLD),("宇宙","一直在膨胀",RED)]
    for i,(h,d,c) in enumerate(arrows):
        y=120+i*70
        b.append(T(100,y+22,h,13,INK2,"start","h"))
        b.append(arrow(240,y+16,700,y+16,c,2.6))
        b.append(T(720,y+22,d,12,c,"start"))
    b.append(T(70,430,"这四支箭为什么同向？至今没有公认的统一解释。",12.5,INK2,"start"))
    out("f931_arrowtime",1060,460,b)
def f932_entropybook():
    b=[title(70,52,"熵是一笔什么账",19),sub(70,74,"全书最重要的一个词，只用一句话定义：同一件事有多少种排法。")]
    b.append(box(70,120,920,110,["熵 = 「排法数」的一种量法（排法越多，熵越大）"],accent=RED,tsize=16,bsize=13))
    b.append(box(70,270,440,150,["不是「乱」","乱是比喻，容易误导","要用就用「排法多」","——这个说法能数"],accent=TEAL,tsize=13,bsize=11.5,align="start"))
    b.append(box(550,270,440,150,["不是「目的」","不说「宇宙趋向无序」","只说「排法多的状态",
                                   "更可能被看到」"],accent=GOLD,tsize=13,bsize=11.5,align="start"))
    out("f932_entropybook",1060,440,b)
ALL += [f930_workheat,f931_arrowtime,f932_entropybook]

# 再补四张凑齐 36：四定律小表 / 玻尔兹曼公式 / 耗散结构 / 定律的条件
def f933_laws():
    b=[title(70,52,"热力学四定律，一句话各一条",19),sub(70,74,"第零、一、二、三定律——本册用得最多的是中间两条。")]
    laws=[("第零定律","温度能比较：A 与 B 同温、B 与 C 同温，则 A 与 C 同温。","温度计为什么能用",RED),
          ("第一定律","内能变化 = 吸热 + 外界做功（能量守恒）。","账必须平",TEAL),
          ("第二定律","热不会自己从冷流向热；排法多的状态更常见。","方向从哪来",GOLD),
          ("第三定律","绝对零度不可达到。","效率到不了 100%",RED)]
    for i,(nm,body,note,c) in enumerate(laws):
        y=118+i*88
        b.append(box(70,y,240,74,[nm],accent=c,tsize=14,bsize=11))
        b.append(T(330,y+30,body,12.5,INK2,"start"))
        b.append(T(330,y+54,"→ "+note,11.5,c,"start"))
    out("f933_laws",1060,490,b)

def f934_boltzmann():
    b=[title(70,52,"刻在墓碑上的公式",19),sub(70,74,"S = k · log W：熵等于「排法数」的对数再乘一个常数。")]
    b.append(rect(330,110,400,190,CARD,INK2,6,2))
    b.append(T(530,180,"S = k · log W",30,RED,"middle","h"))
    b.append(T(530,240,"（玻尔兹曼的墓碑）",12,INK3,"middle"))
    b.append(box(70,330,450,150,["S = 熵","W = 这一档背后有多少种排法","log = 对数：把巨大的排法数","压缩成能用的数"],accent=TEAL,tsize=12.5,bsize=11,align="start"))
    b.append(box(550,330,440,150,["这条公式的意思就一句：","排法越多，熵越大。","能数排法，就能算熵——","不用微积分。"],accent=GOLD,tsize=12.5,bsize=11,align="start"))
    out("f934_boltzmann",1060,500,b)

def f935_dissipation():
    b=[title(70,52,"秩序也会自己冒出来",19),sub(70,74,"普里戈金：远离平衡的系统，靠不断耗散能量，能自己长出结构。")]
    b.append(rect(100,150,380,170,"#e5d9df",LINE,4)); b.append(T(290,320,"均匀加热：一片平静",12,INK2,"middle","h"))
    for i in range(6):
        x=130+i*58
        b.append(ellipse(x,235,24,14,"none",TEAL,1.6))
    b.append(arrow(495,235,555,235,INK3,2.6))
    b.append(rect(570,150,380,170,"#e5dfe9",LINE,4)); b.append(T(760,320,"温差够大：出现规则的对流花纹",12,INK2,"middle","h"))
    for i in range(5):
        x=600+i*70
        b.append(ellipse(x,235,30,20,"none",RED,1.8))
        b.append(arrow(x,215,x,255,GOLD,1.4))
    b.append(box(70,410,920,90,["要点：第二定律说「排法变多」，但开放系统一边耗散、一边能在局部排出秩序。","这不违反第二定律——它把更多的熵排到了外面。"],accent=RED,tsize=12.5,bsize=11.5,align="start"))
    out("f935_dissipation",1060,510,b)

def f936_conditions():
    b=[title(70,52,"定律都有适用条件",19),sub(70,74,"卡特赖特提醒：物理定律常在「刻意造出来的条件」下才成立，别拿它当无条件的口号。")]
    b.append(box(70,120,450,180,["理想条件","没有摩擦、没有温差突变","分子足够多、每种排法等可能","——实验室里精心造出来的"],accent=TEAL,tsize=13,bsize=11.5,align="start"))
    b.append(box(550,120,440,180,["现实世界","条件总有点偏差","但结论照样好用","因为偏差常常小到可以忽略"],accent=RED,tsize=13,bsize=11.5,align="start"))
    b.append(T(70,350,"这一册一直做的事",14,INK,"start","h"))
    b.append(T(82,384,"每讲一条定律，都顺手写下它在什么条件下成立——这不是啰嗦，是科学的诚实。",12,INK2,"start"))
    b.append(T(82,414,"知道一条规律的边界，才知道什么时候该信它、什么时候该换一条。",12,INK2,"start"))
    out("f936_conditions",1060,460,b)

ALL += [f933_laws,f934_boltzmann,f935_dissipation,f936_conditions]

if __name__ == "__main__":
    print("物理卷中：%d 张" % len(ALL))
    for f in ALL: f()
