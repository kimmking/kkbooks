# -*- coding: utf-8 -*-
"""figs_phys1.py — 物理卷上《重的先落地，还是轻的？》全部插图（f801—f836）"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import svgkit as _sk
from svgkit import (svg, T, line, arrow, curve, box, chip, dot, title, sub, wrap,
                    axis, axisv, grid, bracket, badge)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "phys1-kids", "assets")
os.makedirs(A, exist_ok=True)

PAPER = "#f2f1e9"
INK = "#1a1a16"; INK2 = "#463f38"; INK3 = "#8a8273"
RED = "#2f4a63"; TEAL = "#8a6b2b"; GOLD = "#5a6b46"
LINE = "#d6d0bf"; CARD = "#fbf9f1"; SOFT = "#e7e2d0"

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
    """箭头 + 中点标签（svgkit 的 arrow 不支持 label）。"""
    o = [arrow(x1, y1, x2, y2, col or RED, w)]
    if label:
        o.append(T((x1 + x2) / 2, (y1 + y2) / 2 - 12, label, 11.5, col or RED, "middle", "h"))
    return "\n".join(o)


def vec(x, y, dx, dy, col=None, label=None, w=2.6):
    """带箭头的矢量，可标大小。"""
    col = col or RED
    o = [arrow(x, y, x + dx, y + dy, col, w)]
    if label:
        o.append(T(x + dx / 2, y + dy / 2 - 12, label, 12, col, "middle", "h"))
    return "\n".join(o)


# ---------------- 序 ----------------
def f801_feather():
    b = [title(70, 52, "从一根羽毛到一台 GPS", 19),
         sub(70, 74, "全书地图：先学会量，再发现定律，再找到不变的东西，最后走到这套办法的边界。")]
    nodes = [("量", "斜面\n水钟", RED), ("定律", "惯性\n牛三", TEAL),
             ("守恒", "动量\n能量", GOLD), ("对称", "诺特\n场", RED), ("边界", "相对论", TEAL)]
    x = 90
    for i, (h, d, c) in enumerate(nodes):
        b.append(box(x, 120, 150, 96, [h, d], accent=c, tsize=15, bsize=11.5))
        if i < len(nodes) - 1:
            b.append(arrow(x + 152, 168, x + 178, 168, INK3, 1.8))
        x += 180
    b.append(line(70, 250, 990, 250, LINE, 1.2))
    b.append(T(70, 286, "这一册只回答三件事", 14, INK, "start", "h"))
    for i, (q, a) in enumerate([
        ("世界可以被算吗？", "可以——但要先把「多少」量出来。"),
        ("算的时候什么不变？", "动量、能量；它们来自对称。"),
        ("这套算法到哪儿为止？", "到速度接近光速、尺度接近水星轨道的那一点点误差。")]):
        y = 316 + i * 58
        b.append(badge(88, y + 12, i + 1, [RED, TEAL, GOLD][i], r=14))
        b.append(T(120, y + 8, q, 13.5, INK, "start", "h"))
        b.append(T(120, y + 30, a, 11.5, INK2, "start"))
    out("f801_feather", 1060, 520, b)


# ---------------- 一 斜面 ----------------
def f802_incline():
    b = [title(70, 52, "把下落放慢", 19),
         sub(70, 74, "斜面不改变规律，只把下落拉长——让伽利略来得及用滴水计时。")]
    # 斜面
    poly([(110, 380), (620, 130), (620, 380)], None, INK2, 2)
    for i, t in enumerate([0.25, 0.5, 0.75]):
        px = 110 + (620 - 110) * t
        py = 380 - (380 - 130) * t
        b.append(dot(px, py, 7, RED))
        b.append(T(px, py - 18, "t = %s" % ["1", "2", "3"][i], 10.5, INK3, "middle"))
    b.append(dot(110, 380, 7, RED)); b.append(T(110, 404, "起点", 11, INK2, "middle"))
    b.append(T(365, 300, "距离 ∝ 时间的平方", 14, RED, "middle", "h"))
    b.append(box(680, 120, 310, 120, ["为什么要垫斜面",
                                      "自由落体太快，十七世纪没有秒表。",
                                      "斜面把同样的规律摊到几秒里。"], accent=RED, tsize=13, bsize=11, align="start"))
    b.append(box(680, 260, 310, 110, ["他真正量到了什么",
                                      "滚过 1、4、9、16 段距离，", "用时是 1、2、3、4 份。"], accent=TEAL, tsize=13, bsize=11, align="start"))
    b.append(T(70, 450, "结论先于数值：距离随时间的平方增长——这条曲线，是物理第一次被画出来。", 11.5, INK3, "start"))
    out("f802_incline", 1060, 480, b)


def f812_waterclock():
    b = [title(70, 52, "用滴水来计时", 19),
         sub(70, 74, "没有秒表的年代，伽利略称出每一次滴水的时间——把「时间」变成可数的量。")]
    # 水钟
    poly([(150, 120), (250, 120), (230, 250), (170, 250)], CARD, INK2, 1.8)
    b.append(T(200, 108, "水桶", 12, INK2, "middle", "h"))
    for i, y in enumerate([280, 310, 340, 370]):
        b.append(dot(200, y, 4, TEAL))
        b.append(T(232, y + 4, "第 %d 滴" % (i + 1), 10.5, INK3, "start"))
    b.append(rect(160, 392, 80, 26, None, INK2, 3))
    b.append(T(200, 440, "接水杯", 11, INK2, "middle"))
    b.append(box(360, 130, 620, 100, ["一个关键动作：把「无法比较的快」换成「可以数出来的滴数」",
                                      "这一步叫操作化——概念必须落到一个能做的动作上。"], accent=RED, tsize=12.5, bsize=11.5, align="start"))
    b.append(box(360, 250, 620, 130, ["这也是本书反复用的办法",
                                      "说不清「热」，就去量温度；说不清「多少」，就去数排法；",
                                      "说不清「同时」，就去看两只钟走到哪一格。",
                                      "先有读数，再有争论。"], accent=TEAL, tsize=12.5, bsize=11, align="start"))
    out("f812_waterclock", 1060, 500, b)


def f902_boring():
    b = [title(70, 52, "炮膛里的热", 19),
         sub(70, 74, "1798 年，伦福德发现钻头一停不停转，热就一停不停冒——热质说解释不了「热从哪来」。")]
    b.append(rect(120, 150, 340, 130, None, INK2, 6, 2))
    b.append(rect(150, 180, 280, 70, "#c9c0a8", INK2, 4))
    b.append(T(290, 218, "炮膛（铁）", 16, INK2, "middle", "h"))
    b.append(line(460, 214, 700, 214, INK2, 8))
    b.append(rect(480, 200, 60, 28, RED, INK2, 3))
    b.append(T(510, 220, "钻头", 11, "#ffffff", "middle", "h"))
    b.append(alabel(560, 260, 640, 260, RED, 2.6, "持续转"))
    for i, y in enumerate([300, 330, 360]):
        b.append(curve(180 + i * 70, 286, 210 + i * 70, y, 180 + i * 70, y + 26, TEAL, 1.8, marker="at"))
    b.append(T(290, 400, "温度一直升，热似乎取之不尽", 13, TEAL, "middle", "h"))
    b.append(box(720, 140, 280, 200, ["热质说的死穴",
                                      "如果热是一种物质，",
                                      "炮膛里那点热质",
                                      "早该被钻完了。",
                                      "只要一直钻，热就一直有。"], accent=RED, tsize=12.5, bsize=11, align="start"))
    b.append(T(70, 440, "结论：热不是一种「东西」，是能量的一种账目——第五章焦耳给出了汇率。", 11.5, INK3, "start"))
    out("f902_boring", 1060, 470, b)


def f814_galileo():
    b = [title(70, 52, "亚里士多德错在哪儿", 19),
         sub(70, 74, "不是因为笨：他看到的是一个有空气、有摩擦的世界，而他从没让东西在真空里走过。")]
    b.append(box(70, 120, 440, 130, ["日常观察", "羽毛飘、石头落 → 重的落得快", "这句话在空气里是对的"], accent=RED, tsize=13.5, bsize=11.5, align="start"))
    b.append(box(550, 120, 440, 130, ["伽利略的追问", "把空气和摩擦拿掉会怎样？", "他没真空泵，但能用斜面逼近"], accent=TEAL, tsize=13.5, bsize=11.5, align="start"))
    b.append(arrow(515, 185, 545, 185, INK3, 2))
    b.append(T(70, 300, "一个思想实验", 14, INK, "start", "h"))
    b.append(T(82, 334, "把轻的和重的绑在一起：按亚里士多德，轻的会拖慢重的；", 12, INK2, "start"))
    b.append(T(82, 364, "可两样绑在一起又更重了，应该落得更快——两句话打架。", 12, INK2, "start"))
    b.append(box(70, 396, 920, 70, ["矛盾不在实验里，在前提里：『重的落得快』这条规则自己绕不圆。"], accent=GOLD, tsize=13, bsize=12, align="start"))
    out("f814_galileo", 1060, 490, b)


def f815_falling():
    b = [title(70, 52, "月球上的锤子和羽毛", 19),
         sub(70, 74, "1971 年，阿波罗 15 号宇航员在月面同时松手——两样东西一起落地。")]
    b.append(rect(70, 110, 460, 280, CARD, LINE, 4))
    b.append(T(300, 138, "有空气（地球）", 13, RED, "middle", "h"))
    b.append(rect(130, 160, 30, 80, "#8a8271", INK2, 4))
    b.append(T(145, 252, "锤", 11, INK2, "middle"))
    b.append(ellipse(340, 218, 26, 14, "#c8bfa8", INK2))
    b.append(T(340, 252, "羽毛", 11, INK2, "middle"))
    b.append(arrow(145, 270, 145, 350, RED, 2.4)); b.append(arrow(340, 270, 340, 320, RED, 2.4))
    b.append(T(235, 374, "锤先到", 11.5, RED, "middle", "h"))
    b.append(rect(560, 110, 430, 280, CARD, LINE, 4))
    b.append(T(775, 138, "几乎真空（月球）", 13, TEAL, "middle", "h"))
    b.append(rect(715, 160, 30, 80, "#8a8271", INK2, 4))
    b.append(ellipse(900, 196, 26, 14, "#c8bfa8", INK2))
    b.append(arrow(730, 270, 730, 356, TEAL, 2.4)); b.append(arrow(900, 270, 900, 356, TEAL, 2.4))
    b.append(T(775, 374, "同时到（同一个 g ≈ 1.6 m/s²）", 11.5, TEAL, "middle", "h"))
    out("f815_falling", 1060, 440, b)


# ---------------- 二 惯性 ----------------
def f803_inertia():
    b = [title(70, 52, "三种「以为」", 19),
         sub(70, 74, "同一块滑块，三个人给出三种说法；只有第三种经得起把摩擦拿掉。")]
    for i, (h, txt, col) in enumerate([
        ("① 推着才走", "亚里士多德：力维持运动", RED),
        ("② 松手就停", "日常经验：地面有摩擦", TEAL),
        ("③ 一直走", "伽利略—牛顿：力改变运动", GOLD)]):
        x = 70 + i * 330
        b.append(box(x, 120, 300, 150, [h, txt], accent=col, tsize=14, bsize=11.5))
        b.append(rect(x + 40, 300, 220, 10, SOFT, LINE, 2))
        b.append(rect(x + 100 + i * 20, 276, 40, 24, CARD, INK2, 3))
        if i < 2:
            b.append(arrow(x + 145, 288, x + 205, 288, RED, 2))
        else:
            b.append(arrow(x + 155, 288, x + 275, 288, GOLD, 2))
        b.append(T(x + 150, 340, ["一停就说是「没有力」", "看到了摩擦，但当成规律", "把摩擦当干扰，拿掉它"][i], 10.5, INK3, "middle"))
    b.append(box(70, 380, 920, 76, ["牛顿第一定律不是「物体会动」，是「不需要力来维持匀速直线运动」——这句话重新定义了力。"], accent=RED, tsize=13, bsize=12, align="start"))
    out("f803_inertia", 1060, 480, b)


def f816_airtrack():
    b = [title(70, 52, "把摩擦压到几乎为零", 19),
         sub(70, 74, "气垫导轨上喷出薄薄一层气，滑块几乎不受摩擦——牛顿第一定律可以直接看。")]
    b.append(rect(80, 200, 900, 70, None, INK2, 6, 2))
    for x in range(120, 960, 40):
        b.append(arrow(x, 274, x, 296, TEAL, 1.4))
    b.append(T(530, 320, "小孔向上喷气，滑块浮在气垫上", 11.5, TEAL, "middle"))
    for i, x in enumerate([180, 380, 620, 860]):
        b.append(rect(x, 170, 70, 30, CARD, INK2, 4, 1.6))
        b.append(T(x + 35, 158, "t = %d" % i, 10.5, INK3, "middle"))
    b.append(alabel(215, 185, 300, 185, RED, 2.4, "v 不变"))
    b.append(alabel(655, 185, 740, 185, RED, 2.4, "v 不变"))
    b.append(box(80, 360, 900, 90, ["滑块撞到导轨尽头才减速——那是另一股力。",
                                    "在没撞上之前，它不需要任何推力就一直匀速走下去。"], accent=RED, tsize=13, bsize=11.5, align="start"))
    out("f816_airtrack", 1060, 470, b)


def f817_newton1():
    b = [title(70, 52, "第一定律在说什么", 19),
         sub(70, 74, "它给「力」下了一个新定义：力不是让东西动，是让东西的速度变。")]
    b.append(box(70, 120, 440, 170, ["没有合力", "静止的继续静止", "运动的继续匀速直线", "速度不变 → 不需要力"], accent=TEAL, tsize=14, bsize=12, align="start"))
    b.append(box(550, 120, 440, 170, ["有合力", "速度的大小会变（加速/刹车）", "或方向会变（转弯）", "有变化 → 一定有力在推"], accent=RED, tsize=14, bsize=12, align="start"))
    b.append(T(70, 340, "一个最容易错的地方", 14, INK, "start", "h"))
    b.append(T(82, 374, "匀速圆周运动：速率没变，但方向一直在变——所以需要力（向心力）。", 12, INK2, "start"))
    b.append(T(82, 404, "「速度变」包括方向变。这一句把很多人卡了整整一学期。", 12, INK2, "start"))
    out("f817_newton1", 1060, 450, b)


def f818_frames():
    b = [title(70, 52, "换个地方看，方程还成立吗", 19),
         sub(70, 74, "惯性系：在第一定律成立的地方做实验，力学定律长得一模一样。")]
    b.append(box(70, 120, 440, 160, ["车厢匀速", "桌上的球安静待着", "和地面上一样", "这是个惯性系"], accent=TEAL, tsize=13.5, bsize=12, align="start"))
    b.append(box(550, 120, 440, 160, ["车厢突然刹车", "球自己向前滚", "没碰它，它却动了", "这不是惯性系"], accent=RED, tsize=13.5, bsize=12, align="start"))
    b.append(T(70, 330, "这一条后来长成了相对论的第一块砖", 14, INK, "start", "h"))
    b.append(T(82, 364, "如果所有惯性系里物理定律都一样，那么「谁真的在动」就问错了——", 12, INK2, "start"))
    b.append(T(82, 394, "能问的只有：相对于谁在动。第八章会把它推到底。", 12, INK2, "start"))
    out("f818_frames", 1060, 440, b)


# ---------------- 三 牛三 ----------------
def f804_skaters():
    b = [title(70, 52, "两个人，互相推一把", 19),
         sub(70, 74, "穿冰鞋的两个人一推，同时向相反方向退——力总是成对出现。")]
    b.append(line(160, 260, 900, 260, LINE, 3))
    b.append(rect(380, 210, 90, 50, CARD, INK2, 6, 1.8))
    b.append(rect(620, 210, 90, 50, CARD, INK2, 6, 1.8))
    b.append(T(425, 240, "甲", 13, RED, "middle", "h"))
    b.append(T(665, 240, "乙", 13, TEAL, "middle", "h"))
    b.append(alabel(480, 235, 540, 235, RED, 3, "F 甲乙"))
    b.append(alabel(610, 235, 550, 235, TEAL, 3, "F 乙甲"))
    b.append(alabel(400, 300, 280, 300, RED, 2.4, "甲退"))
    b.append(alabel(690, 300, 810, 300, TEAL, 2.4, "乙退"))
    b.append(box(70, 350, 920, 100, ["三个字都不能少：同时、反向、等大。",
                                     "作用力和反作用力作用在不同物体上——所以它们不会互相抵消。"], accent=RED, tsize=13, bsize=11.5, align="start"))
    out("f804_skaters", 1060, 470, b)


def f819_forcepair():
    b = [title(70, 52, "成对出现的力", 19),
         sub(70, 74, "把「作用力—反作用力」和「平衡力」画在一起，差别一眼看清。")]
    b.append(box(70, 120, 450, 170, ["作用力 / 反作用力", "作用在两个物体上", "同时产生、同时消失", "同一直线、反向、等大"], accent=RED, tsize=13.5, bsize=11.5, align="start"))
    b.append(box(550, 120, 440, 170, ["一对平衡力", "作用在同一个物体上", "一个消失，另一个还在", "合力为零 → 不动"], accent=TEAL, tsize=13.5, bsize=11.5, align="start"))
    b.append(T(70, 335, "书放在桌上", 14, INK, "start", "h"))
    b.append(T(82, 369, "书压桌、桌顶书 —— 这是一对作用力反作用力，分别作用在桌和书上。", 12, INK2, "start"))
    b.append(T(82, 399, "书的重力和桌对书的支持力 —— 这是一对平衡力，都作用在书上。", 12, INK2, "start"))
    out("f819_forcepair", 1060, 450, b)


def f820_normal():
    b = [title(70, 52, "斜面上一道题", 19),
         sub(70, 74, "把重力拆成两个方向：一个沿斜面往下滑，一个垂直压住斜面。")]
    poly([(120, 360), (700, 360), (700, 140)], CARD, INK2, 2)
    b.append(rect(390, 226, 70, 50, CARD, RED, 4, 1.8))
    b.append(T(425, 254, "物块", 11, RED, "middle", "h"))
    b.append(vec(425, 254, 0, 120, RED, "重力 mg"))
    b.append(vec(425, 254, 95, 0, TEAL, "压力分量"))
    b.append(vec(425, 254, 0, -70, GOLD, "支持力 N"))
    b.append(vec(425, 254, 150, 100, RED, "下滑分量"))
    b.append(box(740, 130, 260, 190, ["为什么要拆",
                                      "垂直方向：N 顶住重力分量，", "物块不会陷进斜面。",
                                      "沿面方向：没人顶，", "所以它加速下滑。"], accent=TEAL, tsize=12.5, bsize=10.8, align="start"))
    out("f820_normal", 1060, 440, b)


def f821_tension():
    b = [title(70, 52, "绳子里藏着一股力", 19),
         sub(70, 74, "张力沿着绳，两端各拉一次——绳越轻，两端的拉力越接近相等。")]
    b.append(line(100, 200, 960, 200, INK3, 3))
    b.append(rect(150, 170, 60, 60, CARD, INK2, 4))
    b.append(rect(830, 170, 60, 60, CARD, INK2, 4))
    b.append(T(180, 204, "A", 12, RED, "middle", "h"))
    b.append(T(860, 204, "B", 12, TEAL, "middle", "h"))
    b.append(alabel(220, 200, 300, 200, RED, 2.4, "张力 T"))
    b.append(alabel(820, 200, 740, 200, TEAL, 2.4, "张力 T"))
    b.append(box(70, 280, 920, 150, ["轻绳的两端，张力大小相等、方向相反（都指向绳的中间）。",
                                     "注意：这不是牛顿第三定律的一对——它们作用在同一根绳的两个位置上；",
                                     "真正的反作用力，是绳拉 A ↔ A 拉绳、绳拉 B ↔ B 拉绳。"], accent=RED, tsize=12.5, bsize=11, align="start"))
    out("f821_tension", 1060, 450, b)


# ---------------- 四 动量 ----------------
def f805_billiards():
    b = [title(70, 52, "碰前碰后，记一笔账", 19),
         sub(70, 74, "白球停住、红球走了：接触力很复杂，但「质量 × 速度」的总额没变。")]
    for x0, lab in [(80, "碰前"), (570, "碰后")]:
        b.append(rect(x0, 120, 410, 200, CARD, LINE, 4))
        b.append(T(x0 + 205, 148, lab, 13, INK, "middle", "h"))
    b.append(dot(160, 220, 20, "#e8dfc8", INK2)); b.append(T(160, 256, "白球 m", 10.5, INK2, "middle"))
    b.append(alabel(185, 220, 300, 220, RED, 2.8, "v"))
    b.append(dot(440, 220, 20, "#d8b48c", INK2)); b.append(T(440, 256, "红球 m 静止", 10.5, INK2, "middle"))
    b.append(dot(660, 220, 20, "#e8dfc8", INK3)); b.append(T(660, 256, "白球停", 10.5, INK3, "middle"))
    b.append(dot(900, 220, 20, "#d8b48c", INK2))
    b.append(alabel(925, 220, 1000, 220, TEAL, 2.8, "v"))
    b.append(box(70, 350, 920, 90, ["碰前总额：m·v + m·0 = m·v　　碰后总额：m·0 + m·v = m·v",
                                    "中间那一下有多复杂不用管——守恒量只认开头和结尾。"], accent=RED, tsize=13, bsize=11.5, align="start"))
    out("f805_billiards", 1060, 460, b)


def f822_momentum():
    b = [title(70, 52, "动量：一个会记账的量", 19),
         sub(70, 74, "动量 = 质量 × 速度，而且有方向——这是它比「快慢」好用的原因。")]
    b.append(box(70, 120, 440, 130, ["质量大、速度小", "卡车 20 t × 5 m/s = 100 t·m/s", "慢，但很难拦住"], accent=RED, tsize=13, bsize=11.5, align="start"))
    b.append(box(550, 120, 440, 130, ["质量小、速度大", "子弹 0.01 kg × 400 m/s = 4 t·m/s", "快，但动量反而小"], accent=TEAL, tsize=13, bsize=11.5, align="start"))
    b.append(T(70, 300, "有方向的账", 14, INK, "start", "h"))
    b.append(vec(120, 350, 260, 0, RED, "+mv"))
    b.append(vec(620, 350, -260, 0, TEAL, "−mv"))
    b.append(T(500, 350, "两球大小相同、速度相反 → 总动量为 0", 12, INK2, "middle"))
    b.append(box(70, 400, 920, 66, ["方向用正负号记进去，账才会平——这是「矢量」第一次派上用场。"], accent=GOLD, tsize=13, bsize=12, align="start"))
    out("f822_momentum", 1060, 480, b)


def f823_impulse():
    b = [title(70, 52, "力乘时间，才决定撞得狠不狠", 19),
         sub(70, 74, "同样把球接住，手往后收一点，力就小很多——延长时间，动量变化不变。")]
    b.append(box(70, 120, 450, 160, ["硬接（时间短）", "动量在 0.01 秒内归零", "力 = 变化 ÷ 时间 → 很大", "手疼"], accent=RED, tsize=13.5, bsize=11.5, align="start"))
    b.append(box(550, 120, 440, 160, ["收手（时间长）", "同样的动量变化", "摊到 0.2 秒 → 力小二十倍", "不疼"], accent=TEAL, tsize=13.5, bsize=11.5, align="start"))
    b.append(T(70, 330, "两个都对的装置", 14, INK, "start", "h"))
    for i, (nm, d) in enumerate([("汽车安全气囊", "把人停下来的时间拉长"),
                                 ("跳远落地屈膝", "别让腿在 0.02 秒里停住"),
                                 ("包装里的气泡膜", "让冲击持续得久一点")]):
        b.append(badge(90, 372 + i * 44, i + 1, [RED, TEAL, GOLD][i], r=13))
        b.append(T(125, 368 + i * 44, nm, 12.5, INK, "start", "h"))
        b.append(T(125, 390 + i * 44, d, 11, INK2, "start"))
    out("f823_impulse", 1060, 500, b)


def f824_collision():
    b = [title(70, 52, "两种极端碰撞", 19),
         sub(70, 74, "粘在一起还是弹回去：动量都守恒，但动能的账不一样。")]
    b.append(box(70, 120, 450, 190, ["完全非弹性", "碰后粘在一起，同速前进", "动量守恒 ✓", "动能有一部分变成热和形变 ✗"], accent=RED, tsize=13, bsize=11.5, align="start"))
    b.append(box(550, 120, 440, 190, ["完全弹性", "碰后分开，总动能也守恒", "动量守恒 ✓", "动能守恒 ✓（理想化）"], accent=TEAL, tsize=13, bsize=11.5, align="start"))
    b.append(T(70, 350, "台球更接近后者，橡皮泥更接近前者。真实世界在中间。", 12.5, INK2, "start"))
    b.append(box(70, 385, 920, 70, ["守恒定律给的是「账必须平」，不是「结局唯一」——它圈定范围，不替你选结局。"], accent=GOLD, tsize=13, bsize=12, align="start"))
    out("f824_collision", 1060, 470, b)


# ---------------- 五 能量 ----------------
def f806_joule():
    b = [title(70, 52, "砝码下降，水温上升", 19),
         sub(70, 74, "1845 年，焦耳让下落的砝码带动桨叶搅水——热和功，原来是一本账。")]
    b.append(rect(300, 120, 24, 180, "#b8ae94", INK2, 3))
    b.append(rect(270, 120, 84, 40, CARD, INK2, 3, 1.6))
    b.append(T(312, 112, "砝码", 11, INK2, "middle"))
    b.append(alabel(340, 180, 340, 260, RED, 2.4, "下降"))
    b.append(line(312, 300, 312, 340, INK2, 2))
    b.append(curve(312, 340, 350, 360, 312, 392, INK2, 2))
    b.append(rect(230, 392, 300, 90, "none", INK2, 4, 2))
    b.append(poly([(232, 400), (528, 400), (510, 478), (250, 478)], "#dfe6e4", None))
    b.append(T(380, 430, "一桶水", 13, TEAL, "middle", "h"))
    b.append(T(380, 458, "温度上升 →", 11.5, RED, "middle"))
    b.append(box(570, 130, 420, 170, ["账的两端", "砝码失去的重力势能", "= 水得到的热（加一点点损耗）", "热不是一种物质，是能量的一种账目"], accent=RED, tsize=13, bsize=11, align="start"))
    out("f806_joule", 1060, 510, b)


def f807_ledger():
    b = [title(70, 52, "一本必须平的账", 19),
         sub(70, 74, "能量在几种形式之间搬家，总额不变——这本账赢了二百年的实验。")]
    forms = [("动能", "运动着的车", RED), ("势能", "举高的锤", TEAL),
             ("热能", "变热的水", GOLD), ("化学能", "烧掉的煤", RED)]
    for i, (nm, ex, c) in enumerate(forms):
        x = 80 + i * 240
        b.append(box(x, 120, 210, 100, [nm, ex], accent=c, tsize=14, bsize=11))
    b.append(curve(300, 170, 400, 240, 520, 170, INK3, 1.6))
    b.append(curve(560, 170, 660, 240, 780, 170, INK3, 1.6))
    b.append(curve(820, 170, 920, 240, 990, 170, INK3, 1.6))
    b.append(T(530, 236, "互相转换", 11, INK3, "middle"))
    b.append(box(70, 290, 920, 150, ["守恒的意思不是「不变」，是「总和不变」。",
                                     "一笔钱从左口袋到右口袋，口袋里的数变了，你身上的总数没变。",
                                     "物理里最有用的等式，往往是「支出 = 收入」这一句。"], accent=RED, tsize=13, bsize=11.5, align="start"))
    out("f807_ledger", 1060, 460, b)


def f825_potential():
    b = [title(70, 52, "高度可以存起来", 19),
         sub(70, 74, "把锤子举高，你存进去一份势能；松手，它换成动能落下来。")]
    b.append(line(100, 380, 700, 380, INK2, 2))
    for h, lab, col in [(310, "高：势能大", RED), (250, "中", TEAL), (190, "低：势能小", GOLD)]:
        b.append(rect(200, h, 90, 40, CARD, col, 3, 1.8))
        b.append(T(245, h + 26, lab, 10.5, col, "middle"))
    b.append(axisv(640, 380, 140, ticks=[190, 250, 310], labels=["低", "中", "高"]))
    b.append(alabel(320, 350, 320, 262, RED, 2.4, "落下"))
    b.append(box(750, 130, 240, 240, ["高度 → 势能", "速度 → 动能",
                                      "忽略摩擦时，", "两者加起来", "一直是个常数。"], accent=TEAL, tsize=12.5, bsize=11, align="start"))
    out("f825_potential", 1060, 440, b)


def f826_work():
    b = [title(70, 52, "功：一种可换算的转移", 19),
         sub(70, 74, "用力推一段距离，能量就从你身上转移到物体上——这个转移量叫功。")]
    b.append(rect(100, 230, 360, 90, CARD, INK2, 4, 1.8))
    b.append(T(280, 284, "箱子", 13, INK2, "middle", "h"))
    b.append(alabel(280, 210, 480, 210, RED, 3, "力 F"))
    b.append(alabel(280, 350, 480, 350, TEAL, 2.6, "位移 s"))
    b.append(box(510, 120, 470, 130, ["功 = 力 × 沿力方向的位移", "方向垂直时，这份力不做功", "单位：焦耳 J（和热的单位一样）"], accent=RED, tsize=13, bsize=11.5, align="start"))
    b.append(box(510, 270, 470, 130, ["提着箱子水平走：重力不做功", "（力和位移垂直）", "所以你会累，但箱子的能量没变——",
                                      "你的肌肉在内部空转消耗"], accent=TEAL, tsize=12.5, bsize=11, align="start"))
    out("f826_work", 1060, 440, b)


# ---------------- 六 对称 ----------------
def f808_noether():
    b = [title(70, 52, "三行对照：对称 → 守恒", 19),
         sub(70, 74, "诺特 1918 年证明：每一条连续对称，都对应一个守恒量。用法只要三行。")]
    rows = [("今天做 = 明天做", "时间平移对称", "能量守恒", RED),
            ("这里做 = 那里做", "空间平移对称", "动量守恒", TEAL),
            ("转个方向做", "旋转对称", "角动量守恒", GOLD)]
    hdr = [("能验的例子", 70, 300), ("对称的名字", 380, 250), ("换来的守恒", 650, 300)]
    for h, x, w in hdr:
        b.append(rect(x, 120, w, 44, SOFT, LINE, 3))
        b.append(T(x + w / 2, 150, h, 12.5, INK, "middle", "h"))
    for i, (a, bb, c, col) in enumerate(rows):
        y = 176 + i * 74
        b.append(box(70, y, 300, 64, [a], accent=col, tsize=12.5, bsize=12))
        b.append(box(380, y, 250, 64, [bb], accent=col, tsize=12.5, bsize=12))
        b.append(box(650, y, 300, 64, [c], accent=col, tsize=12.5, bsize=12))
        b.append(arrow(375, y + 32, 378, y + 32, INK3, 1.4))
    b.append(T(70, 424, "不推导，只做一件事：每次看到守恒，就问「背后是哪一种『怎么换都一样』」。", 11.5, INK3, "start"))
    out("f808_noether", 1060, 460, b)


def f827_symmetry():
    b = [title(70, 52, "什么是对称", 19),
         sub(70, 74, "对称不是「左右好看」，是「换一下，规律看不出你换过」。")]
    b.append(box(70, 120, 450, 160, ["看得见的对称", "左右脸、雪花、六边形", "换了以后图形重合", "眼睛能判断"], accent=TEAL, tsize=13.5, bsize=11.5, align="start"))
    b.append(box(550, 120, 440, 160, ["物理里的对称", "把整个实验挪到别处", "定律一个字都不用改", "要靠想，不靠看"], accent=RED, tsize=13.5, bsize=11.5, align="start"))
    b.append(T(70, 330, "一个试法", 14, INK, "start", "h"))
    b.append(T(82, 366, "把实验搬到月球去做：引力常数不同，结果当然不同——但 F = ma 的形式不变。", 12, INK2, "start"))
    b.append(T(82, 396, "不变的正是「形式」，而诺特定理说的对称，守的也是这个形式。", 12, INK2, "start"))
    out("f827_symmetry", 1060, 450, b)


def f828_nolocal():
    b = [title(70, 52, "守恒也有「管不着」的地方", 19),
         sub(70, 74, "诺特定理的前提是连续对称；离散的对称换不来守恒量。")]
    b.append(box(70, 120, 450, 180, ["连续对称 ✓", "时间挪一点点、空间挪一点点", "可以小到任意程度", "→ 有守恒量"], accent=TEAL, tsize=13.5, bsize=11.5, align="start"))
    b.append(box(550, 120, 440, 180, ["离散对称 ✗", "左右翻面、正反换号", "只能整步换，没有中间值", "→ 不保证守恒量"], accent=RED, tsize=13.5, bsize=11.5, align="start"))
    b.append(box(70, 330, 920, 100, ["一个具体的例子：一面镜子里的世界，物理定律也成立（左右对称）；",
                                     "但它换不来一条新的守恒定律——这条对称是「跳着换」的。"], accent=GOLD, tsize=12.5, bsize=11.5, align="start"))
    out("f828_nolocal", 1060, 460, b)


# ---------------- 七 场 ----------------
def f809_field():
    b = [title(70, 52, "隔着一张纸", 19),
         sub(70, 74, "磁铁没碰铁屑，铁屑却排出了花纹——中间那个「什么」，我们叫它场。")]
    b.append(rect(70, 120, 460, 260, CARD, LINE, 4))
    b.append(rect(250, 224, 100, 44, "#b8ae94", INK2, 4))
    b.append(T(300, 252, "磁铁", 11, INK2, "middle", "h"))
    for i, s in enumerate([-1, 1]):
        for j in range(4):
            r = 60 + j * 34
            yy = 246 + s * (r * 0.48)
            xx1 = 300 - r * 0.9; xx2 = 300 + r * 0.9
            b.append(curve(300, 246, xx1, yy, xx1 - 30, yy + s * 22, INK3, 1.2))
            b.append(curve(300, 246, xx2, yy, xx2 + 30, yy + s * 22, INK3, 1.2))
    b.append(T(300, 400, "铁屑自己排成线", 11.5, INK3, "middle"))
    b.append(box(570, 120, 420, 180, ["名字放在最后", "① 铁屑排出了花纹", "② 不需要碰，力就传过去了", "③ 给中间这个东西起名：场"], accent=RED, tsize=13, bsize=11.5, align="start"))
    b.append(box(570, 320, 420, 110, ["场不是比喻，是能算的：", "每一点写下一个数（或箭头），", "别的东西到了这里，按这个数受力。"], accent=TEAL, tsize=12.5, bsize=11, align="start"))
    out("f809_field", 1060, 460, b)


def f829_fieldlines():
    b = [title(70, 52, "场线怎么读", 19),
         sub(70, 74, "线的方向是力的方向，线的疏密是力的大小——一张图 encode 了两件事。")]
    b.append(dot(400, 280, 26, RED)); b.append(T(400, 326, "+", 18, RED, "middle", "h"))
    b.append(dot(760, 280, 26, TEAL)); b.append(T(760, 326, "−", 18, TEAL, "middle", "h"))
    for off in [-90, -45, 0, 45, 90]:
        b.append(curve(420, 280 + off * 0.1, 580, 280 + off, 740, 280 + off * 0.1, INK3, 1.6, marker="ar"))
    b.append(T(580, 150, "从 + 出发，到 − 结束", 12.5, INK2, "middle", "h"))
    b.append(box(70, 380, 920, 90, ["线越密，场越强。看两根线之间的间距，就能比较两处受力的大小。",
                                    "场线不是真的丝线，是给人看的记账方式。"], accent=RED, tsize=12.5, bsize=11.5, align="start"))
    out("f829_fieldlines", 1060, 480, b)


def f830_induction():
    b = [title(70, 52, "让磁场动起来", 19),
         sub(70, 74, "磁铁不动，线圈里没有电流；一插进去，指针就摆——发电机的全部秘密。")]
    b.append(rect(120, 180, 320, 100, "none", INK2, 8, 2))
    for i in range(5):
        b.append(ellipse(160 + i * 60, 230, 26, 48, "none", TEAL, 1.6))
    b.append(T(280, 150, "线圈", 12, TEAL, "middle", "h"))
    b.append(rect(430, 200, 90, 60, "#b8ae94", INK2, 4))
    b.append(T(475, 236, "磁铁", 11, INK2, "middle"))
    b.append(alabel(550, 230, 470, 230, RED, 2.6, "插入"))
    b.append(box(600, 120, 390, 160, ["静止：没有电流", "插入：有电流", "拔出：电流反向", "关键不是「有磁场」，", "是「磁场在变」"], accent=RED, tsize=12.5, bsize=11, align="start"))
    b.append(box(70, 330, 500, 110, ["这一条后来直接变成了发电机：", "烧煤、水流、风——都是让线圈和磁场相对动起来。"], accent=TEAL, tsize=12.5, bsize=11.5, align="start"))
    out("f830_induction", 1060, 460, b)


def f831_maxwell():
    b = [title(70, 52, "四个方程，跑出一道光", 19),
         sub(70, 74, "电生磁、磁生电，两个效应轮流发生——电磁波自己就能往前跑。")]
    items = [("变化的电场", "生出磁场", RED), ("变化的磁场", "生出电场", TEAL)]
    for i, (a, bb, c) in enumerate(items):
        x = 90 + i * 400
        b.append(box(x, 120, 300, 100, [a], accent=c, tsize=14, bsize=12))
        b.append(arrow(x + 150, 226, x + 150, 262, INK3, 2))
        b.append(box(x, 268, 300, 80, ["→ " + bb], accent=c, tsize=13, bsize=12))
    b.append(curve(410, 160, 500, 200, 590, 160, GOLD, 2))
    # 画一条传播的波
    pts = [(70 + i * 18, 420 - 26 * math.sin(i * 0.5)) for i in range(52)]
    b.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="2.6"/>' %
             (" ".join("%s,%s" % p for p in pts), GOLD))
    b.append(arrow(200, 420, 990, 420, INK3, 1.4))
    b.append(T(530, 388, "光就是一种电磁波（算出来的速度 = 量出来的光速）", 12, GOLD, "middle", "h"))
    out("f831_maxwell", 1060, 470, b)


# ---------------- 八 相对论 ----------------
def f810_twoclock():
    b = [title(70, 52, "两只钟，飞了整整一圈", 19),
         sub(70, 74, "1971 年，四只铯钟坐飞机绕地球：与地面钟相比，一个慢 59 纳秒，一个快 273 纳秒。")]
    b.append(box(70, 130, 430, 150, ["向东飞（顺着地球转）", "慢了 59 纳秒", "速度效应 + 高度效应一起算"], accent=RED, tsize=13, bsize=11.5, align="start"))
    b.append(box(560, 130, 430, 150, ["向西飞（逆着地球转）", "快了 273 纳秒", "速度更小，高度效应占上风"], accent=TEAL, tsize=13, bsize=11.5, align="start"))
    b.append(T(70, 320, "关键不是「玄」，是数对得上", 14, INK, "start", "h"))
    b.append(T(82, 354, "狭义相对论算「动得快 → 钟慢」；广义相对论算「高处 → 钟快」。", 12, INK2, "start"))
    b.append(T(82, 384, "两笔账一起写，才得到 +273 / −59 这两个和实验一致的数。", 12, INK2, "start"))
    out("f810_twoclock", 1060, 430, b)


def f811_gps():
    b = [title(70, 52, "一天 38 微秒", 19),
         sub(70, 74, "导航卫星上的钟比地面快约 38 微秒/天；不校正，定位每天偏 11 公里。")]
    b.append(box(70, 120, 450, 160, ["卫星在 2 万公里高空", "引力更弱 → 钟每天快 45 微秒", "飞得快 → 钟每天慢 7 微秒", "净快 38 微秒"], accent=TEAL, tsize=12.5, bsize=11, align="start"))
    b.append(box(550, 120, 440, 160, ["不校正会怎样", "信号以光速跑", "38 微秒 × 30 万公里/秒", "≈ 11 公里 / 天"], accent=RED, tsize=12.5, bsize=11, align="start"))
    b.append(box(70, 320, 920, 120, ["GPS 是相对论每天在上班的证据",
                                      "如果没有这两条修正，导航第一天还能用，一周后就完全不能用了。",
                                      "这是全书最实在的一句：『抽象的物理』其实在你口袋里。"], accent=GOLD, tsize=13, bsize=11.5, align="start"))
    out("f811_gps", 1060, 460, b)


def f832_mercury():
    b = [title(70, 52, "每百年多转 43 角秒", 19),
         sub(70, 74, "牛顿的账，只在离太阳最近的那颗行星上，差了一点点。")]
    b.append(dot(530, 280, 34, GOLD)); b.append(T(530, 326, "太阳", 12, INK2, "middle", "h"))
    b.append(ellipse(530, 280, 190, 110, "none", INK3, 1.6, dash="5 5"))
    b.append(ellipse(530, 280, 196, 114, "none", RED, 2, dash=None))
    b.append(dot(720, 280, 10, RED)); b.append(T(748, 270, "水星近日点", 11, RED, "start"))
    b.append(T(250, 200, "虚线：牛顿算出的轨道", 11, INK3, "start"))
    b.append(T(250, 226, "实线：实际多进动一点点", 11, RED, "start"))
    b.append(box(70, 380, 920, 90, ["1 角秒 = 1/3600 度。43 角秒/百年很小，但牛顿定律算出来是 0。",
                                    "差一点点，比差很多更麻烦——它说明理论少了一项，而不是错了。"],
                 accent=RED, tsize=12.5, bsize=11.5, align="start"))
    out("f832_mercury", 1060, 480, b)


def f833_lightclock():
    b = [title(70, 52, "一只用光走的钟", 19),
         sub(70, 74, "光在两面镜子之间来回一次算一「滴」；钟一运动，这一滴就变长。")]
    for x0, lab, moving in [(90, "静止的钟", False), (600, "飞过的钟", True)]:
        b.append(rect(x0, 120, 380, 220, CARD, LINE, 4))
        b.append(T(x0 + 190, 148, lab, 13, INK, "middle", "h"))
        b.append(line(x0 + 100, 180, x0 + 280, 180, INK2, 3))
        b.append(line(x0 + 100, 300, x0 + 280, 300, INK2, 3))
        if not moving:
            b.append(line(x0 + 190, 180, x0 + 190, 300, RED, 2.2))
            b.append(arrow(x0 + 190, 250, x0 + 190, 200, RED, 2))
        else:
            b.append(line(x0 + 140, 180, x0 + 250, 300, RED, 2.2))
            b.append(arrow(x0 + 200, 250, x0 + 238, 200, RED, 2))
            b.append(T(x0 + 190, 320, "斜线更长 → 一滴更久", 10.5, RED, "middle"))
    b.append(box(70, 370, 920, 90, ["光速对谁都一样，这是唯一的前提。",
                                    "要让「斜着走的光」仍然是那个速度，钟就必须走得慢一点。"], accent=TEAL, tsize=13, bsize=11.5, align="start"))
    out("f833_lightclock", 1060, 470, b)


def f834_time():
    b = [title(70, 52, "两套理论，各管一截", 19),
         sub(70, 74, "狭义管「动得快」，广义管「引力强」——它们在各自的地方都对。")]
    b.append(box(70, 120, 450, 190, ["狭义相对论 · 1905", "前提：光速不变、惯性系等价", "结论：动得快 → 钟慢、尺短", "适用：没有引力或引力可忽略"], accent=RED, tsize=13, bsize=11.5, align="start"))
    b.append(box(550, 120, 440, 190, ["广义相对论 · 1915", "前提：自由落体就是惯性运动", "结论：引力 = 时空的几何", "适用：连引力一起算"], accent=TEAL, tsize=13, bsize=11.5, align="start"))
    b.append(box(70, 345, 920, 105, ["不是「牛顿错了」，是「牛顿的账在低速弱引力下够用」。",
                                     "新理论把旧理论收进自己里面：速度一小、引力一弱，方程就退回牛顿那一条。"], accent=GOLD, tsize=12.5, bsize=11.5, align="start"))
    out("f834_time", 1060, 470, b)


def f835_timeline():
    b = [title(70, 52, "三百年，一条线", 19),
         sub(70, 74, "从斜面到 GPS：每一次都是「账对不上 → 改规则 → 账又平了」。")]
    nodes = [(1638, "伽利略斜面", RED), (1687, "牛顿三定律", TEAL),
             (1845, "焦耳热量账", GOLD), (1865, "麦克斯韦方程", RED),
             (1915, "诺特 / 广义相对论", TEAL), (1971, "飞机上的钟", GOLD),
             (1978, "GPS 启用", RED)]
    axis(90, 200, 1000, stroke=INK2)
    for i, (yr, nm, c) in enumerate(nodes):
        x = 110 + i * 145
        b.append(dot(x, 200, 6, c))
        b.append(T(x, 172, str(yr), 11, INK3, "middle"))
        b.append(T(x, 232, nm, 10.5, c, "middle"))
    b.append(box(70, 300, 920, 150, ["一条贯穿的线索：先学会量（长度、时间、质量），",
                                     "再找到不用管的量（动量、能量），",
                                     "再问这些不变量从哪来（对称），",
                                     "最后发现账本的精度有边界——而边界本身也能算出来。"], accent=TEAL, tsize=12.5, bsize=11.5, align="start"))
    out("f835_timeline", 1060, 470, b)


def f836_reading():
    b = [title(70, 52, "读完以后读什么", 19),
         sub(70, 74, "八本延伸读物：前两本可以随手翻，后两本要一支笔。")]
    books = [("《物理学的进化》", "爱因斯坦 / 因费尔德", "最短的一本物理史"),
             ("《时间简史》", "霍金", "挑着读，别被黑洞绕住"),
             ("《费曼物理学讲义》第一卷", "费曼", "讲「为什么」最会"),
             ("《力学与理论力学》", "梁昆淼", "第一本正式的力学教材"),
             ("《普通物理学》", "程守洙", "查公式和例题"),
             ("《上帝掷骰子吗》", "曹天元", "量子那本的课外读物"),
             ("《从一到无穷大》", "伽莫夫", "物理 + 数学 + 天文"),
             ("《物理学基础》", "哈里德", "当工具书用")]
    for i, (nm, au, note) in enumerate(books):
        col = i % 2
        x = 70 + col * 500
        y = 112 + (i // 2) * 84
        b.append(box(x, y, 470, 72, [nm + " · " + au, note], accent=[RED, TEAL, GOLD][i % 3], tsize=12.5, bsize=11, align="start"))
    out("f836_reading", 1060, 480, b)


ALL = [f801_feather, f802_incline, f803_inertia, f804_skaters, f805_billiards,
       f806_joule, f807_ledger, f808_noether, f809_field, f810_twoclock, f811_gps,
       f812_waterclock, f902_boring, f814_galileo, f815_falling, f816_airtrack,
       f817_newton1, f818_frames, f819_forcepair, f820_normal, f821_tension,
       f822_momentum, f823_impulse, f824_collision, f825_potential, f826_work,
       f827_symmetry, f828_nolocal, f829_fieldlines, f830_induction, f831_maxwell,
       f832_mercury, f833_lightclock, f834_time, f835_timeline, f836_reading]

if __name__ == "__main__":
    print("物理卷上：%d 张" % len(ALL))
    for f in ALL:
        f()
