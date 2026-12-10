# -*- coding: utf-8 -*-
"""figs_math1.py — 数学卷上《1+1 为什么等于 2？》全部插图（f501—f536）"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import svgkit as _sk
from svgkit import (svg, T, line, arrow, curve, box, chip, dot, title, sub, wrap,
                    axis, axisv, grid, bracket, badge)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "math1-kids", "assets")
os.makedirs(A, exist_ok=True)

PAPER = "#f3f2ec"
INK = "#1b1a17"
INK2 = "#4a463f"
INK3 = "#8a8478"
RED = "#2f3d63"
TEAL = "#8a5a2b"
GOLD = "#4a6b5a"
LINE = "#d5d3c8"
CARD = "#faf9f3"
SOFT = "#e7e3d6"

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


PRIMES = set()
for _n in range(2, 101):
    if all(_n % _d for _d in range(2, int(_n ** .5) + 1)):
        PRIMES.add(_n)


# ---------------- 序 · 一加一，真的要证明吗 ----------------
def f501_endless():
    """全书地图：自然 → 整 → 有理 → 实 → 超限"""
    b = [title(70, 52, "数轴的尽头", 19),
         sub(70, 74, "全书地图。每往下一层，都要补上一个缺口；补到最下面，缺口还在，只是换了一种缺法。")]
    rows = [("自然数", "1 2 3 4 …", "从这里开始：数得完，一个一个数", GOLD),
            ("整数", "… −2 −1 0 1 2 …", "减法出了洞：3 − 5 不在里面", TEAL),
            ("有理数", "1/2 · 3/4 · −7/5 …", "除法出了洞：正方形对角线量不出来", RED),
            ("实数", "√2 · π · e …", "开方出了洞：x² = 2 没有分数解", TEAL),
            ("超限数", "ℵ₀ · ℵ₁ · …", "「全体自然数」本身成了一个新的数", RED)]
    for i, (nm, eg, gap, col) in enumerate(rows):
        y = 118 + i * 84
        b.append(box(70, y, 216, 62, [nm, eg], accent=col, tsize=14.5, bsize=11.5, align="start"))
        b.append(line(306, y + 31, 600, y + 31, LINE, 1.6))
        for k in range(7):
            b.append(dot(306 + k * 46, y + 31, 2.6, INK3, op=".5"))
        b.append(T(620, y + 36, gap, 11.5, INK2, "start"))
        if i < 4:
            b.append(arrow(178, y + 62, 178, y + 80, INK3, 1.3))
    b.append(line(70, 566, 990, 566, LINE, 1))
    b.append(T(70, 590, "第一章到第三章走下面三层（构造），第四章到第六章问「凭什么」（确定），第七章到第八章走到最边上（无穷）。", 11.5, INK3, "start"))
    out("f501_endless", 1060, 610, b)


# ---------------- 一 · 数出来的，还是数出来的 ----------------
def f502_herdsman():
    """一一对应：四头牛 ↔ 四个结"""
    b = [title(70, 52, "一一对应", 19),
         sub(70, 74, "牧人不会写「四」这个字，但他每天傍晚都数得清牛少没少。数不是符号，是配对。")]
    ys = [150, 222, 294, 366]
    b.append(line(800, 120, 800, 420, TEAL, 2.6))
    for i, y in enumerate(ys):
        b.append('<ellipse cx="176" cy="%d" rx="44" ry="24" fill="%s" stroke="%s" stroke-width="1.4"/>'
                 % (y, CARD, INK3))
        b.append('<circle cx="226" cy="%d" r="14" fill="%s" stroke="%s" stroke-width="1.4"/>'
                 % (y - 20, CARD, INK3))
        b.append(line(226, y - 34, 240, y - 44, INK3, 1.4))
        b.append(line(152, y + 24, 152, y + 44, INK3, 1.6))
        b.append(line(200, y + 24, 200, y + 44, INK3, 1.6))
        b.append(line(250, y, 788, y, INK3, 1.1, dash="4 5"))
        b.append('<circle cx="800" cy="%d" r="8" fill="%s"/>' % (y, TEAL))
        b.append(T(830, y + 5, "第 %d 个结" % (i + 1), 11.5, INK3, "start"))
    b.append(T(176, 440, "四头牛", 13, INK, "middle", "h"))
    b.append(T(800, 440, "四个结", 13, INK, "middle", "h"))
    b.append(box(70, 470, 920, 66, ["关键不在「四」这个字，在那条一对一的线",
                                     "明天多一头牛，就多打一个结。结和牛之间没有名字，只有一条线——这条线才是数。"],
                 accent=RED, tsize=13, bsize=11.5))
    out("f502_herdsman", 1060, 560, b)


def f512_tally():
    """刻痕：一组五个，没有零，没有位值"""
    b = [title(70, 52, "刻在骨头上的数", 19),
         sub(70, 74, "在山顶洞的骨片、周原的甲骨、印加人的奇普上，人先会「记」，很久以后才会「算」。")]
    for g in range(3):
        x0 = 96 + g * 118
        for k in range(4):
            x = x0 + k * 17
            b.append(line(x, 140, x, 258, INK2, 2.4))
        b.append(line(x0 - 6, 244, x0 + 3 * 17 + 6, 154, RED, 2.4))
    b.append(T(96, 292, "一组五道痕，三组就是十五。要再加一个，只能在后面再开一组。", 12, INK2, "start"))
    # 右：位值
    b.append(line(520, 120, 520, 300, LINE, 1.2))
    b.append(T(560, 140, "换一种写法", 13.5, INK, "start", "h"))
    for i, (v, lab) in enumerate([("1", "十位"), ("5", "个位")]):
        b.append(T(580 + i * 90, 236, v, 54, RED if i == 0 else INK, "middle", "h"))
        b.append(T(580 + i * 90, 268, lab, 11, INK3, "middle"))
    b.append(T(700, 200, "=", 26, INK3, "middle"))
    b.append(T(760, 236, "15", 40, INK, "middle", "h"))
    b.append(box(70, 330, 920, 120, ["两种写法的差别，不在符号，在位置有没有意义",
                                     "刻痕：第几道痕在哪里都一样，一道痕就是一个，位置不携带信息。多一个就多一道。",
                                     "位值：同一个「1」，写在左边是十，写在右边是一。位置本身开始携带信息。",
                                     "有了位置，才有可能出现「零」——因为总得有个位置表示「这层是空的」。"],
                 accent=GOLD, tsize=13, bsize=11.5, align="start"))
    out("f512_tally", 1060, 470, b)


def f513_roman():
    """罗马数字为什么算不快"""
    b = [title(70, 52, "字母数不出来", 19),
         sub(70, 74, "罗马数字能记，能算得慢。差的那一步，不是聪明不聪明，是有没有「位置」。")]
    b.append(box(70, 110, 430, 150, ["3888 的罗马写法", "M M M D C C C L X X X V I I I", "十五个字母，每个字母值多少要背下来"],
                 accent=TEAL, tsize=13.5, bsize=12, align="start"))
    b.append(box(560, 110, 430, 150, ["3888 的位值写法", "3 8 8 8", "四个符号，位置决定大小"],
                 accent=RED, tsize=13.5, bsize=12, align="start"))
    b.append(T(70, 320, "乘一个数试试：3888 × 3", 13.5, INK, "start", "h"))
    b.append(box(70, 340, 430, 110, ["罗马写法没法列竖式", "先把 MMMDCCCLXXXVIII 抄三遍，", "再把十五个字母一个个合起来、进位"],
                 tsize=12.5, bsize=11.5, align="start"))
    b.append(box(560, 340, 430, 110, ["位值写法：从右往左，一位一位乘", "8×3=24 写 4 进 2；8×3+2=26 写 6 进 2；", "8×3+2=26 写 6 进 2；3×3+2=11 → 11664"],
                 tsize=12.5, bsize=11.5, align="start"))
    b.append(arrow(500, 385, 560, 385, GOLD, 1.8, marker="ag"))
    b.append(T(70, 492, "竖式不是一种「算得快的小窍门」，它是位置写法的直接后果。没有位置，就没有竖式。", 11.5, INK3, "start"))
    out("f513_roman", 1060, 520, b)


def f514_place():
    """1024：十块一捆"""
    b = [title(70, 52, "十块一捆", 19),
         sub(70, 74, "位值是怎么长出来的：凑够十个，捆成一捆，往左挪一格。挪到哪一格，那一格就叫什么。")]
    cols = [("千", 1, 130), ("百", 0, 250), ("十", 2, 370), ("个", 4, 490)]
    for lab, n, x in cols:
        b.append(rect(x, 108, 96, 40, SOFT, LINE))
        b.append(T(x + 48, 134, lab, 13, INK2, "middle", "h"))
        b.append(T(x + 48, 190, str(n), 30, RED if n else INK3, "middle", "h"))
        for k in range(min(n, 4)):
            b.append(rect(x + 8 + (k % 2) * 42, 214 + (k // 2) * 42, 36, 36, CARD, INK3))
    b.append(T(560, 190, "=", 26, INK3, "middle"))
    b.append(T(640, 190, "1024", 34, INK, "middle", "h"))
    b.append(T(560, 232, "一千零二十四", 12, INK3, "middle"))
    b.append(box(70, 310, 300, 100, ["个位凑到十", "十个一 → 一捆，写进十位"],
                 accent=TEAL, tsize=13, bsize=11.5, align="start"))
    b.append(box(390, 310, 300, 100, ["十位凑到十", "十捆 → 一大捆，写进百位"],
                 accent=TEAL, tsize=13, bsize=11.5, align="start"))
    b.append(box(710, 310, 280, 100, ["百位凑到十", "一百位空空的那个 0，也必须写出来"],
                 accent=RED, tsize=13, bsize=11.5, align="start"))
    b.append(T(70, 452, "「零」不是一个「什么都没有」的符号，是一个占位符：它说「这一格我数过了，是空的，别把后面往上挪」。", 11.5, INK3, "start"))
    out("f514_place", 1060, 480, b)


# ---------------- 二 · 有些数分不开 ----------------
def f503_sieve():
    """埃拉托色尼的筛"""
    b = [title(70, 52, "筛子", 19),
         sub(70, 74, "把 2 的倍数划掉，把 3 的倍数划掉，把 5 的倍数划掉……划到 10，1 到 100 里剩下的就都是素数了。")]
    cell = 42

    def paint(i, j):
        n = j * 10 + i + 1
        if n == 1:
            return "#ded9c8"
        return CARD if n in PRIMES else "#e9e5d8"

    b.append(grid(96, 120, cell, 10, 10, paint=paint))
    for j in range(10):
        for i in range(10):
            n = j * 10 + i + 1
            if n in PRIMES:
                b.append(T(96 + i * cell + cell / 2, 120 + j * cell + cell / 2 + 4, str(n), 10.5, RED, "middle", "h"))
            else:
                b.append(T(96 + i * cell + cell / 2, 120 + j * cell + cell / 2 + 4, str(n), 10.5, "#a9a294", "middle"))
    # 右：说明
    x = 590
    b.append(T(x, 140, "划掉的顺序", 13.5, INK, "start", "h"))
    steps = [("2", "划掉所有偶数（除了 2）", "50 个"),
             ("3", "划掉 3 的倍数", "33 个"),
             ("5", "划掉 5 的倍数", "20 个"),
             ("7", "划掉 7 的倍数", "14 个"),
             ("11", "11² = 121 > 100，停", "不必再划")]
    for i, (p, d, c) in enumerate(steps):
        y = 176 + i * 62
        b.append(badge(x + 14, y, p, TEAL if i < 4 else INK3))
        b.append(T(x + 38, y - 2, d, 11.5, INK2, "start"))
        b.append(T(x + 38, y + 16, c, 10.5, INK3, "start"))
    b.append(rect(x, 490, 400, 88, CARD, LINE))
    b.append(T(x + 16, 516, "100 以内：25 个素数", 12.5, RED, "start", "h"))
    b.append(T(x + 16, 540, "越往后越稀，但一直有——第二章要证这一点。", 11, INK2, "start"))
    b.append(T(x + 16, 562, "这一点没有人能「验完」，只能证。", 11, INK3, "start"))
    out("f503_sieve", 1060, 620, b)


def f515_factor():
    """6 = 2×3，7 拆不动"""
    b = [title(70, 52, "拆得开，和拆不开", 19),
         sub(70, 74, "把一堆方块摆成长方形。摆法不止一种，说明这个数能拆；只有一排，说明拆不动。")]
    u = 15

    def blocks(x, y, m, n, col):
        o = []
        for j in range(n):
            for i in range(m):
                o.append(rect(x + i * u, y + j * u, u - 2, u - 2, col, None, 1.5))
        return o

    b += blocks(96, 120, 2, 3, SOFT)
    b.append(T(96, 200, "6 = 2 × 3", 12.5, INK2, "start", "h"))
    b += blocks(96, 236, 1, 6, SOFT)
    b.append(T(96, 350, "6 = 1 × 6", 12.5, INK2, "start", "h"))
    b.append(T(96, 392, "两种摆法：能拆。", 11.5, INK3, "start"))

    b += blocks(330, 120, 1, 7, "#eee7d2")
    b.append(T(330, 262, "7 = 1 × 7", 12.5, INK2, "start", "h"))
    b.append(T(330, 288, "只有一排。", 11.5, RED, "start", "h"))
    b.append(T(330, 310, "七个方块，除了拉成一排，", 11, INK3, "start"))
    b.append(T(330, 328, "摆不出任何别的长方形。", 11, INK3, "start"))

    # 12 的摆法
    b.append(T(560, 140, "12：三种摆法", 13.5, INK, "start", "h"))
    for i, (m, n) in enumerate([(1, 12), (2, 6), (3, 4)]):
        x = 560 + i * 140
        b += blocks(x, 160, m, n, SOFT)
        b.append(T(x, 160 + n * u + 18, "%d × %d" % (m, n), 11.5, INK2, "start"))
    b.append(T(560, 400, "摆法越多，说明能拆的方式越多；摆法只有一种，说明拆不动。", 11, INK3, "start"))
    b.append(box(70, 430, 920, 78, ["这叫「约数」：能整除它的那些数",
                                     "素数的定义不是「很特别」，是「除了 1 和它自己，没有别人能整除它」。这是一句否定的话。"],
                 accent=RED, tsize=13, bsize=11.5, align="start"))
    out("f515_factor", 1060, 530, b)


def f516_gap():
    """每 100 个数里还剩几个素数"""
    b = [title(70, 52, "越来越稀，但一直有", 19),
         sub(70, 74, "把 1 到 1000 分成十段，数每一段里有多少个素数。阶梯在往下走，但没有落到 0。")]
    counts = [25, 21, 16, 16, 17, 14, 16, 14, 15, 14]
    x0, y0, w, gap = 120, 420, 62, 22
    b.append(axis(x0 - 30, y0, x0 + 10 * (w + gap) + 30, stroke=INK2))
    # 刻度线对着真实高度：25 → 260px、20 → 208、10 → 104、0 → 轴底
    b.append(axisv(x0 - 30, y0, 160, ticks=[160, 212, 316, 420], labels=["25", "20", "10", "0"]))
    for i, c in enumerate(counts):
        h = c * 10.4
        x = x0 + i * (w + gap)
        b.append(rect(x, y0 - h, w, h, "#e3ddc9" if i else "#d9d2ba", None, 2))
        b.append(T(x + w / 2, y0 - h - 8, str(c), 11, INK2, "middle", "h"))
        b.append(T(x + w / 2, y0 + 18, "%d" % (i * 100 + 1), 10, INK3, "middle"))
    b.append(T(x0 + 10 * (w + gap) / 2, y0 + 44, "区间起点（每段 100 个数）", 10.5, INK3, "middle"))
    b.append(T(70, 100, "十段里素数个数", 13.5, INK, "start", "h"))
    b.append(T(70, 500, "从 25 掉到 14，掉了将近一半。如果按这个速度掉下去，总有一段落 0——", 11.5, INK2, "start"))
    b.append(T(70, 524, "但它没有。欧几里得在两千三百年前就证明了：它永远不落 0（见下页）。", 11.5, RED, "start"))
    b.append(T(70, 552, "「越来越少」和「会没有」是两句不同的话。这句区别，是数学里最常被混淆的一句。", 11, INK3, "start"))
    out("f516_gap", 1060, 578, b)


def f517_euclid():
    """素数无穷：四步"""
    b = [title(70, 52, "素数有无穷多个", 19),
         sub(70, 74, "这是全书三次完整证明的第一处。它短到可以背下来，但值得一步一步看清每步在干什么。")]
    steps = [("假设", "素数只有有限个：p₁, p₂, …, pₙ。", "这是反证法的开始：先把要证的事否定掉。"),
             ("造一个数", "N = p₁ × p₂ × … × pₙ + 1", "用已有的全部素数造一个新数，加一。"),
             ("看余数", "任何一个 pᵢ 去除 N，都余 1。", "所以 N 不被任何已知素数整除。"),
             ("矛盾", "那 N 要么自己就是素数，要么有一个新素数因子。", "两种情形都超出「只有这 n 个」的假设。")]
    for i, (h, f, note) in enumerate(steps):
        y = 112 + i * 96
        b.append(badge(96, y + 26, i + 1, RED if i == 3 else TEAL, r=15))
        b.append(box(130, y, 520, 76, [h, f], accent=RED if i == 3 else TEAL, tsize=13, bsize=11.5, align="start"))
        b.append(T(670, y + 30, note, 11, INK3, "start"))
        if i < 3:
            b.append(arrow(390, y + 76, 390, y + 94, INK3, 1.3))
    b.append(box(70, 500, 920, 68, ["为什么它非要有力",
                                     "它没有去检查任何一个具体的数，它把「有限个」这件事本身用掉了——这就是反证法的形状。"],
                 accent=GOLD, tsize=13, bsize=11.5, align="start"))
    out("f517_euclid", 1060, 590, b)


# ---------------- 三 · 除完之后，剩下什么 ----------------
def f504_clock():
    """钟面上的加法"""
    b = [title(70, 52, "5 + 9 = 2", 19),
         sub(70, 74, "在一只只有十二个位置的钟上，走 9 格之后落在 2。这不是算错了，是「位置不够，绕回去了」。")]
    cx, cy, r = 330, 300, 168
    b.append('<circle cx="%d" cy="%d" r="%d" fill="%s" stroke="%s" stroke-width="1.6"/>' % (cx, cy, r, CARD, INK3))
    for k in range(12):
        a = math.radians(-90 + k * 30)
        x = cx + (r - 26) * math.cos(a)
        y = cy + (r - 26) * math.sin(a)
        lab = 12 if k == 0 else k
        b.append(T(x, y + 6, str(lab), 15, INK2, "middle", "h"))
        b.append(dot(cx + (r - 4) * math.cos(a), cy + (r - 4) * math.sin(a), 2.4, INK3))
    # 从 5 出发，顺时针走 9 格落到 2
    a0 = math.radians(-90 + 5 * 30)
    a1 = math.radians(-90 + 2 * 30)
    b.append('<path d="M%s,%s A%s,%s 0 1 1 %s,%s" fill="none" stroke="%s" stroke-width="3" marker-end="url(#ar)"/>'
             % (cx + (r - 52) * math.cos(a0), cy + (r - 52) * math.sin(a0), r - 52, r - 52,
                cx + (r - 52) * math.cos(a1), cy + (r - 52) * math.sin(a1), RED))
    b.append(T(cx + 6, cy - 78, "顺时针 9 格", 10.5, RED, "start"))
    b.append(dot(cx + (r - 52) * math.cos(a0), cy + (r - 52) * math.sin(a0), 8, RED))
    b.append(dot(cx + (r - 52) * math.cos(a1), cy + (r - 52) * math.sin(a1), 8, TEAL))
    b.append(T(560, 130, "5 + 9：分两步看", 13.5, INK, "start", "h"))
    lines = [("5 + 9 = 14", "普通加法：14 在钟面上不存在"),
             ("14 − 12 = 2", "超出十二个位置，就减一轮"),
             ("写作 14 ≡ 2 (mod 12)", "读作「14 和 2 对 12 同余」")]
    for i, (f, d) in enumerate(lines):
        y = 172 + i * 60
        b.append(T(560, y, f, 12.5, INK2 if i < 2 else RED, "start", "h"))
        b.append(T(560, y + 20, d, 11, INK3, "start"))
    b.append(rect(560, 352, 420, 132, CARD, LINE))
    b.append(T(576, 378, "同样的「绕回去」，换个容器就换个名字", 11.5, INK, "start", "h"))
    for i, (w, d) in enumerate([("钟面", "12 个位置：5 + 9 → 2"),
                                ("星期", "7 个位置：今天 + 100 天 → 周几"),
                                ("末位", "10 个位置：只看最后一位")]):
        b.append(T(576, 402 + i * 26, "· " + w, 11, INK2, "start"))
        b.append(T(650, 402 + i * 26, d, 11, INK3, "start"))
    b.append(T(70, 500, "一个容器里有几个位置，就叫模几。模 12 的容器里，13 和 1 是同一个位置。", 11.5, INK3, "start"))
    out("f504_clock", 1060, 520, b)


def f511_checkdigit():
    """校验位：同余天天在上班"""
    b = [title(70, 52, "一位校验位", 19),
         sub(70, 74, "身份证最后一位、书号最后一位、银行卡里那一位——都是同余在做一件很朴素的事：看看有没有抄错。")]
    digits = ["1", "1", "0", "1", "0", "5", "1", "9", "4", "9", "0", "8", "2", "3", "1", "1", "2"]
    weights = ["7", "9", "10", "5", "8", "4", "2", "1", "6", "3", "7", "9", "10", "5", "8", "4", "2"]
    b.append(T(70, 120, "前十七位，每位乘一个固定的数", 12.5, INK, "start", "h"))
    for i, d in enumerate(digits):
        x = 70 + i * 42
        b.append(rect(x, 134, 36, 36, CARD, LINE))
        b.append(T(x + 18, 158, d, 14, INK, "middle", "h"))
        b.append(T(x + 18, 190, "×" + weights[i], 9.5, INK3, "middle"))
    b.append(T(70, 236, "十七个乘积加起来，除以 11，看余几；余几就取几，余 10 就写 X。", 11.5, INK2, "start"))
    b.append(box(70, 258, 440, 92, ["为什么要「除 11」", "11 是素数：抄错一位、或者相邻两位写反，", "余数几乎一定会变。除以 10 就抓不住写反。"],
                 accent=RED, tsize=13, bsize=11.5, align="start"))
    b.append(box(540, 258, 450, 92, ["这是同余，不是「神奇的公式」", "它只是问了一句：这个数在模 11 的容器里，", "落在第几个位置。位置不对，就报警。"],
                 accent=TEAL, tsize=13, bsize=11.5, align="start"))
    b.append(T(70, 392, "还有别处：ISBN 用模 11，银行卡用模 10（Luhn），二维码用多项式除法。", 11.5, INK3, "start"))
    b.append(T(70, 414, "它们全都不「懂」内容，只检查形状对不对——这正是同余能做的全部，也是它够用的原因。", 11.5, INK3, "start"))
    out("f511_checkdigit", 1060, 440, b)


def f518_calendar():
    """星期：模 7"""
    b = [title(70, 52, "一百天以后是周几", 19),
         sub(70, 74, "七个位置，转一圈回到原地。遇到「几天以后」「几年以后」「第几次」，先问：模几？")]
    cx, cy, r = 260, 260, 108
    days = ["一", "二", "三", "四", "五", "六", "日"]
    for k in range(7):
        a = math.radians(-90 + k * (360 / 7))
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        fill = RED if k == 2 else CARD
        b.append('<circle cx="%s" cy="%s" r="22" fill="%s" stroke="%s" stroke-width="1.4"/>'
                 % (x, y, fill, INK3))
        b.append(T(x, y + 5, days[k], 13, CARD if k == 2 else INK2, "middle", "h"))
    b.append('<circle cx="%d" cy="%d" r="%d" fill="none" stroke="%s" stroke-width="1" stroke-dasharray="4 5"/>'
             % (cx, cy, r, LINE))
    b.append(T(cx, cy - 6, "今天", 11.5, INK3, "middle"))
    b.append(T(cx, cy + 14, "周三", 14, RED, "middle", "h"))
    b.append(badge(430, 130, "+100", GOLD, r=17))
    b.append(T(456, 136, "天后", 12, INK2, "start"))
    b.append(box(430, 170, 540, 96, ["100 ÷ 7 = 14 余 2",
                                      "十四圈整圈不管它，只看剩下的两步：",
                                      "周三往后走两天 → 周五"],
                 accent=RED, tsize=13.5, bsize=12, align="start"))
    b.append(box(430, 288, 540, 86, ["为什么整圈可以不管", "七个位置，走七步回到原处；走十四步、七十步，",
                                      "也都回到原处。所以只有余数带走的那几步算数。"],
                 tsize=12.5, bsize=11.5, align="start"))
    b.append(T(70, 430, "换一个容器，问题长得一模一样：模 12 是钟，模 7 是星期，模 10 是末位数字。", 11.5, INK3, "start"))
    out("f518_calendar", 1060, 460, b)


def f519_mod7():
    """模 7 的加法表：一个闭环"""
    b = [title(70, 52, "七乘七的一张表", 19),
         sub(70, 74, "模 7 的加法表：每一格写的是「两个数相加，再绕回 0 到 6」。你会发现整张表都在 0—6 里打转。")]
    cell = 56
    for j in range(8):
        for i in range(8):
            x, y = 110 + i * cell, 110 + j * cell
            if i == 0 and j == 0:
                b.append(rect(x, y, cell, cell, SOFT, LINE))
                b.append(T(x + cell / 2, y + cell / 2 + 5, "+", 14, INK2, "middle", "h"))
            elif i == 0:
                b.append(rect(x, y, cell, cell, SOFT, LINE))
                b.append(T(x + cell / 2, y + cell / 2 + 5, str(j - 1), 13, INK2, "middle", "h"))
            elif j == 0:
                b.append(rect(x, y, cell, cell, SOFT, LINE))
                b.append(T(x + cell / 2, y + cell / 2 + 5, str(i - 1), 13, INK2, "middle", "h"))
            else:
                v = (i - 1 + j - 1) % 7
                b.append(rect(x, y, cell, cell, CARD, LINE))
                b.append(T(x + cell / 2, y + cell / 2 + 5, str(v), 13, RED if v == 0 else INK2, "middle"))
    b.append(T(110, 96, "加数", 10.5, INK3, "start"))
    b.append(T(590, 140, "整张表都在 0—6 之间", 13, INK, "start", "h"))
    for i, t in enumerate(["0 是「绕了一圈」，不是「没有」", "每一行、每一列都是 0—6 各出现一次", "所以模 7 里的减法永远做得出来"]):
        b.append(T(590, 172 + i * 26, "· " + t, 11.5, INK2, "start"))
    b.append(box(590, 262, 400, 106, ["一个容器，一套算法", "七个位置里有自己的加法、减法、乘法。",
                                      "算术不是只有一套——换容器，换一套。"],
                 accent=GOLD, tsize=12.5, bsize=11.5, align="start"))
    b.append(T(70, 592, "这张表小到可以手算一遍。建议真算一遍：算完你会有一个很具体的印象——「绕回去」不是比喻。", 11.5, INK3, "start"))
    out("f519_mod7", 1060, 612, b)


# ---------------- 四 · 证明是什么 ----------------
def f505_threeproofs():
    """三种证法的形状"""
    b = [title(70, 52, "三种形状", 19),
         sub(70, 74, "证明不是一段文字，是一个形状。记住形状，比记住步骤有用。")]
    # 反证：闭环
    b.append(T(70, 120, "反证", 14, INK, "start", "h"))
    cx, cy, r = 190, 250, 88
    b.append('<circle cx="%d" cy="%d" r="%d" fill="none" stroke="%s" stroke-width="2.4"/>' % (cx, cy, r, RED))
    b.append('<path d="M%d,%d A%d,%d 0 1 1 %d,%d" fill="none" stroke="%s" stroke-width="2.4" marker-end="url(#ar)"/>'
             % (cx + r * .5, cy - r * .87, r, r, cx + r * .95, cy + r * .2, RED))
    b.append(T(cx, cy - 26, "假设它不对", 10.5, INK2, "middle"))
    b.append(T(cx, cy + 2, "推下去", 10.5, INK2, "middle"))
    b.append(T(cx, cy + 30, "撞到矛盾", 10.5, RED, "middle", "h"))
    b.append(T(190, 368, "所以它只能是对的", 10.5, INK3, "middle"))
    # 归纳：骨牌
    b.append(T(390, 120, "归纳", 14, INK, "start", "h"))
    for k in range(5):
        x = 400 + k * 56
        b.append(line(x, 300, x + 18, 190, INK2 if k else RED, 4, dash=None))
        if not k:
            b.append(arrow(x - 30, 250, x - 4, 250, RED, 1.6, marker="ar"))
    b.append(T(520, 340, "第一张倒 + 前一张倒则后一张倒", 10.5, INK3, "middle"))
    b.append(T(520, 362, "→ 全部倒", 10.5, RED, "middle", "h"))
    # 构造：图纸
    b.append(T(700, 120, "构造", 14, INK, "start", "h"))
    b.append(rect(690, 150, 270, 160, CARD, LINE, 3))
    b.append(line(710, 290, 940, 290, INK3, 1.2, dash="5 5"))
    b.append(line(710, 170, 710, 290, INK3, 1.2, dash="5 5"))
    b.append('<path d="M710,290 L830,290 L830,190 Z" fill="none" stroke="%s" stroke-width="2"/>' % GOLD)
    b.append(T(880, 210, "按图纸", 10.5, INK2, "middle"))
    b.append(T(880, 232, "造出来", 10.5, INK2, "middle"))
    b.append(T(880, 254, "一个就够", 10.5, GOLD, "middle", "h"))
    b.append(T(825, 340, "证明「有」，只需要举出一个", 10.5, INK3, "middle"))
    b.append(box(70, 390, 920, 80, ["三种形状对应三件事",
                                     "反证要一个「假设」；归纳要一个「第一张」和一个「传递」；构造要一张能照着做的图纸。"],
                 accent=GOLD, tsize=13, bsize=11.5, align="start"))
    out("f505_threeproofs", 1060, 490, b)


def f520_sqrt2():
    """√2 不是分数"""
    b = [title(70, 52, "√2 不是分数", 19),
         sub(70, 74, "全书第二处完整证明。它撞掉的不是某个具体的分数，是「所有分数」这个想法本身。")]
    steps = [("① 假设它是分数", "√2 = p / q，p 与 q 互素（约到最简）"),
             ("② 两边平方", "2 = p² / q²，也就是 p² = 2q²"),
             ("③ 所以 p 是偶数", "p² 含因子 2 → p 含因子 2。令 p = 2m"),
             ("④ 于是 q 也是偶数", "4m² = 2q² → q² = 2m² → q 也是偶数"),
             ("⑤ 矛盾", "p、q 都是偶数，与「已约到最简」冲突")]
    for i, (h, f) in enumerate(steps):
        y = 104 + i * 84
        b.append(box(70, y, 640, 62, [h, f], accent=RED if i == 4 else TEAL, tsize=12.5, bsize=11.5, align="start"))
        if i < 4:
            b.append(arrow(390, y + 62, 390, y + 80, INK3, 1.2))
    b.append(box(744, 150, 246, 220, ["这一步为什么致命",
                                      "「约到最简」不是附加条件，",
                                      "是分数这个说法本身的意思。",
                                      "所以矛盾来自「它是分数」",
                                      "这个假设，不是来自计算。"],
                 accent=RED, tsize=12, bsize=11, align="start"))
    b.append(T(70, 552, "这个证明做完，一件事变了性质：以前「√2 不是分数」是一个发现，之后它是一个定理。", 11.5, INK3, "start"))
    out("f520_sqrt2", 1060, 578, b)


def f521_induction():
    """多米诺：归纳法"""
    b = [title(70, 52, "一排骨牌", 19),
         sub(70, 74, "归纳法不是「一个例子接一个例子地试」，是两句话：第一张会倒；前一张倒，后一张一定倒。")]
    for k in range(9):
        x = 130 + k * 76
        ang = 14 + k * 6
        b.append('<g transform="rotate(%s %d 300)"><rect x="%d" y="204" width="26" height="96" rx="4" fill="%s" stroke="%s" stroke-width="1.3"/></g>'
                 % (ang, x, x - 13, "#e8dfd9" if k == 0 else CARD, RED if k == 0 else INK3))
    b.append(arrow(70, 250, 118, 250, GOLD, 1.8, marker="ag"))
    b.append(T(70, 232, "推第一张", 10.5, GOLD, "start", "h"))
    b.append(box(70, 330, 420, 96, ["第一句：n = 1 成立", "（骨牌第一张会倒）"],
                 accent=TEAL, tsize=12.5, bsize=11.5, align="start"))
    b.append(box(520, 330, 470, 96, ["第二句：n = k 成立 → n = k+1 成立", "（前一张倒，就一定带倒后一张）"],
                 accent=GOLD, tsize=12.5, bsize=11.5, align="start"))
    b.append(T(70, 458, "两句合起来，才有「全部成立」。只做第一句，等于只推倒了第一张；只做第二句，等于骨牌摆着没人推。", 11.5, INK3, "start"))
    out("f521_induction", 1060, 486, b)


def f522_anyone():
    """「任意」是什么意思"""
    b = [title(70, 52, "「任意」一个，就是全部", 19),
         sub(70, 74, "证明里写「设 n 是任意一个自然数」，从头到尾只用了一个 n。为什么这一个能代表无穷多个？")]
    b.append(line(90, 230, 970, 230, LINE, 1.6))
    for k in range(11):
        b.append(dot(110 + k * 84, 230, 4, INK3, op=".7"))
    b.append('<ellipse cx="530" cy="230" rx="452" ry="58" fill="none" stroke="%s" stroke-width="1.4" stroke-dasharray="6 6"/>' % TEAL)
    b.append(T(946, 168, "全体自然数", 10.5, TEAL, "end"))
    b.append('<rect x="%d" y="%d" width="76" height="52" rx="4" fill="none" stroke="%s" stroke-width="1.8"/>' % (452, 204, RED))
    b.append(T(490, 288, "这一个 n", 10.5, RED, "middle", "h"))
    b.append(T(490, 310, "没有给它任何具体值", 10, INK3, "middle"))
    b.append(box(70, 350, 920, 104, ["这一步的合法性，全靠「没有用到它的具体值」",
                                     "如果证明里偷偷用了「n 是偶数」或者「n = 5」，那它只证明了那一类，代表不了全体。",
                                     "所以「任意」不是一个客套词，是一条纪律：整个证明里，不许对它做任何额外假设。"],
                 accent=RED, tsize=13, bsize=11.5, align="start"))
    out("f522_anyone", 1060, 476, b)


# ---------------- 五 · 一句话推翻一座大厦 ----------------
def f506_russell():
    """一封 1902 年的信"""
    b = [title(70, 52, "一封 1902 年的信", 19),
         sub(70, 74, "罗素写给弗雷格的信里只有一句话。弗雷格读完回信说：我的书完了。")]
    b.append(box(70, 116, 460, 132, ["罗素的句子",
                                      "设 R 是「所有不包含自己的集合」的集合。",
                                      "那么 R 包含它自己吗？"],
                 accent=RED, tsize=13, bsize=11.5, align="start"))
    b.append(box(560, 116, 430, 132, ["弗雷格的回信（1902 年 6 月 22 日）",
                                       "「一位科学家不可能遇到比这更不幸的事：",
                                       "他的大厦刚建成就被抽掉了地基。」"],
                 accent=TEAL, tsize=12.5, bsize=11, align="start"))
    # 自指环
    cx, cy, r = 300, 366, 74
    b.append('<circle cx="%d" cy="%d" r="%d" fill="none" stroke="%s" stroke-width="1.6" stroke-dasharray="5 5"/>' % (cx, cy, r, LINE))
    b.append(T(cx, cy - 30, "包含自己？", 11, INK2, "middle"))
    b.append('<path d="M%d,%d A%d,%d 0 1 1 %d,%d" fill="none" stroke="%s" stroke-width="2.2" marker-end="url(#ar)"/>'
             % (cx - r * .85, cy - r * .35, r, r, cx + r * .85, cy - r * .35, RED))
    b.append(T(cx, cy + 40, "答「是」→ 它不该包含自己", 10.5, INK3, "middle"))
    b.append(T(cx, cy + 58, "答「不」→ 它该包含自己", 10.5, INK3, "middle"))
    # 结论
    b.append(T(560, 320, "为什么一个句子能拆掉一座大厦", 13, INK, "start", "h"))
    for i, t in enumerate(["它没有反对任何一条定理，它只问体系「你自己允许这样问吗」",
                           "体系允许——因为它当时允许任何东西构成集合",
                           "于是问题不在某条定理，在「规则太松」这件事本身",
                           "修补的办法不是改定理，是改规则：后来的 ZFC 不许这样造集合"]):
        b.append(T(560, 348 + i * 26, "· " + t, 11, INK2, "start"))
    b.append(T(70, 486, "这一章和第六章是一件事的两面：一个说「规则可以松到出事」，一个说「那就先把规则一条条写清楚」。", 11.5, INK3, "start"))
    out("f506_russell", 1060, 512, b)


def f523_barber():
    """理发师"""
    b = [title(70, 52, "村里那个理发师", 19),
         sub(70, 74, "同一个句子，换成理发师就不吓人了——这说明它的问题不在数学，在「一句话可以指着自己」。")]
    b.append(box(70, 116, 300, 108, ["村里的规矩", "理发师给所有「不自己刮脸的人」刮脸，", "而且只给这些人刮。"],
                 accent=TEAL, tsize=12.5, bsize=11, align="start"))
    b.append(box(70, 244, 300, 96, ["问题", "理发师自己刮不刮脸？"], accent=RED, tsize=12.5, bsize=11.5, align="start"))
    b.append(box(430, 116, 300, 108, ["假设他刮", "那他就属于「自己刮脸的人」，", "按规矩，他不该给自己刮。"],
                 accent=TEAL, tsize=12.5, bsize=11, align="start"))
    b.append(box(430, 244, 300, 96, ["假设他不刮", "那他就属于「不自己刮脸的人」，", "按规矩，他必须给自己刮。"],
                 accent=RED, tsize=12.5, bsize=11, align="start"))
    b.append(box(760, 116, 230, 224, ["两边都塌", "所以这个「规矩」", "不可能在任何一个村子里",
                                       "真的成立。", "", "不是理发师的问题，", "是规矩本身自相冲突。"],
                 accent=GOLD, tsize=12.5, bsize=11, align="start"))
    b.append(T(70, 386, "把「理发师」换成「集合 R」，把「刮脸」换成「包含自己」，就是上一页那句话。", 11.5, INK2, "start"))
    b.append(T(70, 410, "坏事不在于它难，在于它太容易写出来——一句日常语言就能写出的东西，居然能把形式系统戳穿。", 11.5, INK3, "start"))
    out("f523_barber", 1060, 440, b)


def f524_counter():
    """一万个例子 vs 一个反例"""
    b = [title(70, 52, "一万个例子，和一个反例", 19),
         sub(70, 74, "例子再多，也只是「还没有找到反例」；一个反例，就是「已经找到了」。这两句话重量差得很远。")]
    # 天平
    b.append(line(330, 210, 330, 330, INK2, 3))
    b.append(line(170, 210, 490, 210, INK2, 3))
    b.append('<path d="M330,330 L280,380 L380,380 Z" fill="none" stroke="%s" stroke-width="2"/>' % INK3)
    b.append(line(170, 210, 170, 246, INK3, 1.4))
    b.append(line(490, 210, 490, 300, INK3, 1.4))
    b.append(rect(110, 246, 120, 54, CARD, LINE))
    b.append(T(170, 268, "10 000 个", 11.5, INK2, "middle", "h"))
    b.append(T(170, 288, "成立的例子", 10, INK3, "middle"))
    b.append(rect(440, 300, 110, 54, "#f2e6e0", LINE))
    b.append(T(495, 322, "1 个", 11.5, RED, "middle", "h"))
    b.append(T(495, 342, "反例", 10, RED, "middle"))
    b.append(T(330, 400, "右边只放一个，就把左边压起来了", 10.5, INK3, "middle"))
    b.append(box(600, 130, 390, 100, ["例子能做的事", "让你相信「大概对」；", "让你知道下次往哪儿找。"],
                 accent=TEAL, tsize=12.5, bsize=11.5, align="start"))
    b.append(box(600, 246, 390, 100, ["反例能做的事", "让一句话当场作废；", "让「所有」这个词再也用不上。"],
                 accent=RED, tsize=12.5, bsize=11.5, align="start"))
    b.append(T(70, 452, "所以数学里「验证了一万个」不算证明，「找到一个反例」就算驳倒。不对称，但合理：全称的话，一个例外就够。", 11.5, INK3, "start"))
    out("f524_counter", 1060, 478, b)


def f525_naive():
    """n²+n+41：四十个都对，第四十一个不对"""
    b = [title(70, 52, "四十个都对，第四十一个不对", 19),
         sub(70, 74, "n² + n + 41：n 从 0 取到 39，四十个值全都是素数。n = 40 时，它是 1681 = 41 × 41。")]
    cell = 21
    vals = [n * n + n + 41 for n in range(0, 41)]
    for n, v in enumerate(vals):
        x = 70 + n * cell
        col = "#f0ded4" if n == 40 else ("#e6e1cf" if v in PRIMES else "#f7f3e6")
        b.append(rect(x, 140, cell - 1.5, 120, col, LINE, 1, .8))
        b.append(T(x + cell / 2 - .7, 274, str(n % 10), 8, INK3, "middle"))
    b.append(bracket(70, 70 + 40 * cell, 296, "n = 0 … 39：四十个素数", up=False, stroke=GOLD))
    b.append(T(952, 200, "n = 40", 11, RED, "start", "h"))
    b.append(T(952, 222, "1681", 11, RED, "start"))
    b.append(T(952, 244, "= 41²", 11, RED, "start"))
    b.append(box(70, 340, 460, 96, ["公式为什么骗人", "它长得像「总是对的」，因为前四十次都对。", "但它其实只是「很久才错一次」。"],
                 accent=RED, tsize=12.5, bsize=11.5, align="start"))
    b.append(box(560, 340, 430, 96, ["这不是数学家在耍人", "一个模式能撑四十次，说明它背后有真东西；", "但「有真东西」不等于「永远成立」。"],
                 accent=TEAL, tsize=12.5, bsize=11.5, align="start"))
    b.append(T(70, 470, "这一页最好自己动手：把 n 从 0 算到 10，看看四十个素数是怎么一个一个冒出来的。", 11.5, INK3, "start"))
    out("f525_naive", 1060, 496, b)


# ---------------- 六 · 先信点什么，才能开始 ----------------
def f507_parallel():
    """一条线的三种命运"""
    b = [title(70, 52, "一条线的三种命运", 19),
         sub(70, 74, "欧几里得说：过线外一点，只能作一条平行线。两千年里没人证得出来。后来发现——它本来就不必成立。")]
    panels = [("欧氏几何", "过一点，恰好一条", "平坦的纸面", 0),
              ("球面几何", "过一点，一条也没有", "所有「直线」最终都会相交", 1),
              ("双曲几何", "过一点，无穷多条", "空间本身是「多出来」的", 2)]
    for i, (nm, claim, note, kind) in enumerate(panels):
        x = 70 + i * 310
        b.append(box(x, 104, 290, 74, [nm, claim], accent=[RED, TEAL, GOLD][i], tsize=13.5, bsize=11.5))
        # 底座
        if kind == 0:
            b.append(rect(x + 10, 200, 270, 150, CARD, LINE))
            b.append(line(x + 20, 300, x + 270, 300, INK2, 1.6))
            for k in range(4):
                b.append(line(x + 20, 225 + k * 24, x + 270, 225 + k * 24, INK3, 1, dash="4 5"))
            b.append(dot(x + 145, 262, 4, RED))
            b.append(T(x + 158, 258, "P", 10.5, RED, "start", "h"))
        elif kind == 1:
            b.append('<circle cx="%d" cy="%d" r="96" fill="none" stroke="%s" stroke-width="1.4"/>' % (x + 145, 275, LINE))
            for k in range(4):
                b.append('<ellipse cx="%d" cy="%d" rx="96" ry="24" fill="none" stroke="%s" stroke-width="1" transform="rotate(%d %d %d)"/>'
                         % (x + 145, 275, INK3, k * 36, x + 145, 275))
            b.append(dot(x + 145, 179, 4, TEAL))
            b.append(T(x + 158, 176, "P", 10.5, TEAL, "start", "h"))
        else:
            b.append('<path d="M%d,%d Q%d,%d %d,%d" fill="none" stroke="%s" stroke-width="1.4"/>'
                     % (x + 10, 340, x + 145, 150, x + 280, 340, LINE))
            for k in range(5):
                b.append('<path d="M%d,%d Q%d,%d %d,%d" fill="none" stroke="%s" stroke-width="1"/>'
                         % (x + 10, 328 - k * 22, x + 145, 138 - k * 22, x + 280, 328 - k * 22, INK3))
            b.append(dot(x + 145, 214, 4, GOLD))
            b.append(T(x + 158, 211, "P", 10.5, GOLD, "start", "h"))
        b.append(T(x + 10, 372, note, 10.5, INK3, "start"))
    b.append(box(70, 396, 920, 84, ["三种都成立，只是换了「直线」的意思",
                                     "欧氏：直线是纸上画的直；球面：直线是大圆；双曲：直线是那两条不相交的曲线。",
                                     "一旦承认「直线」可以不只有一种意思，三种世界同时成立，谁也不是错的。"],
                 accent=GOLD, tsize=13, bsize=11.5, align="start"))
    out("f507_parallel", 1060, 500, b)


def f526_axioms():
    """五条公理长出自然数"""
    b = [title(70, 52, "五句话，长出全部自然数", 19),
         sub(70, 74, "皮亚诺 1889 年做的事：把「自然数是什么」换成一个更小的问题——「它得守哪几条规矩」。")]
    ax = [("1", "1 是一个自然数。"),
          ("2", "每个自然数 n 都有一个后继 n′。"),
          ("3", "1 不是任何数的后继。"),
          ("4", "后继相同的两个数，本身相同。"),
          ("5", "若一个性质对 1 成立、且对 n 成立则对 n′ 成立，则它对所有自然数成立。")]
    for i, (n, t) in enumerate(ax):
        y = 108 + i * 62
        b.append(badge(96, y + 24, n, TEAL))
        b.append(T(126, y + 29, t, 11.5, INK2, "start"))
    b.append(line(520, 96, 520, 430, LINE, 1.2))
    b.append(T(560, 120, "照着第 1、2 条往下写", 12.5, INK, "start", "h"))
    b.append(T(560, 168, "1 → 1′ → 1′′ → 1′′′ → …", 15, RED, "start", "h"))
    b.append(T(560, 196, "我们习惯把它们叫作 1、2、3、4 …", 11, INK3, "start"))
    b.append(box(560, 226, 430, 96, ["注意第 5 条", "它就是上一章的归纳法。", "也就是说：归纳法不是「技巧」，是自然数的一条公理。"],
                 accent=GOLD, tsize=12.5, bsize=11.5, align="start"))
    b.append(box(560, 342, 430, 84, ["注意这五条里有什么", "没有「数」，没有「加」，没有「大小」。", "加法和乘法是后来用这五条定义出来的。"],
                 accent=RED, tsize=12.5, bsize=11.5, align="start"))
    b.append(T(70, 470, "「1+1=2」之所以要证明，是因为在皮亚诺这里，「2」还不是一个已知的东西，它只是 1′。", 11.5, INK3, "start"))
    out("f526_axioms", 1060, 496, b)


def f527_models():
    """同一套公理，不同的世界"""
    b = [title(70, 52, "同一套规矩，几种世界", 19),
         sub(70, 74, "公理不规定「对象是什么」，只规定「它们怎么相处」。所以同一套公理可以有许多个实现——这叫模型。")]
    b.append(box(70, 116, 250, 150, ["公理组", "① 过两点有一条线", "② 每条线上至少两点", "③ 至少有三个点不共线"],
                 accent=RED, tsize=13, bsize=11.5, align="start"))
    for i, (nm, desc) in enumerate([("平面上的点与直线", "三点、三线：最省的那个模型"),
                                    ("球面上的点与大圆", "任意两条大圆都相交"),
                                    ("只有三个点的「平面」", "三点、三条线，公理照样全满足")]):
        y = 108 + i * 104
        b.append(box(370, y, 260, 88, [nm, desc], accent=TEAL, tsize=12, bsize=10.5, align="start"))
        b.append(arrow(322, 190, 366, y + 44, INK3, 1.3))
        # 小模型图
        if i == 0:
            b.append(dot(720, y + 30, 4, INK2))
            b.append(dot(790, y + 30, 4, INK2))
            b.append(dot(755, y + 66, 4, INK2))
            b.append(line(720, y + 30, 790, y + 30, INK3, 1.2))
            b.append(line(720, y + 30, 755, y + 66, INK3, 1.2))
            b.append(line(790, y + 30, 755, y + 66, INK3, 1.2))
        elif i == 1:
            b.append('<circle cx="755" cy="%d" r="34" fill="none" stroke="%s" stroke-width="1.2"/>' % (y + 44, LINE))
            b.append('<ellipse cx="755" cy="%d" rx="34" ry="12" fill="none" stroke="%s" stroke-width="1.2"/>' % (y + 44, INK3))
            b.append('<ellipse cx="755" cy="%d" rx="12" ry="34" fill="none" stroke="%s" stroke-width="1.2"/>' % (y + 44, INK3))
        else:
            for k in range(3):
                b.append(dot(720 + k * 36, y + 44, 4, TEAL))
            b.append(line(720, y + 44, 792, y + 44, GOLD, 1.2))
    b.append(T(70, 452, "同一个「公理组」，可以有不止一个实现。所以「这条公理对不对」这个问题，问得不清楚——要问「在哪个世界里」。", 11.5, INK2, "start"))
    b.append(T(70, 476, "几何的公理之争，最后就是这样收场的：争的不是真假，是哪个世界。", 11.5, INK3, "start"))
    out("f527_models", 1060, 500, b)


def f528_choice():
    """无数双鞋，无数双袜子"""
    b = [title(70, 52, "无数双鞋，和无数双袜子", 19),
         sub(70, 74, "从无穷多双里各挑一只，鞋子可以，袜子不行。区别不在数量，在「挑的时候说不说得清规则」。")]
    b.append(box(70, 112, 430, 92, ["无穷多双鞋", "每双有左脚和右脚。", "规则：一律取左脚。一句话就挑完了。"],
                 accent=TEAL, tsize=13, bsize=11.5, align="start"))
    b.append(box(560, 112, 430, 92, ["无穷多双袜子", "两只一模一样，没有「哪一只是第一只」。", "没有规则可以一句话说清，挑的动作就完成不了。"],
                 accent=RED, tsize=13, bsize=11.5, align="start"))
    for i in range(6):
        x = 90 + i * 68
        b.append('<path d="M%d,250 q18,-24 34,0 q10,14 -2,22 l-30,0 q-12,-10 -2,-22 z" fill="%s" stroke="%s" stroke-width="1.2"/>' % (x, CARD, INK3))
        b.append('<path d="M%d,250 q18,-24 34,0 q10,14 -2,22 l-30,0 q-12,-10 -2,-22 z" fill="%s" stroke="%s" stroke-width="1.2"/>' % (x + 24, "#efe9d8", INK3))
        b.append(T(x + 34, 292, "第 %d 双" % (i + 1), 9.5, INK3, "middle"))
    b.append(T(90, 330, "……", 16, INK3, "start"))
    b.append(box(560, 232, 430, 92, ["这条公理为什么惹人吵", "它断言「这样的挑选存在」，却不说怎么挑。",
                                      "接受了它，很多定理立刻成立；不接受，很多证明走不下去。"],
                 accent=GOLD, tsize=12.5, bsize=11.5, align="start"))
    b.append(T(70, 400, "「存在」和「找得到」在这里第一次分了家——这一册第八章还会遇到它一次，那时它叫「存在但造不出来」。", 11.5, INK3, "start"))
    out("f528_choice", 1060, 426, b)


# ---------------- 七 · 一间住满人的旅馆 ----------------
def f508_hotel():
    """客满之后"""
    b = [title(70, 52, "客满之后，还能住人", 19),
         sub(70, 74, "希尔伯特 1924 年讲的一个旅馆：有无穷多个房间，全住满了。然后来了客人——居然都住下了。")]
    cases = [("① 客满", "1 2 3 4 5 … 全亮着", "无穷多个房间，一个空位也没有"),
             ("② 来一位", "让 1 号搬到 2 号，2 号搬到 3 号……", "1 号空出来，新客住进去"),
             ("③ 来无穷多位", "让 n 号搬到 2n 号：1→2, 2→4, 3→6 …", "所有奇数号空出来，无穷多个新客全住下"),
             ("④ 来无穷多辆车", "每辆车上有无穷多人", "先按「车号 × 座位号」排成一张表，再沿着对角线一个个数")]
    for i, (h, act, res) in enumerate(cases):
        x = 70 + (i % 2) * 470
        y = 104 + (i // 2) * 176
        b.append(box(x, y, 440, 156, [h, act, res], accent=[RED, TEAL, GOLD, RED][i],
                     tsize=13, bsize=11.5, align="start"))
        for k in range(9):
            cx = x + 24 + k * 46
            b.append(dot(cx, y + 132, 4, GOLD if (i == 1 and k == 0) else INK3, op=".55" if not (i == 1 and k == 0) else None))
    b.append(T(70, 452, "结论不是「无穷大有个大数」，而是：一个无穷集合可以和自己的一部分一样大——这正是「无穷」的定义。", 11.5, INK2, "start"))
    b.append(T(70, 476, "所以「客满」在无穷这里不管用：客满的意思只是「每个房间都有人」，不是「再也塞不进」。", 11.5, INK3, "start"))
    out("f508_hotel", 1060, 500, b)


def f529_bijection():
    """奇数与自然数一样多"""
    b = [title(70, 52, "奇数和自然数，一样多", 19),
         sub(70, 74, "「一样多」在无穷这里不能靠「数完」来判，只能靠「配对」来判：能一一配上，就是一样多。")]
    b.append(T(120, 120, "自然数", 13, INK, "middle", "h"))
    b.append(T(560, 120, "奇数", 13, INK, "middle", "h"))
    for k in range(9):
        y = 156 + k * 40
        b.append(rect(70, y, 100, 30, CARD, LINE, 2))
        b.append(T(120, y + 20, str(k + 1), 12, INK2, "middle"))
        b.append(rect(510, y, 100, 30, CARD, LINE, 2))
        b.append(T(560, y + 20, str(2 * k + 1), 12, TEAL, "middle"))
        b.append(arrow(180, y + 15, 500, y + 15, INK3, 1.1, marker="ar"))
    b.append(T(340, 520, "n ↔ 2n − 1", 12, RED, "middle", "h"))
    b.append(T(340, 544, "一个规则，配完了", 10.5, INK3, "middle"))
    b.append(box(680, 150, 310, 130, ["这里没有「一半」", "奇数看起来只有自然数的一半，",
                                       "但配上对之后，一个不多一个不少。", "在无穷里，「一半」这个词要重新定义。"],
                 accent=RED, tsize=12, bsize=11, align="start"))
    b.append(box(680, 296, 310, 120, ["这个判据叫「可数」", "能和 1、2、3 … 配上对的无穷，",
                                       "就叫可数无穷。有理数也是可数的——", "下一张图会看到怎么数。"],
                 accent=TEAL, tsize=12, bsize=11, align="start"))
    out("f529_bijection", 1060, 566, b)


def f530_countable():
    """分数排成表，沿对角线数"""
    b = [title(70, 52, "分数也能数完", 19),
         sub(70, 74, "分数密密麻麻铺满整条数轴，可它们居然可以一个一个排队——办法是排成表，然后斜着数。")]
    cell = 40
    b.append(T(70, 112, "分子 / 分母", 11.5, INK3, "start"))
    for j in range(6):
        for i in range(6):
            x, y = 130 + i * cell, 130 + j * cell
            b.append(rect(x, y, cell, cell, CARD, LINE, 1, .9))
            b.append(T(x + cell / 2, y + cell / 2 + 4, "%d/%d" % (i + 1, j + 1), 9, INK3, "middle"))
    # 对角线
    for s in range(10):
        pts = []
        for j in range(6):
            i = s - j
            if 0 <= i < 6:
                pts.append((130 + i * cell + cell / 2, 130 + j * cell + cell / 2))
        if len(pts) > 1:
            b.append(line(pts[0][0], pts[0][1], pts[-1][0], pts[-1][1], GOLD, 1, dash="3 4"))
    order = ["1/1", "1/2", "2/1", "3/1", "2/2", "1/3", "1/4", "2/3", "3/2", "4/1"]
    b.append(T(430, 112, "斜着数的顺序", 11.5, INK, "start", "h"))
    for k, s in enumerate(order):
        x = 430 + (k % 5) * 108
        y = 134 + (k // 5) * 44
        b.append(badge(x + 12, y, k + 1, GOLD, r=11, size=10))
        b.append(T(x + 30, y + 4, s, 11, INK2, "start"))
    b.append(box(430, 240, 560, 104, ["这条路为什么行得通", "把「分子、分母」两个下标排成一张表，每个格子是一个分数；",
                                       "沿对角线一个个指过去，就得到一条不重不漏的队。",
                                       "所以：无穷也可以「一个一个数」——只要数得有条理。"],
                 accent=RED, tsize=12.5, bsize=11.5, align="start"))
    b.append(T(70, 392, "这张表上有很多重复（2/2 = 1/1），数的时候跳过重复的就行——有重复不影响「能排队」。", 11.5, INK3, "start"))
    b.append(T(70, 414, "下一章会看到：实数没法排成这样的队。两者之间，隔着一个「不可数」。", 11.5, RED, "start"))
    out("f530_countable", 1060, 440, b)


def f531_diagpp():
    """幂集总是更大"""
    b = [title(70, 52, "它的子集，总比它多", 19),
         sub(70, 74, "三个元素有八个子集。对任何集合，所有子集组成的集合都比它本身大——无穷也一样。")]
    b.append(T(70, 112, "集合 {a, b, c} 的八个子集", 12.5, INK, "start", "h"))
    subs = ["∅", "{a}", "{b}", "{c}", "{a,b}", "{a,c}", "{b,c}", "{a,b,c}"]
    for k, s in enumerate(subs):
        x = 70 + (k % 4) * 170
        y = 136 + (k // 4) * 60
        b.append(rect(x, y, 150, 44, CARD, LINE, 2))
        b.append(T(x + 75, y + 28, s, 12, INK2, "middle"))
    b.append(T(70, 288, "3 个元素 → 8 个子集。一般地，n 个元素有 2ⁿ 个子集，永远比 n 大。", 11.5, INK2, "start"))
    b.append(box(70, 320, 460, 110, ["对无穷集合，这件事仍然成立", "自然数有 ℵ₀ 个，它的子集有 2^ℵ₀ 个。",
                                      "康托尔证明了：后者严格大于前者。", "所以无穷不止一层，是一层套一层。"],
                 accent=RED, tsize=12.5, bsize=11.5, align="start"))
    b.append(box(560, 320, 430, 110, ["这一步比「实数不可数」更狠", "它不是说某一种无穷不够用，",
                                        "是说：无穷永远可以再上一个台阶，", "而且没有最高的一级。"],
                 accent=GOLD, tsize=12.5, bsize=11.5, align="start"))
    out("f531_diagpp", 1060, 460, b)


# ---------------- 八 · 一张表，和一个不在表里的数 ----------------
def f509_diagonal():
    """逐位取反"""
    b = [title(70, 52, "逐位取反", 19),
         sub(70, 74, "康托尔 1891 年的动作：把 0 到 1 之间所有的数排成一张表，然后沿着对角线，把每一位都改掉。")]
    rows = [["0", "5", "0", "0", "0", "0"],
            ["0", "3", "3", "3", "3", "3"],
            ["0", "1", "4", "1", "4", "1"],
            ["0", "2", "7", "1", "8", "2"],
            ["0", "9", "9", "9", "9", "9"],
            ["0", "4", "0", "6", "2", "5"]]
    b.append(T(70, 120, "假设所有的数都能排队：", 12, INK, "start", "h"))
    for j, r in enumerate(rows):
        y = 144 + j * 34
        b.append(T(70, y, "第 %d 个：" % (j + 1), 10, INK3, "start"))
        b.append(T(150, y, "0.", 11, INK2, "start"))
        for i, d in enumerate(r):
            x = 176 + i * 34
            if i == j:
                b.append(rect(x - 9, y - 16, 30, 24, "#e8dfd9", RED, 1.6))
                b.append(T(x + 5, y, d, 12, RED, "middle", "h"))
            else:
                b.append(T(x + 5, y, d, 12, INK3, "middle"))
        b.append(T(380, y, "…", 11, INK3, "start"))
    b.append(T(70, 380, "沿对角线取出的六位：5 3 4 1 9 5", 11.5, TEAL, "start", "h"))
    b.append(T(70, 404, "每一位都改掉（5→4，3→2，4→5 …）：4 2 5 0 8 4 …", 11.5, RED, "start", "h"))
    b.append(box(560, 328, 430, 100, ["这个新数不在表里", "它跟第 1 个数至少第一位不同，",
                                       "跟第 2 个至少第二位不同……", "所以任何一行都不是它。"],
                 accent=RED, tsize=12.5, bsize=11.5, align="start"))
    b.append(box(70, 436, 920, 68, ["于是假设塌了",
                                     "如果 0 到 1 之间的数真能排队，就能造出一个不在队里的数——不可能。所以它们排不成队。"],
                 accent=GOLD, tsize=12.5, bsize=11.5, align="start"))
    out("f509_diagonal", 1060, 530, b)


def f510_godel():
    """一个自己咬自己的句子"""
    b = [title(70, 52, "一个自己咬自己的句子", 19),
         sub(70, 74, "哥德尔 1931 年的做法，形状和康托尔那个动作一模一样：把「这一页上的话」变成「关于这一页的话」。")]
    cx, cy, r = 250, 280, 96
    b.append('<circle cx="%d" cy="%d" r="%d" fill="none" stroke="%s" stroke-width="1.6" stroke-dasharray="5 5"/>' % (cx, cy, r, LINE))
    b.append(T(cx, cy - 14, "这句话", 12, INK2, "middle"))
    b.append(T(cx, cy + 8, "不可证", 12, RED, "middle", "h"))
    b.append('<path d="M%d,%d A%d,%d 0 1 1 %d,%d" fill="none" stroke="%s" stroke-width="2.2" marker-end="url(#ar)"/>'
             % (cx - r * .8, cy + r * .45, r, r, cx + r * .8, cy + r * .45, RED))
    b.append(T(cx, cy + r + 30, "它说的是它自己", 10.5, INK3, "middle"))
    b.append(box(430, 116, 560, 92, ["第一步：给每个句子编号", "像给身份证编号那样，每一句关于数的陈述都能编成一个数。", "于是「证明」变成了「数之间的运算」。"],
                 accent=TEAL, tsize=12.5, bsize=11.5, align="start"))
    b.append(box(430, 226, 560, 92, ["第二步：造一个指着自己的句子", "「编号为 g 的这句话，在系统里没有证明。」", "g 就是这句话自己的编号。"],
                 accent=TEAL, tsize=12.5, bsize=11.5, align="start"))
    b.append(box(430, 336, 560, 92, ["第三步：两头堵", "若它可证 → 它说的「不可证」是假的 → 系统证了假话。", "若它不可证 → 它说的就是真的 → 有一句真话证不出来。"],
                 accent=RED, tsize=12.5, bsize=11.5, align="start"))
    b.append(T(70, 470, "注意：这不是「数学有错」，是「这套规则不够用」。换更强的规则，还能造出新的这种句子——一层套一层。", 11.5, INK3, "start"))
    out("f510_godel", 1060, 496, b)


def f532_halting():
    """停机问题"""
    b = [title(70, 52, "算不完的那件事", 19),
         sub(70, 74, "图灵 1936 年：不是「还没有人算出来」，是「算不出来」——他给「算」本身下了一个定义，然后证明它有个洞。")]
    b.append(box(70, 116, 400, 100, ["假设有一台完美的检查机 H", "输入：一段程序 + 一个输入", "输出：「会停」或「不会停」，从不出错"],
                 accent=TEAL, tsize=12.5, bsize=11.5, align="start"))
    b.append(box(70, 240, 400, 110, ["用它造一台捣蛋机 D", "D 拿到一段程序 P，先问 H：", "「P 输入自己，会不会停？」",
                                      "H 说会停 → D 就死循环；H 说不停 → D 就停。"],
                 accent=RED, tsize=12.5, bsize=11.5, align="start"))
    b.append(box(70, 374, 400, 96, ["现在把 D 交给 D 自己", "问 H：D 输入 D，会不会停？", "会停 → D 死循环；不停 → D 停。两头都反。"],
                 accent=GOLD, tsize=12.5, bsize=11.5, align="start"))
    b.append(arrow(270, 216, 270, 238, INK3, 1.4))
    b.append(arrow(270, 350, 270, 372, INK3, 1.4))
    b.append(T(530, 140, "为什么这个形状很眼熟", 13, INK, "start", "h"))
    for i, t in enumerate(["和康托尔的对角线、哥德尔的自指句，是同一个动作：",
                           "① 把「机器」也当成「数据」；",
                           "② 让它对准自己；",
                           "③ 在最后一步反着来。",
                           "三次都赢了，而且都是同一种赢法。"]):
        b.append(T(530, 168 + i * 26, t, 11, INK2, "start"))
    b.append(box(530, 328, 460, 96, ["它带来的实际后果", "没有一个通用的程序能判断「这段代码会不会卡死」。",
                                      "所以完美的静态检查器不存在——只能做近似的、会误报的。"],
                 accent=GOLD, tsize=12.5, bsize=11.5, align="start"))
    b.append(T(70, 496, "「不可能」有三种：还没找到、找不到、根本不存在。数学最硬的贡献，是把第三种和第二种分开。", 11.5, INK3, "start"))
    out("f532_halting", 1060, 520, b)


def f533_turing():
    """纸带"""
    b = [title(70, 52, "一条纸带，就够了", 19),
         sub(70, 74, "图灵把「算」这件事剥到只剩三样：一条可以无限延长的纸带、一个读写头、一张规则表。")]
    cell = 56
    for k in range(13):
        x = 70 + k * cell
        b.append(rect(x, 180, cell, cell, CARD, LINE, 0, 1))
        b.append(T(x + cell / 2, 216, ["1", "0", "1", "1", "0", "", "", "", "", "", "", "", ""][k], 15, INK2, "middle"))
    b.append('<path d="M%d,172 L%d,172 L%d,196 L%d,196 Z" fill="%s" stroke="%s" stroke-width="1.4"/>'
             % (70 + 4 * cell + 8, 70 + 5 * cell - 8, 70 + 5 * cell - 8, 70 + 4 * cell + 8, "#e9e2cd", RED))
    b.append(arrow(70 + 4.5 * cell, 168, 70 + 4.5 * cell, 140, RED, 1.6, marker="ar"))
    b.append(T(70 + 4.5 * cell, 128, "读写头", 10.5, RED, "middle", "h"))
    b.append(T(70, 276, "纸带上一格一个符号；读写头每次读一格，按表决定：写什么、往左还是往右、换哪个状态。", 11.5, INK2, "start"))
    b.append(box(70, 306, 300, 110, ["三件东西", "纸带：存东西的地方", "读写头：一次看一格", "规则表：有限多行"],
                 accent=TEAL, tsize=12.5, bsize=11.5, align="start"))
    b.append(box(390, 306, 300, 110, ["一个惊人的结论", "凡是「能按步骤算」的东西，", "都能用这三件东西模拟出来。", "包括你现在用的这台机器。"],
                 accent=RED, tsize=12.5, bsize=11.5, align="start"))
    b.append(box(710, 306, 280, 110, ["所以「算」有了定义", "有了定义，才能问：", "「有没有算不出来的东西？」", "然后回答：有。"],
                 accent=GOLD, tsize=12.5, bsize=11.5, align="start"))
    out("f533_turing", 1060, 450, b)


# ---------------- 尾 · 数学不给答案，给判断标准 ----------------
def f534_standard():
    """三把尺子"""
    b = [title(70, 52, "它给的三把尺子", 19),
         sub(70, 74, "学完这一册，能带走的东西不是公式，是三个问句。遇到任何一句斩钉截铁的话，都可以拿它们量一量。")]
    items = [("① 这话能不能被驳倒？", "能被驳倒，才叫断言；怎么驳都不倒，可能是空话。", RED),
             ("② 它是凭什么成立的？", "凭定义、凭公理、凭计算，还是凭「大家都这么说」。", TEAL),
             ("③ 换成别的规则，它还成立吗？", "很多「必然」只是「在某一套约定下的必然」。", GOLD)]
    for i, (h, d, col) in enumerate(items):
        y = 116 + i * 118
        b.append(badge(100, y + 32, i + 1, col, r=17))
        b.append(T(134, y + 24, h, 14, INK, "start", "h"))
        b.append(T(134, y + 52, d, 11.5, INK2, "start"))
    b.append(line(70, 400, 990, 400, LINE, 1.2))
    b.append(T(70, 434, "三句话对应三章：第五章（反例）、第四章（证明）、第六章（公理）。", 11.5, INK3, "start"))
    b.append(T(70, 462, "第七章和第八章加了一句提醒：这三把尺子量到边上，自己也会碰到墙。", 11.5, INK3, "start"))
    out("f534_standard", 1060, 490, b)


# ---------------- 附 · 年表与延伸阅读 ----------------
def f535_timeline():
    """年表"""
    b = [title(70, 52, "一条线上的两千三百年", 19),
         sub(70, 74, "只标那些「从此以后不一样了」的节点。中间的空白，比节点多得多。")]
    nodes = [("约前 300", "《几何原本》", "把证明写成链条"),
             ("约前 240", "埃拉托色尼的筛", "素数可以筛出来"),
             ("263", "刘徽注《九章》", "割圆术：用有限逼近无限"),
             ("约 820", "花拉子米《代数学》", "未知量有了记号"),
             ("1247", "秦九韶大衍求一术", "同余组一次解完"),
             ("1637", "笛卡尔《几何学》", "图形变成式子"),
             ("1736", "欧拉：七座桥", "位置比距离重要"),
             ("1799 / 1801", "高斯《算术研究》", "同余有了系统记号"),
             ("1829 / 1832", "非欧几何", "公理不必唯一"),
             ("1874 / 1891", "康托尔：一一对应、对角线", "无穷分了层"),
             ("1889", "皮亚诺五条公理", "自然数被定义"),
             ("1902", "罗素的信", "体系可以从内部被戳穿"),
             ("1931", "哥德尔不完备", "真 ≠ 可证"),
             ("1936", "图灵：停机问题", "算也有边界"),
             ("1963", "科恩：连续统假设独立", "有些问题在体系内没有答案"),
             ("2013", "张益唐：素数间隔有界", "老问题还能被推一步")]
    y0, dy = 118, 26
    b.append(line(210, y0 - 14, 210, y0 + len(nodes) * dy - 6, LINE, 1.6))
    for i, (yr, ev, note) in enumerate(nodes):
        y = y0 + i * dy
        b.append(dot(210, y, 3.4, RED if i in (11, 12, 13, 14) else INK3))
        b.append(T(196, y + 4, yr, 10.5, INK2, "end", "h"))
        b.append(T(226, y + 4, ev, 11, INK, "start"))
        b.append(T(520, y + 4, note, 10.5, INK3, "start"))
    out("f535_timeline", 1060, 590, b)


def f536_reading():
    """延伸阅读：八本"""
    b = [title(70, 52, "读完以后读什么", 19),
         sub(70, 74, "八本，按「读起来难不难」排。前两本可以在书店站着翻完，后两本需要一支笔和一堆草稿纸。")]
    books = [("《数学：它的内容，方法和意义》", "亚历山大洛夫 等", "第一卷最好读；每章独立，可以跳着看（配第四、六章）"),
             ("《什么是数学》", "柯朗 / 罗宾", "对「证明是什么」讲得最耐心的老书（配第四章）"),
             ("《数学天书中的证明》", "艾格纳 / 齐格勒", "四十来个漂亮证明，每个几页（配第二、八章）"),
             ("《怎样解题》", "波利亚", "解题四步的源头；下册还会提到他（配全书）"),
             ("《从一到无穷大》", "伽莫夫", "无穷、拓扑、四维，讲得像聊天（配第七、八章）"),
             ("《数学桥》", "休伊特", "给要上大学的人看的过渡书（配第三、六章）"),
             ("《哥德尔、艾舍尔、巴赫》", "侯世达", "厚、怪、值得；自指那几章直接接第八章（配第八章）"),
             ("《素数之恋》", "德比夏尔", "黎曼猜想的故事，读完会知道问题有多大（配第二章）")]
    for i, (t, a, note) in enumerate(books):
        x = 70 + (i % 2) * 470
        y = 108 + (i // 2) * 108
        b.append(rect(x, y, 440, 92, CARD, LINE, 3))
        b.append(T(x + 16, y + 26, t, 12.5, INK, "start", "h"))
        b.append(T(x + 16, y + 48, a, 10.5, INK2, "start"))
        b.append(T(x + 16, y + 72, note, 10, INK3, "start"))
    out("f536_reading", 1060, 560, b)


ALL = [f501_endless, f502_herdsman, f512_tally, f513_roman, f514_place,
       f503_sieve, f515_factor, f516_gap, f517_euclid,
       f504_clock, f511_checkdigit, f518_calendar, f519_mod7,
       f505_threeproofs, f520_sqrt2, f521_induction, f522_anyone,
       f506_russell, f523_barber, f524_counter, f525_naive,
       f507_parallel, f526_axioms, f527_models, f528_choice,
       f508_hotel, f529_bijection, f530_countable, f531_diagpp,
       f509_diagonal, f510_godel, f532_halting, f533_turing,
       f534_standard, f535_timeline, f536_reading]

if __name__ == "__main__":
    print("数学卷上：%d 张" % len(ALL))
    for f in ALL:
        f()
