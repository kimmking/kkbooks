# -*- coding: utf-8 -*-
"""figs_art1.py — 艺术上卷《画家是怎么骗过眼睛的？》全部插图（f3001—f3036）"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import svgkit as _sk
from svgkit import (svg, T, line, arrow, curve, box, chip, dot, title, sub, wrap,
                    axis, axisv, grid, bracket, badge)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "art1-kids", "assets")
os.makedirs(A, exist_ok=True)

PAPER = "#f5f1e6"
INK = "#201c18"; INK2 = "#4a443c"; INK3 = "#8b8272"
RED = "#8a3a24"; TEAL = "#2c4f5a"; GOLD = "#a67f28"
LINE = "#d9d0bd"; CARD = "#fdfbf3"; SOFT = "#eee7d6"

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


def rect(x, y, w, h, fill=None, stroke=None, rx=2, wd=1.1, dash=None):
    a = ' stroke-dasharray="%s"' % dash if dash else ""
    return ('<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s" stroke="%s" stroke-width="%s"%s/>'
            % (x, y, w, h, rx, fill or "none", stroke or LINE, wd, a))


def poly(pts, fill=None, stroke=None, w=1.6, dash=None, op=None):
    a = ' fill="%s" stroke="%s" stroke-width="%s"' % (fill or "none", stroke or INK2, w)
    if dash:
        a += ' stroke-dasharray="%s"' % dash
    if op:
        a += ' fill-opacity="%s"' % op
    return '<polygon points="%s"%s/>' % (" ".join("%s,%s" % p for p in pts), a)


def polyline(pts, stroke=None, w=2, dash=None):
    a = ' stroke-dasharray="%s"' % dash if dash else ""
    return ('<polyline points="%s" fill="none" stroke="%s" stroke-width="%s" '
            'stroke-linecap="round" stroke-linejoin="round"%s/>'
            % (" ".join("%s,%s" % p for p in pts), stroke or INK2, w, a))


def tbl(x, y, cols, rows, cw, rh=26, hh=30, size=12, col=None):
    col = col or TEAL
    o = [rect(x, y, sum(cw), hh, SOFT, LINE)]
    xx = x
    for i, c in enumerate(cols):
        o.append(T(xx + cw[i] / 2, y + 20, c, size, col, "middle", "h"))
        xx += cw[i]
    for j, r in enumerate(rows):
        o.append(rect(x, y + hh + j * rh, sum(cw), rh, CARD if j % 2 == 0 else PAPER, LINE))
        xx = x
        for i, c in enumerate(r):
            o.append(T(xx + cw[i] / 2, y + hh + j * rh + rh / 2 + 5, c, size - 0.5, INK2, "middle"))
            xx += cw[i]
    return "\n".join(o)


def axish(x0, y, x1, ticks=(), labels=(), size=10.5):
    o = [line(x0, y, x1, y, INK2, 1.5, marker="ar")]
    step = (x1 - x0 - 20) / max(len(ticks) - 1, 1)
    for i, t in enumerate(ticks):
        xx = x0 + i * step
        o.append(line(xx, y - 4, xx, y + 4, INK2, 1.2))
        if i < len(labels) and labels[i]:
            o.append(T(xx, y + 18, labels[i], size, INK3))
    return "\n".join(o), step


FNS = []


def reg(fn):
    FNS.append(fn)
    return fn


# ---------------- 序 ----------------
@reg
def f3001_handprints():
    b = [title(56, 46, "最早的图像动机：手印、轮廓、记号", 16),
         sub(56, 66, "先有「留下一个样子」，才有后来的画。")]
    # 岩壁背景
    b.append(rect(56, 96, 600, 200, "#e8e0cc", LINE))
    # 手印（手掌轮廓）
    for i, (x, y, s, c) in enumerate([(110, 130, 1.0, INK2), (210, 110, 0.8, RED),
                                       (310, 140, 0.9, TEAL), (400, 118, 0.75, GOLD),
                                       (490, 135, 1.0, INK2)]):
        b.append(poly([(x, y + 55 * s), (x + 12 * s, y + 40 * s), (x + 14 * s, y + 18 * s),
                       (x + 12 * s, y + 6 * s), (x + 8 * s, y), (x + 22 * s, y + 2 * s),
                       (x + 30 * s, y + 10 * s), (x + 30 * s, y + 48 * s),
                       (x + 22 * s, y + 55 * s)], c, c, 1.4, op=0.7))
        b.append(T(x + 15, y + 74, "手印", 9.5, INK3))
    b.append(chip(110, 330, "记数 · 记形 · 记心", color=RED))
    b.append(T(56, 378, "三种工作延续至今：地图记数、图像记形、表情记心。", 10.5, INK2, "start"))
    out("f3001_handprints", 680, 396, b)


@reg
def f3002_timeline():
    b = [title(56, 46, "这一册的一条线", 16),
         sub(56, 66, "岩壁 → 材料 → 透视 → 错觉 → 变形 → 构图 → 颜色 → 观看方式 → 画外")]
    names = ["岩壁", "材料", "透视", "错觉", "变形", "构图", "颜色", "观看", "画外"]
    cols = [RED, RED, TEAL, GOLD, TEAL, GOLD, RED, GOLD, TEAL]
    for i, n in enumerate(names):
        x = 40 + i * 72
        b.append(box(x, 100, 58, 50, [n], CARD, cols[i], cols[i]))
        if i < 8:
            b.append(arrow(x + 58, 125, x + 72, 125, INK3))
    b.append(T(40, 214, "每一站，都是一次「怎么看」的升级；红＝材料，蓝＝规则，金＝脾气。", 10.5, INK2, "start"))
    out("f3002_timeline", 680, 240, b)


# ---------------- 一 画在什么上面 ----------------
@reg
def f3003_surfaces():
    b = [title(56, 46, "材料对照：岩壁 / 陶 / 木板 / 绢 / 纸 / 画布", 15),
         sub(56, 66, "吸水性、耐久性、尺度、携带性各不同。材料选画家，画家也选材料。")]
    rows = [["岩壁", "低", "高", "巨大", "不可移动"],
            ["陶器", "中", "高", "小", "可携带"],
            ["木板", "低", "高", "中", "可移动"],
            ["绢", "中", "中", "中", "可卷"],
            ["纸", "中", "中", "中", "可卷易折"],
            ["画布", "低", "中", "大", "可携带"]]
    b.append(tbl(56, 92, ["材料", "吸水", "耐久", "尺度", "携带性"], rows, [90, 70, 70, 70, 110]))
    b.append(T(56, 372, "吸水慢可厚涂，吸水快须快画；可携带的画，才有了买卖与收藏。", 10.5, INK2, "start"))
    out("f3003_surfaces", 680, 396, b)


@reg
def f3004_cave():
    b = [title(56, 46, "岩壁：最早的画布", 16),
         sub(56, 66, "不能打草稿、不能修改、光源靠火把。")]
    b.append(rect(70, 92, 540, 220, "#e8e0cc", LINE))
    # 野牛轮廓
    b.append(poly([(140, 240), (150, 170), (175, 150), (210, 155), (240, 180),
                   (255, 215), (240, 240), (200, 250)], INK2, INK2, 2.2))
    b.append(poly([(180, 165), (195, 158)], INK2, INK2, 1.5))
    b.append(T(110, 272, "轮廓简练，一笔定形", 10.5, RED))
    b.append(T(110, 290, "改不了，靠几处画足", 10.5, INK2))
    b.append(arrow(300, 150, 280, 150, RED))
    b.append(T(310, 155, "改不了 → 练的就是\"落笔前的准备\"", 10.5, RED, "start"))
    b.append(T(56, 360, "材料的限制，逼出了它的画法；不能改，反而养出更准的手艺。", 10.5, INK2, "start"))
    out("f3004_cave", 680, 396, b)


@reg
def f3005_silk_vs_wood():
    b = [title(56, 46, "绢与木板：两种脾气", 16),
         sub(56, 66, "薄绢要果断，硬木要克制。")]
    b.append(rect(80, 96, 240, 200, "#ece4d2", LINE))
    b.append(T(200, 120, "绢：薄、轻、透", 12.5, TEAL, "middle", "h"))
    for i, y in enumerate([150, 175, 200, 225, 250, 275]):
        b.append(line(110, y, 300, y, TEAL, 1))
    b.append(T(200, 296, "笔一碰就要果断，不宜反复", 10.5, TEAL, "middle"))
    b.append(rect(360, 96, 240, 200, "#e4dcc8", LINE))
    b.append(T(480, 120, "木板：硬、稳、厚", 12.5, RED, "middle", "h"))
    for i in range(3):
        b.append(rect(390, 150 + i * 45, 200, 30, "#d8ccb4", LINE))
    b.append(T(480, 296, "颜料堆不出厚薄，要克制", 10.5, RED, "middle"))
    b.append(T(56, 360, "材料决定怎么下笔，也就慢慢决定了「什么是好画」。", 10.5, INK2, "start"))
    out("f3005_silk_vs_wood", 680, 396, b)


@reg
def f3006_canvas():
    b = [title(56, 46, "纸与画布：新材料的自由", 16),
         sub(56, 66, "自由 = 可厚、可薄、可层叠、可堆叠。")]
    b.append(rect(90, 100, 200, 160, "#fdfbf3", LINE))
    b.append(T(190, 124, "纸：可层叠，有寿数", 12, TEAL, "middle", "h"))
    b.append(T(190, 150, "纸寿千年", 10.5, TEAL, "middle"))
    b.append(T(190, 175, "但易折、怕水", 10.5, INK3, "middle"))
    b.append(rect(390, 100, 200, 160, "#fdfbf3", LINE))
    b.append(T(490, 124, "画布：可堆厚，可携带", 12, RED, "middle", "h"))
    b.append(T(490, 150, "厚涂自由", 10.5, RED, "middle"))
    b.append(T(490, 175, "运输、收藏、买卖", 10.5, INK3, "middle"))
    b.append(arrow(290, 180, 390, 180, GOLD))
    b.append(T(340, 170, "画的\"所有权\"从墙上走下来", 9.5, GOLD, "middle"))
    b.append(T(56, 320, "材料给了画家新自由，也悄悄改了画的归属与「完成」的定义。", 10.5, INK2, "start"))
    out("f3006_canvas", 680, 360, b)


# ---------------- 二 怎么画得像 ----------------
@reg
def f3007_perspective_before():
    b = [title(56, 46, "透视之前：按身份排大小", 16),
         sub(56, 66, "重要的人画得大，不看远近。")]
    b.append(rect(90, 100, 500, 220, "#ece4d2", LINE))
    # 大人物、小人物
    b.append(poly([(260, 290), (275, 180), (290, 180), (305, 290)], RED, RED, 1.6, op=0.6))
    b.append(T(282, 320, "王（最大）", 10.5, RED, "middle"))
    b.append(poly([(140, 290), (150, 230), (160, 230), (170, 290)], INK2, INK2, 1.4, op=0.5))
    b.append(T(155, 320, "臣（中）", 9.5, INK3, "middle"))
    b.append(poly([(380, 290), (388, 245), (396, 245), (404, 290)], INK2, INK2, 1.2, op=0.4))
    b.append(T(392, 320, "侍（小）", 9.5, INK3, "middle"))
    b.append(T(56, 360, "大小按身份，不按距离；空间不按几何，按等级。", 10.5, INK2, "start"))
    out("f3007_perspective_before", 680, 396, b)


@reg
def f3008_perspective():
    b = [title(56, 46, "透视法：给空间立规矩", 16),
         sub(56, 66, "所有向远处去的线，汇聚到一点。")]
    b.append(rect(90, 96, 500, 240, "#fdfbf3", LINE))
    # 画框
    b.append(line(90, 110, 590, 110, INK2, 1.5))
    b.append(line(90, 336, 590, 336, INK2, 1.5))
    b.append(line(90, 110, 90, 336, INK2, 1.5))
    b.append(line(590, 110, 590, 336, INK2, 1.5))
    # 汇聚线
    vx, vy = 340, 220
    b.append(dot(vx, vy, 5, RED, INK, 2))
    for y in [130, 160, 190, 250, 280, 310]:
        b.append(line(110, y, vx, vy, TEAL, 1, dash="3 3"))
        b.append(line(570, y, vx, vy, TEAL, 1, dash="3 3"))
    b.append(T(vx, vy + 18, "灭点", 10.5, RED, "middle"))
    b.append(T(90, 378, "几何投影：近大远小，一切空间账本有据可查。", 10.5, INK2, "start"))
    out("f3008_perspective", 680, 396, b)


@reg
def f3009_chiaroscuro():
    b = [title(56, 46, "明暗：给体积造光", 16),
         sub(56, 66, "一个固定光源，一套明暗，体积就立起来。")]
    # 球体明暗
    b.append(poly([(200, 180), (250, 150), (300, 180), (250, 240)], "#d8ccb4", INK2, 1.6))
    b.append(poly([(250, 150), (300, 180), (250, 240)], "#e6dcc2", INK2, 1.4))
    b.append(poly([(215, 195), (230, 185), (240, 195), (230, 210)], "#b0a088", INK2, 1.2))
    b.append(T(250, 270, "明暗交界 → 反光 → 高光", 10, INK2, "middle"))
    b.append(T(250, 290, "明暗分层，体积自现", 10.5, TEAL, "middle"))
    b.append(arrow(330, 200, 380, 200, GOLD))
    b.append(T(420, 190, "光源", 11, GOLD, "start"))
    b.append(line(420, 190, 360, 200, GOLD, 1.5))
    b.append(T(56, 340, "透视管位置，明暗管起伏；凑齐，画布就成了结实的窗。", 10.5, INK2, "start"))
    out("f3009_chiaroscuro", 680, 370, b)


@reg
def f3010_anatomy():
    b = [title(56, 46, "解剖：给「对」找证据", 16),
         sub(56, 66, "画人画骨，结构先立，皮肉才站得住。")]
    # 骨架示意
    b.append(poly([(250, 120), (260, 150), (250, 220), (240, 260), (230, 230), (230, 150)], INK2, INK2, 1.6))
    b.append(dot(250, 130, 4, TEAL, INK, 1.5))
    b.append(line(250, 150, 300, 170, TEAL, 1.2))
    b.append(line(250, 150, 200, 170, TEAL, 1.2))
    b.append(line(250, 200, 290, 230, TEAL, 1.2))
    b.append(line(250, 200, 210, 230, TEAL, 1.2))
    b.append(T(250, 280, "骨骼 · 肌肉 · 比例", 11, TEAL, "middle"))
    b.append(T(250, 300, "结构先立，动态才可信", 10.5, INK2, "middle"))
    b.append(box(380, 140, 200, 90, ["先骨后肉，先比例后细节"], CARD, RED, RED))
    b.append(T(56, 340, "解剖给「像」打底：知道内部结构，画的形才立得住。", 10.5, INK2, "start"))
    out("f3010_anatomy", 680, 370, b)


# ---------------- 三 眼睛怎么被骗到 ----------------
@reg
def f3011_constancy():
    b = [title(56, 46, "大小恒常：眼睛自动换算", 16),
         sub(56, 66, "视网膜像差几倍，你却觉得他「没变小」。")]
    # 近大远小的人
    b.append(poly([(120, 240), (128, 180), (136, 180), (144, 240)], RED, RED, 1.5, op=0.7))
    b.append(T(132, 262, "近处的人（像大）", 10, RED, "middle"))
    b.append(poly([(400, 240), (406, 220), (412, 220), (418, 240)], INK2, INK2, 1.2, op=0.6))
    b.append(T(409, 262, "远处的人（像小）", 10, INK2, "middle"))
    b.append(line(132, 200, 412, 230, TEAL, 1, dash="4 3"))
    b.append(T(272, 170, "大脑按距离自动还原", 10.5, TEAL, "middle"))
    b.append(T(56, 340, "画家画出透视缩小，你的大脑自动还原出「远处的人」。", 10.5, INK2, "start"))
    out("f3011_constancy", 680, 370, b)


@reg
def f3012_occlusion():
    b = [title(56, 46, "遮挡与补全：眼睛脑补被挡的部分", 16),
         sub(56, 66, "被挡住的地方，眼睛会替你想出来。")]
    b.append(rect(100, 110, 300, 200, "#fdfbf3", LINE))
    b.append(poly([(160, 260), (170, 180), (200, 170), (230, 180), (240, 260)], RED, RED, 1.6, op=0.6))
    b.append(poly([(230, 260), (240, 240), (300, 240), (300, 260)], INK3, INK3, 1.4, op=0.5))
    b.append(T(200, 290, "后半身被挡", 10, INK2, "middle"))
    b.append(T(200, 308, "眼睛自动补全", 10, TEAL, "middle"))
    b.append(arrow(320, 200, 380, 200, GOLD))
    b.append(T(400, 190, "脑补出的完整形状", 10.5, GOLD, "start"))
    b.append(T(400, 215, "信息给多少，是经营问题", 10, INK3, "start"))
    b.append(T(56, 340, "遮挡给画面省钱，也给眼睛留活；给少了看不懂，给多了没味道。", 10.5, INK2, "start"))
    out("f3012_occlusion", 680, 370, b)


@reg
def f3013_illusion():
    b = [title(56, 46, "错觉：知错不改", 16),
         sub(56, 66, "你知道事实，眼睛却不肯改口。")]
    # 两条等长线带箭头
    b.append(line(140, 160, 540, 160, INK2, 3))
    b.append(line(140, 200, 540, 200, INK2, 3))
    b.append(poly([(140, 160), (140, 148), (160, 154)], RED, RED, 1.2))
    b.append(poly([(540, 160), (540, 148), (520, 154)], RED, RED, 1.2))
    b.append(poly([(140, 200), (140, 212), (160, 206)], TEAL, TEAL, 1.2))
    b.append(poly([(540, 200), (540, 212), (520, 206)], TEAL, TEAL, 1.2))
    b.append(T(340, 140, "两条线实际等长", 11, INK2, "middle"))
    b.append(T(340, 240, "箭头方向相反 → 多数觉得上面更长", 10.5, GOLD, "middle"))
    b.append(T(56, 320, "错觉暴露的不是眼睛的笨，是它的主动加工与局限。", 10.5, INK2, "start"))
    out("f3013_illusion", 680, 350, b)


@reg
def f3014_anamorphosis():
    b = [title(56, 46, "故意的错觉：变形画", 16),
         sub(56, 66, "换一个角度，歪斜的画面变正常。")]
    b.append(rect(90, 110, 250, 180, "#fdfbf3", LINE))
    # 拉长的椭圆
    b.append(poly([(150, 250), (230, 150), (310, 250), (230, 260)], "#e0d6c0", INK2, 1.6))
    b.append(T(200, 280, "正视：拉长变形", 10, INK2, "middle"))
    b.append(arrow(340, 200, 390, 200, GOLD))
    b.append(box(400, 140, 200, 110, ["斜视：恢复正常"], CARD, RED, RED))
    b.append(T(400, 175, "变换视角", 10.5, RED, "start"))
    b.append(T(56, 340, "画家算好角度，故意画歪；你站到指定位置，错就「对」了。", 10.5, INK2, "start"))
    out("f3014_anamorphosis", 680, 370, b)


# ---------------- 四 怎么画得不像 ----------------
@reg
def f3015_deform():
    b = [title(56, 46, "变形的账：每一处「不像」，都对应一个「要什么」", 14),
         sub(56, 64, "要动势、要简、要态度、要快。")]
    items = [("动势", "拉长、画飞，静态出现风", RED),
             ("情绪", "线条粗重，情绪先到", TEAL),
             ("速度", "写意几笔，抓住神态", GOLD),
             ("态度", "夸张特征，反显其像", INK2)]
    for i, (n, d, c) in enumerate(items):
        x = 56 + (i % 2) * 320
        y = 96 + (i // 2) * 110
        b.append(box(x, y, 290, 88, [n, d], CARD, c, c))
    b.append(T(56, 330, "变形不是失手，是交换：放弃一部分准确，换回一部分别的。", 10.5, INK2, "start"))
    out("f3015_deform", 680, 360, b)


@reg
def f3016_multipoint():
    b = [title(56, 46, "多视点：把多角度拼进一张画", 16),
         sub(56, 66, "不从一个方向看，而是几个方向各取一部分。")]
    b.append(rect(90, 96, 500, 200, "#fdfbf3", LINE))
    # 四面的小人
    for x, y, c, lab in [(150, 200, RED, "正面"), (530, 200, TEAL, "侧面"),
                          (340, 130, GOLD, "背面"), (340, 270, INK2, "底面")]:
        b.append(dot(x, y, 8, c, INK, 1.6))
        b.append(T(x, y + 22, lab, 10, c, "middle"))
    b.append(line(150, 200, 530, 200, INK3, 1, dash="4 3"))
    b.append(line(340, 130, 340, 270, INK3, 1, dash="4 3"))
    b.append(dot(340, 200, 4, INK2, INK2, 1.2))
    b.append(T(340, 300, "多视点拼装，打破单一视角", 10.5, INK2, "middle"))
    b.append(T(56, 340, "不跟一个方向死磕，把看到的各取一部分，也是「像」的另一套账。", 10.5, INK2, "start"))
    out("f3016_multipoint", 680, 370, b)


@reg
def f3017_abstraction_steps():
    b = [title(56, 46, "抽象的步骤：把「东西」抽走", 16),
         sub(56, 66, "一棵树：枝叶 → 几块面 → 只剩线。")]
    for i, (label, detail) in enumerate([("① 写实", "枝叶俱全，见树是树"),
                                         ("② 简化", "枝叶成块，见树是结构"),
                                         ("③ 抽象", "只剩线，见树是「问题」")]):
        x = 70 + i * 200
        b.append(box(x, 110, 180, 90, [label, detail], CARD, [RED, TEAL, GOLD][i], [RED, TEAL, GOLD][i]))
        if i < 2:
            b.append(arrow(x + 180, 155, x + 200, 155, INK3))
    b.append(T(56, 300, "标准从「和实物对照」搬到「画面内部自洽」。", 10.5, INK2, "start"))
    b.append(T(56, 320, "判断靠结构、色彩、节奏，不靠「认出来」。", 10.5, INK3, "start"))
    out("f3017_abstraction_steps", 680, 350, b)


@reg
def f3018_baimiao():
    b = [title(56, 46, "白描：线条自己的世界", 16),
         sub(56, 66, "一根线，起、行、收，都有讲究。")]
    b.append(rect(90, 100, 500, 200, "#fdfbf3", LINE))
    # 几根示范线
    for i, (y, c) in enumerate([(140, RED), (175, TEAL), (210, GOLD), (245, INK2)]):
        b.append(polyline([(120, y), (250, y - 12), (380, y + 8), (500, y - 4)], c, 2.4))
        b.append(dot(120, y, 3, c, c, 1))
        b.append(dot(500, y - 4, 3, c, c, 1))
    b.append(T(120, 290, "起笔", 10, RED, "middle"))
    b.append(T(500, 290, "收笔", 10, INK2, "middle"))
    b.append(T(250, 320, "每根线都能独立地「好」，不必依附画的是什么", 10.5, INK2, "middle"))
    b.append(T(56, 360, "对「像」要求低，对品质要求高：线条本身就是画。", 10.5, INK3, "start"))
    out("f3018_baimiao", 680, 388, b)


# ---------------- 五 你的眼睛先看哪里 ----------------
@reg
def f3019_viewpath():
    b = [title(56, 46, "视线路线：入口 → 主线 → 停靠点 → 出口", 15),
         sub(56, 66, "眼睛的动线，是可以设计的。")]
    b.append(rect(90, 100, 500, 200, "#fdfbf3", LINE))
    b.append(polyline([(130, 180), (260, 130), (400, 190), (520, 140)], RED, 2.6))
    b.append(dot(130, 180, 6, RED, INK, 2))
    b.append(dot(260, 130, 5, TEAL, INK, 1.6))
    b.append(dot(400, 190, 5, GOLD, INK, 1.6))
    b.append(dot(520, 140, 4, INK2, INK2, 1.2))
    b.append(T(130, 205, "入口", 10, RED, "middle"))
    b.append(T(260, 112, "主线", 10, TEAL, "middle"))
    b.append(T(400, 215, "停靠点", 10, GOLD, "middle"))
    b.append(T(520, 165, "出口", 10, INK2, "middle"))
    b.append(T(56, 340, "对比最强的是入口，动线引导绕行，停靠点让人驻足。", 10.5, INK2, "start"))
    out("f3019_viewpath", 680, 370, b)


@reg
def f3020_composition_grid():
    b = [title(56, 46, "构图网格：三分法与重心", 16),
         sub(56, 66, "九宫格交点，常是视觉焦点。")]
    b.append(rect(120, 100, 420, 220, "#fdfbf3", LINE))
    for i in range(1, 3):
        b.append(line(120, 100 + i * 73, 540, 100 + i * 73, INK3, 1, dash="4 3"))
        b.append(line(120 + i * 140, 100, 120 + i * 140, 320, INK3, 1, dash="4 3"))
    for x in [260, 400]:
        for y in [173, 246]:
            b.append(dot(x, y, 4, TEAL, INK, 1.4))
    b.append(dot(400, 173, 7, RED, INK, 2))
    b.append(T(400, 155, "焦点", 10, RED, "middle"))
    b.append(T(56, 360, "把重要对象放在交点附近，重心就稳；偏离交点，紧张感上升。", 10.5, INK2, "start"))
    out("f3020_composition_grid", 680, 390, b)


@reg
def f3021_sanyuan():
    b = [title(56, 46, "三远：中国画的空间组织", 16),
         sub(56, 66, "高远、深远、平远——三种看山的方式。")]
    rows = [["高远", "自下望上，山势巍峨"], ["深远", "自前观后，层叠纵深"], ["平远", "自近及远，开阔舒展"]]
    b.append(tbl(56, 96, ["远法", "怎么看", "画面效果"], rows, [110, 220, 250]))
    # 三远小示意
    b.append(rect(90, 250, 160, 90, "#e8e0cc", LINE))
    b.append(poly([(100, 330), (170, 260), (230, 330)], TEAL, TEAL, 1.4, op=0.5))
    b.append(T(170, 355, "高", 10, TEAL, "middle"))
    b.append(rect(260, 250, 180, 90, "#e8e0cc", LINE))
    b.append(poly([(270, 320), (330, 280), (390, 320), (330, 335)], GOLD, GOLD, 1.4, op=0.5))
    b.append(T(350, 355, "深", 10, GOLD, "middle"))
    b.append(rect(460, 250, 160, 90, "#e8e0cc", LINE))
    b.append(line(470, 300, 610, 300, RED, 1.4))
    b.append(line(470, 320, 610, 320, RED, 1.2, dash="3 2"))
    b.append(T(540, 355, "平", 10, RED, "middle"))
    out("f3021_sanyuan", 680, 396, b)


@reg
def f3022_rhythm():
    b = [title(56, 46, "节奏：重复与变化", 16),
         sub(56, 66, "重复给秩序，变化给生动。")]
    b.append(rect(90, 110, 500, 160, "#fdfbf3", LINE))
    for i in range(7):
        x = 120 + i * 70
        c = RED if i % 3 == 0 else (TEAL if i % 3 == 1 else GOLD)
        b.append(rect(x, 140, 40, 80, c, c, 2, 1.2))
    b.append(T(120, 300, "左：重复过密 → 呆板", 10, INK3, "start"))
    b.append(T(320, 300, "中：有节奏 → 有秩序", 10, TEAL, "start"))
    b.append(T(56, 330, "重复给秩序，变化给生动；节奏是「有规律的不规律」。", 10.5, INK2, "start"))
    out("f3022_rhythm", 680, 360, b)


# ---------------- 六 颜色从哪来 ----------------
@reg
def f3023_pigment_timeline():
    b = [title(56, 46, "颜料史时间轴", 16),
         sub(56, 66, "每一支新颜色，都改写过一段画面史。")]
    ax, step = axish(70, 150, 610, ["矿石土色", "植物染", "宝石研磨", "人工合成", "管装颜料"])
    labels = ["赭石炭黑", "靛蓝茜红", "群青朱砂", "合成蓝", "便携色管"]
    cols = [INK2, TEAL, RED, GOLD, RED]
    for i in range(5):
        x = 70 + i * step
        b.append(dot(x, 150, 5, cols[i], INK, 1.6))
        b.append(T(x, 128, labels[i], 9.5, cols[i], "middle"))
        b.append(box(x - 40, 180, 80, 50, [""], CARD, cols[i], cols[i]))
    b.append(T(56, 270, "越往右，颜色越便宜、越多样；画的题材与空间，随之放开。", 10.5, INK2, "start"))
    out("f3023_pigment_timeline", 680, 300, b)


@reg
def f3024_royal_purple():
    b = [title(56, 46, "贵色：颜色即身份", 16),
         sub(56, 66, "颜料比金子贵，画什么颜色是花钱的事。")]
    b.append(rect(90, 100, 200, 180, "#b08a6a", LINE))
    b.append(T(190, 124, "群青（青金石）", 11.5, RED, "middle", "h"))
    b.append(T(190, 150, "比等重金子贵", 10.5, "#fff", "middle"))
    b.append(T(190, 180, "神像长袍", 10.5, "#f5f1e6", "middle"))
    b.append(rect(300, 100, 200, 180, "#7a4a6a", LINE))
    b.append(T(400, 124, "紫（海螺提取）", 11.5, TEAL, "middle", "h"))
    b.append(T(400, 150, "几万只螺", 10.5, "#fff", "middle"))
    b.append(T(400, 180, "皇帝衣裳", 10.5, "#f5f1e6", "middle"))
    b.append(T(56, 340, "画面上的颜色等级，对应世界上的价格等级；贵色配贵身份。", 10.5, INK2, "start"))
    out("f3024_royal_purple", 680, 370, b)


@reg
def f3025_new_pigments():
    b = [title(56, 46, "新颜色改写画面", 16),
         sub(56, 66, "便宜的颜色，放开题材与空间。")]
    b.append(rect(90, 110, 500, 150, "#fdfbf3", LINE))
    b.append(T(200, 140, "管装颜料前", 11, INK3, "middle"))
    for i in range(4):
        b.append(rect(120, 165 + i * 24, 160, 18, "#c8bca4", LINE))
    b.append(T(200, 300, "颜色有限，多室内、多暗部", 10, INK3, "middle"))
    b.append(arrow(290, 185, 360, 185, GOLD))
    b.append(T(360, 140, "管装颜料后", 11, RED, "start"))
    for i, c in enumerate([RED, TEAL, GOLD, INK2]):
        b.append(rect(390, 165 + i * 24, 160, 18, c, c, 2, 1.2))
    b.append(T(390, 300, "颜色多样，户外、亮部、新题材放开", 10, RED, "start"))
    b.append(T(56, 360, "颜料一便宜，画家敢画的题材和空间就跟着变。", 10.5, INK2, "start"))
    out("f3025_new_pigments", 680, 388, b)


@reg
def f3026_color_relations():
    b = [title(56, 46, "颜色关系：色轮与互补", 16),
         sub(56, 66, "正对的两色互相推亮，相邻的色和谐相处。")]
    cx, cy, r = 340, 200, 110
    # 色轮
    for i, c in enumerate([RED, "#b0402a", "#d08a6a", GOLD, "#c9a04a", "#8aa04a", TEAL, "#4a6a78", "#7a9aa8"]):
        import math
        a = math.radians(-90 + i * 40)
        x1, y1 = cx + (r - 18) * math.cos(a), cy + (r - 18) * math.sin(a)
        x2, y2 = cx + r * math.cos(a), cy + r * math.sin(a)
        b.append(line(x1, y1, x2, y2, c, 6, op=0.7))
    b.append(dot(cx, cy, 6, INK2, INK, 1.4))
    b.append(T(cx, cy + 26, "色轮", 10.5, INK2, "middle"))
    b.append(T(120, 360, "互补：红—绿、蓝—橙、黄—紫，并置最亮", 10.5, RED, "start"))
    b.append(T(120, 380, "冷暖：暖色拉近，冷色推远", 10.5, TEAL, "start"))
    out("f3026_color_relations", 680, 406, b)


# ---------------- 七 观看的时间与距离 ----------------
@reg
def f3027_viewing_modes():
    b = [title(56, 46, "观看方式对照", 16),
         sub(56, 66, "载体决定观看的姿势与时长。")]
    rows = [["壁画", "仰视 / 环视", "场所，不可移动", RED],
            ["手卷", "拉行，案上同看", "时间叙事，可卷", TEAL],
            ["立轴", "登览，悬挂看", "空间与时间兼备", GOLD],
            ["架上", "远观，定点凝视", "可移动，精细", INK2]]
    y = 100
    for n, pos, feat, c in rows:
        b.append(rect(70, y, 540, 56, CARD, LINE))
        b.append(rect(70, y, 6, 56, c, c, 0))
        b.append(T(100, y + 22, n, 12, c, "start", "h"))
        b.append(T(220, y + 22, pos, 11, INK2, "start"))
        b.append(T(420, y + 22, feat, 11, INK3, "start"))
        y += 64
    b.append(T(56, 372, "先问「这画要被怎么看」，比急着看画面更要紧。", 10.5, INK2, "start"))
    out("f3027_viewing_modes", 680, 396, b)


@reg
def f3028_handscroll():
    b = [title(56, 46, "手卷：拉出来的时间", 16),
         sub(56, 66, "一段段展开，时间从右往左流。")]
    b.append(rect(70, 120, 540, 120, "#fdfbf3", LINE))
    # 分段场景
    for i, (x, c, lab) in enumerate([(100, RED, "出发"), (220, TEAL, "行舟"), (340, GOLD, "靠岸"), (460, INK2, "聚会")]):
        b.append(rect(x, 140, 90, 80, "#ece4d2", LINE))
        b.append(dot(x + 45, 180, 6, c, c, 1.5))
        b.append(T(x + 45, 226, lab, 10, c, "middle"))
        if i < 3:
            b.append(arrow(x + 90, 180, x + 130, 180, INK3))
    b.append(T(70, 276, "长度就是片长；细节藏在只有凑近才看得见的地方。", 10.5, INK2, "start"))
    b.append(T(70, 296, "不可全摊开，一段段看才对——保护与节奏兼得。", 10.5, INK3, "start"))
    out("f3028_handscroll", 680, 320, b)


@reg
def f3029_distance():
    b = [title(56, 46, "距离与观看", 16),
         sub(56, 66, "远观与凑近，看到的东西不同。")]
    b.append(box(70, 100, 250, 110, ["远观（立轴/架上）", "看整体、气韵、构图"], CARD, TEAL, TEAL))
    b.append(box(360, 100, 250, 110, ["凑近（手卷局部）", "看细节、笔触、巧思"], CARD, RED, RED))
    b.append(arrow(320, 155, 360, 155, GOLD))
    b.append(T(340, 172, "切换", 9.5, GOLD, "middle"))
    b.append(T(70, 260, "一幅好画，经得起远观，也经得起凑近；两头都能读，才完整。", 10.5, INK2, "start"))
    out("f3029_distance", 680, 300, b)


@reg
def f3030_light():
    b = [title(56, 46, "灯光与观看", 16),
         sub(56, 66, "光源升级，给画面细节松绑。")]
    rows = [["烛光", "火苗摇曳，反差要大"], ["射灯", "稳定集中，细节放行"], ["屏幕", "随时随处，看更碎"]]
    b.append(tbl(56, 100, ["光源", "对观看的影响"], rows, [120, 400]))
    b.append(T(56, 300, "每一次光源升级，都让画家的细节预算松一次绑。", 10.5, INK2, "start"))
    b.append(T(56, 320, "展厅的灯光，决定了你今天看到的细节，是画家当年的还是现在的。", 10.5, INK3, "start"))
    out("f3030_light", 680, 350, b)


# ---------------- 八 没画出来的部分 ----------------
@reg
def f3031_frame():
    b = [title(56, 46, "边框：一个切口", 16),
         sub(56, 66, "切的位置、切的方式，决定你相信外面还有什么。")]
    b.append(rect(110, 110, 360, 200, "#ece4d2", INK2, 2))
    # 半个人进入
    b.append(poly([(390, 310), (390, 180), (430, 180), (430, 310)], RED, RED, 1.6, op=0.6))
    b.append(T(300, 340, "画外的人：半张脸进入画面", 10, RED, "middle"))
    b.append(T(300, 360, "观众自动脑补出画面外的整个房间", 10, INK3, "middle"))
    b.append(T(56, 400, "边框是画面与画外的边界协议：默认框内可信，自动为框外补全。", 10.5, INK2, "start"))
    out("f3031_frame", 680, 424, b)


@reg
def f3032_blank():
    b = [title(56, 46, "留白：画的呼吸", 16),
         sub(56, 66, "不画也是画，空处是情绪的位置。")]
    b.append(rect(120, 110, 440, 180, "#fdfbf3", LINE))
    # 一山一水一留白
    b.append(poly([(160, 250), (240, 150), (320, 250)], TEAL, TEAL, 1.6, op=0.6))
    b.append(line(160, 270, 320, 270, INK2, 1.2))
    b.append(T(360, 200, "留白处", 10.5, GOLD, "start"))
    b.append(T(360, 222, "信息给多少，是经营问题", 10, INK3, "start"))
    b.append(T(360, 244, "空得亮，留出的是「无」", 10, INK3, "start"))
    b.append(T(56, 330, "满纸的画给信息，留白的画给余地；信息让你知道，余地让你回味。", 10.5, INK2, "start"))
    out("f3032_blank", 680, 360, b)


@reg
def f3033_closure():
    b = [title(56, 46, "收住：画怎么「完」", 16),
         sub(56, 66, "停在哪里，怎么收笔，都是设计。")]
    items = [("边框收", "完整收在框内，像正式合影"),
             ("动作收", "停在将发未发，留观众补完"),
             ("笔意收", "笔虽尽，意未尽，意在笔外")]
    y = 100
    for n, d in items:
        b.append(box(70, y, 540, 60, [n, d], CARD, TEAL, TEAL))
        y += 72
    b.append(T(56, 350, "给观众留多少事做，和留白是同一门功课——留的是时间上的空。", 10.5, INK2, "start"))
    out("f3033_closure", 680, 380, b)


@reg
def f3034_settle():
    b = [title(56, 46, "题跋与印章：长在画上的「画外」", 16),
         sub(56, 66, "每次题跋盖章，都是一次「进入这幅画」。")]
    b.append(rect(90, 100, 400, 220, "#fdfbf3", LINE))
    b.append(poly([(140, 250), (200, 170), (260, 250)], TEAL, TEAL, 1.4, op=0.5))
    b.append(rect(330, 130, 120, 180, "#f5f1e6", LINE))
    # 印章方块
    for i in range(4):
        b.append(rect(345 + i * 3, 145 + i * 42, 26, 26, RED if i % 2 == 0 else GOLD, None, 2, 0))
    b.append(T(390, 330, "题跋、印章是流传档案", 10.5, RED, "middle"))
    b.append(T(56, 370, "画外的信息写在画面上：谁藏过、谁赞过、谁为它吵过。", 10.5, INK2, "start"))
    out("f3034_settle", 680, 396, b)


# ---------------- 尾 ----------------
@reg
def f3035_howtosee():
    b = [title(56, 46, "看画四问", 17),
         sub(56, 66, "前三问问画，最后一问问你。")]
    steps = [("① 材料", "画在什么、用什么颜料", RED),
             ("② 技术", "用了哪些骗眼手段", TEAL),
             ("③ 意图", "在追求哪一种「真」", GOLD),
             ("④ 自己", "眼睛带到哪、补了啥", INK2)]
    for i, (n, d, c) in enumerate(steps):
        x = 70 + i * 155
        b.append(box(x, 110, 140, 90, [n, d], CARD, c, c))
        if i < 3:
            b.append(arrow(x + 140, 155, x + 155, 155, INK3))
    b.append(T(56, 280, "材料 → 技术 → 意图 → 自己", 11, INK2, "start"))
    b.append(T(56, 300, "四问走完，一幅画的底细和你的关系，都清楚了。", 10.5, INK3, "start"))
    out("f3035_howtosee", 680, 330, b)


# ---------------- 附 ----------------
@reg
def f3036_chrono():
    b = [title(56, 46, "三千年，十二个坐标", 17),
         sub(56, 66, "红＝材料，蓝＝标准，金＝变革。轴上间隔不等比。")]
    ax, step = axish(70, 140, 620, ["岩壁", "埃及", "顾恺之", "谢赫", "张彦远", "透视", "晕涂", "架上", "牛顿", "印象派", "抽象", "今天"])
    ups = [("岩壁", RED, True), ("埃及", RED, False), ("顾恺之", TEAL, True), ("谢赫", TEAL, False),
           ("张彦远", TEAL, True), ("透视", TEAL, False), ("晕涂", GOLD, True), ("架上", GOLD, False),
           ("牛顿", TEAL, True), ("印象派", GOLD, False), ("抽象", GOLD, True), ("今天", INK3, False)]
    for i, (s, c, up) in enumerate(ups):
        x = 70 + i * step
        b.append(dot(x, 140, 4, PAPER, c, 1.5))
        b.append(T(x, 116 if up else 168, s, 8.8, c, "middle", "h"))
    b.append(T(70, 210, "材料在前，规则跟上，变革最后到——每一次，都跟着使用场景走。", 10, INK2, "start"))
    out("f3036_chrono", 680, 232, b)


if __name__ == "__main__":
    for f in FNS:
        f()
    print("共 %d 张" % len(FNS))
