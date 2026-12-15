# -*- coding: utf-8 -*-
"""figs_lang1.py — 语言上卷《一句话怎么变成另一种话？》全部插图（f2801—f2836）"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import svgkit as _sk
from svgkit import (svg, T, line, arrow, curve, box, chip, dot, title, sub, wrap,
                    axis, axisv, grid, bracket, badge)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "lang1-kids", "assets")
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
def f2801_map():
    b = [title(56, 46, "一条线：声音 → 词 → 句子 → 分化 → 接触 → 翻译 → 消失 → 重建", 16)]
    names = ["声音", "词", "句子", "分化", "接触", "翻译", "消失", "重建"]
    for i, n in enumerate(names):
        x = 34 + i * 79
        c = RED if i in (0, 2, 5, 6) else (TEAL if i in (1, 3, 7) else GOLD)
        b.append(box(x, 84, 66, 54, [n], CARD, c, c))
        if i < 7:
            b.append(arrow(x + 66, 111, x + 79, 111, INK3))
    b.append(T(34, 176, "八章追八个变化；三种颜色是三条线索：声音（红）、结构（蓝）、接触（金）。", 10.5, INK2, "start"))
    out("f2801_map", 680, 198, b)


@reg
def f2802_first():
    b = [title(56, 46, "从哭声到第一个词", 17)]
    b.append(box(60, 92, 130, 70, ["哭", "气流 + 声带"], CARD, RED, RED))
    b.append(box(215, 92, 130, 70, ["咿呀", "重复最容易的音"], CARD, TEAL, TEAL))
    b.append(box(370, 92, 130, 70, ["指物", "声音指向东西"], CARD, GOLD, GOLD))
    b.append(box(525, 92, 110, 70, ["词", "约定"], CARD, RED, RED))
    for x in (190, 345, 500):
        b.append(arrow(x, 127, x + 25, 127, INK3))
    b.append(T(60, 200, "声音先于意义，重复先于规则；语言不是一次发明，是一段很长的路。", 11, INK2, "start"))
    out("f2802_first", 680, 222, b)


# ---------------- 第一章 ----------------
@reg
def f2803_sound():
    b = [title(56, 46, "声音的三站：肺 → 喉 → 口鼻", 17)]
    b.append(box(60, 92, 150, 80, ["肺", "气流从哪来"], CARD, RED, RED))
    b.append(box(265, 92, 150, 80, ["喉", "声带振不振"], CARD, TEAL, TEAL))
    b.append(box(470, 92, 150, 80, ["口鼻", "怎么共鸣"], CARD, GOLD, GOLD))
    b.append(arrow(210, 132, 265, 132, INK3))
    b.append(arrow(415, 132, 470, 132, INK3))
    b.append(T(60, 206, "改变任何一站，音就变了：气流强弱、声带松紧、舌头位置。", 11, INK2, "start"))
    b.append(T(60, 228, "语音学把这三站拆开量；语言学只关心：它区不区别意义。", 11, INK3, "start"))
    out("f2803_sound", 680, 250, b)


@reg
def f2804_arbitrary():
    b = [title(56, 46, "任意性：声音和意义之间是一条虚线", 17)]
    b.append(box(90, 100, 120, 50, ["狗"], CARD, RED, RED))
    b.append(box(280, 100, 120, 50, ["dog"], CARD, TEAL, TEAL))
    b.append(box(470, 100, 120, 50, ["chien"], CARD, GOLD, GOLD))
    b.append(dot(340, 200, 60, "none", LINE, 2))
    b.append(T(340, 206, "意义", 12, INK2, "middle", "h"))
    for x, c in ((150, RED), (340, TEAL), (530, GOLD)):
        b.append(line(x, 150, 340, 200, LINE, 1.2, "4 4"))
    b.append(T(56, 286, "同一样东西，三种声音；虚线不是「没关系」，是「约定出来的关系」。", 11, INK2, "start"))
    out("f2804_arbitrary", 680, 308, b)


@reg
def f2805_phoneme():
    b = [title(56, 46, "同一个音，两个格子：r 与 l", 17)]
    b.append(box(60, 92, 250, 120, [], CARD, TEAL, TEAL))
    b.append(T(185, 118, "英语的音位表", 12, TEAL, "middle", "h"))
    b.append(chip(100, 138, "/r/", 60))
    b.append(chip(180, 138, "/l/", 60))
    b.append(T(185, 190, "两个格子，区别意义", 10, INK3))
    b.append(box(370, 92, 250, 120, [], CARD, RED, RED))
    b.append(T(495, 118, "日语的音位表", 12, RED, "middle", "h"))
    b.append(chip(455, 138, "/r/ ～ /l/", 110))
    b.append(T(495, 190, "一个格子，不区别意义", 10, INK3))
    b.append(T(56, 246, "耳朵没坏，是格子只装了那么几个。", 11.5, INK, "start", "h"))
    out("f2805_phoneme", 680, 268, b)


@reg
def f2806_ipa():
    b = [title(56, 46, "国际音标：一张跨语言的音表", 17)]
    b.append(tbl(50, 80, ["", "双唇", "齿龈", "软腭"], [
        ("塞音", "p b", "t d", "k g"),
        ("鼻音", "m", "n", "ŋ"),
        ("擦音", "f v", "s z", "x"),
    ], [90, 130, 130, 130], rh=30, hh=30, size=11))
    b.append(T(50, 228, "一个符号，一个发音位置；不跟任何语言的拼写走。", 10.5, INK2, "start"))
    b.append(T(50, 250, "它是语言的「通用录音笔」，也是比较古音的前提。", 10.5, INK3, "start"))
    out("f2806_ipa", 680, 272, b)


# ---------------- 第二章 ----------------
@reg
def f2807_order():
    b = [title(56, 46, "语序不是天生的：三种标记法", 17)]
    rows = [("中文", "我 打 你", "靠位置", RED),
            ("拉丁语", "ego te pulso", "靠词尾", TEAL),
            ("日语", "私は あなたを 打つ", "靠助词", GOLD)]
    for i, (l, s, m, c) in enumerate(rows):
        y = 84 + i * 62
        b.append(rect(60, y, 560, 50, CARD, c, 2, 1.2))
        b.append(T(90, y + 30, l, 11.5, c, "start", "h"))
        b.append(T(210, y + 30, s, 11.5, INK2, "start"))
        b.append(T(520, y + 30, m, 10.5, INK3, "middle"))
    b.append(T(60, 286, "同一个意思，三种办法；没有哪种「更自然」。", 11, INK2, "start"))
    out("f2807_order", 680, 308, b)


@reg
def f2808_case():
    b = [title(56, 46, "词尾：位置可以换，角色不换", 17)]
    b.append(T(70, 92, "puella（女孩，主格）", 11.5, TEAL, "start", "h"))
    b.append(T(70, 120, "puellam（女孩，宾格）", 11.5, RED, "start", "h"))
    b.append(T(70, 148, "amat（爱，第三人称）", 11.5, GOLD, "start", "h"))
    b.append(arrow(300, 108, 390, 108, INK3))
    b.append(box(390, 88, 230, 78, ["Puella puellam amat", "女孩爱女孩"], CARD, INK3, INK3))
    b.append(arrow(300, 200, 390, 200, INK3))
    b.append(box(390, 180, 230, 78, ["Puellam puella amat", "还是：女孩爱女孩"], CARD, INK3, INK3))
    b.append(T(56, 300, "词尾把「谁做什么」标死了，位置就自由了。", 11.5, INK, "start", "h"))
    out("f2808_case", 680, 322, b)


@reg
def f2809_tree_syntax():
    b = [title(56, 46, "句子是一棵树，不是一个链", 17)]
    b.append(T(340, 88, "句子", 12, INK, "middle", "h"))
    b.append(line(340, 96, 200, 130, INK3, 1.5))
    b.append(line(340, 96, 480, 130, INK3, 1.5))
    b.append(T(185, 146, "名词短语", 11, TEAL, "middle", "h"))
    b.append(T(495, 146, "动词短语", 11, RED, "middle", "h"))
    b.append(line(185, 154, 130, 190, INK3, 1.4))
    b.append(line(185, 154, 250, 190, INK3, 1.4))
    b.append(T(120, 208, "那个", 10, INK3, "middle"))
    b.append(T(260, 208, "女孩", 10, INK3, "middle"))
    b.append(line(495, 154, 440, 190, INK3, 1.4))
    b.append(line(495, 154, 555, 190, INK3, 1.4))
    b.append(T(430, 208, "打了", 10, INK3, "middle"))
    b.append(T(565, 208, "他", 10, INK3, "middle"))
    b.append(T(56, 262, "层级决定谁修饰谁；同样的词，换个层级，意思就变。", 11, INK2, "start"))
    out("f2809_tree_syntax", 680, 284, b)


@reg
def f2810_recursion():
    b = [title(56, 46, "递归：句子套句子", 17)]
    b.append(box(90, 86, 500, 48, ["我知道 [ 你知道 [ 他知道…… ] ]"], CARD, TEAL, TEAL))
    b.append(box(130, 148, 420, 48, ["一只戴帽子的猫 追 一只穿靴子的狗"], CARD, GOLD, GOLD))
    b.append(box(170, 210, 340, 48, ["从句里还能再放从句"], CARD, RED, RED))
    b.append(T(56, 300, "有限的词，无限的句子——因为结构可以复用。", 11.5, INK, "start", "h"))
    out("f2810_recursion", 680, 322, b)


# ---------------- 第三章 ----------------
@reg
def f2811_soundlaw():
    b = [title(56, 46, "音变定律：三个格子，整批词一起搬", 17)]
    b.append(tbl(60, 84, ["拉丁语", "英语", "规则"], [
        ("pater", "father", "p → f"),
        ("tres", "three", "t → th"),
        ("cornu", "horn", "k → h"),
        ("dent-", "tooth", "d → t"),
    ], [140, 140, 140], rh=30, hh=30, size=11))
    b.append(T(60, 256, "不是「听起来像」，是同一个位置、同一批词、同一条规则。", 10.5, INK2, "start"))
    out("f2811_soundlaw", 680, 278, b)


@reg
def f2812_grimm():
    b = [title(56, 46, "格林定律：三组对应", 17)]
    b.append(box(70, 90, 160, 120, ["p — t — k", "印欧语"], CARD, RED, RED))
    b.append(arrow(230, 150, 320, 150, INK3))
    b.append(box(320, 90, 160, 120, ["f — th — h", "日耳曼语"], CARD, TEAL, TEAL))
    b.append(box(500, 90, 120, 120, ["成批", "不是个案"], CARD, GOLD, GOLD))
    b.append(T(56, 252, "规律的价值：能预测，也能被反例检验。", 11, INK2, "start"))
    out("f2812_grimm", 680, 274, b)


@reg
def f2813_vowel():
    b = [title(56, 46, "元音的变化：舌头抬高一点、靠前一点", 17)]
    b.append(rect(180, 84, 320, 150, CARD, INK3, 2, 1.2))
    b.append(line(200, 210, 480, 210, INK3, 1.2))
    b.append(line(200, 210, 200, 100, INK3, 1.2))
    b.append(T(200, 94, "前", 10, INK3, "middle"))
    b.append(T(480, 94, "后", 10, INK3, "middle"))
    b.append(T(340, 226, "低 → 高", 10, INK3, "middle"))
    for x, y, s in ((240, 180, "a"), (280, 150, "e"), (320, 128, "i"), (420, 170, "o"), (450, 140, "u")):
        b.append(dot(x, y, 9, CARD, RED, 1.4))
        b.append(T(x, y + 4, s, 10, RED, "middle", "h"))
    b.append(T(56, 270, "音变是连续的；我们记的符号是离散的。", 11, INK2, "start"))
    out("f2813_vowel", 680, 292, b)


@reg
def f2814_chain():
    b = [title(56, 46, "链式音变：推一个，倒一排", 17)]
    steps = [("a → e", 90), ("e → i", 250), ("i → ai", 410)]
    for s, x in steps:
        b.append(box(x, 100, 120, 56, [s], CARD, RED, RED))
    b.append(arrow(210, 128, 250, 128, INK3))
    b.append(arrow(370, 128, 410, 128, INK3))
    b.append(T(56, 202, "一个音挪位，挤走下一个；箱子倒了，整排都得动。", 11, INK2, "start"))
    b.append(T(56, 224, "英语的「元音大推移」，就是一条几百年的链。", 11, INK3, "start"))
    out("f2814_chain", 680, 246, b)


# ---------------- 第四章 ----------------
@reg
def f2815_family():
    b = [title(56, 46, "谱系树：一个祖先，向下分叉", 17)]
    b.append(dot(340, 96, 8, CARD, INK2, 1.6))
    b.append(T(340, 78, "祖语", 10.5, INK3))
    for x, n, c in ((160, "印度—伊朗", RED), (340, "希腊", TEAL), (520, "日耳曼", GOLD)):
        b.append(line(340, 100, x, 150, INK3, 1.4))
        b.append(box(x - 70, 150, 140, 42, [n], CARD, c, c))
    for x, n in ((120, "梵语"), (200, "波斯语"), (300, "希腊语"), (380, "拉丁语"), (480, "英语"), (560, "德语")):
        b.append(line(x, 192, x, 220, INK3, 1.1))
        b.append(T(x, 236, n, 9.5, INK3))
    b.append(T(56, 278, "树讲「分家」；它不负责讲「来往」。", 11, INK2, "start"))
    out("f2815_family", 680, 300, b)


@reg
def f2816_wave():
    b = [title(56, 46, "波浪说：变化像水波，从中心扩散", 17)]
    for r, c in ((80, RED), (130, TEAL), (180, GOLD)):
        b.append('<circle cx="340" cy="150" r="%s" fill="none" stroke="%s" stroke-width="1.6" stroke-dasharray="5 5"/>' % (r, c))
    b.append(dot(340, 150, 6, CARD, INK2, 1.4))
    b.append(T(340, 132, "创新中心", 10, INK3, "middle"))
    b.append(T(56, 300, "越近影响越大，越远越弱；两波相遇处，特征会混。", 11, INK2, "start"))
    out("f2816_wave", 680, 322, b)


@reg
def f2817_borrow():
    b = [title(56, 46, "方言之间也借词：通道与筛子", 17)]
    b.append(box(70, 96, 130, 60, ["集市"], CARD, RED, RED))
    b.append(box(70, 176, 130, 60, ["婚姻"], CARD, TEAL, TEAL))
    b.append(box(70, 256, 130, 60, ["学校"], CARD, GOLD, GOLD))
    b.append(box(290, 176, 140, 60, ["借进来的词"], CARD, INK3, INK3))
    for y in (126, 206, 286):
        b.append(arrow(200, y, 290, 206, INK3))
    b.append(box(490, 176, 130, 60, ["按本地音改造"], CARD, RED, RED))
    b.append(arrow(430, 206, 490, 206, RED))
    b.append(T(56, 340, "借的是词，改造的是音；边界不是墙，是筛子。", 11, INK2, "start"))
    out("f2817_borrow", 680, 362, b)


@reg
def f2818_dialect():
    b = [title(56, 46, "方言连续体：相邻可通，隔远不可通", 17)]
    xs = [90, 200, 310, 420, 530]
    names = ["A 村", "B 村", "C 村", "D 村", "E 村"]
    for i, (x, n) in enumerate(zip(xs, names)):
        b.append(dot(x, 130, 14, CARD, TEAL if i < 4 else RED, 1.6))
        b.append(T(x, 166, n, 10.5, INK3))
        if i < 4:
            b.append(line(x + 16, 130, xs[i + 1] - 16, 130, TEAL, 1.2))
            b.append(T((x + xs[i + 1]) / 2, 112, "通", 9.5, TEAL, "middle"))
    b.append(T(90, 220, "A 听得懂 B，B 听得懂 C……但 A 未必听得懂 E。", 11, INK2, "start"))
    b.append(T(90, 242, "「哪种算语言」，一半是语言学，一半是政治。", 11, INK3, "start"))
    out("f2818_dialect", 680, 264, b)


# ---------------- 第五章 ----------------
@reg
def f2819_pidgin():
    b = [title(56, 46, "皮钦语：几种话的词汇 + 极简语法", 17)]
    b.append(box(60, 90, 130, 60, ["英语"], CARD, RED, RED))
    b.append(box(60, 170, 130, 60, ["当地话"], CARD, TEAL, TEAL))
    b.append(box(60, 250, 130, 60, ["商人的话"], CARD, GOLD, GOLD))
    b.append(box(300, 156, 160, 80, ["皮钦语", "够用、能学"], CARD, INK3, INK3))
    for y in (120, 200, 280):
        b.append(arrow(190, y, 300, 196, INK3))
    b.append(T(56, 340, "不是「坏掉的语言」，是「为特定目的造的工具」。", 11, INK2, "start"))
    out("f2819_pidgin", 680, 362, b)


@reg
def f2820_creole():
    b = [title(56, 46, "克里奥尔化：孩子把碎片补成系统", 17)]
    b.append(box(80, 100, 180, 80, ["皮钦语", "简单、无母语者"], CARD, INK3, INK3))
    b.append(arrow(260, 140, 360, 140, INK3))
    b.append(box(360, 100, 220, 80, ["孩子学话", "按本能补全"], CARD, GOLD, GOLD))
    b.append(arrow(470, 180, 470, 230, GOLD))
    b.append(box(360, 230, 220, 70, ["克里奥尔语", "完整语法、有母语者"], CARD, TEAL, TEAL))
    b.append(T(56, 336, "语法不是教的，是长出来的。", 11.5, INK, "start", "h"))
    out("f2820_creole", 680, 358, b)


@reg
def f2821_lingua():
    b = [title(56, 46, "通用语：谁的话变成「大家的」", 17)]
    b.append(dot(340, 150, 60, "none", TEAL, 1.8))
    for a in range(0, 360, 60):
        import math
        x = 340 + math.cos(math.radians(a)) * 100
        y = 150 + math.sin(math.radians(a)) * 80
        b.append(dot(x, y, 8, CARD, INK3, 1.2))
    b.append(T(340, 155, "通用语", 12, TEAL, "middle", "h"))
    b.append(T(56, 278, "不是靠「优美」传播，是靠「有用」传播。", 11, INK2, "start"))
    out("f2821_lingua", 680, 300, b)


@reg
def f2822_loanword():
    b = [title(56, 46, "借词的两道关：先改音，再改用法", 17)]
    b.append(box(70, 100, 150, 60, ["外来词"], CARD, RED, RED))
    b.append(arrow(220, 130, 300, 130, INK3))
    b.append(box(300, 100, 150, 60, ["音系关"], CARD, TEAL, TEAL))
    b.append(arrow(450, 130, 520, 130, INK3))
    b.append(box(520, 100, 110, 60, ["本地音"], CARD, GOLD, GOLD))
    b.append(box(300, 196, 150, 60, ["语法关"], CARD, TEAL, TEAL))
    b.append(box(520, 196, 110, 60, ["本地用法"], CARD, GOLD, GOLD))
    b.append(arrow(450, 226, 520, 226, INK3))
    b.append(T(56, 300, "借进来的是词，不是原封不动的「外来物」。", 11, INK2, "start"))
    out("f2822_loanword", 680, 322, b)


# ---------------- 第六章 ----------------
@reg
def f2823_translate():
    b = [title(56, 46, "翻译的两条路线", 17)]
    b.append(box(70, 90, 240, 90, ["鸠摩罗什", "读得懂，宁可少一点字面"], CARD, TEAL, TEAL))
    b.append(box(370, 90, 240, 90, ["玄奘", "不丢原意，五种不翻"], CARD, RED, RED))
    b.append(T(340, 214, "同一个「翻译」，两种取舍。", 11.5, INK, "middle", "h"))
    b.append(T(56, 240, "两条路线，一直吵到今天：归化，还是异化？", 11, INK3, "start"))
    out("f2823_translate", 680, 262, b)


@reg
def f2824_calque():
    b = [title(56, 46, "仿译：把词的结构原样搬过来", 17)]
    b.append(box(80, 100, 180, 70, ["hot dog", "热 + 狗"], CARD, RED, RED))
    b.append(arrow(260, 135, 350, 135, INK3))
    b.append(box(350, 100, 180, 70, ["热狗", "结构搬了，意思也搬了"], CARD, TEAL, TEAL))
    b.append(T(56, 224, "仿译不是借音，是借「造词的思路」。", 11, INK2, "start"))
    out("f2824_calque", 680, 246, b)


@reg
def f2825_name():
    b = [title(56, 46, "名字的移民：改的是音，保留的是「同一个人」", 17)]
    b.append(box(60, 96, 130, 60, ["Shakespeare"], CARD, RED, RED))
    b.append(arrow(190, 126, 250, 126, INK3))
    b.append(box(250, 96, 130, 60, ["莎士比"], CARD, INK3, INK3))
    b.append(arrow(250, 200, 190, 200, INK3, 1.4, marker=None))
    b.append(box(250, 170, 130, 60, ["莎士比亚"], CARD, TEAL, TEAL))
    b.append(arrow(380, 126, 430, 126, INK3))
    b.append(box(430, 96, 130, 60, ["Shakespeare"], CARD, GOLD, GOLD))
    b.append(T(56, 276, "译名是约定，不是对错；约定形成后，改起来成本很高。", 11, INK2, "start"))
    out("f2825_name", 680, 298, b)


@reg
def f2826_untranslatable():
    b = [title(56, 46, "不可译的词：不是没意思，是没有「一个词」", 17)]
    b.append(box(60, 92, 180, 70, ["缘分", "中文"], CARD, RED, RED))
    b.append(box(290, 92, 180, 70, ["木漏れ日", "日语"], CARD, TEAL, TEAL))
    b.append(box(520, 92, 120, 70, ["saudade", "葡语"], CARD, GOLD, GOLD))
    b.append(box(60, 196, 580, 60, ["the fate that brings people together　/　树叶间漏下的阳光"], CARD, INK3, INK3))
    b.append(T(56, 292, "翻译只能用一段话，换掉一个词；味道和节奏，都变了。", 11, INK2, "start"))
    out("f2826_untranslatable", 680, 314, b)


# ---------------- 第七章 ----------------
@reg
def f2827_endanger():
    b = [title(56, 46, "濒危的阶梯：使用场合一级级失守", 17)]
    names = ["家庭", "市场", "学校", "正式场合"]
    cols = [TEAL, GOLD, RED, INK3]
    for i, (n, c) in enumerate(zip(names, cols)):
        x = 60 + i * 145
        b.append(box(x, 100, 130, 80, [n, "还能说吗？"], CARD, c, c))
        if i < 3:
            b.append(arrow(x + 130, 140, x + 145, 140, INK3))
    b.append(T(56, 220, "一级一级退出，最后只剩「节日表演」。", 11, INK2, "start"))
    b.append(T(56, 242, "语言不是被消灭的，是被挤出去的。", 11, INK3, "start"))
    out("f2827_endanger", 680, 264, b)


@reg
def f2828_record():
    b = [title(56, 46, "记录：保住材料，保不住使用", 17)]
    b.append(box(70, 96, 150, 60, ["录音"], CARD, RED, RED))
    b.append(box(70, 176, 150, 60, ["词典"], CARD, TEAL, TEAL))
    b.append(box(70, 256, 150, 60, ["语料库"], CARD, GOLD, GOLD))
    b.append(box(320, 176, 200, 60, ["标本"], CARD, INK3, INK3))
    b.append(box(320, 256, 200, 60, ["活的语言"], CARD, INK3, INK3))
    for y in (126, 206, 286):
        b.append(arrow(220, y, 320, 206, INK3))
    b.append(T(56, 340, "标本能证明它存在过，不能证明它还活着。", 11, INK2, "start"))
    out("f2828_record", 680, 362, b)


@reg
def f2829_revive():
    b = [title(56, 46, "复活的条件：少一样，就只能记录", 17)]
    conds = [("文字", 70), ("社群", 200), ("学校", 330), ("决心", 460)]
    for n, x in conds:
        b.append(box(x, 100, 110, 60, [n], CARD, TEAL, TEAL))
    b.append(arrow(340, 190, 340, 230, TEAL))
    b.append(box(220, 230, 240, 60, ["重新使用", "不是「保护」"], CARD, GOLD, GOLD))
    b.append(T(56, 330, "希伯来语的复活，靠的不是「禁止别的语言」，是「重新用它」。", 11, INK2, "start"))
    out("f2829_revive", 680, 352, b)


@reg
def f2830_hebrew():
    b = [title(56, 46, "希伯来语：从宗教语言到日常母语", 17)]
    ax, step = axish(80, 130, 620, ["古代", "19 世纪", "20 世纪", "今天"], ["宗教", "复兴", "学校", "母语"])
    for i, (n, c) in enumerate([("口语断了", INK3), ("开始教", TEAL), ("一代人", GOLD), ("活过来", RED)]):
        x = 80 + i * step
        b.append(dot(x, 130, 5, PAPER, c, 1.6))
        b.append(T(x, 170, n, 10, c, "middle"))
    b.append(T(80, 214, "特殊条件：文字、社群、学校、决心——缺一样，故事就不成立。", 10.5, INK2, "start"))
    out("f2830_hebrew", 680, 236, b)


# ---------------- 第八章 ----------------
@reg
def f2831_reconstruct():
    b = [title(56, 46, "重构：从今天的语言，反推祖语", 17)]
    b.append(box(60, 90, 130, 60, ["pater"], CARD, RED, RED))
    b.append(box(60, 170, 130, 60, ["father"], CARD, TEAL, TEAL))
    b.append(box(60, 250, 130, 60, ["pitar"], CARD, GOLD, GOLD))
    b.append(box(300, 170, 190, 60, ["*pəter-", "推出来的祖语"], CARD, INK3, INK3))
    for y in (120, 200, 280):
        b.append(arrow(190, y, 300, 200, INK3, 1.4, "4 3"))
    b.append(T(56, 340, "星号是诚实的标记：这是推的，不是录的。", 11.5, INK, "start", "h"))
    out("f2831_reconstruct", 680, 362, b)


@reg
def f2832_cognate():
    b = [title(56, 46, "同源词：长得像，还得对应得上", 17)]
    b.append(tbl(60, 84, ["语言", "词", "对应"], [
        ("拉丁语", "pater", "p"),
        ("英语", "father", "f"),
        ("希腊语", "patēr", "p"),
        ("梵语", "pitṛ", "p"),
    ], [130, 160, 100], rh=28, hh=30, size=11))
    b.append(T(60, 252, "一两个像，可能是巧合；成批对上，才算同源。", 10.5, INK2, "start"))
    out("f2832_cognate", 680, 274, b)


@reg
def f2833_soundcorr():
    b = [title(56, 46, "音对应：不是「像」，是「对得上」", 17)]
    b.append(line(100, 110, 100, 250, INK3, 1.2))
    b.append(line(100, 110, 560, 110, INK3, 1.2))
    pairs = [("p", "f"), ("t", "th"), ("k", "h")]
    for i, (a, c) in enumerate(pairs):
        y = 140 + i * 40
        b.append(T(130, y, a, 12, RED, "middle", "h"))
        b.append(arrow(180, y - 5, 430, y - 5, INK3, 1.2))
        b.append(T(480, y, c, 12, TEAL, "middle", "h"))
    b.append(T(100, 286, "同一个格子、同一批词、同一条规则——这才叫对应。", 10.5, INK2, "start"))
    out("f2833_soundcorr", 680, 308, b)


@reg
def f2834_familytree():
    b = [title(56, 46, "一棵印欧语树，几种画法", 17)]
    b.append(dot(340, 84, 7, CARD, INK2, 1.6))
    b.append(T(340, 66, "印欧祖语", 10, INK3))
    branches = [("印度—伊朗", 90, RED), ("希腊", 200, TEAL), ("拉丁", 310, GOLD), ("日耳曼", 420, RED), ("斯拉夫", 530, TEAL)]
    for n, x, c in branches:
        b.append(line(340, 88, x, 130, INK3, 1.3))
        b.append(T(x, 150, n, 9.5, c, "middle", "h"))
    b.append(T(56, 208, "树是工具，不是真相；不同画法，强调不同的关系。", 10.5, INK2, "start"))
    out("f2834_familytree", 680, 230, b)


# ---------------- 尾 ----------------
@reg
def f2835_give():
    b = [title(56, 46, "语言上能给你的：三个动作、两条边界", 17)]
    b.append(rect(60, 84, 270, 160, CARD, TEAL, 3, 1.4))
    b.append(T(195, 110, "可以带走", 12, TEAL, "middle", "h"))
    for i, s in enumerate(["听声音：物理 vs 音位", "找规律：借词 vs 同源", "看变化：谁定的规矩"]):
        b.append(T(80, 142 + i * 30, "· " + s, 10.5, INK2, "start"))
    b.append(rect(350, 84, 270, 160, CARD, RED, 3, 1.4))
    b.append(T(485, 110, "别向它要", 12, RED, "middle", "h"))
    for i, s in enumerate(["标准答案", "「哪种话更高级」", "「这个词对不对」"]):
        b.append(T(370, 142 + i * 30, "· " + s, 10.5, INK2, "start"))
    b.append(T(60, 276, "能懂，不等于正确；规范，不等于永恒。", 11.5, INK, "start", "h"))
    out("f2835_give", 680, 298, b)


# ---------------- 附 ----------------
@reg
def f2836_chrono():
    b = [title(56, 46, "两百年，十二个坐标", 17),
         sub(56, 66, "红＝思想，蓝＝方法，金＝社会。轴上间隔不等比。")]
    ax, step = axish(70, 140, 620, ["1786", "1816", "1822", "1861", "1916", "1939", "1957", "1959", "1975", "1990", "2010", "今天"])
    ups = [("琼斯", RED, True), ("博普", TEAL, False), ("格林", RED, True), ("谱系树", GOLD, False),
           ("索绪尔", RED, True), ("音位学", TEAL, False), ("句法结构", TEAL, True), ("翻译三型", RED, False),
           ("会话原则", RED, True), ("濒危议题", GOLD, False), ("数字语言", GOLD, True), ("时点", INK3, False)]
    for i, (s, c, up) in enumerate(ups):
        x = 70 + i * step
        b.append(dot(x, 140, 4, PAPER, c, 1.5))
        b.append(T(x, 116 if up else 168, s, 8.8, c, "middle", "h"))
    b.append(T(70, 210, "思想与方法在前，社会议题在后——语言学的每一次转向，都跟着问题走。", 10, INK2, "start"))
    out("f2836_chrono", 680, 232, b)


if __name__ == "__main__":
    for f in FNS:
        f()
    print("共 %d 张" % len(FNS))