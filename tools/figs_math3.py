# -*- coding: utf-8 -*-
"""figs_math3.py — 数学卷下《抓几张牌，才能保证有一对？》全部插图（f701—f736）"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import svgkit as _sk
from svgkit import (svg, T, line, arrow, curve, box, chip, dot, title, sub, wrap,
                    axis, axisv, grid, bracket, badge)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "math3-kids", "assets")
os.makedirs(A, exist_ok=True)

PAPER = "#f4f0e6"
INK = "#1c1a15"
INK2 = "#4a453a"
INK3 = "#8a8271"
RED = "#7a3f2a"
TEAL = "#3f5a6b"
GOLD = "#7c6a2f"
LINE = "#d8d1bd"
CARD = "#fbf8ee"
SOFT = "#e8e1cb"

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
    d = " ".join("%s,%s" % p for p in pts)
    a = ' fill="%s" stroke="%s" stroke-width="%s"' % (fill or "none", stroke or INK2, w)
    if dash:
        a += ' stroke-dasharray="%s"' % dash
    return '<polygon points="%s"%s/>' % (d, a)


# ---------------- 序 · 抽屉里放几个苹果 ----------------
def f701_pigeon():
    b = [title(70, 52, "抽屉柜", 19),
         sub(70, 74, "全书地图：三条线索——数清有多少种、猜准会不会发生、以及四把刀。")]
    # 抽屉柜
    b.append(rect(70, 108, 300, 180, CARD, INK2, 3, 1.6))
    b.append(line(220, 108, 220, 288, INK2, 1.6))
    apples = [(140, 150), (180, 196), (110, 236)]
    for ax, ay in apples:
        b.append('<circle cx="%d" cy="%d" r="15" fill="#dcc9b4" stroke="%s" stroke-width="1.2"/>' % (ax, ay, INK3))
        b.append(line(ax, ay + 14, ax + 6, ay + 24, GOLD, 1.6))
    for k in range(2):
        b.append(rect(86 + k * 142, 250, 128, 12, SOFT, LINE, 2, 1))
    b.append(T(70, 316, "3 个苹果，2 个抽屉：必有一格至少 2 个", 11.5, INK2, "start", "h"))
    # 三条线索
    rows = [("🟥 数清", "多少种可能", "二、三章：乘法原理、排列组合、容斥", RED),
            ("🟦 猜准", "会不会发生", "六、七章：期望、赔率、大数定律", TEAL),
            ("🟨 四把刀", "没思路时怎么下手", "一、四、五、八章：抽屉、不变量、极端、构造", GOLD)]
    for i, (tag, what, where, col) in enumerate(rows):
        y = 108 + i * 92
        b.append(rect(430, y, 560, 76, CARD, LINE, 3))
        b.append(rect(430, y, 5, 76, col, None, 0))
        b.append(T(452, y + 30, tag, 13, col, "start", "h"))
        b.append(T(540, y + 30, what, 12, INK2, "start"))
        b.append(T(452, y + 56, where, 10.5, INK3, "start"))
    b.append(T(70, 372, "三条线索不是三个难度，是三类问题：有多少、会不会、怎么办。", 11.5, INK3, "start"))
    out("f701_pigeon", 1060, 400, b)


# ---------------- 一 · 抽屉原理 ----------------
def f702_socks():
    b = [title(70, 52, "摸几只袜子", 19),
         sub(70, 74, "抽屉里有三种颜色的袜子，摸黑拿。要「保证」有一双同色，得先算最坏能坏到什么程度。")]
    cols = ["#b0855f", "#5c7080", "#8a8a6e"]
    for k in range(3):
        b.append('<ellipse cx="%d" cy="%d" rx="20" ry="28" fill="%s" stroke="%s" stroke-width="1.2"/>'
                 % (120 + k * 56, 150, cols[k], INK3))
        b.append(T(120 + k * 56, 202, ["黑", "蓝", "灰"][k], 10.5, INK3, "middle"))
    # 前三只各一色
    b.append(T(330, 120, "最坏：前三只各一色", 12, INK, "start", "h"))
    for k in range(3):
        b.append('<ellipse cx="%d" cy="%d" rx="18" ry="26" fill="%s" stroke="%s" stroke-width="1.2"/>'
                 % (360 + k * 56, 176, cols[k], INK3))
    b.append(T(430, 226, "没有一双同色", 10.5, INK3, "middle"))
    b.append(arrow(360, 240, 640, 240, INK3, 1.6))
    b.append(T(500, 262, "第 4 只", 10.5, RED, "start", "h"))
    b.append('<ellipse cx="688" cy="240" rx="18" ry="26" fill="%s" stroke="%s" stroke-width="2"/>' % ("#e6d6c2", RED))
    b.append(T(688, 292, "必然重复一色", 10.5, RED, "middle", "h"))
    b.append(box(70, 320, 920, 96, ["一般化：k 种颜色，要保证有一双同色，需要摸 k + 1 只",
                                     "最坏情况是「每种颜色各摸一只」，此时还没有一双；再摸一只，必然重复。",
                                     "所以「保证」这个问法，等价于「先让最坏情况发生，再往前一步」。"],
                 accent=RED, tsize=12.5, bsize=11, align="start"))
    out("f702_socks", 1060, 440, b)


def f713_worst():
    b = [title(70, 52, "最坏情况走一遍", 19),
         sub(70, 74, "「保证」不是「大概」。它的意思是：连最坏的那种走法都逃不掉。所以先让最坏发生。")]
    steps = [("第 1 只", "放进第 1 个抽屉", "还没重复", GOLD),
             ("第 2 只", "放进第 2 个抽屉", "还没重复", GOLD),
             ("第 3 只", "放进第 3 个抽屉", "还没重复", GOLD),
             ("第 4 只", "三个抽屉都满了", "只能重复", RED)]
    for i, (h, d, res, col) in enumerate(steps):
        y = 112 + i * 84
        b.append(badge(100, y + 22, i + 1, col))
        b.append(T(130, y + 16, h, 12, INK, "start", "h"))
        b.append(T(130, y + 40, d, 11, INK2, "start"))
        b.append(T(480, y + 28, res, 11.5, col, "start", "h"))
        for k in range(4):
            filled = k < min(i + 1, 3) or (i == 3 and k == 0)
            b.append(rect(650 + k * 68, y, 56, 48, "#e6d6c2" if filled and k < 3 else CARD, INK3, 2))
    b.append(T(650, 456, "四个抽屉（示意）", 10.5, INK3, "start"))
    b.append(T(70, 480, "这条「先让最坏发生」的思路，是本章所有题的通用起手式。", 11.5, INK3, "start"))
    out("f713_worst", 1060, 504, b)


def f714_dirichlet():
    b = [title(70, 52, "狄利克雷原理", 19),
         sub(70, 74, "n 个抽屉，n+1 个东西。如果每格最多一个，就只能装 n 个——装不下。证明只用了这一句。")]
    for k in range(5):
        b.append(rect(90 + k * 100, 130, 84, 120, CARD, INK2, 3, 1.6))
        b.append(T(132 + k * 100, 272, str(k + 1), 11, INK3, "middle"))
    b.append(T(310, 300, "5 个抽屉", 11.5, INK2, "middle"))
    for k in range(6):
        cx = 120 + k * 66
        b.append('<circle cx="%d" cy="%d" r="13" fill="%s" stroke="%s" stroke-width="1.2"/>' % (cx, 190, "#dcc9b4", INK3))
    b.append(T(300, 340, "6 个东西", 11.5, RED, "middle", "h"))
    b.append(box(70, 372, 920, 96, ["为什么要写成「原理」而不是「常识」",
                                     "因为它可以被反复使用，而且每一次都要重新造抽屉。",
                                     "「n+1 个放进 n 个」是它的骨架；真正的功夫在「什么东西算一个，什么算一个抽屉」。",
                                     "第一章那道倍数题，抽屉是「奇数部分」——这个抽屉不是题目给的，是你造出来的。"],
                 accent=TEAL, tsize=12.5, bsize=11, align="start"))
    out("f714_dirichlet", 1060, 488, b)


def f715_drawer():
    b = [title(70, 52, "一般形式", 19),
         sub(70, 74, "n 个抽屉、kn+1 个东西，必有一个抽屉里至少有 k+1 个。k = 1 就是最普通的那句话。")]
    cases = [("k = 1", "3 个东西，2 个抽屉", "必有一格 2 个", RED),
             ("k = 2", "7 个东西，3 个抽屉", "必有一格 3 个", TEAL),
             ("k = 3", "13 个东西，4 个抽屉", "必有一格 4 个", GOLD)]
    for i, (k, setup, res, col) in enumerate(cases):
        y = 112 + i * 92
        b.append(T(70, y + 22, k, 13, col, "start", "h"))
        b.append(T(140, y + 22, setup, 11.5, INK2, "start"))
        b.append(T(380, y + 22, "→  " + res, 11.5, col, "start", "h"))
        n = [2, 3, 4][i]
        cnt = [3, 7, 13][i]
        for d in range(n):
            b.append(rect(600 + d * 62, y, 52, 40, CARD, INK2, 2, 1))
        for c in range(min(cnt, 13)):
            cx = 606 + (c % n) * 62 + 8
            cy = y + 8 + (c // n) * 11
            b.append(dot(cx, cy, 3.4, "#c9ac8e"))
    b.append(box(70, 400, 920, 88, ["12 个月，13 个人 → 必有一个月有 2 个人",
                                     "12 个月，40 个人 → 40 = 3 × 12 + 4，必有一个月有 4 个人",
                                     "把 n 和 k 认准，答案就出来了——难的是认出「谁是抽屉」。"],
                 accent=RED, tsize=12.5, bsize=11, align="start"))
    out("f715_drawer", 1060, 508, b)


# ---------------- 二 · 计数 ----------------
def f703_tree():
    b = [title(70, 52, "分步长成一棵树", 19),
         sub(70, 74, "三件上衣、四条裤子。先选上衣，再选裤子，每一步的分支数相乘——这就是乘法原理。")]
    b.append(T(70, 118, "上衣", 11.5, INK3, "start", "h"))
    b.append(T(330, 118, "裤子", 11.5, INK3, "start", "h"))
    for i in range(3):
        y = 160 + i * 90
        b.append(rect(80, y, 110, 46, "#e8e1cb", INK3, 2))
        b.append(T(135, y + 30, "上衣 %d" % (i + 1), 10.5, INK2, "middle"))
        for j in range(4):
            yy = 118 + i * 90 + j * 24
            if yy > 400:
                continue
            b.append(line(190, y + 23, 330, yy + 12, LINE, 1))
            b.append(rect(340, yy, 92, 20, CARD, LINE, 1, .9))
            b.append(T(386, yy + 14, "裤 %d" % (j + 1), 9, INK3, "middle"))
    b.append(T(470, 160, "3 × 4 = 12 种穿法", 13, RED, "start", "h"))
    b.append(T(470, 190, "叶子数 = 每一层的分支数相乘", 11, INK2, "start"))
    b.append(box(470, 226, 520, 96, ["什么时候用乘：两步「接着做」", "先选上衣，再选裤子——两件事都要做，所以乘。",
                                       "什么时候用加：两件事「二选一」", "坐飞机或者坐高铁——只做一件，所以加。"],
                 accent=TEAL, tsize=12, bsize=10.5, align="start"))
    b.append(box(470, 340, 520, 84, ["12 种，你从来没数过", "但每天都在用。这类数不清的东西，正是计数的地盘。"],
                 accent=GOLD, tsize=12, bsize=10.5, align="start"))
    out("f703_tree", 1060, 448, b)


def f704_grid():
    b = [title(70, 52, "网格里的路", 19),
         sub(70, 74, "4 步向右、3 步向上，一共 7 步。任何一条走法都是这 7 步的一种排列。")]
    cell = 54
    x0, y0 = 130, 130
    b.append(grid(x0, y0, cell, 5, 4, stroke=LINE))
    nums = [[1, 5, 15, 35, 70], [1, 4, 10, 20, 35], [1, 3, 6, 10, 15], [1, 2, 3, 4, 5]]
    for j in range(4):
        for i in range(5):
            b.append(T(x0 + i * cell + cell / 2, y0 + (3 - j) * cell + cell / 2 + 5,
                       str(nums[j][i]), 10.5, RED if (i == 4 and j == 0) else INK3, "middle"))
    b.append(dot(x0, y0 + 3 * cell, 5, RED))
    b.append(T(x0 - 12, y0 + 3 * cell + 4, "起点", 9.5, INK3, "end"))
    b.append(dot(x0 + 4 * cell, y0, 5, RED))
    b.append(T(x0 + 4 * cell - 6, y0 - 12, "终点", 9.5, RED, "end", "h"))
    b.append(box(460, 130, 530, 100, ["格子里的数怎么来的", "每个格子 = 左边格子的数 + 下面格子的数。",
                                       "走到这个格子的所有路线，都要从左边或下面进来。",
                                       "最右上角是 35。"],
                 accent=RED, tsize=12, bsize=10.5, align="start"))
    b.append(box(460, 246, 530, 100, ["它也是个组合数", "7 步里挑 3 步「向上」：C(7,3) = 35。",
                                       "挑哪三步都行，顺序由「上」和「右」自己决定。",
                                       "所以走法数 = 从 7 个位置里挑 3 个。"],
                 accent=TEAL, tsize=12, bsize=10.5, align="start"))
    b.append(T(70, 392, "这条路清之后，很多「看起来是几何」的题就变成了计数题。", 11.5, INK3, "start"))
    out("f704_grid", 1060, 414, b)


def f716_perm():
    b = [title(70, 52, "排成一列", 19),
         sub(70, 74, "五个位置，一个一个放。每放一个，可选的就少一个——所以是 5 × 4 × 3 × 2 × 1。")]
    xs = [110, 200, 290, 380, 470]
    for i, x in enumerate(xs):
        b.append(rect(x, 140, 70, 70, CARD, INK2, 3, 1.4))
        b.append(T(x + 35, 185, ["5", "4", "3", "2", "1"][i], 20, RED if i == 0 else INK2, "middle", "h"))
        b.append(T(x + 35, 236, "第 %d 个位置" % (i + 1), 9.5, INK3, "middle"))
        b.append(T(x + 35, 122, "%d 种选法" % [5, 4, 3, 2, 1][i], 9.5, INK3, "middle"))
    b.append(T(560, 185, "= 120", 18, RED, "start", "h"))
    b.append(T(560, 214, "5! 读作「5 的阶乘」", 11, INK3, "start"))
    b.append(box(70, 274, 920, 96, ["阶乘不是定义，是数出来的",
                                     "第一个位置 5 种、第二个 4 种……每一个选择都让剩下的少一个，所以相乘。",
                                     "如果只排前三个位置：5 × 4 × 3 = 60，也可以写成 5!/2!。",
                                     "为什么除以 2!？因为 5! 里多乘了后面两个位置的排法，而那些位置根本没用上。"],
                 accent=RED, tsize=12.5, bsize=11, align="start"))
    out("f716_perm", 1060, 390, b)


def f717_choose():
    b = [title(70, 52, "挑出来：为什么要除", 19),
         sub(70, 74, "从 5 个人里挑 3 个组队，顺序不算不同。先按「排」数出 60，再除掉组内的重复。")]
    b.append(T(70, 120, "先按顺序数：60 种", 12, INK, "start", "h"))
    orders = [("ABC", True), ("ACB", False), ("BAC", False), ("BCA", False), ("CAB", False), ("CBA", False)]
    for k, (s, first) in enumerate(orders):
        x = 80 + (k % 3) * 130
        y = 146 + (k // 3) * 48
        b.append(rect(x, y, 110, 34, "#e6d6c2" if first else CARD, LINE, 2))
        b.append(T(x + 55, y + 22, s, 12, RED if first else INK3, "middle", "h" if first else ""))
    b.append(T(70, 268, "这 6 个，都是「同一个人队」", 11, RED, "start", "h"))
    b.append(bracket(80, 500, 290, "6 种排法 = 3! ", up=False, stroke=GOLD))
    b.append(T(70, 340, "60 ÷ 6 = 10 种队伍", 15, RED, "start", "h"))
    b.append(box(560, 130, 430, 106, ["除法的意思是「同一个东西被数了几遍」", "三个人内部怎么排，都算同一队，",
                                       "而三个人有 3! = 6 种排法。", "所以数出来的 60，每种队伍多算了 6 次。"],
                 accent=RED, tsize=12, bsize=10.5, align="start"))
    b.append(box(560, 250, 430, 106, ["判断排列还是组合，只问一句", "把两个结果交换一下，是不是同一个结果？",
                                       "是 → 组合（除以重复）。", "不是 → 排列（顺序算不同）。"],
                 accent=TEAL, tsize=12, bsize=10.5, align="start"))
    b.append(T(70, 396, "「除以 k!」不用背，只要想清楚：我数的对象，被重复数了几遍。", 11.5, INK3, "start"))
    out("f717_choose", 1060, 418, b)


# ---------------- 三 · 容斥 ----------------
def f705_venn():
    b = [title(70, 52, "三个圆", 19),
         sub(70, 74, "加三次、减三次、再加一次。每一块都要刚好被算一次——这是容斥唯一的要求。")]
    cx, cy, r = 400, 230, 106
    centers = [(cx - 60, cy - 40, RED), (cx + 60, cy - 40, TEAL), (cx, cy + 60, GOLD)]
    for x, y, col in centers:
        b.append('<circle cx="%d" cy="%d" r="%d" fill="%s" fill-opacity=".10" stroke="%s" stroke-width="1.6"/>'
                 % (x, y, r, col, col))
    b.append(T(cx - 130, cy - 70, "A", 14, RED, "middle", "h"))
    b.append(T(cx + 130, cy - 70, "B", 14, TEAL, "middle", "h"))
    b.append(T(cx, cy + 160, "C", 14, GOLD, "middle", "h"))
    b.append(T(cx - 118, cy + 10, "+1", 11, RED, "middle"))
    b.append(T(cx + 118, cy + 10, "+1", 11, TEAL, "middle"))
    b.append(T(cx, cy + 110, "+1", 11, GOLD, "middle"))
    b.append(T(cx, cy - 6, "+1", 11, RED, "middle", "h"))
    b.append(box(560, 120, 430, 116, ["用公式之前，先看「每一块算了几次」",
                                        "三块都算一次，是对的；",
                                        "两两重叠的块被算了两次，要减一次；",
                                        "中间那块被加了三次、减了三次，变成 0，最后要加回来一次。"],
                 accent=RED, tsize=12, bsize=10.5, align="start"))
    b.append(box(560, 250, 430, 116, ["所以公式是「加—减—加」", "|A∪B∪C| = |A|+|B|+|C| − |A∩B| − |A∩C| − |B∩C| + |A∩B∩C|",
                                        "四个集合就是「加—减—加—减」。",
                                        "不要背符号，要数次数。"],
                 accent=TEAL, tsize=12, bsize=10.5, align="start"))
    b.append(T(70, 432, "容斥不是公式，是「补账」：哪块算多了就减，哪块减多了就加。", 11.5, INK3, "start"))
    out("f705_venn", 1060, 454, b)


def f718_three():
    b = [title(70, 52, "每一块只算一次", 19),
         sub(70, 74, "把三个圆切成七块（不含外面）。数一数每一块在公式里被算了几次，就知道符号该是什么。")]
    regions = [("只属于 A", "+1", RED), ("只属于 B", "+1", TEAL), ("只属于 C", "+1", GOLD),
               ("A∩B", "+1+1−1 = +1", RED), ("A∩C", "+1+1−1 = +1", RED),
               ("B∩C", "+1+1−1 = +1", TEAL), ("A∩B∩C", "+1+1+1−1−1−1+1 = +1", INK2)]
    for i, (nm, cnt, col) in enumerate(regions):
        y = 116 + i * 46
        b.append(T(70, y + 4, nm, 11.5, INK, "start", "h"))
        b.append(T(210, y + 4, cnt, 11, col, "start"))
    b.append(box(560, 116, 430, 200, ["这张表说明了什么",
                                        "七个区域，每个都恰好算「1」次。",
                                        "所以公式只需要满足这一件事——",
                                        "至于符号怎么排，是算出来的，不是记下来的。"],
                 accent=RED, tsize=12.5, bsize=11, align="start"))
    b.append(T(70, 452, "竞赛里判断容斥写对没写对，最快的办法就是这张表：挑中间那块，看它被加减了几次。", 11.5, INK3, "start"))
    out("f718_three", 1060, 474, b)


def f719_inout():
    b = [title(70, 52, "先加后减", 19),
         sub(70, 74, "会游泳 25 人，会骑车 22 人，两样都会 12 人。两样至少会一样的：25 + 22 − 12 = 35。")]
    cx1, cx2, cy, r = 300, 480, 230, 130
    b.append('<circle cx="%d" cy="%d" r="%d" fill="%s" fill-opacity=".10" stroke="%s" stroke-width="1.6"/>' % (cx1, cy, r, RED, RED))
    b.append('<circle cx="%d" cy="%d" r="%d" fill="%s" fill-opacity=".10" stroke="%s" stroke-width="1.6"/>' % (cx2, cy, r, TEAL, TEAL))
    b.append(T(cx1 - 70, cy - 8, "25", 15, RED, "middle", "h"))
    b.append(T(cx2 + 70, cy - 8, "22", 15, TEAL, "middle", "h"))
    b.append(T((cx1 + cx2) / 2, cy - 8, "12", 15, INK, "middle", "h"))
    b.append(T((cx1 + cx2) / 2, cy + 24, "两样都会", 9.5, INK3, "middle"))
    b.append(T(cx1, cy + r + 34, "游泳", 11, INK2, "middle"))
    b.append(T(cx2, cy + r + 34, "骑车", 11, INK2, "middle"))
    b.append(box(660, 130, 330, 120, ["为什么不能直接加", "25 + 22 = 47，但全班只有 40 人。",
                                        "多出来的是「两样都会」的那 12 个人，", "他们被数了两遍。", "所以减一次：35。"],
                 accent=RED, tsize=12, bsize=10.5, align="start"))
    b.append(box(660, 266, 330, 106, ["公式只有一句", "并集 = 各自之和 − 交集",
                                        "三个集合时，再加回三块重叠。", "（见上一页）"],
                 accent=TEAL, tsize=12, bsize=10.5, align="start"))
    out("f719_inout", 1060, 420, b)


def f720_birthday():
    b = [title(70, 52, "四十个人的生日", 19),
         sub(70, 74, "「一个都没有」好算得多：365/365 × 364/365 × 363/365 × … 乘到第 40 项。")]
    b.append(T(70, 120, "第 1 个人：随便哪天", 11, INK2, "start"))
    b.append(T(370, 120, "365/365", 11, RED, "start", "h"))
    b.append(T(70, 152, "第 2 个人：不能跟他同天", 11, INK2, "start"))
    b.append(T(370, 152, "364/365", 11, RED, "start", "h"))
    b.append(T(70, 184, "第 3 个人：不能跟前两个同天", 11, INK2, "start"))
    b.append(T(370, 184, "363/365", 11, RED, "start", "h"))
    b.append(T(70, 216, "…", 11, INK3, "start"))
    b.append(T(70, 248, "第 40 个人：不能跟前 39 个同天", 11, INK2, "start"))
    b.append(T(370, 248, "326/365", 11, RED, "start", "h"))
    b.append(line(70, 268, 470, 268, LINE, 1.2))
    b.append(T(70, 296, "乘起来 ≈ 0.109", 12, INK, "start", "h"))
    b.append(T(70, 326, "所以「至少一对同天」≈ 1 − 0.109 = 0.891", 12.5, RED, "start", "h"))
    # 曲线
    ox, oy = 560, 340
    b.append(axis(ox, oy, 980, stroke=INK2))
    b.append(axisv(ox, oy, 140, ticks=[140, 240, 340], labels=["100%", "50%", "0"]))
    pts = []
    for n in range(1, 41):
        p = 1.0
        for k in range(n):
            p *= (365 - k) / 365
        pts.append((ox + (n - 1) * 10.2, oy - (1 - p) * 190))
    b.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="2.2"/>'
             % (" ".join("%.1f,%.1f" % q for q in pts), RED))
    b.append(dot(ox + 22 * 10.2, oy - 0.5 * 190, 4.5, TEAL))
    b.append(T(ox + 22 * 10.2 + 8, oy - 0.5 * 190 - 8, "23 人：过半", 9.5, TEAL, "start", "h"))
    b.append(T(ox + 396, oy - 0.891 * 190 - 10, "40 人：89%", 9.5, RED, "end", "h"))
    b.append(T(770, 372, "人数", 10, INK3, "middle"))
    b.append(T(70, 420, "这个数让很多人不舒服：直觉算的是「有没有人和我同天」，不是「任意两个人之间」。", 11.5, INK3, "start"))
    b.append(T(70, 444, "40 人之间有 780 对，而「和我同天」只比 40 次——这就是差别。", 11.5, INK3, "start"))
    out("f720_birthday", 1060, 470, b)


# ---------------- 四 · 不变量 ----------------
def f706_board():
    b = [title(70, 52, "剪掉两个对角的棋盘", 19),
         sub(70, 74, "黑白各 32 格。每张骨牌盖一黑一白——31 张要盖 31 黑 31 白，可剪完只剩 30 和 32。")]
    cell = 34
    x0, y0 = 120, 120

    def paint(i, j):
        if (i, j) in [(0, 0), (7, 7)]:
            return None
        return "#3f4a44" if (i + j) % 2 == 0 else CARD

    b.append(grid(x0, y0, cell, 8, 8, paint=paint, stroke=LINE, w=1))
    b.append(T(x0 + 4 * cell, y0 - 12, "黑 32，白 32", 11, INK2, "middle"))
    b.append(T(x0 + 4 * cell, y0 + 8 * cell + 26, "剪掉两个对角：黑 30，白 32", 11.5, RED, "middle", "h"))
    # 骨牌
    b.append(rect(520, 130, 96, 44, CARD, INK2, 3, 1.6))
    b.append(line(568, 130, 568, 174, INK2, 1.6))
    b.append(rect(520, 136, 44, 32, "#3f4a44", None, 0))
    b.append(T(650, 158, "一张骨牌盖相邻两格 = 一黑一白", 11.5, INK2, "start"))
    b.append(box(520, 200, 460, 96, ["所以这题不需要试任何一种摆法", "31 张骨牌 → 必须盖 31 黑 31 白。",
                                       "棋盘只剩 30 黑 32 白。", "数量不对，铺不满。"],
                 accent=RED, tsize=12, bsize=11, align="start"))
    b.append(box(520, 316, 460, 96, ["换一种剪法，结论就变了", "剪掉两个异色的角：黑 31 白 31。",
                                       "这时数量对得上，而且真的能铺成。", "染色论证是真的在起作用。"],
                 accent=TEAL, tsize=12, bsize=11, align="start"))
    out("f706_board", 1060, 460, b)


def f707_parity():
    b = [title(70, 52, "七枚硬币", 19),
         sub(70, 74, "每次翻两枚。正面数的奇偶性永远不变：7 是奇数，0 是偶数，所以永远到不了。")]
    rows = [("开始", [1, 1, 1, 1, 1, 1, 1], "正面 7（奇）"),
            ("翻一次", [1, 0, 0, 1, 1, 1, 1], "正面 5（奇）"),
            ("翻两次", [0, 0, 0, 0, 1, 1, 1], "正面 3（奇）"),
            ("目标", [0, 0, 0, 0, 0, 0, 0], "正面 0（偶）✗")]
    for i, (nm, st, note) in enumerate(rows):
        y = 118 + i * 74
        b.append(T(70, y + 22, nm, 11.5, INK, "start", "h"))
        for k, v in enumerate(st):
            x = 180 + k * 52
            b.append('<circle cx="%d" cy="%d" r="19" fill="%s" stroke="%s" stroke-width="1.4"/>'
                     % (x, y + 16, "#c9ac8e" if v else CARD, INK3))
            if v:
                b.append(T(x, y + 21, "正", 10, INK2, "middle"))
            else:
                b.append(T(x, y + 21, "反", 10, INK3, "middle"))
        b.append(T(600, y + 21, note, 11.5, RED if i == 3 else INK2, "start", "h"))
    b.append(box(70, 428, 920, 88, ["每一步，正面数的变化只能是 −2、0、+2",
                                     "所以「正面数的奇偶」在每一步都不变。",
                                     "起点是奇数、终点是偶数 → 走不到。",
                                     "这就是不变量：找一个被操作「锁住」的量。"],
                 accent=RED, tsize=12.5, bsize=11, align="start"))
    out("f707_parity", 1060, 528, b)


def f721_domino():
    b = [title(70, 52, "骨牌为什么必须一黑一白", 19),
         sub(70, 74, "骨牌盖的是「相邻两格」，而相邻两格在棋盘上必定异色。这一条是染色法全部力量的来源。")]
    cell = 40
    x0, y0 = 120, 120

    def paint(i, j):
        return "#3f4a44" if (i + j) % 2 == 0 else CARD

    b.append(grid(x0, y0, cell, 6, 4, paint=paint, stroke=LINE, w=1))
    for (i, j) in [(0, 0), (2, 1), (4, 2)]:
        b.append(rect(x0 + i * cell, y0 + j * cell, cell * 2, cell, "none", RED, 0, 2.4))
    b.append(T(120, y0 + 4 * cell + 26, "每一张骨牌盖住的两格，一定一黑一白", 11.5, RED, "start", "h"))
    b.append(box(520, 120, 460, 106, ["染色法的通用套路", "① 给格子赋值（黑 = +1，白 = −1）",
                                        "② 看每种覆盖方式的「总代价」", "③ 比较起点与终点的代价"],
                 accent=RED, tsize=12, bsize=11, align="start"))
    b.append(box(520, 244, 460, 106, ["它能做什么", "排除「数量不平衡」的局面。",
                                        "也能处理「模 3 染色」之类的变体。",
                                        "不能做：证明「能铺」——那是构造的活。"],
                 accent=TEAL, tsize=12, bsize=11, align="start"))
    b.append(T(70, 386, "染色和奇偶是同一件事的两种说法：都在找一个「每次操作都固定不变」的量。", 11.5, INK3, "start"))
    out("f721_domino", 1060, 408, b)


def f722_invariant():
    b = [title(70, 52, "不变量三步", 19),
         sub(70, 74, "找不变量、算起点、算终点。三个值一摆，能不能到就清楚了。")]
    steps = [("① 找", "找一个量，它在每一步操作下都不变", "奇偶、染色代价、模 n 的余数", TEAL),
             ("② 算起点", "初始局面里，这个量是多少", "比如：7（奇数）", RED),
             ("③ 算终点", "目标局面里，这个量是多少", "比如：0（偶数）", RED)]
    for i, (h, d, eg, col) in enumerate(steps):
        y = 116 + i * 100
        b.append(badge(100, y + 30, i + 1, col, r=16))
        b.append(T(130, y + 22, h, 12.5, INK, "start", "h"))
        b.append(T(130, y + 50, d, 11, INK2, "start"))
        b.append(T(620, y + 36, eg, 11, INK3, "start"))
    b.append(box(70, 420, 920, 84, ["两个值不同 → 到不了（这就是结论，不需要再试）",
                                     "两个值相同 → 不知道。不变量只能否定，不能肯定。"],
                 accent=GOLD, tsize=12.5, bsize=11, align="start"))
    out("f722_invariant", 1060, 524, b)


# ---------------- 五 · 极端 ----------------
def f708_extreme():
    b = [title(70, 52, "取最小的那个正距离", 19),
         sub(70, 74, "在所有「点—直线」组合里，取点到直线距离最小且不为零的那一对。它是这把刀的全部起点。")]
    # 点与线
    b.append(line(120, 320, 620, 240, INK2, 1.6))
    pts = [(200, 150), (320, 190), (450, 210), (560, 170)]
    for p in pts:
        b.append(dot(p[0], p[1], 4.5, INK3))
    b.append(dot(450, 210, 5, RED))
    b.append(T(450, 196, "P", 11, RED, "middle", "h"))
    b.append(line(450, 210, 450, 268, RED, 1.4, dash="4 3"))
    b.append(T(458, 250, "最小正距离", 9.5, RED, "start"))
    # 更小的距离
    b.append(line(320, 190, 560, 170, TEAL, 1.2, dash="5 4"))
    b.append(T(430, 168, "有第三个点时，能造出更小的距离", 10, TEAL, "middle"))
    b.append(box(70, 356, 920, 92, ["为什么「最小」这么有力",
                                     "它等于多了一条已知条件：「没有比它更小的了」。",
                                     "所以你只要造出一个更小的，就矛盾——这就是反证的支点。",
                                     "刀砍下去的那一下，砍的是「假设线上还有第三个点」。"],
                 accent=RED, tsize=12.5, bsize=11, align="start"))
    out("f708_extreme", 1060, 464, b)


def f723_min():
    b = [title(70, 52, "最大、最小、最边上", 19),
         sub(70, 74, "「最」这个字自带条件：它不能再往那个方向走了。这话可以当已知条件用。")]
    kinds = [("最大", "比它更大的不存在", "「在最大的里面，再取编号最小的」"),
             ("最小", "比它更小的不存在", "「取最小正距离」"),
             ("最边上", "再往外就出去了", "「最靠左的那个点」"),
             ("最远", "再远就够不着了", "「离圆心最远的那个」")]
    for i, (k, mean, ex) in enumerate(kinds):
        x = 70 + (i % 2) * 470
        y = 110 + (i // 2) * 116
        b.append(rect(x, y, 440, 96, CARD, LINE, 3))
        b.append(T(x + 16, y + 30, k, 14, RED, "start", "h"))
        b.append(T(x + 16, y + 56, mean, 11, INK2, "start"))
        b.append(T(x + 16, y + 78, "例：" + ex, 10.5, INK3, "start"))
    b.append(T(70, 366, "取极端之后，你手上的条件从「题给的」变成「题给的 + 它不能再更极端」。", 11.5, INK2, "start"))
    b.append(T(70, 390, "这一条额外的信息，往往就是证明缺的那一半。", 11.5, INK3, "start"))
    out("f723_min", 1060, 412, b)


def f724_descend():
    b = [title(70, 52, "无穷递降", 19),
         sub(70, 74, "假设有反例，就造出一个更小的反例；再小，再小——而自然数总有个底。")]
    for k in range(6):
        x = 110 + k * 130
        r = 54 - k * 8
        b.append('<circle cx="%d" cy="%d" r="%d" fill="%s" stroke="%s" stroke-width="1.5"/>'
                 % (x + 40, 210, r, "#e8e1cb" if k == 0 else CARD, INK3))
        if k < 5:
            b.append(arrow(x + 40 + r + 6, 210, x + 130 + 40 - (54 - (k + 1) * 8) - 6, 210, INK3, 1.5))
    b.append(T(150, 130, "假设有一个反例", 11, RED, "middle", "h"))
    b.append(T(910, 130, "越造越小", 11, INK3, "middle"))
    b.append(T(530, 300, "自然数不能无限下降 → 矛盾", 12, RED, "middle", "h"))
    b.append(box(70, 330, 920, 92, ["它和「反证」是同一件事，只是换了个说法",
                                     "√2 不是分数那题，可以写成：假设 p/q 最简，推出还能再约——",
                                     "「还能再约」就是「造出一个更小的反例」。",
                                     "费马最爱用这一招，他管它叫「无穷递降法」。"],
                 accent=GOLD, tsize=12.5, bsize=11, align="start"))
    out("f724_descend", 1060, 438, b)


def f725_corner():
    b = [title(70, 52, "六个人，两类关系", 19),
         sub(70, 74, "取一个人，他和其余五人要么认识、要么不认识——五条关系分进两个筐，必有一筐至少三人。")]
    cx, cy, r = 260, 210, 120
    b.append('<circle cx="%d" cy="%d" r="%d" fill="none" stroke="%s" stroke-width="1.2"/>' % (cx, cy, r + 20, LINE))
    b.append('<circle cx="%d" cy="%d" r="22" fill="%s" stroke="%s" stroke-width="1.8"/>' % (cx, cy, "#e8e1cb", RED))
    b.append(T(cx, cy + 5, "A", 13, RED, "middle", "h"))
    for k in range(5):
        a = math.radians(-90 + k * 72)
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        b.append('<circle cx="%d" cy="%d" r="15" fill="%s" stroke="%s" stroke-width="1.2"/>' % (x, y, CARD, INK3))
        b.append(line(cx + 22 * math.cos(a), cy + 22 * math.sin(a), x - 15 * math.cos(a), y - 15 * math.sin(a),
                      TEAL if k < 3 else LINE, 1.4, dash=None if k < 3 else "4 4"))
    b.append(T(500, 140, "认识的三个（同类）", 11, TEAL, "start", "h"))
    b.append(T(500, 168, "→ 他们之间若有一对认识，就连成三人互识", 10.5, INK2, "start"))
    b.append(T(500, 194, "→ 若两两都不认识，他们就是三人互不识", 10.5, INK2, "start"))
    b.append(box(500, 220, 470, 96, ["所以只需看那一堆里的三个人", "抽屉把五种关系压成两类，两类里必有一类至少三人。",
                                       "剩下的事，只看那三个人之间的关系。", "整道题就落到三行。"],
                 accent=RED, tsize=12, bsize=10.5, align="start"))
    b.append(T(70, 372, "这道题的真名是拉姆齐定理的一个特例（R(3,3) = 6）：足够大的系统里，一定有局部的秩序。", 11.5, INK3, "start"))
    out("f725_corner", 1060, 394, b)


# ---------------- 六 · 期望 ----------------
def f726_coin():
    b = [title(70, 52, "一局值多少钱", 19),
         sub(70, 74, "赢的时候赚 9 毛，输的时候亏 1 块。一半一半，平均每局亏 5 分。")]
    b.append('<circle cx="190" cy="200" r="74" fill="%s" stroke="%s" stroke-width="1.8"/>' % ("#e8e1cb", INK3))
    b.append(T(190, 190, "正", 22, RED, "middle", "h"))
    b.append(T(190, 226, "概率 1/2", 10, INK3, "middle"))
    b.append('<circle cx="380" cy="200" r="74" fill="%s" stroke="%s" stroke-width="1.8"/>' % (CARD, INK3))
    b.append(T(380, 190, "反", 22, TEAL, "middle", "h"))
    b.append(T(380, 226, "概率 1/2", 10, INK3, "middle"))
    b.append(T(190, 300, "赢 +0.9 元", 12, RED, "middle", "h"))
    b.append(T(380, 300, "输 −1 元", 12, TEAL, "middle", "h"))
    b.append(T(540, 200, "期望 = 0.5 × 0.9 + 0.5 × (−1) = −0.05 元", 13, INK, "start", "h"))
    b.append(box(70, 330, 920, 96, ["这个「平均」的意思",
                                     "不是「你下一局亏 5 分」——下一局你只会赢 9 毛或者亏 1 块。",
                                     "是「玩很多局之后，平均每局亏 5 分」。",
                                     "期望描述重复，不描述单次。"],
                 accent=RED, tsize=12.5, bsize=11, align="start"))
    out("f726_coin", 1060, 448, b)


def f709_casino():
    b = [title(70, 52, "一千局之后", 19),
         sub(70, 74, "每局亏 5 分。局数越多，平均值越贴近 −0.05，而波动只按 √n 增长。")]
    ox, oy = 130, 340
    b.append(axis(ox, oy, 760, stroke=INK2))
    b.append(axisv(ox, oy, 120, ticks=[120, 230, 340], labels=["+50", "0", "−50"]))
    b.append(line(ox, oy - 60, 760, oy - 60, INK3, 1.2, dash="5 5"))
    b.append(T(150, oy - 70, "期望线：每局 −0.05", 10, INK3, "start"))
    b.append('<path d="M%d,%d C%d,%d %d,%d %d,%d" fill="none" stroke="%s" stroke-width="2.2"/>'
             % (ox, oy - 10, ox + 120, oy - 40, ox + 300, oy - 50, 760, oy - 60, RED))
    b.append('<path d="M%d,%d C%d,%d %d,%d %d,%d" fill="none" stroke="%s" stroke-width="1" stroke-opacity=".55"/>'
             % (ox, oy - 10, ox + 120, oy - 110, ox + 300, oy - 130, 760, oy - 40, TEAL))
    b.append('<path d="M%d,%d C%d,%d %d,%d %d,%d" fill="none" stroke="%s" stroke-width="1" stroke-opacity=".55"/>'
             % (ox, oy - 10, ox + 120, oy + 70, ox + 300, oy + 40, 760, oy - 80, TEAL))
    b.append(T(770, oy - 80, "运气好的路径", 9.5, TEAL, "start"))
    b.append(T(770, oy - 56, "运气差的路径", 9.5, TEAL, "start"))
    b.append(T(770, oy - 30, "平均线", 9.5, RED, "start", "h"))
    b.append(T(440, 372, "局数", 10, INK3, "middle"))
    b.append(box(70, 396, 920, 88, ["一千局：平均亏 50 元，波动约 ±30 元",
                                     "一万局：平均亏 500 元，波动只有 ±95 元。",
                                     "平均按 n 增长，波动按 √n 增长——所以亏越来越「确定」。",
                                     "赌场不需要作弊，它只要次数。"],
                 accent=RED, tsize=12.5, bsize=11, align="start"))
    out("f709_casino", 1060, 504, b)


def f727_monty():
    b = [title(70, 52, "三扇门", 19),
         sub(70, 74, "不信就数。三种情况列完，「换」赢两次，「不换」赢一次。")]
    b.append(T(70, 118, "车在", 11, INK3, "start", "h"))
    b.append(T(180, 118, "你选了", 11, INK3, "start", "h"))
    b.append(T(300, 118, "主持人开", 11, INK3, "start", "h"))
    b.append(T(470, 118, "不换", 11, INK3, "start", "h"))
    b.append(T(600, 118, "换", 11, INK3, "start", "h"))
    rows = [("1 号", "1 号", "2 或 3 号", "赢", "输"),
            ("2 号", "1 号", "3 号", "输", "赢"),
            ("3 号", "1 号", "2 号", "输", "赢")]
    for i, r in enumerate(rows):
        y = 148 + i * 46
        b.append(line(70, y + 14, 700, y + 14, LINE, 1))
        for k, v in enumerate(r):
            x = [70, 180, 300, 470, 600][k]
            col = RED if v == "赢" else (TEAL if v == "输" else INK2)
            b.append(T(x, y, v, 11.5, col, "start", "h" if v in ("赢", "输") else ""))
    b.append(T(70, 320, "不换：1 胜 2 负。换：2 胜 1 负。所以换的胜率 2/3。", 12, RED, "start", "h"))
    b.append(box(70, 348, 920, 96, ["反直觉在哪儿",
                                     "主持人不是随机开门的——他知道车在哪儿，避开了它。",
                                     "所以你原来那 1/3 的胜率没变，剩下的 2/3 全压到另一扇门上。",
                                     "「信息」改变了概率，但只改变「没被选中的那些门」的概率。"],
                 accent=TEAL, tsize=12.5, bsize=11, align="start"))
    out("f727_monty", 1060, 470, b)


def f728_expect():
    b = [title(70, 52, "期望是一根杠杆", 19),
         sub(70, 74, "把每种结果画成一根柱子，高度是概率，位置是收益。期望就是这根杠杆的支点。")]
    ox, oy = 540, 300
    b.append(line(100, oy, 980, oy, INK2, 1.6))
    vals = [(-3, 0.1), (-1, 0.3), (0, 0.2), (2, 0.3), (5, 0.1)]
    for v, p in vals:
        x = ox + v * 55
        h = p * 400
        b.append(rect(x - 18, oy - h, 36, h, SOFT, INK3, 2))
        b.append(T(x, oy - h - 8, str(v), 10.5, INK2, "middle"))
        b.append(T(x, oy + 20, "p=%.1f" % p, 9, INK3, "middle"))
    ex = sum(v * p for v, p in vals)
    b.append(dot(ox + ex * 55, oy, 6, RED))
    b.append(T(ox + ex * 55, oy - 12, "期望 %.2f" % ex, 11, RED, "middle", "h"))
    b.append(box(70, 356, 920, 92, ["它就是「加权平均」",
                                     "每种结果的收益，乘以它的概率，加起来。",
                                     "写成一列更清楚：−3×0.1 + −1×0.3 + 0×0.2 + 2×0.3 + 5×0.1。",
                                     "「加权」的意思是：可能性大的，说话声音大。"],
                 accent=GOLD, tsize=12.5, bsize=11, align="start"))
    out("f728_expect", 1060, 464, b)


# ---------------- 七 · 大数定律 ----------------
def f710_shuffle():
    b = [title(70, 52, "交叉洗牌", 19),
         sub(70, 74, "把牌分成两半，交错插回去。每洗一次，牌序与原始的关联就减弱一半。")]
    # 一次洗牌
    b.append(T(70, 118, "分成两半", 11, INK3, "start", "h"))
    for k in range(8):
        b.append(rect(80 + k * 26, 140, 22, 34, "#e8e1cb" if k < 4 else CARD, LINE, 1))
    b.append(T(300, 162, "→", 16, INK3, "middle"))
    b.append(T(360, 118, "交错插回", 11, INK3, "start", "h"))
    order = [1, 5, 2, 6, 3, 7, 4, 8]
    for k, v in enumerate(order):
        b.append(rect(360 + k * 26, 140, 22, 34, "#e8e1cb" if v <= 4 else CARD, LINE, 1))
        b.append(T(371 + k * 26, 162, str(v), 9, INK3, "middle"))
    b.append(T(590, 118, "再洗一次", 11, INK3, "start", "h"))
    order2 = [1, 3, 5, 7, 2, 4, 6, 8]
    for k, v in enumerate(order2):
        b.append(rect(590 + k * 26, 140, 22, 34, "#e8e1cb" if v <= 2 else CARD, LINE, 1))
        b.append(T(601 + k * 26, 162, str(v), 9, INK3, "middle"))
    b.append(box(70, 208, 920, 96, ["为什么是「交叉」这么关键",
                                     "交叉洗牌一次，每张牌的位置变化最大，但「相邻的牌还相邻」的概率仍然很高。",
                                     "洗得越多次，这种残留的关联越弱——但弱得很不均匀（见下页的悬崖）。",
                                     "换成「把最上面一张插到中间」那种洗法，要洗一万次以上。"],
                 accent=RED, tsize=12.5, bsize=11, align="start"))
    b.append(box(70, 320, 920, 88, ["52 张牌的可能顺序：52! ≈ 8 × 10⁶⁷ 种",
                                      "「洗开」的标准不是「看着乱」，是「每种顺序出现的可能性差不多」。",
                                      "数学上用一个量测它：与均匀分布的「全变差距离」。"],
                 accent=TEAL, tsize=12.5, bsize=11, align="start"))
    out("f710_shuffle", 1060, 428, b)


def f731_7times():
    b = [title(70, 52, "七次之后的悬崖", 19),
         sub(70, 74, "交叉洗牌次数 vs 与均匀分布的距离。曲线在 7 附近突然掉下去，然后贴着地面。")]
    ox, oy = 140, 350
    b.append(axis(ox, oy, 960, stroke=INK2))
    b.append(axisv(ox, oy, 130, ticks=[130, 240, 350], labels=["1.0", "0.5", "0"]))
    pts = [(ox + k * 78, oy - h * 210) for k, h in
           [(0, 0.98), (1, 0.88), (2, 0.72), (3, 0.55), (4, 0.40), (5, 0.28),
            (6, 0.20), (7, 0.09), (8, 0.05), (9, 0.03), (10, 0.02)]]
    b.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="2.6"/>'
             % (" ".join("%.1f,%.1f" % p for p in pts), RED))
    for k, (x, y) in enumerate(pts):
        b.append(dot(x, y, 4, INK3 if k != 7 else RED))
        b.append(T(x, oy + 20, str(k), 9.5, RED if k == 7 else INK3, "middle"))
    b.append(T(ox + 7 * 78 + 26, oy - 0.20 * 210 - 14, "第 7 次：陡降", 10.5, RED, "start", "h"))
    b.append(T(560, 382, "洗牌次数（交叉洗牌）", 10.5, INK3, "middle"))
    b.append(T(140, 118, "距离最大值 1.0 = 完全没洗开", 10.5, INK3, "start"))
    b.append(box(70, 400, 920, 92, ["为什么是「悬崖」而不是「斜坡」",
                                     "很多随机过程都有这个形状，数学上叫 cutoff 现象。",
                                     "在悬崖左边：残留的规律还很明显；右边：再洗也没意义了。",
                                     "所以答案不是「越多越好」，是「够用就行——7 次」。"],
                 accent=RED, tsize=12.5, bsize=11, align="start"))
    out("f731_7times", 1060, 508, b)


def f729_lawlarge():
    b = [title(70, 52, "次数越多，频率越靠近概率", 19),
         sub(70, 74, "抛硬币：频率曲线越来越贴近 1/2，但它是「靠近」，不是「钉住」。")]
    ox, oy = 130, 350
    b.append(axis(ox, oy, 960, stroke=INK2))
    b.append(axisv(ox, oy, 130, ticks=[130, 240, 350], labels=["1.0", "0.5", "0"]))
    b.append(line(ox, oy - 130 + 15, 960, oy - 130 + 15, INK3, 1.2, dash="5 5"))
    b.append(T(700, oy - 128, "1/2", 10, INK3, "start"))
    import random
    random.seed(7)
    x, y, acc, n = ox, oy - 60, 0, 0
    path = []
    for k in range(1, 60):
        n += 4
        acc += sum(random.choice([0, 1]) for _ in range(4))
        f = acc / n
        path.append((ox + k * 13.5, oy - f * 160))
    b.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="1.8"/>'
             % (" ".join("%.1f,%.1f" % p for p in path), RED))
    b.append(T(500, 382, "抛的次数（每次 4 抛）", 10.5, INK3, "middle"))
    b.append(box(70, 400, 920, 96, ["「拉平」是误读",
                                     "抛 100 次得 60 正 40 反，再抛 100 次，正面不会「欠」回来。",
                                     "新的 100 次仍然各半，所以总数变成 110:90——差距没缩小，只是比例缩了。",
                                     "标准差按 √n 涨：比例上的偏差变小，绝对偏差变大。"],
                 accent=RED, tsize=12.5, bsize=11, align="start"))
    out("f729_lawlarge", 1060, 508, b)


def f730_samples():
    b = [title(70, 52, "样本量：5 次够不够", 19),
         sub(70, 74, "同样的真实值，样本越小，平均值跳得越厉害。所以小样本的差别，先当成噪声。")]
    import random
    for i, (nm, n, col) in enumerate([("测 3 次", 3, RED), ("测 10 次", 10, TEAL), ("测 30 次", 30, GOLD)]):
        x = 90 + i * 320
        b.append(T(x, 130, nm, 12, INK, "start", "h"))
        random.seed(11)
        for trial in range(6):
            s = sum(random.gauss(1.2, 0.35) for _ in range(n)) / n
            y = 160 + trial * 40
            b.append(line(x, y, x + 240, y, LINE, 1))
            px = x + min(240, max(0, (s - 0.7) / 1.0 * 240))
            b.append(dot(px, y, 4.5, col))
        b.append(T(x, 420, "波动 ≈ %.2f 秒" % (0.35 / math.sqrt(n)), 10.5, INK3, "start"))
    b.append(T(70, 456, "标准差除以 √n：3 次约 0.20，30 次约 0.064。所以 30 次的平均值稳得多。", 11.5, INK3, "start"))
    b.append(T(70, 480, "结论：小样本之间的差别，先当成噪声；要判断「真的变了」，要么多测，要么差别足够大。", 11.5, INK2, "start"))
    out("f730_samples", 1060, 506, b)


# ---------------- 八 · 构造与反证 ----------------
def f711_pairs():
    b = [title(70, 52, "对称着走", 19),
         sub(70, 74, "后手必胜的关键：让局面永远保持对称。对手动一边，你动另一边。")]
    # 一条对称线 + 圆桌
    cx, cy, r = 330, 230, 130
    b.append('<circle cx="%d" cy="%d" r="%d" fill="none" stroke="%s" stroke-width="1.2" stroke-dasharray="6 5"/>' % (cx, cy, r, INK3))
    for k in range(8):
        a = math.radians(15 + k * 45)
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        b.append(dot(x, y, 6, RED if k % 2 == 0 else TEAL))
    for k in range(4):
        a1 = math.radians(15 + k * 90)
        a2 = math.radians(15 + k * 90 + 45)
        b.append(line(cx + r * math.cos(a1), cy + r * math.sin(a1), cx + r * math.cos(a2), cy + r * math.sin(a2), INK3, 1))
    b.append(line(cx, cy - r - 20, cx, cy + r + 20, GOLD, 1.4, dash="5 5"))
    b.append(T(cx, cy + r + 42, "对称轴", 10, GOLD, "middle"))
    b.append(box(560, 130, 430, 200, ["配对策略怎么用", "① 找到局面里的对称（轴、中心、两两配对）",
                                        "② 先手一动，后手就在对称位置动同样的东西",
                                        "③ 对称性一旦建立，对手永远无法打破它",
                                        "④ 于是后手总能回应——最后一步一定是先手走完"],
                 accent=RED, tsize=12, bsize=10.5, align="start"))
    b.append(T(560, 352, "它适用于：圆形桌面摆硬币、取子游戏、棋盘上的对称攻防。", 11, INK3, "start"))
    out("f711_pairs", 1060, 404, b)


def f712_fivecard():
    b = [title(70, 52, "五张牌戏法", 19),
         sub(70, 74, "一个戏法串起三样工具：抽屉给出同花色，排列编码 1—6，同余算距离。")]
    # 五张牌
    cols = [RED, TEAL, GOLD, "#5c7080"]
    suits = [0, 0, 1, 2, 3]
    for k in range(5):
        x = 80 + k * 60
        b.append(rect(x, 120, 46, 64, CARD, INK3, 4, 1.4))
        b.append(T(x + 23, 160, str(k + 1), 15, cols[suits[k]], "middle", "h"))
        b.append(T(x + 23, 194, "花色 %d" % (suits[k] + 1), 8, INK3, "middle"))
    b.append(T(80, 218, "5 张，4 种花色 → 必有两张同花色", 11, RED, "start", "h"))
    steps = [("钥匙", "同花色的那张放第一张", "剩下那张藏起来", RED),
             ("编码", "剩下三张的 6 种排法 → 1—6", "3! = 6，刚好够", TEAL),
             ("距离", "13 张一圈，两个方向里近的那个 ≤ 6", "模 13 的余数", GOLD)]
    for i, (h, d, note, col) in enumerate(steps):
        y = 240 + i * 78
        b.append(badge(100, y + 20, i + 1, col))
        b.append(T(130, y + 14, h, 12.5, INK, "start", "h"))
        b.append(T(130, y + 38, d, 11, INK2, "start"))
        b.append(T(560, y + 26, note, 10.5, INK3, "start"))
    b.append(box(70, 470, 920, 84, ["三样工具刚好各用一次",
                                     "抽屉保证有同花色的一对；排列提供 6 个信号；同余把 13 压成 6。",
                                     "少任何一样，戏法都做不成——这是「工具够用」最漂亮的一个例子。"],
                 accent=GOLD, tsize=12.5, bsize=11, align="start"))
    out("f712_fivecard", 1060, 570, b)


def f732_nim():
    b = [title(70, 52, "十七颗石子", 19),
         sub(70, 74, "每次拿 1—3 颗，拿最后一颗的赢。必输局面是 4 的倍数——先手只要把它留给对手。")]
    b.append(T(70, 118, "17 颗", 12, INK, "start", "h"))
    for k in range(17):
        x = 100 + (k % 9) * 34
        y = 140 + (k // 9) * 34
        b.append(dot(x, y, 11, "#c9ac8e", INK3))
    b.append(T(100, 232, "17 = 4 × 4 + 1：先拿 1 颗，剩 16", 11, RED, "start", "h"))
    rows = [("4 的倍数", "必输（轮到谁走谁输）", TEAL), ("其他", "必胜（把它变成 4 的倍数）", RED)]
    for i, (h, d, col) in enumerate(rows):
        y = 270 + i * 54
        b.append(T(70, y, h, 12, col, "start", "h"))
        b.append(T(200, y, d, 11, INK2, "start"))
    b.append(box(70, 380, 920, 96, ["为什么「补足 4」有效",
                                     "对手拿 k 颗，你拿 4−k 颗，两人一轮共拿 4 颗。",
                                     "所以「4 的倍数」这个性质，在你的回合里一直保持。",
                                     "最后对手面对 4 颗，无论他拿几颗，你都能拿走剩下的——你拿最后一颗。"],
                 accent=RED, tsize=12.5, bsize=11, align="start"))
    out("f732_nim", 1060, 500, b)


def f733_strategy():
    b = [title(70, 52, "同一道题的两面", 19),
         sub(70, 74, "要证「有」，就造一个出来；要证「没有」，就假设它有，推到矛盾。中间那条线是同一道题。")]
    b.append(box(70, 120, 380, 120, ["证「有」：构造",
                                       "把东西造出来，摆在面前。",
                                       "例：先手第一步拿 1 颗，之后每轮补足 4。",
                                       "一个就够，不需要解释为什么想到。"],
                 accent=RED, tsize=12.5, bsize=11, align="start"))
    b.append(box(610, 120, 380, 120, ["证「没有」：反证",
                                        "假设它有，一路推到矛盾。",
                                        "例：假设先手面对 4 也必胜 → 推出他反而必输。",
                                        "矛盾来自假设本身，不是来自计算。"],
                 accent=TEAL, tsize=12.5, bsize=11, align="start"))
    b.append(arrow(460, 180, 600, 180, INK3, 1.8))
    b.append(arrow(600, 200, 460, 200, INK3, 1.8))
    b.append(box(70, 274, 920, 96, ["这一册最后一道砍不动的题，就藏在这条线的尽头",
                                     "「存在一个函数，从每个非空实数集合里各挑一个元素」——这条能证，但造不出来。",
                                     "构造的这一面在这里完全使不上劲：你不知道集合里有什么，没法挑。",
                                     "所以「存在」和「找到」是两件事——这是上册第八章那根梁的另一头。"],
                 accent=GOLD, tsize=12.5, bsize=11, align="start"))
    out("f733_strategy", 1060, 394, b)


# ---------------- 尾 · 没有提示怎么办 ----------------
def f734_start():
    b = [title(70, 52, "卡住的时候，四个动作", 19),
         sub(70, 74, "没有提示时，按顺序试这四个。多数「没思路」，是因为只试了一个。")]
    acts = [("造抽屉", "我手上的东西，能不能分成几类？", "一类特别满 → 抽屉原理", RED),
            ("找不变量", "每次操作改变了什么？什么它动不了？", "有东西不变 → 不变量", TEAL),
            ("取极端", "最大、最小、最边上的是哪个？", "有最值 → 极端原理", GOLD),
            ("造/假设", "能造一个吗？假设没有会撞到谁？", "→ 构造或反证", "#5c7080")]
    for i, (h, q, res, col) in enumerate(acts):
        x = 70 + (i % 2) * 470
        y = 108 + (i // 2) * 128
        b.append(rect(x, y, 440, 108, CARD, LINE, 3))
        b.append(rect(x, y, 5, 108, col, None, 0))
        b.append(T(x + 18, y + 32, h, 14, col, "start", "h"))
        b.append(T(x + 18, y + 58, q, 11, INK2, "start"))
        b.append(T(x + 18, y + 84, res, 10.5, INK3, "start"))
    b.append(T(70, 386, "做错了不要紧：错了也会留下痕迹，而痕迹就是下一步的线索。", 11.5, INK2, "start"))
    out("f734_start", 1060, 410, b)


# ---------------- 附 ----------------
def f735_timeline():
    b = [title(70, 52, "从赌桌到信息论", 19),
         sub(70, 74, "概率的四百年，全都从「分赌注」这个问题开始——一个赌徒问了帕斯卡一句。")]
    nodes = [("1494", "帕乔利：赌局怎么算", "第一本讲赌局的书"),
             ("1564", "卡尔达诺：骰子的 36 种结果", "身后出版"),
             ("1654", "德·梅雷问帕斯卡", "点数问题：赌注怎么分"),
             ("1654", "帕斯卡 × 费马通信", "概率论的开端"),
             ("1657", "惠更斯：期望", "第一本概率教科书"),
             ("1713", "雅各布·伯努利：大数定律", "身后八年出版"),
             ("1718", "棣莫弗：钟形曲线", "从抛硬币里长出来"),
             ("1763", "贝叶斯：逆概率", "遗稿，由普莱斯整理"),
             ("1812", "拉普拉斯：分析理论", "概率变成一门学科"),
             ("1933", "柯尔莫哥洛夫：公理化", "概率 = 测度"),
             ("1948", "香农：信息熵", "信息可以量"),
             ("1992", "拜尔 × 迪亚科尼斯：洗七次", "cutoff 现象")]
    y0, dy = 118, 32
    b.append(line(210, y0 - 14, 210, y0 + len(nodes) * dy - 10, LINE, 1.6))
    for i, (yr, ev, note) in enumerate(nodes):
        y = y0 + i * dy
        b.append(dot(210, y, 3.4, RED if i in (2, 3, 11) else INK3))
        b.append(T(194, y + 4, yr, 10.5, INK2, "end", "h"))
        b.append(T(226, y + 4, ev, 11, INK, "start"))
        b.append(T(560, y + 4, note, 10.5, INK3, "start"))
    out("f735_timeline", 1060, 528, b)


def f736_reading():
    b = [title(70, 52, "读完以后读什么", 19),
         sub(70, 74, "八本。前两本讲怎么想，中间三本是题集，后三本走得更远。")]
    books = [("《怎样解题》", "波利亚", "四步法，这一册的四个动作来自这里（配全书）"),
             ("《数学与猜想》", "波利亚", "讲「怎么猜规律」，比上一本更细（配第二、五章）"),
             ("《数学奥林匹克小丛书·组合》", "单墫 等", "题多、答案详细，适合闷头做（配一、四、八章）"),
             ("《具体数学》", "格雷厄姆 等", "组合与计数的正经教材，前几章就能读（配第二、三章）"),
             ("《概率论及其应用》", "费勒", "第一卷前几章不需要微积分（配第六、七章）"),
             ("《随机性》", "贝内特", "讲人怎么被概率骗，例子极好（配第六、七章）"),
             ("《怎样证明数学问题》", "波利亚", "证「有」和证「没有」的完整方法（配第八章）"),
             ("《信息论》", "任何入门本", "香农那套东西的通俗讲法（配第七章）")]
    for i, (t, a, note) in enumerate(books):
        x = 70 + (i % 2) * 470
        y = 108 + (i // 2) * 108
        b.append(rect(x, y, 440, 92, CARD, LINE, 3))
        b.append(T(x + 16, y + 26, t, 12, INK, "start", "h"))
        b.append(T(x + 16, y + 48, a, 10.5, INK2, "start"))
        b.append(T(x + 16, y + 72, note, 10, INK3, "start"))
    out("f736_reading", 1060, 560, b)


ALL = [f701_pigeon, f702_socks, f713_worst, f714_dirichlet, f715_drawer,
       f703_tree, f704_grid, f716_perm, f717_choose,
       f705_venn, f718_three, f719_inout, f720_birthday,
       f706_board, f707_parity, f721_domino, f722_invariant,
       f708_extreme, f723_min, f724_descend, f725_corner,
       f709_casino, f726_coin, f727_monty, f728_expect,
       f710_shuffle, f729_lawlarge, f730_samples, f731_7times,
       f711_pairs, f712_fivecard, f732_nim, f733_strategy,
       f734_start, f735_timeline, f736_reading]

if __name__ == "__main__":
    print("数学卷下：%d 张" % len(ALL))
    for f in ALL:
        f()
