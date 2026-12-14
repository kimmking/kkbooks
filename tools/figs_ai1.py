# -*- coding: utf-8 -*-
"""figs_ai1.py — 人工智能上卷《它是在学，还是在背？》全部插图（f2601—f2636）"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import svgkit as _sk
from svgkit import (svg, T, line, arrow, curve, box, chip, dot, title, sub, wrap,
                    axis, axisv, grid, bracket, badge)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "ai1-kids", "assets")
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
    return ('<polyline points="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round"%s/>'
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


def reg(f):
    FNS.append(f)
    return f


# ---------------- 序 ----------------
@reg
def f2601_map():
    b = [title(56, 46, "全书一张图：两条路，一座桥", 18),
         sub(56, 66, "把聪明写成规则（红），从例子里找规律（蓝）——七十年的双线。")]
    b.append(rect(60, 92, 270, 130, CARD, RED, 3, 1.5))
    b.append(T(195, 118, "规则之路（1956—）", 13.5, RED, "middle", "h"))
    for i, s in enumerate(["人写规则，机器执行", "推理、证明、专家系统", "清晰，但例子装不下"]):
        b.append(T(74, 150 + i * 24, "· " + s, 10.5, INK2, "start"))
    b.append(rect(370, 92, 250, 130, CARD, TEAL, 3, 1.5))
    b.append(T(495, 118, "例子之路（1943—）", 13.5, TEAL, "middle", "h"))
    for i, s in enumerate(["机器从数据里找规律", "感知机、神经网络", "能干，但解释难"]):
        b.append(T(384, 150 + i * 24, "· " + s, 10.5, INK2, "start"))
    b.append(curve(330, 157, 360, 157, 370, 157, GOLD, 2))
    b.append(T(60, 248, "第一章到第三章：两条路各自的故事与两次寒冬。", 12, INK, "start"))
    b.append(T(60, 272, "第四至七章：例子之路的胜利（数据、算力、表示、语言）。", 12, INK, "start"))
    b.append(T(60, 298, "第八章：能力边界清单——它凭什么在这次做对了？", 12.5, GOLD, "start", "h"))
    out("f2601_map", 680, 322, b)


@reg
def f2602_twoways():
    b = [title(56, 46, "两种办法：告诉它怎么做 vs 给它看例子", 18),
         sub(56, 66, "教一个孩子认猫的两种方式——机器的两种学法。")]
    b.append(rect(60, 92, 280, 140, CARD, RED, 3, 1.4))
    b.append(T(200, 118, "办法一：写规则", 13, RED, "middle", "h"))
    for i, s in enumerate(["「有胡须、有尾巴、会叫」", "人想清楚，机器照办", "清晰、可检查", "例外的海洋会淹死它"]):
        b.append(T(74, 148 + i * 24, "· " + s, 10.5, INK2, "start"))
    b.append(rect(370, 92, 250, 140, CARD, TEAL, 3, 1.4))
    b.append(T(495, 118, "办法二：看例子", 13, TEAL, "middle", "h"))
    for i, s in enumerate(["给它一万张猫的照片", "机器自己找规律", "能干、能泛化", "怎么找到的，人说不清"]):
        b.append(T(384, 148 + i * 24, "· " + s, 10.5, INK2, "start"))
    b.append(T(60, 258, "这本册子的问题只有一个：它凭什么在这次做对了？", 12.5, INK, "start"))
    b.append(T(60, 284, "答案永远三选一：人写的规则 / 从例子里估的规律 / 统计上的可能。", 12.5, RED, "start", "h"))
    out("f2602_twoways", 680, 308, b)


# ---------------- 一 规则 ----------------
@reg
def f2603_expert():
    b = [title(56, 46, "专家系统的骨架：规则库+推理机", 18),
         sub(56, 66, "把老专家的「如果……就……」一条条写下来。")]
    b.append(rect(70, 96, 250, 110, CARD, RED, 3, 1.4))
    b.append(T(195, 122, "规则库", 13, RED, "middle", "h"))
    for i, s in enumerate(["如果 叶子发黄", "且 叶背有黑点", "则 可能是某病"]):
        b.append(T(84, 150 + i * 20, s, 10.5, INK2, "start"))
    b.append(rect(360, 96, 250, 110, CARD, TEAL, 3, 1.4))
    b.append(T(485, 122, "推理机", 13, TEAL, "middle", "h"))
    for i, s in enumerate(["拿新病例对照规则", "一条条试，推出结论", "还能说明用了哪条"]):
        b.append(T(374, 150 + i * 20, "· " + s, 10.5, INK2, "start"))
    b.append(arrow(320, 151, 360, 151, INK2, 1.7))
    b.append(T(60, 232, "优点：每一步都可解释——「我按第三条规则判断的」。", 12, INK2, "start"))
    b.append(T(60, 258, "一九八〇年代医疗、化学、金融各领域都养过一套。", 12, INK2, "start"))
    b.append(T(60, 284, "弱点在「知识从哪来」——下一节的瓶颈。", 12, GOLD, "start", "h"))
    out("f2603_expert", 680, 308, b)


@reg
def f2604_brittle():
    b = [title(56, 46, "例外爆炸：规则系统的天敌", 18),
         sub(56, 66, "每条规则都有例外，每个例外又有例外。")]
    b.append(T(60, 100, "规则：「鸟会飞」", 12.5, INK2, "start"))
    for i, s in enumerate(["例外：企鹅、鸵鸟不会飞 → 加规则", "例外：玩具鸟、死的鸟 → 再加规则", "例外：被剪了羽毛的鹰 → 继续加……"]):
        b.append(T(80, 126 + i * 26, "· " + s, 11, RED, "start"))
    b.append(T(60, 214, "规则的数目指数式增长，冲突开始出现：", 12, INK2, "start"))
    for i, s in enumerate(["「会飞」与「不会飞」同时命中，听谁的？", "优先级怎么定？例外谁管例外？"]):
        b.append(T(80, 240 + i * 26, "· " + s, 11, GOLD, "start"))
    b.append(T(60, 296, "这就是「知识工程瓶颈」：世界装不进规则表——", 12.5, RED, "start", "h"))
    b.append(T(60, 322, "不是规则不聪明，是例外的海洋没有边。", 12, INK2, "start"))
    out("f2604_brittle", 680, 346, b)


@reg
def f2605_winter1():
    b = [title(56, 46, "第一次寒冬（1974—1980）", 18),
         sub(56, 66, "承诺与兑现的落差——经费的冬天。")]
    ax, step = axish(80, 140, 620, ["1956", "1960s", "1973", "1974—", "1980"])
    ups = [("达特茅斯", True), ("热潮", False), ("报告泼冷水", True), ("经费冻结", False), ("缓慢回温", True)]
    for i, (s, up) in enumerate(ups):
        x = 80 + i * step
        b.append(dot(x, 140, 4, PAPER, RED if up else TEAL, 1.6))
        b.append(T(x, 118 if up else 166, s, 9.5, RED if up else TEAL, "middle", "h"))
    b.append(T(60, 200, "当时做过的事：定理证明、通用解题、机器翻译初试——", 12, INK2, "start"))
    b.append(T(76, 226, "真实但远不如承诺（「一代人的问题将解决」）。", 12, INK2, "start"))
    b.append(T(60, 254, "一份评估报告列出三大失望：机器翻译卡壳、组合爆炸、感知机局限——", 12, INK, "start"))
    b.append(T(60, 282, "寒冬不是失败，是承诺与兑现的对账。", 12.5, GOLD, "start", "h"))
    out("f2605_winter1", 680, 306, b)


@reg
def f2606_knowledge():
    b = [title(56, 46, "知识工程：瓶颈的解剖", 18),
         sub(56, 66, "专家系统的成本，几乎全在「把知识挖出来」。")]
    b.append(tbl(60, 92, ["环节", "实际困难", "比例（示意）"], rows := [
        ["访谈专家", "专家说不清自己的直觉", "40%"],
        ["整理成规则", "例外与冲突的处理", "35%"],
        ["维护更新", "世界一变，规则重写", "25%"],
    ], [140, 260, 170]))
    b.append(T(60, 236, "结论写在账上：知识获取是整个系统的咽喉。", 12.5, INK, "start"))
    b.append(T(60, 222, "于是有人换思路：与其人挖知识，不如机器自己从例子里长知识——", 12.5, TEAL, "start"))
    b.append(T(60, 248, "这就是第二章的入口：联接主义的复兴，从这口瓶颈里钻出来。", 12.5, TEAL, "start", "h"))
    out("f2606_knowledge", 680, 300, b)


# ---------------- 二 例子 ----------------
@reg
def f2607_perceptron():
    b = [title(56, 46, "感知机：一台会自己画线的机器", 18),
         sub(56, 66, "输入乘上权重、加起来过阈值——线在自己调整。")]
    b.append(rect(70, 96, 170, 60, CARD, TEAL, 3, 1.4))
    b.append(T(155, 120, "输入特征", 12, TEAL, "middle", "h"))
    b.append(T(155, 142, "（有胡须？有尾巴？）", 9.5, INK3, "middle"))
    b.append(rect(300, 96, 160, 60, CARD, GOLD, 3, 1.4))
    b.append(T(380, 120, "加权求和", 12, GOLD, "middle", "h"))
    b.append(T(380, 142, "× 权重 再相加", 9.5, INK3, "middle"))
    b.append(rect(520, 96, 110, 60, CARD, RED, 3, 1.4))
    b.append(T(575, 120, "过阈值", 12, RED, "middle", "h"))
    b.append(T(575, 142, "是猫 / 不是", 9.5, INK3, "middle"))
    b.append(arrow(240, 126, 300, 126, INK2, 1.7)); b.append(arrow(460, 126, 520, 126, INK2, 1.7))
    b.append(T(60, 190, "学习=改权重：答错了，把每个权重往「对」的方向挪一点。", 12.5, INK, "start"))
    b.append(T(60, 216, "赫布法则的机器版：一起出现的输入，权重一起涨。", 12, TEAL, "start"))
    b.append(T(60, 244, "报纸曾预言它将走路说话——过誉的代价见本章末。", 11.5, INK3, "start"))
    out("f2607_perceptron", 680, 268, b)


@reg
def f2608_xor():
    b = [title(56, 46, "异或困境：一条线不够", 18),
         sub(56, 66, "四个点，红蓝交错——单层感知机画不出那条分界线。")]
    b.append(rect(70, 92, 260, 220, SOFT, LINE, 4))
    pts = [(130, 140, "A", RED), (270, 140, "B", TEAL), (130, 240, "B", TEAL), (270, 240, "A", RED)]
    for x, y, s, c in pts:
        dot(x, y, 9, CARD, c, 0)
        b.append(T(x + 16, y + 5, s, 11, c, "middle", "h"))
    b.append(T(200, 296, "对角同色：一条直线分不开", 11, RED, "middle"))
    b.append(rect(400, 92, 220, 220, CARD, GOLD, 3, 1.4))
    b.append(T(510, 122, "出路", 13, GOLD, "middle", "h"))
    for i, s in enumerate(["加一层（多层网络）", "先组合特征再分类", "1969 年指出了困境", "算力时代才解围"]):
        b.append(T(414, 152 + i * 26, "· " + s, 10.5, INK2, "start"))
    b.append(T(60, 340, "感知机的批判决不是死刑，是处方：加层。药三十年后才开得起。", 12.5, RED, "start", "h"))
    out("f2608_xor", 680, 364, b)


@reg
def f2609_backprop():
    b = [title(56, 46, "反向传播：误差往回传", 18),
         sub(56, 66, "答错了，从输出往回逐层算「谁的锅」，各改各的权重。")]
    nodes = [(100, 130, "输入"), (280, 130, "隐层"), (460, 130, "输出")]
    for x, y, s in nodes:
        b.append(rect(x - 55, y - 26, 110, 52, CARD, TEAL if s != "输出" else RED, 3, 1.4))
        b.append(T(x, y, s, 12.5, TEAL if s != "输出" else RED, "middle", "h"))
    b.append(arrow(155, 130, 225, 130, INK2, 1.7)); b.append(arrow(335, 130, 405, 130, INK2, 1.7))
    b.append(T(270, 92, "前向：算答案", 11, TEAL, "middle"))
    curve(460, 160, 370, 220, 280, 160, RED, 1.8, marker="ar")
    b.append(T(370, 238, "反向：算责任（误差怎么分摊）", 11, RED, "middle"))
    b.append(T(60, 268, "三层账：预测差多少 → 每层贡献了多少错 → 每个权重改多少。", 12, INK, "start"))
    b.append(T(60, 296, "1986 年的三人合著让它广为流传——联接主义复兴的发动机。", 12, TEAL, "start"))
    b.append(T(60, 324, "它的脾气：要大量数据、大量算力——两者直到几十年后才就位。", 12, GOLD, "start"))
    out("f2609_backprop", 680, 348, b)


@reg
def f2610_winter2():
    b = [title(56, 46, "第二次寒冬（1987—1993）", 18),
         sub(56, 66, "专家系统维护费烧钱，专用机滞销——又一轮对账。")]
    rows = [["专家系统", "维护费高、知识过时", "项目下马"],
            ["专用 AI 计算机", "通用 PC 性能追平", "市场消失"],
            ["联接主义", "算力不足、数据不够", "冷板凳待复兴"]]
    b.append(tbl(60, 92, ["方向", "困境", "结果"], rows, [170, 240, 170]))
    b.append(T(60, 236, "两次寒冬的共同语法：承诺跑在能力前面。", 12.5, INK, "start"))
    b.append(T(60, 222, "冬天的幸存者名单值得记：反向传播的论文（1986）、", 12, INK2, "start"))
    b.append(T(60, 248, "霍普菲尔德的物理视角（1982）、卷积网络的试验（1989）——", 12, INK2, "start"))
    b.append(T(60, 276, "春天需要的种子，都是冬天里埋下的。", 12.5, TEAL, "start", "h"))
    out("f2610_winter2", 680, 328, b)


# ---------------- 三 深度 ----------------
@reg
def f2611_layers():
    b = [title(56, 46, "层数多起来：特征自己长出来", 18),
         sub(56, 66, "第一层认边缘，第二层认纹理，第三层认形状。")]
    layers = [("第 1 层", "边缘与色块", RED), ("第 2 层", "纹理与角", TEAL),
              ("第 3 层", "局部形状", GOLD), ("输出层", "整物：猫", RED)]
    for i, (s1, s2, c) in enumerate(layers):
        y = 96 + i * 56
        b.append(rect(70, y, 300, 44, CARD, c, 3, 1.3))
        b.append(T(220, y + 27, s1 + " ｜ " + s2, 12, c, "middle", "h"))
    b.append(T(60, 340, "关键：这些特征没有人教——是误差反传自己长出来的。", 12.5, INK, "start"))
    b.append(T(60, 366, "「深度」的意思就是层数多：表示一层层抽象，越往高层越接近语义。", 12, TEAL, "start", "h"))
    out("f2611_layers", 680, 390, b)


@reg
def f2612_threegifts():
    b = [title(56, 46, "复兴的三件礼物", 18),
         sub(56, 66, "深度学习不是新发明，是三样老东西终于凑齐。")]
    gifts = [("算法", "反向传播（1986）", RED), ("数据", "互联网+标注集", TEAL), ("算力", "GPU 的并行", GOLD)]
    for i, (s1, s2, c) in enumerate(gifts):
        x = 60 + i * 195
        b.append(rect(x, 96, 175, 110, CARD, c, 3, 1.4))
        b.append(T(x + 87, 126, s1, 15, c, "middle", "h"))
        b.append(T(x + 87, 156, s2, 11, INK2, "middle"))
        b.append(T(x + 87, 184, "终于到位", 10, INK3, "middle"))
    b.append(T(60, 232, "辛顿们的三十年坚守是第四样：人还在。", 12.5, INK, "start"))
    b.append(T(60, 258, "数据从哪来？互联网的副本与一位标图三年的科学家（第四章）。", 12, INK2, "start"))
    b.append(T(60, 286, "算力从哪来？游戏显卡的并行架构，恰好适合神经网络的乘加。", 12, INK2, "start"))
    out("f2612_threegifts", 680, 310, b)


@reg
def f2613_imagenet():
    b = [title(56, 46, "2012 年的那一跳", 18),
         sub(56, 66, "识别错误率逐年缓降，深度网络入场后一跳到底（示意）。")]
    pts = [(90, 230), (170, 224), (250, 218), (330, 212), (410, 120), (490, 90), (570, 82)]
    b.append(polyline(pts, RED, 2.4))
    axish(80, 250, 620, ["2010", "2011", "2012", "2013", "2015"], ["", "", "", "", ""])
    b.append(T(410, 106, "深度网络入场", 10.5, RED, "middle"))
    b.append(T(90, 272, "传统方法：每年挤一小步", 10.5, TEAL, "start"))
    b.append(T(400, 272, "2012 起断崖式下降", 10.5, RED, "start"))
    b.append(T(60, 300, "跳变的三要素齐了：百万级标注图（第四章）+ 卷积网络（第三章）+ 显卡训练（本章）。", 12, INK2, "start"))
    b.append(T(60, 328, "此后一切「AI 热潮」，都从这一跳起算。", 12.5, GOLD, "start", "h"))
    out("f2613_imagenet", 680, 352, b)


@reg
def f2614_learn_what():
    b = [title(56, 46, "「学」的三种说法，只一种是真的", 18),
         sub(56, 66, "学/背/猜——本章的分辨练习。")]
    cols = [("背", "训练集里的原题答得对", "换个问法就崩", RED),
            ("学", "没见过的题也能答（泛化）", "第六章的主角", TEAL),
            ("猜", "答案对了但理由不成立", "第七章的主角", GOLD)]
    for i, (s1, s2, s3, c) in enumerate(cols):
        x = 60 + i * 195
        b.append(rect(x, 96, 175, 130, CARD, c, 3, 1.4))
        b.append(T(x + 87, 124, s1, 16, c, "middle", "h"))
        for k, seg in enumerate(wrap(s2, 14)[:2]):
            b.append(T(x + 87, 152 + k * 22, seg, 10.5, INK2, "middle"))
        b.append(T(x + 87, 206, s3, 10.5, INK3, "middle"))
    b.append(T(60, 254, "分辨的基准只有一条：测试集里没见过的题。", 12.5, INK, "start"))
    b.append(T(60, 280, "第六章给出全套判别工具——先记住这个标准。", 12, TEAL, "start", "h"))
    out("f2614_learn_what", 680, 304, b)


# ---------------- 四 表示 ----------------
@reg
def f2615_pixels():
    b = [title(56, 46, "图像=数阵", 18),
         sub(56, 66, "放大一张照片：一格一个颜色数——机器眼里的世界。")]
    for i in range(8):
        for j in range(5):
            v = (i * 7 + j * 13) % 4
            c = [SOFT, "#d9c9a8", "#b8a888", "#8a7a5a"][v]
            b.append(rect(90 + i * 34, 100 + j * 30, 30, 26, c, LINE, 1, 0.8))
    b.append(T(400, 130, "一格 = 三个数（红绿蓝各 0—255）", 12, INK2, "start"))
    b.append(T(400, 158, "放大看：世界是数字的——上册第一章的编码条约", 12, INK2, "start"))
    b.append(T(400, 186, "卷积网络在数阵上「滑动小窗」找模式", 12, TEAL, "start"))
    b.append(T(60, 240, "第四章的方法论：表示决定了它能学什么——", 12.5, INK, "start"))
    b.append(T(60, 266, "数阵里的猫和文字里的猫，是两种完全不同的学习任务。", 12, TEAL, "start", "h"))
    out("f2615_pixels", 680, 290, b)


@reg
def f2616_sound_text():
    b = [title(56, 46, "声音与文字的表示", 18),
         sub(56, 66, "声音切成采样数列；文字切成词块（token）。")]
    b.append(rect(60, 92, 280, 120, CARD, TEAL, 3, 1.4))
    b.append(T(200, 118, "声音", 13, TEAL, "middle", "h"))
    pts = [(80, 190), (100, 168), (120, 186), (140, 160), (160, 182), (180, 158), (200, 178), (220, 162), (240, 180)]
    b.append(polyline([(x, y) for x, y in pts], RED, 2))
    b.append(T(74, 142, "· 每秒几万个采样点 → 数列", 10.5, INK2, "start"))
    b.append(T(74, 166, "· 模型学「数列里的模式」", 10.5, INK2, "start"))
    b.append(T(74, 190, "· 波形越平滑，声越低", 10.5, INK2, "start"))
    b.append(rect(370, 92, 250, 120, CARD, GOLD, 3, 1.4))
    b.append(T(495, 118, "文字", 13, GOLD, "middle", "h"))
    for i, s in enumerate(["先切成词块（token）", "每个词块一个编号", "「明早球赛」= 4 个块", "模型学块与块的概率"]):
        b.append(T(384, 146 + i * 22, "· " + s, 10.5, INK2, "start"))
    b.append(T(60, 232, "表示决定能学什么：图像学「数阵的模式」，声音学「波形」，文字学「接龙」。", 12, INK, "start"))
    b.append(T(60, 258, "第五章的语言模型，就是文字接龙的冠军。", 12, TEAL, "start", "h"))
    out("f2616_sound_text", 680, 282, b)


@reg
def f2617_tokens():
    b = [title(56, 46, "接龙游戏的规则", 18),
         sub(56, 66, "给一句开头，模型算「下一个词块的概率」。")]
    words = ["今天", "早上", "我", "吃了", "一个", "……"]
    x = 80
    for w in words:
        b.append(rect(x, 100, 92, 40, CARD, TEAL, 3, 1.3))
        b.append(T(x + 46, 126, w, 12.5, TEAL, "middle", "h"))
        x += 98
    b.append(T(60, 170, "模型做的事：给定前面所有块，算出下一个块的概率分布——", 12, INK, "start"))
    for i, s in enumerate(["「面包」 45%　「鸡蛋」 20%　「包子」 12%　……（示意）"]):
        b.append(T(76, 196, s, 11, RED, "start"))
    b.append(T(60, 232, "选一个 → 接在后面 → 再算下一个 → 直到收尾。", 12, INK2, "start"))
    b.append(T(60, 258, "「说得像人」的全部秘密：接龙接得好——机制简单，数据海量。", 12.5, RED, "start", "h"))
    b.append(T(60, 286, "它懂不懂自己在说什么？第七章与下一册专门处理这个问题。", 12, GOLD, "start"))
    out("f2617_tokens", 680, 310, b)


@reg
def f2618_scale2():
    b = [title(56, 46, "两条曲线：参数与语料", 18),
         sub(56, 66, "模型变大、语料变多——能力随两条曲线爬升（示意）。")]
    pts = [(90, 240), (180, 232), (270, 216), (360, 188), (450, 150), (540, 104), (600, 84)]
    b.append(polyline(pts, RED, 2.4))
    axish(80, 260, 620, ["小", "中", "大", "更大"], ["", "", "", ""])
    b.append(T(90, 282, "模型小：接龙常常不通", 10.5, TEAL, "start"))
    b.append(T(420, 282, "模型大：接龙渐渐像话", 10.5, RED, "start"))
    b.append(T(60, 312, "曲线的解释有两派：量变引起质变 vs 依然是接龙，只是接得更顺——", 12, INK2, "start"))
    b.append(T(60, 340, "两派的分歧属于下一册（意识争论）；本册只记录曲线形状。", 12, TEAL, "start"))
    b.append(T(60, 368, "本册的立场：无论曲线多陡，「凭什么做对了」的答案仍是三选一。", 12.5, GOLD, "start", "h"))
    out("f2618_scale2", 680, 392, b)



# ---------------- 五 生成一段话 ----------------
@reg
def f2619_lm():
    b = [title(56, 46, "语言模型：一次接龙的解剖", 18),
         sub(56, 66, "输入一段话 → 算下一个词块的概率 → 选一个 → 循环。")]
    b.append(rect(70, 96, 540, 56, SOFT, LINE, 3))
    b.append(T(90, 118, "输入：「今天早上天气很好，我想去」", 12, INK2, "start"))
    b.append(T(90, 140, "输出概率（示意）：公园 34%　散步 21%　打球 15%　……", 12, TEAL, "start"))
    b.append(T(60, 180, "循环：选「公园」接上 → 再算下一个 → 直到收尾符。", 12, INK, "start"))
    for i, s in enumerate(["它只有这一个动作——不管问题多深，动作都是「算下一个」。",
                           "「说得像人」=接龙接得顺；「答得对」是另一件事（第六章）。",
                           "贾里尼克的名言可以当本节校训：数据多一分，语言懂一分。"]):
        b.append(T(76, 206 + i * 26, "· " + s, 11.5, INK2, "start"))
    b.append(T(60, 300, "机制上一句话：**它不会「回答」，它只会「续写」**——问答是续写的伪装。", 12.5, RED, "start", "h"))
    out("f2619_lm", 680, 324, b)


@reg
def f2620_context():
    b = [title(56, 46, "上下文：它的「记性」有多长", 18),
         sub(56, 66, "模型每算一次，都把整段对话重新看一遍——看多长有上限。")]
    b.append(rect(80, 96, 180, 60, CARD, TEAL, 3, 1.4))
    b.append(T(170, 120, "对话历史", 12.5, TEAL, "middle", "h"))
    b.append(T(170, 142, "（在窗口内的部分）", 9.5, INK3, "middle"))
    b.append(rect(300, 96, 180, 60, CARD, GOLD, 3, 1.4))
    b.append(T(390, 120, "窗口上限", 12.5, GOLD, "middle", "h"))
    b.append(T(390, 142, "（能看的最大长度）", 9.5, INK3, "middle"))
    b.append(rect(520, 96, 110, 60, CARD, RED, 3, 1.4))
    b.append(T(575, 120, "窗口外的", 12.5, RED, "middle", "h"))
    b.append(T(575, 142, "＝看不见", 9.5, INK3, "middle"))
    b.append(arrow(260, 126, 300, 126, INK2, 1.6)); b.append(arrow(480, 126, 520, 126, INK2, 1.6))
    b.append(T(60, 190, "推论一：聊得越久，越「忘」开头——不是性格，是窗口。", 12, INK, "start"))
    for i, s in enumerate(["推论二：窗口外的资料需要「搬进来」（检索、摘要）。",
                           "推论三：它没有跨对话的记忆——每次开场都是陌生人（截至写作时）。"]):
        b.append(T(76, 216 + i * 26, "· " + s, 11.5, INK2, "start"))
    b.append(T(60, 300, "使用纪律：**重要的背景，每次重新给出**——它的记性是窗口给的。", 12.5, RED, "start", "h"))
    out("f2620_context", 680, 324, b)


@reg
def f2621_sampling():
    b = [title(56, 46, "温度旋钮：稳定与活泼", 18),
         sub(56, 66, "选词时可以永远选最像的，也可以按概率抽——抽的尺度叫温度。")]
    b.append(rect(60, 96, 280, 130, CARD, TEAL, 3, 1.4))
    b.append(T(200, 122, "低温：永远选最像", 13, TEAL, "middle", "h"))
    for i, s in enumerate(["回答稳定、可复现", "适合查资料、算事实", "也更容易啰嗦重复"]):
        b.append(T(74, 152 + i * 24, "· " + s, 10.5, INK2, "start"))
    b.append(rect(370, 96, 250, 130, CARD, RED, 3, 1.4))
    b.append(T(495, 122, "高温：按概率抽签", 13, RED, "middle", "h"))
    for i, s in enumerate(["回答活泼、有变化", "适合创作、头脑风暴", "也可能跑得更远（错得更多）"]):
        b.append(T(384, 152 + i * 24, "· " + s, 10.5, INK2, "start"))
    b.append(T(60, 254, "同一只模型，两种性格——**旋钮在采样层，不在「智能」里**。", 12.5, INK, "start"))
    b.append(T(60, 280, "读输出时多一问：这次是「认真的它」还是「活泼的它」？", 12, TEAL, "start"))
    b.append(T(60, 308, "温度不改变能力，只改变风格——**风格不能抵消第七章的错**。", 12.5, GOLD, "start", "h"))
    out("f2621_sampling", 680, 332, b)


@reg
def f2622_pair():
    b = [title(56, 46, "指令跟随：从接龙到帮工", 18),
         sub(56, 66, "语言模型怎么会「听话」？——再训一层：拿人类偏好当老师。")]
    steps = [("第一步", "海量文本学接龙", TEAL), ("第二步", "示范与偏好打分", GOLD),
             ("结果", "回答更对题、更有分寸", RED)]
    for i, (s1, s2, c) in enumerate(steps):
        x = 60 + i * 195
        b.append(rect(x, 96, 175, 100, CARD, c, 3, 1.4))
        b.append(T(x + 87, 126, s1, 13.5, c, "middle", "h"))
        for k, seg in enumerate(wrap(s2, 13)[:2]):
            b.append(T(x + 87, 156 + k * 22, seg, 10.5, INK2, "middle"))
        if i:
            b.append(arrow(x - 20, 146, x - 8, 146, INK2, 1.6))
    b.append(T(60, 232, "关键认知：**第二层训练教的是「人喜欢什么样的回答」**——", 12, INK, "start"))
    b.append(T(60, 258, "它让回答更合用，也让模型更会「说人想听的话」——双刃剑（第七章）。", 12, INK2, "start"))
    b.append(T(60, 286, "截至写作时的通行做法，标注：**这条会变**。", 12, TEAL, "start", "h"))
    out("f2622_pair", 680, 310, b)


# ---------------- 六 学还是背 ----------------
@reg
def f2623_split():
    b = [title(56, 46, "切三份：训练、验证、测试", 18),
         sub(56, 66, "考试之前，先把「没见过的题」锁进保险柜。")]
    b.append(rect(60, 96, 280, 50, CARD, TEAL, 3, 1.3))
    b.append(T(200, 127, "训练集：练习册（大多半）", 12, TEAL, "middle", "h"))
    b.append(rect(360, 96, 130, 50, CARD, GOLD, 3, 1.3))
    b.append(T(425, 127, "验证：调参", 12, GOLD, "middle", "h"))
    b.append(rect(510, 96, 110, 50, CARD, RED, 3, 1.3))
    b.append(T(565, 127, "测试：大考", 12, RED, "middle", "h"))
    b.append(T(60, 176, "规矩铁打的三条：", 12.5, INK, "start"))
    for i, s in enumerate(["测试集绝不参与训练——开考之前不能拆封；",
                           "验证集用来调配置，测试集只许碰一次；",
                           "两套集子必须「同一分布、不同题目」。" ]):
        b.append(T(76, 202 + i * 26, "· " + s, 11.5, INK2, "start"))
    b.append(T(60, 288, "这套流程是「学还是背」的唯一裁判：没见过的题才作数。", 12.5, RED, "start", "h"))
    out("f2623_split", 680, 312, b)


@reg
def f2624_overfit():
    b = [title(56, 46, "过拟合：把练习册背下来了", 18),
         sub(56, 66, "训练成绩越来越好，考试成绩越来越差。")]
    train = [(90, 240), (180, 200), (270, 160), (360, 120), (450, 90), (540, 70)]
    test = [(90, 242), (180, 230), (270, 224), (360, 228), (450, 244), (540, 262)]
    b.append(polyline(train, TEAL, 2.4))
    b.append(polyline(test, RED, 2.4))
    axish(80, 290, 620, ["训练越久 →", "", "", ""], ["", "", "", ""])
    b.append(T(560, 62, "训练集成绩", 10.5, TEAL, "middle"))
    b.append(T(560, 278, "测试集成绩", 10.5, RED, "middle"))
    b.append(T(60, 316, "症状：练习册满分，考卷崩盘——它背下了每一道原题，没学会解题。", 12, INK, "start"))
    b.append(T(60, 342, "药方四味：更多数据、更简单模型、随机丢弃、提前收手——", 12, TEAL, "start"))
    b.append(T(60, 370, "核心思想一句话：给记忆的能力设上限，逼它去学规律。", 12.5, RED, "start", "h"))
    out("f2624_overfit", 680, 394, b)


@reg
def f2625_leak():
    b = [title(56, 46, "数据泄漏：最隐蔽的作弊", 18),
         sub(56, 66, "测试题悄悄混进了练习册——成绩全真，能力全假。")]
    rows = [["泄漏方式", "例子", "后果"],
            ["测试题混入训练", "复制粘贴时的重复样例", "分数虚高"],
            ["考后污染", "测试集在网上流传，被爬进语料", "「开卷考试」"],
            ["标签泄漏", "答案的特征被无意放进输入", "假规律"]]
    b.append(tbl(60, 92, ["方式", "例子", "后果"], rows, [180, 260, 190]))
    b.append(T(60, 236, "第七章的「它对了吗」与此呼应：成绩单好看，不等于能力成立。", 12.5, INK, "start"))
    b.append(T(60, 262, "判别泄漏的直觉一问：这道「没见过的题」，真的没见过吗？", 12.5, RED, "start", "h"))
    b.append(T(60, 290, "语言模型时代的新麻烦：全网语料可能包含历年考题——开卷如何算分？", 12, TEAL, "start"))
    out("f2625_leak", 680, 314, b)


@reg
def f2626_calibration():
    b = [title(56, 46, "自信与正确：最好对得上", 18),
         sub(56, 66, "校准图：说「九成把握」的事，最好九成是对的。")]
    for i in range(5):
        x = 100 + i * 100
        dot(x, 200, 8, CARD, TEAL, 0)
    b.append(line(90, 200, 590, 200, INK2, 1.5, marker="ar"))
    b.append(T(340, 224, "模型说的把握（0%—100%）", 10.5, INK3, "middle"))
    b.append(T(90, 178, "0%", 10, INK3)); b.append(T(590, 178, "100%", 10, INK3))
    b.append(T(60, 258, "校准好的模型：说的把握=实际正确率；", 12, INK, "start"))
    b.append(T(60, 284, "校准差的模型：永远自信满满（说九成对七成）——过度自信是常态。", 12, RED, "start"))
    b.append(T(60, 312, "读输出的规矩：把「流利」与「正确」分开听——语气不加分。", 12.5, TEAL, "start", "h"))
    out("f2626_calibration", 680, 336, b)


# ---------------- 七 错 ----------------
@reg
def f2627_hallucination():
    b = [title(56, 46, "幻觉：接龙接出来的虚构", 18),
         sub(56, 66, "它不是撒谎——它在算「下一个最像的词」。")]
    b.append(rect(70, 96, 540, 110, SOFT, LINE, 4))
    for i, s in enumerate(["问：某位古代学者的生卒年？",
                           "模型在接龙：名人的名字常连着「数字年份」的模式——",
                           "于是它流畅地输出一组听起来极合理的年份——可惜是编的。"]):
        b.append(T(90, 128 + i * 26, s, 11.5, INK2, "start"))
    b.append(T(60, 234, "机制在表示层：模型学的是「像不像」，不是「是不是」——", 12.5, INK, "start"))
    b.append(T(60, 260, "流畅与真实是两个维度，接龙冠军不自动是事实专家。", 12, INK2, "start"))
    b.append(T(60, 288, "护栏：联网查证、只答训练里见过的、学会说「不知道」——三招各有代价。", 12, TEAL, "start"))
    b.append(T(60, 316, "使用者的对策：重要的数字自己核对——这条纪律永不过时。", 12.5, RED, "start", "h"))
    out("f2627_hallucination", 680, 340, b)


@reg
def f2628_bias():
    b = [title(56, 46, "偏见：数据是一面镜子", 18),
         sub(56, 66, "例子里有什么，它就学到什么——镜子不会自己变公正。")]
    b.append(rect(70, 96, 250, 140, CARD, RED, 3, 1.4))
    b.append(T(195, 122, "数据里有什么", 13, RED, "middle", "h"))
    for i, s in enumerate(["历史数据的旧格局", "标注者的主观判断", "语料的比例失衡"]):
        b.append(T(84, 150 + i * 26, "· " + s, 10.5, INK2, "start"))
    b.append(rect(360, 96, 250, 140, CARD, TEAL, 3, 1.4))
    b.append(T(485, 122, "模型学到什么", 13, TEAL, "middle", "h"))
    for i, s in enumerate(["把旧格局当成规律", "把偏好当成标准", "把少数声音压低"]):
        b.append(T(374, 150 + i * 26, "· " + s, 10.5, INK2, "start"))
    b.append(T(60, 262, "对策的难点：「公平」本身没有无损的数学定义——", 12, INK, "start"))
    b.append(T(60, 288, "每种公平度量互相冲突，选哪一种是一个社会问题（下一册展开）。", 12, INK2, "start"))
    b.append(T(60, 316, "本册只立一条：镜子不会自己变公正，擦镜子是人做的事。", 12.5, RED, "start", "h"))
    out("f2628_bias", 680, 340, b)


@reg
def f2629_errors():
    b = [title(56, 46, "错的种类：三种错，三种对策", 18),
         sub(56, 66, "错认、错答、错配——治理各不相同。")]
    rows = [["错认", "把 A 认成 B（图像）", "更多更好的数据"],
            ["错答", "接龙接出了虚构", "查证、拒答、检索"],
            ["错配", "回答对、场合错", "语境判断、人在环上"]]
    b.append(tbl(60, 92, ["错的种类", "长什么样", "对策方向"], rows, [130, 270, 170]))
    b.append(T(60, 236, "共同点：三种错都不「随机」——它们有模式、可预测、可预防。", 12.5, INK, "start"))
    b.append(T(60, 222, "这也是「错得有规律」的深意：错法本身就是它工作原理的证词。", 12.5, TEAL, "start", "h"))
    out("f2629_errors", 680, 274, b)


@reg
def f2630_guardrails():
    b = [title(56, 46, "护栏三件：查证、拒答、人在环上", 18),
         sub(56, 66, "承认会错之后，工程学的三板斧。")]
    tools = [("查证", "答案挂上出处，可核对", TEAL), ("拒答", "没把握就说不知道", RED),
             ("人在环上", "关键决定留给人的签字", GOLD)]
    for i, (s1, s2, c) in enumerate(tools):
        x = 60 + i * 195
        b.append(rect(x, 96, 175, 100, CARD, c, 3, 1.4))
        b.append(T(x + 87, 126, s1, 14, c, "middle", "h"))
        for k, seg in enumerate(wrap(s2, 13)[:2]):
            b.append(T(x + 87, 156 + k * 22, seg, 10.5, INK2, "middle"))
    b.append(T(60, 232, "三板斧的共同前提：承认边界——「它可能错」不是免责声明，是设计输入。", 12, INK, "start"))
    b.append(T(60, 258, "「人在环上」的位置，下一册整册讨论——这里只立路标。", 12, INK2, "start"))
    b.append(T(60, 286, "诚实的系统比自信的系统有用：说不知道是一种能力。", 12.5, TEAL, "start", "h"))
    out("f2630_guardrails", 680, 310, b)


# ---------------- 八 边界 ----------------
@reg
def f2631_checklist():
    b = [title(56, 46, "能力边界清单（截至写作时）", 18),
         sub(56, 66, "三栏：能做、看起来能做、做不到。")]
    rows = [["能做（规律型）", "图像分类、翻译、摘要", "例子充足的规律任务"],
            ["看起来能做", "聊天像懂、代码像对", "流利 ≠ 正确（第五、七章）"],
            ["做不到（截至写作时）", "真正的新目标、可靠的事实", "接龙的机制不产生意图"]]
    b.append(tbl(60, 92, ["栏", "表现", "备注"], rows, [190, 240, 140]))
    b.append(T(60, 236, "清单自带时点标注：「截至写作时」是本册的诚实条款——", 12.5, INK, "start"))
    b.append(T(60, 262, "能力在变，机制不变：每一次新能力的报料，先问「凭什么做对了」。", 12, TEAL, "start"))
    b.append(T(60, 290, "清单的用法：把「能做」交给它，把「签字」留给自己。", 12.5, RED, "start", "h"))
    out("f2631_checklist", 680, 314, b)


@reg
def f2632_tasks():
    b = [title(56, 46, "任务的分布：哪些适合交给它", 18),
         sub(56, 66, "规律性、容错度、验证难度——三轴定位置。")]
    rows = [["非常适合", "大量例子+容错+易验证", "翻译初稿、图片整理"],
            ["有条件适合", "例子多但错不起", "草稿生成+人工把关"],
            ["不适合", "例子少+错不起+难验证", "关键决策、事实承诺"]]
    b.append(tbl(60, 92, ["位置", "特征", "例子"], rows, [160, 240, 200]))
    b.append(T(60, 236, "三轴里「易验证」最关键：能快速核对对错的任务，才适合放手。", 12.5, INK, "start"))
    b.append(T(60, 262, "反例：写一封信容易（流畅），判断信里的事实难（验证）——", 12, INK2, "start"))
    b.append(T(60, 288, "所以「它写你查」是当前最稳的分工：生成便宜，验证宝贵。", 12.5, RED, "start", "h"))
    out("f2632_tasks", 680, 312, b)


@reg
def f2633_human():
    b = [title(56, 46, "人的位置：三个不可外包的动作", 18),
         sub(56, 66, "定问题、验结果、担责任——清单长在人的身上。")]
    roles = [("定问题", "问什么、什么算好", RED), ("验结果", "抽查、核对、怀疑", TEAL),
             ("担责任", "签字的人永远是人", GOLD)]
    for i, (s1, s2, c) in enumerate(roles):
        x = 60 + i * 195
        b.append(rect(x, 96, 175, 100, CARD, c, 3, 1.4))
        b.append(T(x + 87, 126, s1, 14, c, "middle", "h"))
        for k, seg in enumerate(wrap(s2, 13)[:2]):
            b.append(T(x + 87, 156 + k * 22, seg, 10.5, INK2, "middle"))
    b.append(T(60, 232, "下一册的全部话题（责任、治理、对齐）都长在这三格上——", 12, INK, "start"))
    b.append(T(60, 258, "本册的收束：机器接管「步骤」，人守住「判断」——这句在下一册要接受严格审视。", 12.5, TEAL, "start", "h"))
    out("f2633_human", 680, 282, b)



@reg
def f2634_verbs():
    b = [title(56, 46, "三档用法：把它放在哪一格", 18),
         sub(56, 66, "同一册机器，三档授权——按三轴定位选档。")]
    rows = [["它干（抽检）", "规律稳、错误可验、代价低", "发票归类、照片整理"],
            ["它干我查", "生成便宜、验证贵", "草稿、翻译初稿、摘要"],
            ["人做它帮", "例子少、错不起、难验证", "关键决策、事实承诺"]]
    b.append(tbl(60, 92, ["档位", "三轴特征", "典型任务"], rows, [150, 260, 190]))
    b.append(T(60, 236, "授权不是立场，是定位：三轴一变，档位跟着变。", 12.5, INK, "start"))
    b.append(T(60, 262, "跨档的纪律只有一条：从「它干我查」升到「它干」，必须先有验证手段。", 12, RED, "start"))
    b.append(T(60, 290, "本表的用法与清单同款：贴在墙上，按任务逐格填写。", 12, TEAL, "start"))
    out("f2634_verbs", 680, 314, b)


# ---------------- 尾 ----------------
@reg
def f2635_give():
    b = [title(56, 48, "人工智能上能给你的，和你别向它要的", 17)]
    b.append(rect(60, 80, 280, 170, CARD, TEAL, 3, 1.4))
    b.append(T(200, 106, "可以带走", 13.5, TEAL, "middle", "h"))
    for i, s in enumerate(["三选一的判据", "两次寒冬的教训", "三件礼物与一跳", "学/背/猜的分辨", "能力边界清单"]):
        b.append(T(74, 136 + i * 26, "· " + s, 11.5, INK2, "start"))
    b.append(rect(370, 80, 280, 170, CARD, RED, 3, 1.4))
    b.append(T(510, 106, "别向它要", 13.5, RED, "middle", "h"))
    for i, s in enumerate(["对事实的打包票", "「它懂我」的错觉", "无监督的签字权", "对意识下结论", "预测能力时间表"]):
        b.append(T(384, 136 + i * 26, "· " + s, 11.5, INK2, "start"))
    b.append(T(60, 286, "它凭什么在这次做对了？——答案只有三个：规则、规律、概率。", 12.5, INK, "start"))
    b.append(T(60, 310, "分清这三个，你就拿到了与它相处的说明书第一页。", 12.5, GOLD, "start", "h"))
    out("f2635_give", 680, 332, b)


@reg
def f2636_chrono():
    b = [title(56, 48, "七十年，十二个坐标", 17),
         sub(56, 66, "两条线：规则之路与例子之路。")]
    ax, step = axish(80, 150, 620, ["1943", "1956", "1958", "1969", "1986", "1989", "2012", "今天"])
    ups = [("神经元模型", True), ("达特茅斯", False), ("感知机", True), ("异或困境", False),
           ("反向传播", True), ("卷积试验", False), ("ImageNet 一跳", True), ("语言模型", False)]
    for i, (s, up) in enumerate(ups):
        x = 80 + i * step
        b.append(dot(x, 150, 4, PAPER, RED if up else TEAL, 1.6))
        b.append(T(x, 128 if up else 176, s, 9.5, RED if up else TEAL, "middle", "h"))
    for i, s in enumerate(["两次寒冬：1974—1980 / 1987—1993"]):
        b.append(T(240, 216, s, 10, GOLD, "middle", "h"))
    b.append(T(80, 240, "红=例子之路（今称深度学习），蓝=规则之路（今仍在工业界运转）。", 11, INK2, "start"))
    b.append(T(80, 260, "轴上间隔不等比：越近，事件越密。", 10.5, INK3, "start"))
    out("f2636_chrono", 680, 284, b)


if __name__ == "__main__":
    for f in FNS:
        f()
    print("共 %d 张" % len(FNS))
