# -*- coding: utf-8 -*-
"""figs_lang2.py — 语言下卷《一个字是怎么定下来的？》全部插图（f2901—f2936）"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import svgkit as _sk
from svgkit import (svg, T, line, arrow, curve, box, chip, dot, title, sub, wrap,
                    axis, axisv, grid, bracket, badge)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "lang2-kids", "assets")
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
def f2901_map():
    b = [title(56, 46, "一条线：写下来 → 定标准 → 词典 → 印刷 → 争对错 → 改革 → 失传/破译 → 屏幕", 15)]
    names = ["写字", "正字", "词典", "印刷", "标准", "改革", "破译", "屏幕"]
    for i, n in enumerate(names):
        x = 34 + i * 79
        c = RED if i in (0, 3) else (TEAL if i in (1, 2, 4) else GOLD)
        b.append(box(x, 84, 66, 50, [n], CARD, c, c))
        if i < 7:
            b.append(arrow(x + 66, 109, x + 79, 109, INK3))
    b.append(T(34, 172, "八章追八个变化；红＝材料，蓝＝标准，金＝变革。", 10.5, INK2, "start"))
    out("f2901_map", 680, 194, b)


@reg
def f2902_oral():
    b = [title(56, 46, "口语是流水，文字是石头", 17)]
    b.append(box(70, 92, 220, 80, ["口语", "说的人会死 / 听的人会忘"], CARD, TEAL, TEAL))
    b.append(box(390, 92, 220, 80, ["文字", "埋着也能留"], CARD, RED, RED))
    b.append(arrow(290, 132, 390, 132, INK3))
    b.append(T(70, 214, "文字绕开了「人会死」「人会忘」，绕不开「字也会变」——只是变得慢。", 11, INK2, "start"))
    out("f2902_oral", 680, 236, b)


# ---------------- 第一章 ----------------
@reg
def f2903_scripts():
    b = [title(56, 46, "三种早期文字：压、画、刻", 17)]
    b.append(box(60, 92, 170, 90, ["楔形", "泥板 + 芦苇杆"], CARD, RED, RED))
    b.append(box(255, 92, 170, 90, ["圣书体", "石头 + 颜料"], CARD, TEAL, TEAL))
    b.append(box(450, 92, 170, 90, ["甲骨文", "龟甲 + 刀"], CARD, GOLD, GOLD))
    b.append(T(60, 222, "材料不同，笔画就不同；笔画不是「风格」，是「工具的形状」。", 11, INK2, "start"))
    out("f2903_scripts", 680, 244, b)


@reg
def f2904_alphabets():
    b = [title(56, 46, "三种切法：词 / 音节 / 音", 17)]
    b.append(box(60, 92, 170, 80, ["表意", "一个符号 = 一个词"], CARD, RED, RED))
    b.append(box(255, 92, 170, 80, ["音节", "一个符号 = 一个音节"], CARD, TEAL, TEAL))
    b.append(box(450, 92, 170, 80, ["音素", "一个符号 = 一个音"], CARD, GOLD, GOLD))
    b.append(T(60, 214, "切得越细，符号越少，拼写越长；没有「最先进」，只有「最适合」。", 11, INK2, "start"))
    out("f2904_alphabets", 680, 236, b)


@reg
def f2905_chinese():
    b = [title(56, 46, "汉字：一个字，挂住形、音、义", 17)]
    b.append(dot(340, 160, 70, "none", TEAL, 2))
    b.append(T(340, 165, "字", 26, INK, "middle", "h"))
    for n, x, y, c in (("形", 220, 100, RED), ("音", 460, 100, TEAL), ("义", 340, 250, GOLD)):
        b.append(box(x - 50, y - 24, 100, 48, [n], CARD, c, c))
        b.append(line(x, y, 340, 160, LINE, 1.2, "4 4"))
    b.append(T(56, 300, "拼音只挂「音」；汉字三样一起挂，所以跨方言、跨时代都能读。", 10.5, INK2, "start"))
    out("f2905_chinese", 680, 322, b)


@reg
def f2906_material():
    b = [title(56, 46, "材料决定笔画", 17)]
    b.append(box(60, 92, 180, 80, ["软泥", "压 → 三角"], CARD, RED, RED))
    b.append(box(270, 92, 180, 80, ["硬骨", "刻 → 细线"], CARD, TEAL, TEAL))
    b.append(box(480, 92, 140, 80, ["纸", "写 → 放开"], CARD, GOLD, GOLD))
    b.append(T(60, 214, "不是「文字选择材料」，是「材料选择文字」。", 11, INK2, "start"))
    out("f2906_material", 680, 236, b)


# ---------------- 第二章 ----------------
@reg
def f2907_orthography():
    b = [title(56, 46, "正字法：几个写法 → 选一个", 17)]
    b.append(box(60, 92, 150, 60, ["回"], CARD, INK3, INK3))
    b.append(box(60, 166, 150, 60, ["囘"], CARD, INK3, INK3))
    b.append(box(60, 240, 150, 60, ["囬"], CARD, INK3, INK3))
    b.append(arrow(210, 196, 320, 196, INK3))
    b.append(box(320, 166, 160, 60, ["选一个", "定成标准"], CARD, TEAL, TEAL))
    b.append(arrow(480, 196, 540, 196, INK3))
    b.append(box(540, 166, 100, 60, ["正字"], CARD, RED, RED))
    b.append(T(60, 340, "其余不是「错了」，是「不用了」。", 11, INK2, "start"))
    out("f2907_orthography", 680, 362, b)


@reg
def f2908_variant():
    b = [title(56, 46, "异体字：它们曾经都是「回」", 17)]
    chars = ["回", "囘", "囬", "廻"]
    for i, c in enumerate(chars):
        x = 80 + i * 130
        b.append(rect(x, 100, 100, 100, CARD, LINE, 3, 1.2))
        b.append(T(x + 50, 170, c, 40, INK2, "middle", "f"))
    b.append(T(70, 244, "写法不同，字是同一个；标准一立，只剩一个「正」。", 11, INK2, "start"))
    out("f2908_variant", 680, 266, b)


@reg
def f2909_standard():
    b = [title(56, 46, "标准的三个支点", 17)]
    b.append(dot(340, 150, 70, "none", TEAL, 1.8))
    b.append(T(340, 156, "标准", 13, TEAL, "middle", "h"))
    for n, x, y, c in (("官方强制", 230, 92, RED), ("专家论证", 450, 92, TEAL), ("出版教育", 340, 244, GOLD)):
        b.append(box(x - 70, y - 24, 140, 48, [n], CARD, c, c))
        b.append(line(x, y, 340, 150, LINE, 1.2, "4 4"))
    b.append(T(56, 300, "缺一个支点，标准就悬空。", 11, INK2, "start"))
    out("f2909_standard", 680, 322, b)


@reg
def f2910_cost():
    b = [title(56, 46, "标准化的账：一边得到，一边失去", 17)]
    b.append(rect(60, 90, 270, 170, CARD, TEAL, 3, 1.4))
    b.append(T(195, 116, "得到", 12, TEAL, "middle", "h"))
    for i, s in enumerate(["好教", "好查", "好印", "好交流"]):
        b.append(T(80, 148 + i * 30, "· " + s, 10.5, INK2, "start"))
    b.append(rect(350, 90, 270, 170, CARD, RED, 3, 1.4))
    b.append(T(485, 116, "失去", 12, RED, "middle", "h"))
    for i, s in enumerate(["异体字", "方言写法", "古籍原貌", "手写自由"]):
        b.append(T(370, 148 + i * 30, "· " + s, 10.5, INK2, "start"))
    b.append(T(56, 292, "标准不是「消灭多样性」，是「把多样性赶到边缘」。", 11, INK2, "start"))
    out("f2910_cost", 680, 314, b)


# ---------------- 第三章 ----------------
@reg
def f2911_shuowen():
    b = [title(56, 46, "《说文解字》：按部首排字", 17)]
    b.append(box(60, 92, 250, 150, [], CARD, RED, RED))
    b.append(T(185, 118, "540 部", 12, RED, "middle", "h"))
    for i, s in enumerate(["一 丨 丶 丿 乙", "人 大 女 子 宀", "水 火 木 金 土"]):
        b.append(T(185, 150 + i * 26, s, 11, INK2, "middle"))
    b.append(arrow(310, 166, 390, 166, INK3))
    b.append(box(390, 132, 220, 70, ["9,353 字", "一字一条小传"], CARD, TEAL, TEAL))
    b.append(T(60, 280, "「看到字能查」——部首是汉字的「目录」。", 11, INK2, "start"))
    out("f2911_shuowen", 680, 302, b)


@reg
def f2912_dictionary():
    b = [title(56, 46, "词典的三种入口", 17)]
    b.append(box(70, 92, 160, 70, ["部首", "看字形查"], CARD, RED, RED))
    b.append(box(260, 92, 160, 70, ["读音", "会读就能查"], CARD, TEAL, TEAL))
    b.append(box(450, 92, 160, 70, ["字母", "按拼写查"], CARD, GOLD, GOLD))
    b.append(T(70, 208, "三种入口，对应「你手上有什么」：字形、读音、拼写。", 11, INK2, "start"))
    out("f2912_dictionary", 680, 230, b)


@reg
def f2913_corpus():
    b = [title(56, 46, "语料库：词典的证据库", 17)]
    for i in range(4):
        for j in range(3):
            b.append(rect(90 + i * 120, 100 + j * 42, 100, 30, CARD, LINE, 2, 1))
            b.append(T(140 + i * 120, 120 + j * 42, "用例", 9, INK3, "middle"))
    b.append(arrow(340, 232, 340, 268, INK3))
    b.append(box(250, 268, 180, 44, ["一条释义"], CARD, TEAL, TEAL))
    b.append(T(56, 340, "一句句真实用例，撑起一条条释义。", 10.5, INK2, "start"))
    out("f2913_corpus", 680, 362, b)


@reg
def f2914_definition():
    b = [title(56, 46, "一条释义的组成", 17)]
    parts = [("词头", 70), ("读音", 190), ("义项", 310), ("例句", 430), ("出处", 550)]
    for n, x in parts:
        b.append(box(x, 100, 100, 56, [n], CARD, TEAL, TEAL))
    b.append(T(56, 200, "缺一样，可信度就少一分；例句不是装饰，是证据。", 11, INK2, "start"))
    out("f2914_definition", 680, 222, b)


# ---------------- 第四章 ----------------
@reg
def f2915_print():
    b = [title(56, 46, "印刷的三件套", 17)]
    b.append(box(60, 92, 170, 80, ["字模", "可重复用"], CARD, RED, RED))
    b.append(box(255, 92, 170, 80, ["油墨", "均匀附着"], CARD, TEAL, TEAL))
    b.append(box(450, 92, 170, 80, ["压印", "一次成型"], CARD, GOLD, GOLD))
    b.append(T(60, 214, "三样凑齐，复制才成为产业；缺一样，还是手抄。", 11, INK2, "start"))
    out("f2915_print", 680, 236, b)


@reg
def f2916_type():
    b = [title(56, 46, "活字：一枚字，一个模", 17)]
    for i in range(6):
        x = 70 + i * 90
        b.append(rect(x, 100, 70, 70, CARD, TEAL, 2, 1.2))
        b.append(T(x + 35, 145, "字", 22, INK2, "middle", "serif"))
    b.append(arrow(340, 184, 340, 224, INK3))
    b.append(box(220, 224, 240, 56, ["排成一页 → 印一千份"], CARD, RED, RED))
    b.append(T(56, 316, "字模一致，印出来才一致；标准化，是印刷的硬要求。", 11, INK2, "start"))
    out("f2916_type", 680, 338, b)


@reg
def f2917_standardize():
    b = [title(56, 46, "印刷怎么「定标准」", 17)]
    steps = [("字模", 70), ("字形", 200), ("拼写", 330), ("版式", 460)]
    for i, (n, x) in enumerate(steps):
        b.append(box(x, 110, 110, 56, [n], CARD, TEAL if i < 2 else GOLD, TEAL if i < 2 else GOLD))
        if i < 3:
            b.append(arrow(x + 110, 138, x + 130, 138, INK3))
    b.append(T(70, 210, "统一不是「一次决定」，是「一层层传下去」。", 11, INK2, "start"))
    out("f2917_standardize", 680, 232, b)


@reg
def f2918_literacy():
    b = [title(56, 46, "印刷的正反馈", 17)]
    b.append(box(70, 92, 170, 60, ["书变便宜"], CARD, RED, RED))
    b.append(arrow(240, 122, 300, 122, INK3))
    b.append(box(300, 92, 170, 60, ["识字的人多"], CARD, TEAL, TEAL))
    b.append(arrow(470, 122, 530, 122, INK3))
    b.append(box(530, 92, 100, 60, ["需求大"], CARD, GOLD, GOLD))
    b.append(curve(580, 152, 480, 210, 340, 210, GOLD))
    b.append(curve(300, 210, 180, 210, 155, 152, GOLD))
    b.append(T(56, 244, "一个正反馈：越多越便宜，越便宜越多。", 11, INK2, "start"))
    out("f2918_literacy", 680, 266, b)


# ---------------- 第五章 ----------------
@reg
def f2919_correct():
    b = [title(56, 46, "「对」的三层", 17)]
    layers = [("约定俗成", "大家都这么说", RED, 88), ("权威规定", "字典、标准说", TEAL, 146), ("考试评分", "分数说了算", GOLD, 204)]
    for n, d, c, y in layers:
        b.append(rect(70, y, 540, 46, CARD, c, 2, 1.2))
        b.append(T(100, y + 29, n, 12, c, "start", "h"))
        b.append(T(300, y + 29, d, 10.5, INK2, "start"))
    b.append(T(56, 286, "三层不总是一致：口语活的，考试可能算错。", 11, INK2, "start"))
    out("f2919_correct", 680, 308, b)


@reg
def f2920_dialect_written():
    b = [title(56, 46, "方言写作：口语 → 找字 → 造字", 17)]
    b.append(box(70, 100, 140, 60, ["口语"], CARD, RED, RED))
    b.append(arrow(210, 130, 270, 130, INK3))
    b.append(box(270, 100, 140, 60, ["找字"], CARD, TEAL, TEAL))
    b.append(arrow(410, 130, 470, 130, INK3))
    b.append(box(470, 100, 140, 60, ["造字"], CARD, GOLD, GOLD))
    b.append(T(56, 210, "没有对应字，就借音、造字、约定；每套方言，都在自己造字。", 11, INK2, "start"))
    out("f2920_dialect_written", 680, 232, b)


@reg
def f2921_exam():
    b = [title(56, 46, "考试：把标准变成分数", 17)]
    b.append(box(80, 100, 180, 80, ["标准"], CARD, TEAL, TEAL))
    b.append(arrow(260, 140, 340, 140, INK3))
    b.append(box(340, 100, 120, 80, ["分数"], CARD, GOLD, GOLD))
    b.append(arrow(460, 140, 520, 140, INK3))
    b.append(box(520, 110, 100, 60, ["压力"], CARD, RED, RED))
    b.append(T(56, 226, "分数越重要，标准越硬；标准之外的东西，越难进考场。", 11, INK2, "start"))
    out("f2921_exam", 680, 248, b)


@reg
def f2922_power():
    b = [title(56, 46, "标准扩散的四条管道", 17)]
    pipes = [("学校", 80, RED), ("媒体", 220, TEAL), ("考试", 360, GOLD), ("公文", 500, RED)]
    for n, x, c in pipes:
        b.append(box(x, 100, 100, 56, [n], CARD, c, c))
        b.append(arrow(x + 50, 156, 340, 210, INK3, 1.1))
    b.append(box(250, 210, 180, 50, ["一种变体 → 通用"], CARD, INK3, INK3))
    b.append(T(56, 300, "谁掌握教育和媒体，谁就更有机会定义标准。", 11, INK2, "start"))
    out("f2922_power", 680, 322, b)


# ---------------- 第六章 ----------------
@reg
def f2923_simplify():
    b = [title(56, 46, "简化：笔画少了，门槛低了", 17)]
    pairs = [("體", "体"), ("為", "为"), ("鬱", "郁")]
    for i, (a, c) in enumerate(pairs):
        y = 96 + i * 62
        b.append(T(120, y + 36, a, 30, INK3, "middle", "serif"))
        b.append(arrow(180, y + 26, 260, y + 26, INK3))
        b.append(T(320, y + 36, c, 30, RED, "middle", "serif"))
        b.append(T(420, y + 32, "笔画减少", 10, INK3, "start"))
    b.append(T(56, 300, "学起来快；可字里的「历史」，也少了一截。", 11, INK2, "start"))
    out("f2923_simplify", 680, 322, b)


@reg
def f2924_pinyin():
    b = [title(56, 46, "拼音的三种用途，三种地位", 17)]
    b.append(box(60, 92, 180, 70, ["注音工具"], CARD, TEAL, TEAL))
    b.append(box(260, 92, 180, 70, ["检索工具"], CARD, GOLD, GOLD))
    b.append(box(460, 92, 160, 70, ["输入工具"], CARD, RED, RED))
    b.append(T(60, 208, "官方定位是「注音」，实际用途早就超出了注音。", 11, INK2, "start"))
    out("f2924_pinyin", 680, 230, b)


@reg
def f2925_spelling():
    b = [title(56, 46, "拼写改革：想改的人多，愿改的人少", 17)]
    b.append(box(70, 100, 200, 80, ["through / though", "tough / bough"], CARD, RED, RED))
    b.append(arrow(270, 140, 360, 140, INK3))
    b.append(box(360, 100, 250, 80, ["按读音改拼写"], CARD, TEAL, TEAL))
    b.append(T(70, 230, "已识字的人不想重学、出版商不想重排、法律不想重写。", 10.5, INK2, "start"))
    out("f2925_spelling", 680, 252, b)


@reg
def f2926_debate():
    b = [title(56, 46, "改革的两栏", 17)]
    b.append(rect(60, 90, 270, 180, CARD, TEAL, 3, 1.4))
    b.append(T(195, 116, "效率", 12, TEAL, "middle", "h"))
    for i, s in enumerate(["好学", "好印", "好用", "多数人先受益"]):
        b.append(T(78, 148 + i * 28, "· " + s, 10.5, INK2, "start"))
    b.append(rect(350, 90, 270, 180, CARD, RED, 3, 1.4))
    b.append(T(485, 116, "记忆", 12, RED, "middle", "h"))
    for i, s in enumerate(["字形有历史", "古籍可读", "认同有载体", "改字伤连续"]):
        b.append(T(368, 148 + i * 28, "· " + s, 10.5, INK2, "start"))
    b.append(T(340, 300, "不是对错之争，是取舍之争。", 11, INK, "middle", "h"))
    out("f2926_debate", 680, 322, b)


# ---------------- 第七章 ----------------
@reg
def f2927_cuneiform():
    b = [title(56, 46, "楔形文字：曾经是西亚的「通用文字」", 17)]
    b.append(rect(90, 100, 500, 110, CARD, INK3, 2, 1.2))
    for i in range(9):
        x = 120 + i * 50
        b.append(T(x, 160, "𒀭", 24, INK2, "middle", "serif"))
    b.append(T(56, 250, "钉头、三角、压痕——它记过账、记过法、记过史诗。", 11, INK2, "start"))
    out("f2927_cuneiform", 680, 272, b)


@reg
def f2928_rosetta():
    b = [title(56, 46, "罗塞塔石碑：三种文字并列", 17)]
    b.append(rect(180, 90, 320, 160, CARD, RED, 2, 1.4))
    for i, s in enumerate(["圣书体", "世俗体", "希腊文"]):
        b.append(T(340, 130 + i * 40, s, 12, INK2, "middle", "h"))
    b.append(T(56, 290, "同一段话，三种写法——双语材料，是破译的钥匙。", 11, INK2, "start"))
    out("f2928_rosetta", 680, 312, b)


@reg
def f2929_decipher():
    b = [title(56, 46, "破译三步", 17)]
    steps = [("双语材料", 60, RED), ("专名", 260, TEAL), ("结构", 460, GOLD)]
    for i, (n, x, c) in enumerate(steps):
        b.append(box(x, 100, 160, 66, [n], CARD, c, c))
        if i < 2:
            b.append(arrow(x + 160, 133, x + 200, 133, INK3))
    b.append(T(56, 214, "每一步，都在缩小「可能」的范围。", 11, INK2, "start"))
    out("f2929_decipher", 680, 236, b)


@reg
def f2930_lost():
    b = [title(56, 46, "文字死亡的路径", 17)]
    steps = [("语言转用", 70), ("新文本少", 210), ("学校不教", 350), ("没人能读", 490)]
    for i, (n, x) in enumerate(steps):
        b.append(box(x, 100, 120, 56, [n], CARD, INK3, INK3))
        if i < 3:
            b.append(arrow(x + 120, 128, x + 140, 128, INK3))
    b.append(T(70, 208, "不是「被禁止」，是「没有新读者」。", 11, INK2, "start"))
    out("f2930_lost", 680, 230, b)


# ---------------- 第八章 ----------------
@reg
def f2931_telegraph():
    b = [title(56, 46, "电报：把字变成码", 17)]
    b.append(box(70, 100, 170, 70, ["文字"], CARD, RED, RED))
    b.append(arrow(240, 135, 300, 135, INK3))
    b.append(box(300, 100, 170, 70, ["电码"], CARD, TEAL, TEAL))
    b.append(arrow(470, 135, 530, 135, INK3))
    b.append(box(530, 100, 100, 70, ["收费"], CARD, GOLD, GOLD))
    b.append(T(56, 214, "传的是码，不是字形；长度变成成本，越短越省。", 11, INK2, "start"))
    out("f2931_telegraph", 680, 236, b)


@reg
def f2932_sms():
    b = [title(56, 46, "短信与网络：字变短、变活", 17)]
    b.append(box(60, 92, 170, 70, ["字数限制"], CARD, RED, RED))
    b.append(arrow(230, 127, 290, 127, INK3))
    b.append(box(290, 92, 170, 70, ["缩写、谐音"], CARD, TEAL, TEAL))
    b.append(arrow(460, 127, 520, 127, INK3))
    b.append(box(520, 92, 110, 70, ["更快"], CARD, GOLD, GOLD))
    b.append(T(60, 206, "屏幕不传语调，文字就自己长语调：表情、重复、语气词。", 11, INK2, "start"))
    out("f2932_sms", 680, 228, b)


@reg
def f2933_emoji():
    b = [title(56, 46, "表情符号：另一种标点", 17)]
    for i, s in enumerate(["🙂", "😅", "😭", "👍", "？", "！"]):
        x = 90 + i * 85
        b.append(rect(x, 110, 64, 64, CARD, LINE, 3, 1.2))
        b.append(T(x + 32, 156, s, 24, INK2, "middle"))
    b.append(T(56, 218, "它不表音，但表语气、表情、场合。", 11, INK2, "start"))
    out("f2933_emoji", 680, 240, b)


@reg
def f2934_input():
    b = [title(56, 46, "输入法：你在「选字」，不是「写字」", 17)]
    b.append(box(70, 100, 160, 70, ["拼音"], CARD, RED, RED))
    b.append(arrow(230, 135, 290, 135, INK3))
    b.append(box(290, 100, 160, 70, ["候选"], CARD, TEAL, TEAL))
    b.append(arrow(450, 135, 510, 135, INK3))
    b.append(box(510, 100, 110, 70, ["选字"], CARD, GOLD, GOLD))
    b.append(T(56, 214, "输入法会「猜」你，也会「带」你；工具在塑造用词。", 11, INK2, "start"))
    out("f2934_input", 680, 236, b)


# ---------------- 尾 ----------------
@reg
def f2935_read():
    b = [title(56, 46, "语言下能给你的：三个判断、两条边界", 17)]
    b.append(rect(60, 84, 270, 150, CARD, TEAL, 3, 1.4))
    b.append(T(195, 110, "可以带走", 12, TEAL, "middle", "h"))
    for i, s in enumerate(["约定，还是规律", "谁定的、为谁定", "字形为什么这样"]):
        b.append(T(80, 142 + i * 30, "· " + s, 10.5, INK2, "start"))
    b.append(rect(350, 84, 270, 150, CARD, RED, 3, 1.4))
    b.append(T(485, 110, "别向它要", 12, RED, "middle", "h"))
    for i, s in enumerate(["唯一正确", "永恒标准", "一纸改一切"]):
        b.append(T(370, 142 + i * 30, "· " + s, 10.5, INK2, "start"))
    b.append(T(60, 266, "可读，不等于唯一；标准会变，但不会随意变。", 11, INK, "start", "h"))
    out("f2935_read", 680, 288, b)


# ---------------- 附 ----------------
@reg
def f2936_chrono():
    b = [title(56, 46, "三千年，十二个坐标", 17),
         sub(56, 66, "红＝材料，蓝＝标准，金＝变革。轴上间隔不等比。")]
    ax, step = axish(70, 140, 620, ["前3200", "前1200", "100", "601", "1040s", "1450s", "1822", "1873", "1956", "1958", "1990s", "今天"])
    ups = [("楔形", RED, True), ("甲骨", RED, False), ("说文", TEAL, True), ("切韵", TEAL, False),
           ("活字", RED, True), ("印刷", RED, False), ("破译", GOLD, True), ("打字机", GOLD, False),
           ("简化", TEAL, True), ("拼音", TEAL, False), ("网络", GOLD, True), ("时点", INK3, False)]
    for i, (s, c, up) in enumerate(ups):
        x = 70 + i * step
        b.append(dot(x, 140, 4, PAPER, c, 1.5))
        b.append(T(x, 116 if up else 168, s, 8.8, c, "middle", "h"))
    b.append(T(70, 210, "材料在前，标准跟上，变革最后到——每一次，都跟着使用场景走。", 10, INK2, "start"))
    out("f2936_chrono", 680, 232, b)


if __name__ == "__main__":
    for f in FNS:
        f()
    print("共 %d 张" % len(FNS))