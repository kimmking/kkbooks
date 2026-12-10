# -*- coding: utf-8 -*-
"""figs_math2.py — 数学卷中《为什么肥皂泡总是圆的？》全部插图（f601—f636）"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import svgkit as _sk
from svgkit import (svg, T, line, arrow, curve, box, chip, dot, title, sub, wrap,
                    axis, axisv, grid, bracket, badge)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "math2-kids", "assets")
os.makedirs(A, exist_ok=True)

PAPER = "#f2f1ea"
INK = "#1a1b18"
INK2 = "#454a44"
INK3 = "#828879"
RED = "#2c5d63"
TEAL = "#8f6b2f"
GOLD = "#6a4a63"
LINE = "#d2d3c6"
CARD = "#faf9f1"
SOFT = "#e6e4d4"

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


# ---------------- 序 · 一根铁丝，一层膜 ----------------
def f601_three():
    b = [title(70, 52, "三种「最省」", 19),
         sub(70, 74, "全书地图：前一半问「什么东西最省」，后一半问「什么样的结构藏在形状里」。")]
    cols = [("🟥 空间", "一 最短的路", ["球面上最短是大圆", "距离取决于走法", "肥皂膜 = 最小面积"], RED),
            ("🟦 结构", "四 七座桥", ["擦掉地图，只剩连接", "一笔画看奇点", "地图化成点与线"], TEAL),
            ("🟨 不可能", "五 四种颜色", ["四色等了 124 年", "八 三等分角", "有些东西造不出来"], GOLD)]
    for i, (tag, ch, items, col) in enumerate(cols):
        x = 70 + i * 310
        b.append(rect(x, 104, 290, 288, CARD, LINE, 3))
        b.append(rect(x, 104, 290, 6, col, None, 0))
        b.append(T(x + 16, 140, tag, 12, col, "start", "h"))
        b.append(T(x + 16, 172, ch, 14.5, INK, "start", "h"))
        for k, it in enumerate(items):
            b.append(T(x + 16, 206 + k * 30, "· " + it, 11, INK2, "start"))
    b.append(T(70, 428, "三条线索不是三种难度，是三种问法：多大、怎么连、能不能。", 11.5, INK3, "start"))
    out("f601_three", 1060, 460, b)


# ---------------- 一 · 最短的路不止一条 ----------------
def f602_greatcircle():
    b = [title(70, 52, "拱起来的航线", 19),
         sub(70, 74, "同一条路，在球上是直的，在地图上拱起来。地图必须撕开才能摊平，撕开的地方，距离就变了。")]
    # 球
    cx, cy, r = 290, 230, 132
    b.append('<circle cx="%d" cy="%d" r="%d" fill="%s" stroke="%s" stroke-width="1.4"/>' % (cx, cy, r, CARD, LINE))
    b.append('<ellipse cx="%d" cy="%d" rx="%d" ry="34" fill="none" stroke="%s" stroke-width="1"/>' % (cx, cy, r, LINE))
    b.append('<ellipse cx="%d" cy="%d" rx="34" ry="%d" fill="none" stroke="%s" stroke-width="1"/>' % (cx, cy, r, LINE))
    b.append('<ellipse cx="%d" cy="%d" rx="%d" ry="%d" fill="none" stroke="%s" stroke-width="2.6" transform="rotate(-24 %d %d)"/>'
             % (cx, cy, r - 6, 42, RED, cx, cy))
    b.append(dot(cx - 78, cy - 44, 5, RED))
    b.append(dot(cx + 82, cy + 34, 5, RED))
    b.append(T(cx - 88, cy - 58, "北京", 10.5, INK2, "middle"))
    b.append(T(cx + 96, cy + 24, "纽约", 10.5, INK2, "middle"))
    b.append(T(cx, cy + r + 34, "球面上：大圆，最短", 11, RED, "middle", "h"))
    # 平面地图
    b.append(rect(540, 110, 450, 200, CARD, LINE, 3))
    b.append(line(560, 200, 970, 200, LINE, 1.2, dash="5 5"))
    b.append(T(560, 194, "赤道（平面地图上）", 9.5, INK3, "start"))
    b.append('<path d="M600,270 Q740,120 940,240" fill="none" stroke="%s" stroke-width="2.6"/>' % RED)
    b.append(dot(600, 270, 5, RED))
    b.append(dot(940, 240, 5, RED))
    b.append(T(596, 290, "北京", 10.5, INK2, "middle"))
    b.append(T(944, 262, "纽约", 10.5, INK2, "middle"))
    b.append(T(765, 340, "平面地图上：同一条路，拱起来", 11, RED, "middle", "h"))
    b.append(box(540, 366, 450, 96, ["飞机为什么真的往北飞", "因为球面上「绕着北极走」比「沿纬度横着走」短。",
                                      "纬度 40° 那一圈，半径只有赤道的 cos40° ≈ 0.77 倍。"],
                 accent=GOLD, tsize=12.5, bsize=11, align="start"))
    out("f602_greatcircle", 1060, 500, b)


def f613_flat():
    b = [title(70, 52, "球面摊不平", 19),
         sub(70, 74, "球面撕开才能压平。所以任何一张平面地图，都在某些地方「骗」了你——只是骗的地方不同。")]
    cx, cy, r = 260, 246, 120
    b.append('<circle cx="%d" cy="%d" r="%d" fill="%s" stroke="%s" stroke-width="1.4"/>' % (cx, cy, r, CARD, LINE))
    b.append('<path d="M%d,%d L%d,%d L%d,%d Z" fill="%s" stroke="%s" stroke-width="1"/>'
             % (cx, cy, cx + r * .97, cy - r * .24, cx + r * .55, cy + r * .84, "#e8e4d2", LINE))
    b.append(T(cx, cy - 20, "球面", 12, INK2, "middle", "h"))
    b.append(T(cx, cy + 4, "（撕掉一块才摊得平）", 9.5, INK3, "middle"))
    b.append(arrow(430, 246, 500, 246, INK3, 1.8))
    b.append(T(466, 232, "摊平", 10.5, INK3, "middle"))
    # 摊平后
    b.append(poly([(540, 150), (900, 150), (960, 350), (500, 350)], CARD, LINE, 1.4))
    b.append('<path d="M540,150 L900,150 M540,150 L500,350" stroke="%s" stroke-width="1" stroke-dasharray="5 5" fill="none"/>' % TEAL)
    b.append(T(720, 190, "画出来的地图", 11.5, INK2, "middle", "h"))
    b.append(T(720, 240, "中间被拉伸，边上被压缩", 10.5, INK3, "middle"))
    b.append(T(720, 262, "越靠近极点，变形越大", 10.5, INK3, "middle"))
    b.append(T(70, 416, "任何地图都必须变形，区别只在「在哪儿变形」。这不是制图水平问题，是球面摊不平这个事实的直接后果。", 11.5, INK3, "start"))
    out("f613_flat", 1060, 442, b)


def f614_manhattan():
    b = [title(70, 52, "同一对点，三种距离", 19),
         sub(70, 74, "直线 5，沿街走 7，绕一大圈更远。三种都叫「距离」——因为它们各自满足「距离」该有的那几条规矩。")]
    x0, y0, cell = 130, 120, 52
    b.append(grid(x0, y0, cell, 8, 5, stroke=LINE))
    ax, ay = x0 + cell * .5, y0 + cell * 4.5
    bx, by = x0 + cell * 4.5, y0 + cell * 1.5
    b.append(line(ax, ay, bx, by, RED, 2.6))
    b.append('<path d="M%s,%s L%s,%s L%s,%s" fill="none" stroke="%s" stroke-width="2.4"/>'
             % (ax, ay, bx, ay, bx, by, TEAL))
    b.append(dot(ax, ay, 5.5, INK))
    b.append(dot(bx, by, 5.5, INK))
    b.append(T(ax - 6, ay + 22, "A", 12, INK, "middle", "h"))
    b.append(T(bx + 16, by - 8, "B", 12, INK, "middle", "h"))
    b.append(bracket(ax, bx, ay + 34, "横走 3 格", up=False, stroke=TEAL))
    b.append(bracket(bx + 12, bx + 12, ay, "", up=False))
    b.append(T(bx + 24, (ay + by) / 2, "竖走 4 格", 10.5, TEAL, "start", rot=-90))
    b.append(box(640, 120, 350, 108, ["三种距离", "直线距离 √(3²+4²) = 5（能斜穿）",
                                       "曼哈顿距离 3 + 4 = 7（只能沿街）", "绕圈距离：任意更长"],
                 accent=RED, tsize=12.5, bsize=11, align="start"))
    b.append(box(640, 246, 350, 108, ["最短的路不止一条", "沿街走，最短的走法有很多条：",
                                       "先横后竖、先竖后横、中途随便换", "条条都是 7 步。直线上只有一条。"],
                 accent=TEAL, tsize=12.5, bsize=11, align="start"))
    b.append(T(70, 424, "「最短」这句话，得先定「怎么走」。定了走法，最短才唯一（或几条一样短）。", 11.5, INK3, "start"))
    out("f614_manhattan", 1060, 450, b)


def f615_soapfilm():
    b = [title(70, 52, "膜自己找到最小", 19),
         sub(70, 74, "同一个铁丝框，浸两次，可能得到两个不同的膜——它们都是「每一处都平衡」的，但面积不一定一样。")]
    frames = [("平面框", [(200, 200), (330, 200), (330, 300), (200, 300)]),
              ("扭成马鞍", [(180, 210), (330, 180), (350, 300), (200, 320)]),
              ("两个圈之间", None)]
    for i, (nm, pts) in enumerate(frames):
        x = 90 + i * 300
        if pts:
            moved = [(px + i * 300 - 200, py) for px, py in pts]
            b.append(poly(moved, "#e4e6dd", INK2, 2))
            b.append(T(x + 75, 356, nm, 11, INK2, "middle"))
        else:
            b.append('<ellipse cx="%d" cy="215" rx="70" ry="16" fill="none" stroke="%s" stroke-width="2"/>' % (x + 75, INK2))
            b.append('<ellipse cx="%d" cy="300" rx="70" ry="16" fill="none" stroke="%s" stroke-width="2"/>' % (x + 75, INK2))
            for k in range(9):
                a = k * 40
                b.append(curve(x + 75 + 68 * math.cos(math.radians(a)), 215,
                               x + 75 + 68 * math.cos(math.radians(a)) * 1.02, 258,
                               x + 75 + 68 * math.cos(math.radians(a)), 300,
                               "#9fb0ab", 1.2, marker=None))
            b.append(T(x + 75, 356, nm + "（悬链面）", 11, INK2, "middle"))
    b.append(box(70, 386, 920, 96, ["它不计算，它只是被均匀地拉着",
                                     "每一处张力平衡 → 面积不再减小 → 停下来。",
                                     "「局部平衡」和「全局最小」在这里恰好重合，是因为面积这个量长得很规整。"],
                 accent=RED, tsize=12.5, bsize=11, align="start"))
    out("f615_soapfilm", 1060, 508, b)


# ---------------- 二 · 三角形推不动 ----------------
def f603_truss():
    b = [title(70, 52, "推不动的三角形", 19),
         sub(70, 74, "四条边钉成的四边形，一推就歪；三根棍钉成的三角形，怎么推都不动。")]
    # 四边形变形
    b.append(T(70, 118, "四边形：推一下", 12, INK, "start", "h"))
    for k, skew in enumerate([0, 40, 70]):
        x = 90 + k * 120
        b.append(poly([(x, 300), (x + 34, 190), (x + 100 + skew * .4, 190), (x + 134, 300)], SOFT, INK2, 1.6))
        b.append(T(x + 67, 328, ["原样", "推歪", "更歪"][k], 10, INK3, "middle"))
    # 三角形
    b.append(T(560, 118, "三角形：推不动", 12, INK, "start", "h"))
    for k in range(2):
        x = 580 + k * 180
        b.append(poly([(x, 300), (x + 50, 180), (x + 150, 300)], "#e4e6dd", RED, 2))
        b.append(T(x + 75, 328, ["推一下", "还是原样"][k], 10, INK3, "middle"))
    b.append(box(70, 370, 920, 96, ["脚手架、吊桥、自行车架、电塔、机翼内部，全是三角形",
                                     "三角形三条边定了，形状就定了（SSS）；四边形四条边定了，还能晃。",
                                     "多一个自由度，就要多一根杆来补——斜撑就是这么来的。"],
                 accent=RED, tsize=12.5, bsize=11, align="start"))
    out("f603_truss", 1060, 492, b)


def f616_congruent():
    b = [title(70, 52, "三条边锁死形状", 19),
         sub(70, 74, "以 A、B 为圆心，分别以两条边长为半径画弧，交点只有两个，而且互为镜像。所以形状被逼出来了。")]
    # 几何必须自洽：两段弧的半径就是 |AC| 与 |BC|，交点才是 C 与 C′
    ax, ay, bx, by = 230, 350, 470, 350
    c1x, c1y, c2x, c2y = 320, 235, 320, 465
    rA, rB = 146, 189
    b.append(line(ax, ay, bx, by, INK2, 2))
    b.append(dot(ax, ay, 4.5, INK))
    b.append(dot(bx, by, 4.5, INK))
    b.append(T(ax, ay + 24, "A", 11, INK2, "middle", "h"))
    b.append(T(bx, by + 24, "B", 11, INK2, "middle", "h"))
    b.append('<circle cx="%d" cy="%d" r="%d" fill="none" stroke="%s" stroke-width="1" stroke-dasharray="4 5"/>'
             % (ax, ay, rA, TEAL))
    b.append('<circle cx="%d" cy="%d" r="%d" fill="none" stroke="%s" stroke-width="1" stroke-dasharray="4 5"/>'
             % (bx, by, rB, GOLD))
    b.append(poly([(ax, ay), (c1x, c1y), (bx, by)], "none", RED, 2.2))
    b.append(poly([(ax, ay), (c2x, c2y), (bx, by)], "none", INK3, 1.6, dash="5 4"))
    b.append(dot(c1x, c1y, 5, RED))
    b.append(dot(c2x, c2y, 5, INK3))
    b.append(T(c1x, c1y - 14, "C", 11, RED, "middle", "h"))
    b.append(T(c2x, c2y + 24, "C′（镜像）", 10.5, INK3, "middle"))
    b.append(box(670, 130, 330, 120, ["两个交点，一个三角形", "以 AB 为对称轴，C 和 C′ 互为镜像。",
                                      "所以「三条边定了」= 「形状定了」（只差翻面）。",
                                      "这就是边边边（SSS）。"],
                 accent=RED, tsize=12.5, bsize=11, align="start"))
    b.append(box(670, 268, 330, 100, ["为什么边边角不行", "两条边加一个「不是夹角」的角，",
                                      "画弧时可能有两个不对称的交点，", "于是能画出两个不一样的三角形。"],
                 accent=TEAL, tsize=12.5, bsize=11, align="start"))
    b.append(T(70, 572, "全等判据不是要背的清单，是「最少给几个条件就能锁死」的答案：三个。", 11.5, INK3, "start"))
    out("f616_congruent", 1060, 600, b)


def f617_similar():
    b = [title(70, 52, "用影子量树", 19),
         sub(70, 74, "同一天、同一时刻，所有竖直物体的「高 ÷ 影」都一样。所以量一根杆子的影子就够了。")]
    b.append(line(90, 360, 970, 360, INK2, 2))
    # 杆
    b.append(line(200, 360, 200, 250, INK2, 3.4))
    b.append(line(200, 360, 280, 360, TEAL, 3))
    b.append(T(200, 240, "杆", 11, INK2, "middle", "h"))
    b.append(T(240, 384, "杆影 1.2 米", 10.5, TEAL, "middle"))
    # 树
    b.append(line(700, 360, 700, 170, INK2, 4.4))
    b.append('<ellipse cx="700" cy="160" rx="54" ry="34" fill="#e2e0cc" stroke="%s" stroke-width="1.2"/>' % LINE)
    b.append(line(700, 360, 940, 360, RED, 3))
    b.append(T(700, 116, "树高 = ?", 11.5, RED, "middle", "h"))
    b.append(T(820, 384, "树影 4.8 米", 10.5, RED, "middle"))
    # 相似三角形
    b.append(line(200, 250, 280, 360, INK3, 1.2, dash="5 5"))
    b.append(line(700, 170, 940, 360, INK3, 1.2, dash="5 5"))
    b.append(T(520, 300, "两个直角三角形相似", 12, INK, "middle", "h"))
    b.append(T(520, 324, "树高 / 4.8 = 杆高 / 1.2", 11.5, INK2, "middle"))
    b.append(T(70, 428, "这一招只依赖「角相等」，不依赖任何长度信息——所以它可以用来量树、量山、量月亮。", 11.5, INK3, "start"))
    out("f617_similar", 1060, 452, b)


def f618_pyth():
    b = [title(70, 52, "三个正方形", 19),
         sub(70, 74, "两条直角边上的正方形，拼起来正好是大正方形。这不是巧合，是能剪开对上的一件事。")]
    # 3-4-5 直角三角形：1 单位 = 30px，直角在 P，两腿 P→R（4）、P→Q（3）
    px, py = 150, 330
    rx, ry = 270, 330
    qx, qy = 150, 240
    b.append(poly([(px, py), (rx, ry), (qx, qy)], SOFT, INK2, 2))
    # 每条边上的正方形：边长 = 该边实长（3²=9 的边长是 90，4²=16 是 120，5²=25 是 150）
    b.append(rect(px - 90, qy, 90, 90, "#e4e6dd", INK3, 2, 1.2))       # 竖腿左侧，3×3
    b.append(T(px - 45, qy + 50, "9", 13, INK2, "middle", "h"))
    b.append(rect(px, py, 120, 120, "#e6ddcf", INK3, 2, 1.2))          # 横腿下方，4×4
    b.append(T(px + 60, py + 66, "16", 13, INK2, "middle", "h"))
    # 斜边外侧：Q → R 沿法向 (0.6, -0.8) 平移 150
    b.append(poly([(qx, qy), (rx, ry), (rx + 90, ry - 120), (qx + 90, qy - 120)],
                  "#efe3d1", RED, 2))                                  # 5×5
    b.append(T(qx + 105, qy - 10, "25", 13, RED, "middle", "h"))
    # 边长标签：贴着三角形内侧，避免压在正方形中央
    b.append(T(px + 60, py - 12, "4", 11, INK2, "middle", "h"))
    b.append(T(px + 12, py - 45, "3", 11, INK2, "middle", "h"))
    b.append(T(qx + 62, qy + 46, "5", 11, RED, "middle", "h"))
    b.append(box(620, 120, 370, 130, ["为什么能对上", "把小正方形剪成几块，可以平移、旋转，",
                                       "正好铺满大正方形——一块不剩。",
                                       "这种证法叫「割补」，历史上流传几十种。"],
                 accent=RED, tsize=12.5, bsize=11, align="start"))
    b.append(box(620, 268, 370, 130, ["它真正的身份", "它是「平面距离」的代数写法：",
                                       "距离 = √(Δx² + Δy²)。",
                                       "换成别的距离公式，就换了一个世界。"],
                 accent=GOLD, tsize=12.5, bsize=11, align="start"))
    out("f618_pyth", 1060, 490, b)


# ---------------- 三 · 同样的面积，谁最短 ----------------
def f604_honeycomb():
    b = [title(70, 52, "三种能密铺的形状", 19),
         sub(70, 74, "同样的面积，谁用的边最少？把三种正多边形各铺一片，算周长——六边形赢。")]
    def tri(ox, oy, s):
        o = []
        for j in range(4):
            for i in range(4 + j % 2):
                x = ox + i * s + (j % 2) * s / 2
                y = oy + j * s * .87
                o.append(poly([(x, y), (x + s, y), (x + s / 2, y + s * .87)], "#e6e2cf", INK3, 1))
        return o
    b += tri(90, 130, 34)
    b.append(T(160, 300, "正三角形", 11.5, INK2, "middle", "h"))
    b.append(T(160, 322, "周长 ≈ 4.56", 10.5, INK3, "middle"))
    b.append(grid(350, 130, 40, 4, 4, paint=lambda i, j: "#e6e2cf", stroke=INK3, w=1))
    b.append(T(430, 300, "正方形", 11.5, INK2, "middle", "h"))
    b.append(T(430, 322, "周长 = 4", 10.5, INK3, "middle"))
    for j in range(3):
        for i in range(3):
            cx = 640 + i * 72 + (j % 2) * 36
            cy = 150 + j * 62
            pts = [(cx + 24 * math.cos(math.radians(60 * k)), cy + 24 * math.sin(math.radians(60 * k))) for k in range(6)]
            b.append(poly(pts, "#e6e2cf", INK3, 1))
    b.append(T(730, 300, "正六边形", 11.5, RED, "middle", "h"))
    b.append(T(730, 322, "周长 ≈ 3.72", 10.5, RED, "middle"))
    b.append(box(70, 356, 920, 110, ["三种都能密铺，为什么只有六边形被蜜蜂用了",
                                       "面积都取 1 时，正三角形周长 4.56、正方形 4、正六边形 3.72。",
                                       "蜜蜂要的是「一整片格子」，圆排起来会留缝，所以先被排除。",
                                       "在「能密铺」这个条件下，六边形最省墙——这就是蜂巢的答案（只说了一半，见正文）。"],
                 accent=TEAL, tsize=12.5, bsize=11, align="start"))
    out("f604_honeycomb", 1060, 486, b)


def f619_isoperim():
    b = [title(70, 52, "同一根绳子，谁围得最大", 19),
         sub(70, 74, "周长固定，面积最大的是圆。正方形只能到圆的 π/4 ≈ 78.5%。这条规律叫等周不等式。")]
    items = [("圆", 1.0, RED), ("正方形", 1.273, TEAL), ("细长的长方形", 2.4, GOLD)]
    for i, (nm, ratio, col) in enumerate(items):
        x = 110 + i * 300
        if i == 0:
            b.append('<circle cx="%d" cy="190" r="80" fill="#efe3d1" stroke="%s" stroke-width="2"/>' % (x + 80, col))
        elif i == 1:
            b.append(rect(x + 9, 119, 142, 142, "#e4e6dd", col, 2, 2))
        else:
            b.append(rect(x + 60, 88, 40, 204, "#ece6d6", col, 2, 2))
        b.append(T(x + 80, 300, nm, 11.5, INK2, "middle", "h"))
    b.append(T(190, 330, "面积 = 100%", 10.5, RED, "middle"))
    b.append(T(490, 330, "面积 ≈ 78.5%", 10.5, TEAL, "middle"))
    b.append(T(790, 330, "面积 ≈ 42%", 10.5, GOLD, "middle"))
    b.append(box(70, 356, 920, 104, ["同样的篱笆，能多围两成地",
                                       "L² ≥ 4πA 是等周不等式，等号只在圆上成立。",
                                       "牧民知道圆好，但圆羊圈不好搭、不好分——现实里的「最省」总跟别的条件一起算。"],
                 accent=RED, tsize=12.5, bsize=11, align="start"))
    out("f619_isoperim", 1060, 480, b)


def f620_area():
    b = [title(70, 52, "同高不同底", 19),
         sub(70, 74, "三个三角形的顶点在同一条线上、底在同一条线上，所以高一样。它们的面积比，就是底边比。")]
    b.append(line(80, 150, 980, 150, LINE, 1.2, dash="6 5"))
    b.append(line(80, 320, 980, 320, LINE, 1.2, dash="6 5"))
    b.append(T(84, 142, "顶点所在直线", 9.5, INK3, "start"))
    b.append(T(84, 340, "底边所在直线", 9.5, INK3, "start"))
    tris = [((120, 320), (240, 320), (400, 150), "底 2"), ((280, 320), (520, 320), (400, 150), "底 4"),
            ((460, 320), (940, 320), (400, 150), "底 8")]
    cols = [TEAL, INK3, GOLD]
    for i, (p1, p2, p3, lab) in enumerate(tris):
        b.append(poly([p1, p2, p3], None, cols[i], 2))
        b.append(T((p1[0] + p2[0]) / 2, 296, lab, 10.5, cols[i], "middle"))
    b.append(T(400, 216, "高一样", 10.5, RED, "middle"))
    b.append(line(400, 150, 400, 320, RED, 1, dash="4 4"))
    b.append(box(70, 372, 920, 92, ["用它可以做什么",
                                       "面积比 = 底边比。所以「求面积比」的题，不必算具体面积。",
                                       "把难算的面积换成好算的面积比，这一步能省掉大半个证明。"],
                 accent=RED, tsize=12.5, bsize=11, align="start"))
    out("f620_area", 1060, 484, b)


def f621_circle():
    b = [title(70, 52, "同一个「最小」，不同尺度", 19),
         sub(70, 74, "肥皂泡、水滴、雨点、行星、细胞——它们都不知道自己在优化，但都长成了球。")]
    cx, cy, r = 240, 230, 100
    b.append('<circle cx="%d" cy="%d" r="%d" fill="#efe9d9" stroke="%s" stroke-width="1.6"/>' % (cx, cy, r, INK3))
    b.append(line(cx, cy, cx + r * .94, cy - r * .34, RED, 1.6))
    b.append(T(cx + 54, cy - 26, "r", 11, RED, "middle", "h"))
    b.append(T(cx, cy + r + 30, "球的表面积最小（体积固定时）", 11, INK2, "middle"))
    labels = [("肥皂泡", 40), ("水滴", 26), ("雨点", 18), ("行星", 12), ("细胞", 8)]
    for i, (nm, rr) in enumerate(labels):
        x = 520 + (i % 3) * 150
        y = 140 + (i // 3) * 120
        b.append('<circle cx="%d" cy="%d" r="%d" fill="#e8e4d4" stroke="%s" stroke-width="1.2"/>' % (x, y, rr, LINE))
        b.append(T(x, y + 4, nm, 9.5, INK2, "middle"))
    b.append(T(70, 396, "这些系统都没有「计算」过什么。它们只是让力平衡，而力平衡的解恰好是最优解。", 11.5, INK3, "start"))
    b.append(T(70, 420, "「局部处处平衡」和「全局最优」经常重合，但不总是——这是变分法要处理的问题。", 11.5, INK3, "start"))
    out("f621_circle", 1060, 442, b)


# ---------------- 四 · 七座桥 ----------------
def f605_bridges():
    b = [title(70, 52, "七座桥", 19),
         sub(70, 74, "哥尼斯堡：四块地，七座桥。数每个点连了几条线，答案就出来了。")]
    # 城市示意：一条河把地分成四块
    b.append('<path d="M70,240 L420,240" stroke="#b9cbcd" stroke-width="34" fill="none"/>')
    b.append('<path d="M250,240 L250,440" stroke="#b9cbcd" stroke-width="34" fill="none"/>')
    b.append(T(96, 232, "河", 10.5, INK3, "start"))
    regions = [("A", 160, 140), ("B", 330, 140), ("C", 140, 360), ("D", 350, 360)]
    for nm, x, y in regions:
        b.append('<ellipse cx="%d" cy="%d" rx="52" ry="36" fill="%s" stroke="%s" stroke-width="1.2"/>' % (x, y, CARD, INK3))
        b.append(T(x, y + 5, nm, 13, INK2, "middle", "h"))
    # 七座桥：示意位置，只表示连接关系
    bridges = [(160, 240), (240, 240), (330, 240), (250, 272), (250, 330),
               (218, 300), (300, 300)]
    for bx, by in bridges:
        b.append(line(bx - 13, by, bx + 13, by, RED, 3.6))
    b.append(T(120, 452, "四块地、七座桥（示意图）", 11, INK2, "start"))
    b.append(badge(430, 240, "→", INK3, r=14))
    # 图
    nodes = {"A": (580, 140), "B": (700, 200), "C": (580, 330), "D": (700, 400)}
    edges = [("A", "B", 0), ("A", "B", 22), ("A", "C", 0), ("A", "C", 22), ("A", "D", 0),
             ("B", "D", 0), ("C", "D", 0)]
    for u, v, bow in edges:
        (x1, y1), (x2, y2) = nodes[u], nodes[v]
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        dx, dy = y2 - y1, x1 - x2
        L = max(1.0, math.hypot(dx, dy))
        b.append(curve(x1, y1, mx + dx / L * bow, my + dy / L * bow, x2, y2, INK3, 1.5, marker=None))
    deg = {"A": 5, "B": 3, "C": 3, "D": 3}
    for nm, (x, y) in nodes.items():
        b.append('<circle cx="%d" cy="%d" r="24" fill="%s" stroke="%s" stroke-width="1.6"/>' % (x, y, CARD, RED))
        b.append(T(x, y - 4, nm, 13, RED, "middle", "h"))
        b.append(T(x, y + 14, str(deg[nm]), 10, RED, "middle"))
    b.append(T(640, 452, "缩成四个点、七条线", 11, INK2, "middle"))
    b.append(box(840, 140, 160, 270, ["四个奇点", "A 5", "B 3", "C 3", "D 3", "", "最多允许 2 个", "所以走不通"],
                 accent=RED, tsize=12, bsize=11))
    out("f605_bridges", 1060, 480, b)


def f606_onestroke():
    b = [title(70, 52, "一笔画的条件", 19),
         sub(70, 74, "数奇点：0 个（回到原处）、2 个（从一处出发另一处收）、4 个以上（画不出来）。")]
    cases = [("0 个奇点", "能，而且能回到起点", [
        [(150, 200), (300, 200), (300, 320), (150, 320), (150, 200)],
        [(225, 200), (225, 320)]], True),
        ("2 个奇点", "能，但必须从一个奇点出发", [
            [(430, 200), (430, 320), (580, 320)], [(430, 320), (580, 200)], [(500, 320), (500, 200)]], True),
        ("4 个奇点", "画不出来", [
            [(710, 190), (900, 190), (900, 330), (710, 330), (710, 190)], [(805, 190), (805, 330)],
            [(710, 260), (900, 260)]], False)]
    for nm, res, segs, ok in cases:
        for s in segs:
            d = " ".join("%s,%s" % p for p in s)
            b.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="2"/>'
                     % (d, (RED if ok else INK3)))
    b.append(T(225, 366, "0 个奇点", 11.5, RED, "middle", "h"))
    b.append(T(225, 388, "能，回到原处", 10.5, INK3, "middle"))
    b.append(T(505, 366, "2 个奇点", 11.5, RED, "middle", "h"))
    b.append(T(505, 388, "能，出发与收尾在奇点", 10.5, INK3, "middle"))
    b.append(T(805, 366, "4 个奇点", 11.5, INK2, "middle", "h"))
    b.append(T(805, 388, "画不出来（哥尼斯堡就是这个）", 10.5, INK3, "middle"))
    b.append(box(70, 412, 920, 80, ["为什么奇点最多只能有两个",
                                     "路过一个点总是「进一次、出一次」，用掉两条线。",
                                     "所以只有起点和终点能各多出一次——剩下的奇点，总有一条线用不掉。"],
                 accent=RED, tsize=12.5, bsize=11, align="start"))
    out("f606_onestroke", 1060, 512, b)


def f622_euler():
    b = [title(70, 52, "点 − 线 + 面 = 2", 19),
         sub(70, 74, "凡能画在平面上、线不交叉、且连成一片的图，都满足这条式子。跟图形长什么样无关。")]
    def draw(x, y, name, pts, edges, faces):
        b.append(T(x, y - 16, name, 12, INK, "start", "h"))
        for e in edges:
            b.append(line(pts[e[0]][0], pts[e[0]][1], pts[e[1]][0], pts[e[1]][1], INK3, 1.6))
        for p in pts:
            b.append(dot(p[0], p[1], 4.5, RED))
        b.append(T(x, y + 210, "V=%d  E=%d  F=%d → %d" % (len(pts), len(edges), faces, len(pts) - len(edges) + faces),
                   11, INK2, "start"))
    draw(90, 130, "三角形", [(0, 0), (120, 0), (60, 100)], [(0, 1), (1, 2), (2, 0)], 2)
    draw(330, 130, "正方形加对角线", [(0, 0), (110, 0), (110, 110), (0, 110)], [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)], 3)
    draw(620, 130, "正八面体的投影", [(60, 0), (120, 60), (60, 120), (0, 60), (60, 60)],
         [(0, 1), (1, 2), (2, 3), (3, 0), (0, 4), (1, 4), (2, 4), (3, 4)], 5)
    b.append(box(70, 400, 920, 80, ["它为什么这么重要",
                                     "它把「形状」变成了一个算式。你揉它、拉它、改它的样子，只要不撕不粘，这个数不变。",
                                     "这个「不变的数」是拓扑学的第一件工具（见第六章）。"],
                 accent=RED, tsize=12.5, bsize=11, align="start"))
    out("f622_euler", 1060, 500, b)


def f623_konigsberg():
    b = [title(70, 52, "擦掉地图", 19),
         sub(70, 74, "欧拉做的第一步不是解题，是改写题目：把一座城变成一个点线图。距离、大小、方向，全丢了。")]
    b.append(box(70, 110, 300, 92, ["原来的问题", "七座桥，每座恰好走一次，", "能不能回到出发的地方？"],
                 accent=TEAL, tsize=12.5, bsize=11, align="start"))
    b.append(arrow(380, 156, 460, 156, INK3, 1.8))
    b.append(box(470, 110, 260, 92, ["改写", "每块地缩成点，每座桥画成线", "问题：这张图能不能一笔画完"],
                 accent=RED, tsize=12.5, bsize=11, align="start"))
    b.append(box(70, 224, 660, 92, ["改写丢掉了什么", "距离、桥的宽窄、河的形状、东西南北——全都不要了。",
                                     "留下的只有一件事：谁跟谁连着。"],
                 accent=GOLD, tsize=12.5, bsize=11, align="start"))
    b.append(box(70, 336, 920, 88, ["这一步值得学",
                                     "遇到复杂问题，先问「它真正依赖的是什么」，然后把不依赖的全删掉。",
                                     "删得对不对，标准只有一条：删完之后，问题还答得出来吗。"],
                 accent=RED, tsize=12.5, bsize=11, align="start"))
    out("f623_konigsberg", 1060, 444, b)


# ---------------- 五 · 四种颜色 ----------------
def f607_fourcolor():
    b = [title(70, 52, "一百二十四年，卡在同一个地方", 19),
         sub(70, 74, "1976 年的证明分两半：人证「总有某种构形出现」，机器证「每一种构形都能处理」。")]
    steps = [("1852", "格思里提出：四种够吗？", TEAL),
             ("1879", "肯普宣布证明成功", TEAL),
             ("1890", "希伍德指出漏洞，只证出五种够", GOLD),
             ("1976", "阿佩尔 + 哈肯：1936 种构形，1200 小时机时", RED),
             ("2005", "贡塔尔用机器形式化验证了证明", TEAL)]
    for i, (yr, ev, col) in enumerate(steps):
        y = 118 + i * 62
        b.append(T(80, y + 5, yr, 11.5, col, "start", "h"))
        b.append(line(150, y, 180, y, LINE, 1.2))
        b.append(T(190, y + 5, ev, 11.5, INK2, "start"))
    b.append(line(150, 118, 150, 118 + 4 * 62, LINE, 1.2))
    b.append(box(620, 110, 350, 120, ["证明的两半", "人做的：证明「不可避免」——",
                                       "任何地图都含有这 1936 种构形之一。",
                                       "机器做的：逐种检查「都能处理」。"],
                 accent=RED, tsize=12.5, bsize=11, align="start"))
    b.append(box(620, 246, 350, 120, ["争议在哪儿", "没有人能从头看到尾。",
                                       "「被检查过」和「被执行过」，", "在哲学上是两件事。"],
                 accent=TEAL, tsize=12.5, bsize=11, align="start"))
    b.append(T(70, 442, "一百二十四年不是没人努力，是每一代人都卡在「连锁改色」的情形太多——人脑穷举不完。", 11.5, INK3, "start"))
    out("f607_fourcolor", 1060, 468, b)


def f624_mapfail():
    b = [title(70, 52, "四块地，两两相邻", 19),
         sub(70, 74, "三块两两相邻画得出来，四块也画得出来（围着一点），五块就不行——所以四种颜色刚好够。")]
    # 三块
    b.append(T(80, 118, "三块：两两相邻", 11.5, INK, "start", "h"))
    cx, cy = 200, 240
    for k in range(3):
        a0 = -90 + k * 120
        b.append('<path d="M%d,%d L%s,%s A90,90 0 0 1 %s,%s Z" fill="%s" stroke="%s" stroke-width="1.2"/>'
                 % (cx, cy, cx + 90 * math.cos(math.radians(a0)), cy + 90 * math.sin(math.radians(a0)),
                    cx + 90 * math.cos(math.radians(a0 + 120)), cy + 90 * math.sin(math.radians(a0 + 120)),
                    ["#e6e2cf", "#efe3d1", "#e2e4de"][k], INK3))
    b.append(T(cx, cy + 130, "3 种颜色", 10.5, INK3, "middle"))
    # 四块
    b.append(T(440, 118, "四块：两两相邻", 11.5, INK, "start", "h"))
    cx2, cy2 = 560, 240
    b.append('<circle cx="%d" cy="%d" r="84" fill="#efe3d1" stroke="%s" stroke-width="1.2"/>' % (cx2, cy2, INK3))
    b.append(line(cx2 - 90, cy2, cx2 + 90, cy2, INK3, 1.2))
    b.append(line(cx2, cy2 - 90, cx2, cy2 + 90, INK3, 1.2))
    b.append('<path d="M%d,%d L%d,%d L%d,%d Z" fill="%s" stroke="%s" stroke-width="1"/>'
             % (cx2 - 4, cy2 - 4, cx2 + 60, cy2 + 60, cx2 + 60, cy2 - 60, "#e6e2cf", INK3))
    b.append(T(cx2, cy2 + 130, "4 种颜色（中心那块是第三、四块）", 10.5, INK3, "middle"))
    # 五块不可能
    b.append(T(810, 118, "五块：画不出来", 11.5, RED, "start", "h"))
    b.append(box(800, 140, 180, 160, ["要五块两两相邻，", "就要把 K₅ 画在平面上。",
                                       "K₅ 有 5 点 10 线，", "而平面图要求 E ≤ 3V − 6 = 9。",
                                       "10 > 9，画不出来。"],
                 accent=RED, tsize=11.5, bsize=10.5, align="start"))
    b.append(T(70, 412, "所以「四种够用」有一个位置上的理由：你根本造不出必须用五种颜色的地图。", 11.5, INK3, "start"))
    out("f624_mapfail", 1060, 440, b)


def f625_planar():
    b = [title(70, 52, "五块地，为什么画不出来", 19),
         sub(70, 74, "把每块地缩成点，相邻就连一条线：五块两两相邻 = 五个点两两相连 = K₅。它画不进平面。")]
    pts = [(200, 150), (330, 150), (265, 240), (215, 340), (315, 340)]
    for i in range(5):
        for j in range(i + 1, 5):
            b.append(line(pts[i][0], pts[i][1], pts[j][0], pts[j][1], INK3, 1.4))
    for p in pts:
        b.append(dot(p[0], p[1], 5, RED))
    b.append(T(265, 390, "K₅：5 个点，10 条线——必然有一处交叉", 11, INK2, "middle"))
    b.append(box(500, 130, 460, 108, ["平面图的一条硬限制", "画在平面上、线不交叉的连通图，必须满足 E ≤ 3V − 6。",
                                       "每个面至少三条边，每条边被两个面共用，",
                                       "配合欧拉公式 V − E + F = 2，就推出来了。"],
                 accent=RED, tsize=12.5, bsize=11, align="start"))
    b.append(box(500, 258, 460, 108, ["代进去", "V = 5，3 × 5 − 6 = 9。",
                                       "可 K₅ 有 10 条线。10 > 9，矛盾。",
                                       "所以五块地两两相邻的地图不存在。"],
                 accent=TEAL, tsize=12.5, bsize=11, align="start"))
    b.append(T(70, 440, "这就是四色定理「位置上的理由」：不是颜色不够，是这种地图根本造不出来。", 11.5, INK3, "start"))
    out("f625_planar", 1060, 466, b)


def f626_fivecolor():
    b = [title(70, 52, "五种颜色，为什么容易", 19),
         sub(70, 74, "证法只有三步。第三步之所以轻松，全靠「邻居最多 5 个、而颜色有 5 种」。")]
    b.append(box(70, 110, 260, 96, ["① 找一块邻居最少的", "任何地图里，必有一块地邻居不超过 5 个。",
                                     "（用欧拉公式数出来）"],
                 accent=TEAL, tsize=12.5, bsize=10.5, align="start"))
    b.append(box(70, 226, 260, 96, ["② 抠掉它", "剩下 n−1 块，按假设已经能五色染好。"],
                 accent=TEAL, tsize=12.5, bsize=10.5, align="start"))
    b.append(box(70, 342, 260, 96, ["③ 放回去", "它最多 5 个邻居，颜色有 5 种，", "总有一种没用过——涂上就行。"],
                 accent=RED, tsize=12.5, bsize=10.5, align="start"))
    b.append(arrow(200, 206, 200, 224, INK3, 1.4))
    b.append(arrow(200, 322, 200, 340, INK3, 1.4))
    # 示意
    cx, cy = 560, 270
    for k in range(5):
        a0 = -90 + k * 72
        b.append('<path d="M%d,%d L%s,%s A86,86 0 0 1 %s,%s Z" fill="%s" stroke="%s" stroke-width="1.2"/>'
                 % (cx, cy, cx + 86 * math.cos(math.radians(a0)), cy + 86 * math.sin(math.radians(a0)),
                    cx + 86 * math.cos(math.radians(a0 + 72)), cy + 86 * math.sin(math.radians(a0 + 72)),
                    ["#e6e2cf", "#efe3d1", "#e2e4de", "#ece6d6", "#e4e6dd"][k], INK3))
    b.append('<circle cx="%d" cy="%d" r="40" fill="%s" stroke="%s" stroke-width="1.6"/>' % (cx, cy, CARD, RED))
    b.append(T(cx, cy + 4, "?", 14, RED, "middle", "h"))
    b.append(T(cx, cy + 118, "中心那块最多 5 个邻居，5 种颜色里必有一种空着", 10.5, INK3, "middle"))
    b.append(box(700, 130, 270, 100, ["换成 4 种，第三步就断", "5 个邻居用 4 种颜色，必然有重复。",
                                       "你就得「腾出一种颜色」——", "而这一步要连锁改色。"],
                 accent=RED, tsize=12, bsize=10.5, align="start"))
    b.append(box(700, 250, 270, 100, ["四色定理全部困难所在", "连锁改色的情形太多，",
                                       "人手穷举不完，", "所以最后要靠机器。"],
                 accent=GOLD, tsize=12, bsize=10.5, align="start"))
    b.append(T(70, 462, "五色定理 1879 年就证出来了。四色定理要到 1976 年——中间差的那一步，是「腾颜色」。", 11.5, INK3, "start"))
    out("f626_fivecolor", 1060, 488, b)


# ---------------- 六 · 拓扑 ----------------
def f608_topology():
    b = [title(70, 52, "洞的个数", 19),
         sub(70, 74, "只允许连续变形（不撕、不粘），那么所有区别都只剩一个数：有几个洞。")]
    # 球
    b.append('<circle cx="180" cy="230" r="78" fill="#e8e4d4" stroke="%s" stroke-width="1.6"/>' % INK3)
    b.append('<ellipse cx="180" cy="212" rx="40" ry="18" fill="none" stroke="%s" stroke-width="1"/>' % INK3)
    b.append(T(180, 340, "球：0 个洞", 11, INK2, "middle", "h"))
    # 甜甜圈
    cx, cy = 430, 232
    b.append('<circle cx="%d" cy="%d" r="76" fill="none" stroke="%s" stroke-width="26"/>' % (cx, cy, "#e0dcc8"))
    b.append('<circle cx="%d" cy="%d" r="76" fill="none" stroke="%s" stroke-width="1.6"/>' % (cx, cy, INK3))
    b.append('<circle cx="%d" cy="%d" r="76" fill="none" stroke="%s" stroke-width="26" stroke-dasharray="0"/>' % (cx, cy, INK3))
    b.append(T(430, 340, "甜甜圈：1 个洞", 11, INK2, "middle", "h"))
    # 双环
    for dx in (-1, 1):
        b.append('<circle cx="%d" cy="%d" r="58" fill="none" stroke="%s" stroke-width="20"/>' % (700 + dx * 46, 232, "#e0dcc8"))
        b.append('<circle cx="%d" cy="%d" r="58" fill="none" stroke="%s" stroke-width="1.4"/>' % (700 + dx * 46, 232, INK3))
    b.append(T(700, 340, "双环：2 个洞", 11, INK2, "middle", "h"))
    b.append(box(70, 366, 920, 92, ["为什么洞是一个「数得住」的东西",
                                     "连续变形不改洞的个数：拉大、压扁、扭歪都不影响，",
                                     "只有「撕开」或「黏合」才会改变它。",
                                     "所以洞的个数是这类变形里的不变量。"],
                 accent=RED, tsize=12.5, bsize=11, align="start"))
    out("f608_topology", 1060, 478, b)


def f627_mobius():
    b = [title(70, 52, "拧半圈，只有一个面", 19),
         sub(70, 74, "拿一条纸带，一端拧半圈再粘上。它只有一个面，一条边——而且剪开会得到你猜不到的东西。")]
    # 普通环
    b.append('<ellipse cx="230" cy="220" rx="130" ry="52" fill="none" stroke="%s" stroke-width="18"/>' % "#e0dcc8")
    b.append('<ellipse cx="230" cy="220" rx="130" ry="52" fill="none" stroke="%s" stroke-width="1.4"/>' % INK3)
    b.append('<ellipse cx="230" cy="220" rx="130" ry="52" fill="none" stroke="%s" stroke-width="1.2" stroke-dasharray="6 6"/>' % TEAL)
    b.append(T(230, 310, "普通环：两个面，两条边", 11, INK2, "middle"))
    b.append(T(230, 332, "沿中线剪 → 两个环", 10.5, TEAL, "middle"))
    # 莫比乌斯：两条边界在中途交叉一次，表示拧了半圈
    x0, x1, yt, yb = 560, 940, 176, 286
    b.append('<path d="M%d,%d C%d,%d %d,%d %d,%d C%d,%d %d,%d %d,%d Z" fill="%s" stroke="none"/>'
             % (x0, yt, x0 + 120, yt - 70, x1 - 120, yb + 20, x1, yb,
                x1 - 120, yt - 30, x0 + 120, yt + 130, x0, yb, "#e6e1cc"))
    b.append('<path d="M%d,%d C%d,%d %d,%d %d,%d" fill="none" stroke="%s" stroke-width="2"/>'
             % (x0, yt, x0 + 120, yt - 70, x1 - 120, yb + 20, x1, yb, INK3))
    b.append('<path d="M%d,%d C%d,%d %d,%d %d,%d" fill="none" stroke="%s" stroke-width="2"/>'
             % (x0, yb, x0 + 120, yt + 130, x1 - 120, yt - 30, x1, yt, INK3))
    b.append('<path d="M%d,%d C%d,%d %d,%d %d,%d" fill="none" stroke="%s" stroke-width="1.6" stroke-dasharray="7 6"/>'
             % (x0, (yt + yb) / 2, x0 + 130, yt + 24, x1 - 130, yb - 24, x1, (yt + yb) / 2, RED))
    b.append(T(700, 310, "莫比乌斯带：一个面，一条边", 11, INK2, "middle"))
    b.append(T(700, 332, "沿中线剪 → 一个更大的环（两个面）", 10.5, RED, "middle"))
    b.append(box(70, 366, 920, 92, ["这个实验的意义",
                                     "「面」和「边」这两个词，你以为你懂——直到你把纸带拧半圈。",
                                     "拧过之后，你沿着「正面」画，能画到「背面」；这说明「正面背面」这个区分本身，依赖你没拧。",
                                     "先写下猜测，再剪。这是这一册最值得亲手做的一个实验。"],
                 accent=GOLD, tsize=12.5, bsize=11, align="start"))
    out("f627_mobius", 1060, 478, b)


def f628_eulerchar():
    b = [title(70, 52, "一个数抓住所有曲面", 19),
         sub(70, 74, "欧拉示性数 χ = V − E + F。球面 2，环面 0，双环 −2——它的公式是 χ = 2 − 2g。")]
    rows = [("球面", "2", "0", "任意多面体 8−12+6=2"), ("环面", "0", "1", "甜甜圈，洞 1 个"),
            ("双环", "−2", "2", "两个洞"), ("三环", "−4", "3", "三个洞")]
    b.append(T(70, 120, "曲面", 11, INK3, "start", "h"))
    b.append(T(280, 120, "χ", 11, INK3, "start", "h"))
    b.append(T(400, 120, "洞 g", 11, INK3, "start", "h"))
    b.append(T(560, 120, "怎么来的", 11, INK3, "start", "h"))
    for i, (nm, chi, g, note) in enumerate(rows):
        y = 150 + i * 52
        b.append(line(70, y + 14, 990, y + 14, LINE, 1))
        b.append(T(70, y, nm, 12, INK2, "start", "h"))
        b.append(T(280, y, chi, 12, RED if i == 0 else INK, "start", "h"))
        b.append(T(400, y, g, 12, INK2, "start"))
        b.append(T(560, y, note, 11, INK3, "start"))
    b.append(box(70, 380, 920, 88, ["它比「洞的个数」更进一步",
                                     "因为 χ 是算出来的（数点、数线、数面），不是「看」出来的。",
                                     "形状分不清的时候，算一个数——这是拓扑学最常用的手法。"],
                 accent=RED, tsize=12.5, bsize=11, align="start"))
    out("f628_eulerchar", 1060, 490, b)


def f629_coffee():
    b = [title(70, 52, "杯子和甜甜圈", 19),
         sub(70, 74, "压个坑、拉个把、把杯身压扁——全程没撕没粘，杯子就成了甜甜圈。所以它们「一样」。")]
    stages = ["球", "压一个坑", "拉出杯把", "把杯身压扁"]
    for i, nm in enumerate(stages):
        cx, cy = 150 + i * 230, 230
        if i == 0:
            b.append('<circle cx="%d" cy="%d" r="66" fill="#e8e4d4" stroke="%s" stroke-width="1.6"/>' % (cx, cy, INK3))
        elif i == 1:
            b.append('<path d="M%d,%d a66,66 0 1 0 132,0 a66,66 0 0 0 -132,0" fill="%s" stroke="%s" stroke-width="1.6" transform="translate(0,0)"/>'
                     % (cx - 66, cy, "#e8e4d4", INK3))
            b.append('<ellipse cx="%d" cy="%d" rx="34" ry="20" fill="%s" stroke="%s" stroke-width="1.2"/>' % (cx, cy - 40, CARD, INK3))
        elif i == 2:
            b.append('<path d="M%d,%d a54,54 0 1 0 108,0 a54,54 0 0 0 -108,0" fill="%s" stroke="%s" stroke-width="1.6"/>' % (cx - 54, cy, "#e8e4d4", INK3))
            b.append('<ellipse cx="%d" cy="%d" rx="30" ry="16" fill="%s" stroke="%s" stroke-width="1.2"/>' % (cx, cy - 32, CARD, INK3))
            b.append('<path d="M%d,%d q40,4 40,32 q0,28 -40,30" fill="none" stroke="%s" stroke-width="9"/>' % (cx + 52, cy - 6, INK3))
        else:
            b.append('<ellipse cx="%d" cy="%d" rx="74" ry="44" fill="none" stroke="%s" stroke-width="16"/>' % (cx, cy, "#e0dcc8"))
            b.append('<ellipse cx="%d" cy="%d" rx="74" ry="44" fill="none" stroke="%s" stroke-width="1.4"/>' % (cx, cy, INK3))
        b.append(T(cx, cy + 110, nm, 11, INK2, "middle", "h"))
        if i < 3:
            b.append(arrow(cx + 86, 230, cx + 142, 230, INK3, 1.6))
    b.append(box(70, 386, 920, 88, ["为什么球变不过去",
                                     "球没有洞，甜甜圈有一个洞。",
                                     "「造一个洞」必须撕开或黏合，而这两件事都不许做。",
                                     "所以洞的个数是这类变形里唯一不变的东西——它就是「同一个东西」的判据。"],
                 accent=RED, tsize=12.5, bsize=11, align="start"))
    out("f629_coffee", 1060, 496, b)


# ---------------- 七 · 辅助线 ----------------
def f609_auxline():
    b = [title(70, 52, "三种添法，三种目的", 19),
         sub(70, 74, "添线不是灵感的产物，是「我需要一对相似三角形」这句话的产物。你需要什么，就造什么。")]
    # 一：作平行
    b.append(T(70, 118, "① 作平行线：造相似", 11.5, INK, "start", "h"))
    b.append(poly([(90, 300), (330, 300), (300, 200), (150, 200)], "none", INK3, 1.6))
    b.append(line(90, 300, 300, 200, TEAL, 1.6))
    b.append(line(150, 200, 330, 300, TEAL, 1.6))
    b.append(T(120, 330, "上底 4", 10, INK3, "start"))
    b.append(T(250, 330, "下底 10", 10, INK3, "start"))
    b.append(T(210, 262, "比例 = 2 : 5", 10.5, TEAL, "middle", "h"))
    # 二：倍长中线
    b.append(T(400, 118, "② 倍长中线：造全等", 11.5, INK, "start", "h"))
    b.append(poly([(420, 300), (560, 300), (470, 200)], "none", INK3, 1.6))
    b.append(dot(490, 250, 4, RED))
    b.append(line(560, 300, 490, 250, RED, 1.4, dash="4 3"))
    b.append(line(490, 250, 420, 200, INK3, 1.2, dash="4 3"))
    b.append(poly([(560, 300), (420, 200), (490, 250)], "none", TEAL, 1.2, dash="5 4"))
    b.append(T(490, 330, "延长一倍，得到平行四边形", 10, INK3, "middle"))
    # 三：旋转
    b.append(T(700, 118, "③ 旋转：把两块拼一起", 11.5, INK, "start", "h"))
    b.append(poly([(730, 300), (830, 300), (780, 210)], "#e8e4d4", INK3, 1.4))
    b.append('<g transform="rotate(60 730 300)">' + poly([(730, 300), (830, 300), (780, 210)], "none", RED, 1.4, "5 4") + '</g>')
    b.append('<path d="M700,300 A60,60 0 0 0 760,330" fill="none" stroke="%s" stroke-width="1.2" marker-end="url(#ar)"/>' % RED)
    b.append(T(790, 350, "绕顶点转 60°", 10, INK3, "middle"))
    b.append(box(70, 372, 920, 92, ["怎么决定添哪一条",
                                     "先问：我手上缺的是什么关系？缺相似 → 平行；缺全等 → 倍长或旋转；缺直角 → 作高；缺等角 → 辅助圆。",
                                     "先有问题，再找线。反过来（先画线再找问题）就是碰运气。"],
                 accent=RED, tsize=12.5, bsize=11, align="start"))
    out("f609_auxline", 1060, 484, b)


def f612_area():
    b = [title(70, 52, "梯形那道题，面积法", 19),
         sub(70, 74, "上底 4，下底 10。对角线交于一点，交点的位置不用算长度——比面积就够了。")]
    ax, ay, bx, by = 180, 320, 700, 320
    dx, dy, cx, cy = 340, 200, 620, 200
    b.append(poly([(ax, ay), (bx, by), (cx, cy), (dx, dy)], "#f0eee2", INK2, 1.8))
    b.append(line(ax, ay, cx, cy, RED, 1.4))
    b.append(line(dx, dy, bx, by, RED, 1.4))
    px, py = 470, 256
    b.append(dot(px, py, 5, RED))
    b.append(T(px, py - 14, "交点", 10.5, RED, "middle", "h"))
    b.append(T((ax + dx) / 2, 186, "上底 4", 10.5, INK2, "middle"))
    b.append(T((ax + bx) / 2, 348, "下底 10", 10.5, INK2, "middle"))
    b.append(T(400, 268, "16", 11, TEAL, "middle"))
    b.append(T(548, 268, "100", 11, TEAL, "middle"))
    b.append(T(330, 296, "40", 10.5, GOLD, "middle"))
    b.append(T(600, 296, "40", 10.5, GOLD, "middle"))
    b.append(box(70, 388, 920, 88, ["四块面积，一步就出来了",
                                     "上下两个三角形相似，面积比 = 边长比的平方 = 4²:10² = 16:100。",
                                     "左右两个同底同高，面积相等，各是 16 与 100 的比例中项 = 40。",
                                     "所以交点把每条对角线分成 2 : 5。"],
                 accent=RED, tsize=12.5, bsize=11, align="start"))
    out("f612_area", 1060, 496, b)


def f630_rotate():
    b = [title(70, 52, "把一块转过去", 19),
         sub(70, 74, "正方形、正三角形、正六边形自带旋转对称。转多少度，取决于图形本身能转多少度不变。")]
    # 正方形：90°
    cx, cy, s = 200, 240, 74
    b.append(rect(cx - s, cy - s, 2 * s, 2 * s, "#e8e4d4", INK3, 2))
    b.append(poly([(cx, cy), (cx + s, cy), (cx + s, cy + s)], "none", RED, 1.6))
    b.append('<g transform="rotate(90 %d %d)">' % (cx, cy)
             + poly([(cx, cy), (cx + s, cy), (cx + s, cy + s)], "none", TEAL, 1.4, "5 4") + '</g>')
    b.append(T(cx, cy + 130, "正方形：转 90° 不变", 10.5, INK2, "middle"))
    # 正三角形：60° 或 120°
    cx2, cy2, r = 540, 250, 80
    pts = [(cx2 + r * math.cos(math.radians(-90 + 120 * k)), cy2 + r * math.sin(math.radians(-90 + 120 * k))) for k in range(3)]
    b.append(poly(pts, "#e8e4d4", INK3, 1.8))
    b.append(poly([pts[0], pts[1], (cx2, cy2 + 26)], "none", RED, 1.4))
    b.append('<g transform="rotate(120 %d %d)">' % (cx2, cy2)
             + poly([pts[0], pts[1], (cx2, cy2 + 26)], "none", TEAL, 1.2, "5 4") + '</g>')
    b.append(T(cx2, cy2 + 130, "正三角形：转 120° 不变", 10.5, INK2, "middle"))
    # 正六边形
    cx3, cy3, r3 = 870, 248, 76
    pts3 = [(cx3 + r3 * math.cos(math.radians(60 * k)), cy3 + r3 * math.sin(math.radians(60 * k))) for k in range(6)]
    b.append(poly(pts3, "#e8e4d4", INK3, 1.6))
    b.append(line(cx3, cy3, pts3[0][0], pts3[0][1], RED, 1.4))
    b.append(line(cx3, cy3, pts3[2][0], pts3[2][1], RED, 1.4))
    b.append(T(cx3, cy3 + 130, "正六边形：转 60° 不变", 10.5, INK2, "middle"))
    b.append(box(70, 400, 920, 84, ["旋转技巧的全部秘密",
                                     "把一个三角形绕某个顶点转过去，让它的一条边跟另一条边重合——于是两块图形拼到了一起。",
                                     "转多少度？看图形自己的对称：正方形 90°，正三角形 120°，正六边形 60°。"],
                 accent=RED, tsize=12.5, bsize=11, align="start"))
    out("f630_rotate", 1060, 508, b)


def f631_menelaus():
    b = [title(70, 52, "两个比例定理", 19),
         sub(70, 74, "一个管「三点共线」，一个管「三线共点」。长得几乎一样，方向相反。")]
    # 梅涅劳斯
    b.append(T(70, 118, "梅涅劳斯：一条直线切三边", 11.5, INK, "start", "h"))
    A, B, C = (140, 300), (400, 300), (250, 160)
    b.append(poly([A, B, C], "none", INK3, 1.6))
    P, Q, R = (470, 300), (330, 130), (100, 258)
    b.append(line(P[0], P[1], R[0], R[1], RED, 1.6))
    for p, nm in [(P, "P"), (Q, "Q"), (R, "R")]:
        b.append(dot(p[0], p[1], 4.5, RED))
        b.append(T(p[0] + 12, p[1] - 8, nm, 10.5, RED, "start", "h"))
    b.append(T(250, 340, "AP/PB · BQ/QC · CR/RA = 1", 11, TEAL, "middle", "h"))
    # 塞瓦
    b.append(T(560, 118, "塞瓦：三条线共点", 11.5, INK, "start", "h"))
    A2, B2, C2 = (620, 300), (900, 300), (740, 160)
    b.append(poly([A2, B2, C2], "none", INK3, 1.6))
    O = (760, 250)
    for v in (A2, B2, C2):
        b.append(line(v[0], v[1], O[0], O[1], RED, 1.4))
    b.append(dot(O[0], O[1], 4.5, RED))
    b.append(T(O[0] + 12, O[1] + 16, "O", 10.5, RED, "start", "h"))
    b.append(T(760, 340, "三个比的乘积也等于 1", 11, TEAL, "middle", "h"))
    b.append(box(70, 366, 920, 92, ["它们把「共线」「共点」变成「算乘积」",
                                     "共线、共点在图上不好看准（差一点也是共线），算乘积是硬的。",
                                     "用的时候注意：比要按「顺着走一圈」的顺序取，方向反了会差一个负号。"],
                 accent=GOLD, tsize=12.5, bsize=11, align="start"))
    out("f631_menelaus", 1060, 476, b)


# ---------------- 八 · 尺规 ----------------
def f610_tools():
    b = [title(70, 52, "两件工具，五条操作", 19),
         sub(70, 74, "没刻度的直尺只能过两点画线；圆规只能以一点为心、过一点画圆。所有作图都是它们的组合。")]
    b.append(box(70, 110, 300, 78, ["一把直尺", "没有刻度：不能量长度"], accent=RED, tsize=12.5, bsize=11, align="start"))
    b.append(box(70, 200, 300, 78, ["一个圆规", "只能画圆，不能量角度"], accent=TEAL, tsize=12.5, bsize=11, align="start"))
    ops = ["① 过两点作直线", "② 以一点为心、过另一点作圆", "③ 取两直线交点", "④ 取直线与圆的交点", "⑤ 取两圆交点"]
    for i, t in enumerate(ops):
        b.append(badge(420, 126 + i * 34, i + 1, RED if i < 2 else INK3, r=12, size=11))
        b.append(T(442, 131 + i * 34, t, 11.5, INK2, "start"))
    b.append(box(70, 306, 920, 92, ["为什么「不许有刻度」反而是好事",
                                     "因为工具越弱，「能作什么」这个问题就越清楚——",
                                     "它最后变成了一个纯代数问题：能作的数，是什么数。",
                                     "这就是第八章后半段要讲的事。"],
                 accent=GOLD, tsize=12.5, bsize=11, align="start"))
    out("f610_tools", 1060, 418, b)


def f611_trisect():
    b = [title(70, 52, "为什么三等分不行", 19),
         sub(70, 74, "三等分 60° 等价于作出 cos20°，而 cos20° 是一个三次方程的根——次数 3，不是 2 的幂。")]
    # 60° 与三等分
    cx, cy, r = 200, 260, 120
    b.append(line(cx, cy, cx + r, cy, INK3, 1.6))
    b.append(line(cx, cy, cx + r * math.cos(math.radians(-60)), cy + r * math.sin(math.radians(-60)), RED, 2))
    b.append('<path d="M%d,%d A60,60 0 0 0 %d,%d" fill="none" stroke="%s" stroke-width="1.2"/>'
             % (cx + 60, cy, cx + 60 * math.cos(math.radians(-60)), cy + 60 * math.sin(math.radians(-60)), INK3))
    b.append(T(cx + 74, cy - 44, "60°", 10.5, INK2, "start"))
    b.append('<path d="M%d,%d A40,40 0 0 0 %d,%d" fill="none" stroke="%s" stroke-width="1" stroke-dasharray="3 3"/>'
             % (cx + 40, cy, cx + 40 * math.cos(math.radians(-20)), cy + 40 * math.sin(math.radians(-20)), GOLD))
    b.append(T(cx + 52, cy - 8, "20°？", 10.5, GOLD, "start", "h"))
    b.append(T(cx, cy + 150, "三等分 60° = 作出 20°", 11, INK2, "middle", "h"))
    # 三次方程
    b.append(box(430, 120, 350, 96, ["三倍角公式（不是恒等式变形，是写条件）", "cos60° = 4cos³20° − 3cos20°",
                                      "→ 8c³ − 6c − 1 = 0"], accent=RED, tsize=12, bsize=11, align="start"))
    b.append(box(430, 236, 350, 96, ["这个方程在有理数上没有根", "试 ±1、±1/2、±1/4、±1/8，都不成立。",
                                      "所以 cos20° 的次数是 3。"], accent=TEAL, tsize=12, bsize=11, align="start"))
    b.append(box(430, 352, 350, 96, ["尺规只能造 2 的幂次", "开平方 → 次数乘 2；四则运算不变次数。",
                                      "所以次数只能是 2、4、8、16…… 3 不在里面。"], accent=GOLD, tsize=12, bsize=11, align="start"))
    b.append(T(70, 470, "1837 年旺策尔给出这个论证。它第一次说明：「作不出来」是可以被证明的，而且用代数证明。", 11.5, INK3, "start"))
    out("f611_trisect", 1060, 494, b)


def f632_construct():
    b = [title(70, 52, "能作的正多边形", 19),
         sub(70, 74, "高斯 1796 年给出完整判据：n 的奇素因子都是费马素数（3、5、17、257、65537）。")]
    ok = [3, 4, 5, 6, 8, 10, 12, 15, 16, 17]
    no = [7, 9, 11, 13, 14, 18, 19, 21, 22, 23]
    b.append(T(70, 120, "能作", 12, RED, "start", "h"))
    b.append(T(70, 290, "不能作", 12, INK3, "start", "h"))
    for i, n in enumerate(ok):
        cx, cy, rr = 110 + i * 88, 190, 28
        pts = [(cx + rr * math.cos(math.radians(-90 + 360 * k / n)), cy + rr * math.sin(math.radians(-90 + 360 * k / n))) for k in range(n)]
        b.append(poly(pts, "#efe9d9", RED, 1.2))
        b.append(T(cx, cy + 48, "正 %d" % n, 9.5, INK2, "middle"))
    for i, n in enumerate(no):
        cx, cy, rr = 110 + i * 88, 360, 28
        pts = [(cx + rr * math.cos(math.radians(-90 + 360 * k / n)), cy + rr * math.sin(math.radians(-90 + 360 * k / n))) for k in range(n)]
        b.append(poly(pts, "none", INK3, 1, "4 3"))
        b.append(T(cx, cy + 48, "正 %d" % n, 9.5, INK3, "middle"))
    b.append(T(70, 452, "判据不看「图形难不难画」，看「n 的因子结构」。这是代数闯进几何的一次典型胜利。", 11.5, INK3, "start"))
    out("f632_construct", 1060, 476, b)


def f633_impossible():
    b = [title(70, 52, "三个「不可能」，两种理由", 19),
         sub(70, 74, "三等分角、倍立方：卡在「次数 3」。化圆为方：卡在「π 根本不是代数数」。")]
    cols = [("三等分角", "要作出 cos20°，次数 3", "3 不是 2 的幂 → 作不出", RED),
            ("倍立方", "要作出 ∛2，次数 3", "同样卡在 3 → 作不出", TEAL),
            ("化圆为方", "要作出 √π，而 π 是超越数", "连「某个方程的根」都不是 → 更不行", GOLD)]
    for i, (nm, need, why, col) in enumerate(cols):
        x = 70 + i * 310
        b.append(rect(x, 108, 290, 210, CARD, LINE, 3))
        b.append(rect(x, 108, 290, 6, col, None, 0))
        b.append(T(x + 16, 146, nm, 14, INK, "start", "h"))
        b.append(T(x + 16, 178, need, 11, INK2, "start"))
        for k, t in enumerate(wrap(why, 17)):
            b.append(T(x + 16, 210 + k * 20, t, 11, INK3, "start"))
    b.append(box(70, 344, 920, 104, ["两种理由，性质不同",
                                       "第一种：要造的数「次数不对」——它还在代数的范围里，只是阶太高。",
                                       "第二种：要造的数「根本不在代数范围里」——π 是超越数（林德曼 1882）。",
                                       "所以化圆为方比前两个更绝望：换更强的工具都未必行。"],
                 accent=RED, tsize=12.5, bsize=11, align="start"))
    out("f633_impossible", 1060, 470, b)


# ---------------- 尾 · 数学不承诺「简单」 ----------------
def f634_unsolved():
    b = [title(70, 52, "一个还没解决的小问题", 19),
         sub(70, 74, "这道题三行就能说清，小学文化能听懂，至今没人做出来。它是这一册最好的注脚。")]
    b.append(box(70, 110, 920, 108, ["考拉兹猜想（1937）",
                                      "任取一个正整数 n：偶数就除以 2，奇数就乘 3 加 1，反复做。",
                                      "猜想：不管从哪个 n 出发，最后都会落到 1。",
                                      "试过 2⁶⁸ 以内的所有数，都对。没有人证明它对所有数都对。"],
                 accent=RED, tsize=13, bsize=11.5, align="start"))
    seqs = [(27, [27, 82, 41, 124, 62, 31, 94, 47, 142, 71, 214, 107, 322, 161, 484, 242, 121]),
            (7, [7, 22, 11, 34, 17, 52, 26, 13, 40, 20, 10, 5, 16, 8, 4, 2, 1])]
    for i, (n, seq) in enumerate(seqs):
        y = 260 + i * 96
        b.append(T(70, y + 4, "从 %d 出发：" % n, 10.5, INK3, "start"))
        for k, v in enumerate(seq):
            x = 190 + k * 46
            b.append(T(x, y + 4, str(v), 9.5, RED if v == 1 else INK2, "middle"))
        b.append(T(970, y + 4, "…", 12, INK3, "end"))
    b.append(T(70, 470, "它的「简单」是表述简单；它的「难」是：不知道该用什么工具。这跟四色定理、庞加莱猜想是同一类处境。", 11.5, INK3, "start"))
    out("f634_unsolved", 1060, 496, b)


def f635_timeline():
    b = [title(70, 52, "从一根绳子到一台计算机", 19),
         sub(70, 74, "两段长时间空白：欧几里得到笛卡尔近两千年，几何没换过方法；1976 到 2003，两个大问题都靠「非传统」办法解决。")]
    nodes = [("约前 300", "《几何原本》", "把证明写成链条"),
             ("约前 250", "阿基米德：球与圆柱", "用穷竭法算体积"),
             ("约 100", "《天文学大成》", "弦表与球面三角"),
             ("263", "刘徽注《九章》", "割圆术"),
             ("1077", "海亚姆：三次方程", "圆锥曲线交点"),
             ("1637", "笛卡尔《几何学》", "图形变成式子"),
             ("1736", "欧拉：七座桥", "位置比距离重要"),
             ("1829", "罗巴切夫斯基：非欧几何", "平行线不止一种"),
             ("1837", "旺策尔：三等分不可能", "代数管住作图"),
             ("1858", "莫比乌斯带", "一个面的曲面"),
             ("1852 — 1976", "四色定理", "124 年，最后靠机器"),
             ("1895", "庞加莱《位置分析》", "拓扑学成立"),
             ("1904 — 2003", "庞加莱猜想", "里奇流，佩雷尔曼"),
             ("1996", "高斯：正十七边形", "作图判据")]
    y0, dy = 118, 34
    b.append(line(230, y0 - 14, 230, y0 + len(nodes) * dy - 10, LINE, 1.6))
    for i, (yr, ev, note) in enumerate(nodes):
        y = y0 + i * dy
        b.append(dot(230, y, 3.4, RED if i in (10, 12) else INK3))
        b.append(T(214, y + 4, yr, 10.5, INK2, "end", "h"))
        b.append(T(248, y + 4, ev, 11, INK, "start"))
        b.append(T(600, y + 4, note, 10.5, INK3, "start"))
    out("f635_timeline", 1060, 610, b)


def f636_reading():
    b = [title(70, 52, "读完以后读什么", 19),
         sub(70, 74, "八本。前两本随手翻，中间三本要动笔，最后两本要一个假期。")]
    books = [("《几何原本》", "欧几里得", "读前六卷就够（配第二、七章）"),
             ("《什么是数学》", "柯朗 / 罗宾", "几何那几章讲得最耐心（配全书）"),
             ("《拓扑学奇趣》", "入门读物", "先玩莫比乌斯带，再看（配第六章）"),
             ("《数学天书中的证明》", "艾格纳 / 齐格勒", "几何部分的证明最漂亮（配第五、八章）"),
             ("《怎样解题》", "波利亚", "辅助线那一章最实用（配第七章）"),
             ("《庞加莱猜想》", "奥谢", "一个人怎么独自解决大问题（配第六章）"),
             ("《数学：它的内容，方法和意义》", "亚历山大洛夫", "第二卷讲几何与拓扑（配全书）"),
             ("《平面几何中的小花》", "入门题集", "做完再看答案，别先看（配第七章）")]
    for i, (t, a, note) in enumerate(books):
        x = 70 + (i % 2) * 470
        y = 108 + (i // 2) * 108
        b.append(rect(x, y, 440, 92, CARD, LINE, 3))
        b.append(T(x + 16, y + 26, t, 12.5, INK, "start", "h"))
        b.append(T(x + 16, y + 48, a, 10.5, INK2, "start"))
        b.append(T(x + 16, y + 72, note, 10, INK3, "start"))
    out("f636_reading", 1060, 560, b)


ALL = [f601_three, f602_greatcircle, f613_flat, f614_manhattan, f615_soapfilm,
       f603_truss, f616_congruent, f617_similar, f618_pyth,
       f604_honeycomb, f619_isoperim, f620_area, f621_circle,
       f605_bridges, f606_onestroke, f622_euler, f623_konigsberg,
       f607_fourcolor, f624_mapfail, f625_planar, f626_fivecolor,
       f608_topology, f627_mobius, f628_eulerchar, f629_coffee,
       f609_auxline, f612_area, f630_rotate, f631_menelaus,
       f610_tools, f611_trisect, f632_construct, f633_impossible,
       f634_unsolved, f635_timeline, f636_reading]

if __name__ == "__main__":
    print("数学卷中：%d 张" % len(ALL))
    for f in ALL:
        f()
