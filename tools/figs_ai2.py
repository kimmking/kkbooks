# -*- coding: utf-8 -*-
"""figs_ai2.py — 人工智能下卷《它做的决定算谁的？》全部插图（f2701—f2736）"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import svgkit as _sk
from svgkit import (svg, T, line, arrow, curve, box, chip, dot, title, sub, wrap,
                    axis, axisv, grid, bracket, badge)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "ai2-kids", "assets")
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
def f2701_map():
    b = [title(56, 46, "一条链：数据 → 模型 → 决定 → 后果", 17),
         sub(56, 66, "八章各管其中一段；责任要落，先看每一格站着谁。")]
    xs = [70, 225, 380, 535]
    names = ["数据", "模型", "决定", "后果"]
    labs = ["谁的数据？", "谁的目标？", "谁签的字？", "谁承担？"]
    for i, (x, n, l) in enumerate(zip(xs, names, labs)):
        b.append(box(x, 100, 125, 70, [n, l], CARD, TEAL if i < 3 else GOLD, GOLD if i == 3 else TEAL))
        if i < 3:
            b.append(arrow(x + 125, 135, xs[i + 1], 135, TEAL))
    b.append(T(70, 206, "第一至四章补前面几格，第五至七章处理目标与规矩，第八章问边界。", 11.5, INK2, "start"))
    b.append(T(70, 228, "每一章末尾都回到这张图：这一格，是空的，还是有人站着的？", 12, GOLD, "start", "h"))
    out("f2701_map", 680, 254, b)


@reg
def f2702_three():
    b = [title(56, 46, "三个嫌疑人：设计者、使用者、被影响者", 17)]
    b.append(box(70, 92, 170, 92, ["设计者", "写目标的人", "数据从哪来"], CARD, RED, RED))
    b.append(box(450, 92, 170, 92, ["使用者", "部署与执行", "有没有说不"], CARD, TEAL, TEAL))
    b.append(box(255, 92, 170, 92, ["被影响者", "承受结果", "有没有申诉"], CARD, GOLD, GOLD))
    b.append(arrow(240, 138, 255, 138, INK3))
    b.append(arrow(425, 138, 450, 138, INK3))
    b.append(rect(255, 206, 170, 44, "none", INK3, 2, 1.2, "4 4"))
    b.append(T(340, 233, "谁对整体负责？", 12.5, INK3))
    b.append(T(70, 274, "三个人都说「不是我」的时候，中间那一格就空了。", 12, RED, "start", "h"))
    out("f2702_three", 680, 296, b)


# ---------------- 第一章 ----------------
@reg
def f2703_history():
    b = [title(56, 46, "决定外包简史：查表 → 打分 → 排序 → 调度", 17),
         sub(56, 64, "每一代，都把更多判断压进规则里。")]
    ax, step = axish(80, 150, 620, ["1900", "1970", "1990", "2010"], ["查表", "打分", "排序", "调度"])
    nodes = [("核保手册", "规则写成条目", RED), ("信用评分", "判断换成数", TEAL),
             ("推荐排序", "比较成为目标", GOLD), ("流程调度", "决定自动执行", RED)]
    for i, (n, d, c) in enumerate(nodes):
        x = 80 + i * step
        b.append(dot(x, 150, 5, PAPER, c, 1.6))
        b.append(T(x, 128, n, 11.5, c, "middle", "h"))
        b.append(T(x, 186, d, 10, INK3, "middle"))
    b.append(T(80, 226, "共同点：先把「为什么」拿掉，只留下「查哪一行 / 算什么分 / 排哪个位」。", 11.5, INK2, "start"))
    out("f2703_history", 680, 248, b)


@reg
def f2704_layers():
    b = [title(56, 46, "决定的三层：规则表 → 打分 → 排序", 17)]
    b.append(box(70, 84, 250, 64, ["规则表", "能查：如果 A 且 B，那么 C"], CARD, RED, RED))
    b.append(arrow(195, 148, 195, 172, INK3))
    b.append(box(70, 172, 250, 64, ["打分", "能排：把判断压成一个数"], CARD, TEAL, TEAL))
    b.append(arrow(195, 236, 195, 260, INK3))
    b.append(box(70, 260, 250, 64, ["排序", "能选：按什么比，先还是后"], CARD, GOLD, GOLD))
    b.append(T(350, 104, "越往下，越依赖", 12, INK3, "start"))
    b.append(T(350, 128, "「什么算重要」", 14, INK, "start", "h"))
    b.append(T(350, 152, "这个判断。", 12, INK3, "start"))
    b.append(T(350, 204, "分数让决定可比；", 12, INK2, "start"))
    b.append(T(350, 228, "排序让决定可以", 12, INK2, "start"))
    b.append(T(350, 252, "批量执行。", 12, INK2, "start"))
    out("f2704_layers", 680, 340, b)


@reg
def f2705_scale():
    b = [title(56, 46, "规模对照：一天几十件，还是一天几百万件", 17)]
    b.append(T(90, 100, "人", 12, INK3, "start", "h"))
    b.append(rect(90, 110, 160, 26, RED, None, 2, 0))
    b.append(T(258, 128, "几十件 / 天", 11.5, INK2, "start"))
    b.append(T(90, 160, "系统", 12, INK3, "start", "h"))
    b.append(rect(90, 170, 500, 26, TEAL, None, 2, 0))
    b.append(T(598, 188, "百万件 / 天", 11.5, INK2, "start"))
    b.append(T(90, 228, "同一个错误逻辑，在小规模是个案；在百万规模是分布。", 12, INK, "start", "h"))
    b.append(T(90, 250, "错误不再挑人，它按参数区间均匀地落在每个人身上。", 11.5, INK3, "start"))
    out("f2705_scale", 680, 272, b)


@reg
def f2706_batch():
    b = [title(56, 46, "批量决定：错一次，还是错一百万次", 17)]
    b.append(box(60, 84, 260, 150, [], CARD, RED, RED))
    b.append(T(190, 108, "一个人", 13, RED, "middle", "h"))
    for i in range(3):
        for j in range(4):
            b.append(dot(110 + i * 60, 138 + j * 24, 5, SOFT, INK3, 1.2))
    b.append(dot(170, 162, 6, RED, RED, 1))
    b.append(T(190, 222, "一次只能错一件", 10.5, INK3))
    b.append(box(360, 84, 260, 150, [], CARD, TEAL, TEAL))
    b.append(T(490, 108, "一套系统", 13, TEAL, "middle", "h"))
    for i in range(3):
        for j in range(4):
            b.append(dot(410 + i * 60, 138 + j * 24, 5, TEAL, TEAL, 0.5))
    b.append(T(490, 222, "错起来一模一样", 10.5, INK3))
    b.append(T(60, 262, "规模把「谁干的」变成「哪个参数在哪个区间上偏了」。", 12, INK, "start", "h"))
    out("f2706_batch", 680, 282, b)


# ---------------- 第二章 ----------------
@reg
def f2707_chain():
    b = [title(56, 46, "决定链五格：数据 → 模型 → 部署 → 使用 → 后果", 17)]
    xs = [46, 172, 298, 424, 550]
    names = ["数据", "模型", "部署", "使用", "后果"]
    for i, (x, n) in enumerate(zip(xs, names)):
        b.append(box(x, 86, 100, 74, [n, "谁签字？"], CARD, RED if i < 2 else TEAL,
                     RED if i < 2 else TEAL))
        if i < 4:
            b.append(arrow(x + 100, 123, xs[i + 1], 123, INK3))
    b.append(T(46, 196, "责任要落，先得知道每一格站着谁；五格都空着，就只能找最像负责人的人。", 11.5, INK2, "start"))
    out("f2707_chain", 680, 218, b)


@reg
def f2708_holes():
    b = [title(56, 46, "责任空洞：每只手都指向别处", 17)]
    cx, cy = 340, 168
    labels = [("数据", 100, 100), ("模型", 560, 100), ("部署", 100, 240), ("使用", 560, 240), ("后果", 340, 290)]
    for i, (n, x, y) in enumerate(labels):
        b.append(box(x - 55, y - 22, 110, 44, [n, "不是我"], CARD, INK3, INK3))
        b.append(arrow(x + (0 if x == cx else (55 if x < cx else -55)), y,
                       cx + (0 if y == cy else (0 if x == cx else (-40 if x < cx else 40))),
                       cy + (0 if x == cx else (0 if y < cy else 40)), INK3, 1.4, "4 3"))
    b.append(rect(cx - 70, cy - 32, 140, 64, "none", RED, 2, 1.4, "5 4"))
    b.append(T(cx, cy + 5, "整体由谁负责？", 12, RED, "middle", "h"))
    out("f2708_holes", 680, 322, b)


@reg
def f2709_transfer():
    b = [title(56, 46, "三种转移姿势：箭头都往外", 17)]
    b.append(box(270, 120, 140, 62, ["出了错", "谁负责？"], CARD, RED, RED))
    b.append(arrow(280, 182, 150, 240, RED))
    b.append(arrow(340, 182, 340, 240, TEAL))
    b.append(arrow(400, 182, 530, 240, GOLD))
    b.append(T(150, 262, "甩给机器", 12, RED, "middle", "h"))
    b.append(T(150, 280, "「算法算的」", 10, INK3))
    b.append(T(340, 262, "甩给用户", 12, TEAL, "middle", "h"))
    b.append(T(340, 280, "「已经提示了」", 10, INK3))
    b.append(T(530, 262, "甩给概率", 12, GOLD, "middle", "h"))
    b.append(T(530, 280, "「本来就有误差」", 10, INK3))
    out("f2709_transfer", 680, 300, b)


@reg
def f2710_manyhands():
    b = [title(56, 46, "多手问题：十只手各拿一段绳子", 17)]
    b.append(dot(340, 160, 12, CARD, RED, 1.8))
    b.append(T(340, 200, "整条绳子断了", 12, RED, "middle", "h"))
    angle = 0
    import math
    for i in range(10):
        a = math.radians(i * 36)
        x = 340 + math.cos(a) * 150
        y = 160 + math.sin(a) * 100
        b.append(line(340 + math.cos(a) * 18, 160 + math.sin(a) * 12, x, y, LINE, 2))
        b.append(T(x, y + (14 if math.sin(a) >= 0 else -6), "手%d" % (i + 1), 9.5, INK3))
    b.append(T(56, 292, "每一只手都说「我只拿了我这一段」；没有一只手握着整条。", 11.5, INK2, "start"))
    out("f2710_manyhands", 680, 310, b)


# ---------------- 第三章 ----------------
@reg
def f2711_sources():
    b = [title(56, 46, "偏差的四个来源", 17),
         sub(56, 64, "四个都在数据里，没有一个在「算法」里。")]
    cells = [("样本", "只采到世界的一部分", 60, 92, RED), ("标签", "打标签的人带着偏见", 360, 92, TEAL),
             ("代理", "用相关变量替代身份", 60, 190, GOLD), ("目标", "只优化一个数", 360, 190, RED)]
    for n, d, x, y, c in cells:
        b.append(box(x, y, 260, 76, [n, d], CARD, c, c))
    b.append(T(60, 296, "四者常常同时出现：样本偏、标签也偏，代理再把偏差藏进分数里。", 11.5, INK2, "start"))
    out("f2711_sources", 680, 318, b)


@reg
def f2712_proxy():
    b = [title(56, 46, "代理变量：换个名字，偏见的实质没变", 17)]
    b.append(box(60, 96, 130, 60, ["邮编"], CARD, INK3, INK3))
    b.append(box(60, 176, 130, 60, ["学校"], CARD, INK3, INK3))
    b.append(box(60, 256, 130, 60, ["语言"], CARD, INK3, INK3))
    b.append(box(280, 166, 120, 80, ["身份", "猜个八九不离十"], CARD, INK3, INK3))
    b.append(arrow(190, 126, 280, 186, INK3))
    b.append(arrow(190, 206, 280, 206, INK3))
    b.append(arrow(190, 286, 280, 226, INK3))
    b.append(box(470, 166, 140, 80, ["分数", "不可见的分层"], CARD, RED, RED))
    b.append(arrow(400, 206, 470, 206, RED))
    b.append(T(60, 340, "删掉某个变量，模型会去找下一个替代品。", 11.5, INK2, "start"))
    out("f2712_proxy", 680, 362, b)


@reg
def f2713_loop():
    b = [title(56, 46, "反馈回路：预测自己证明自己", 17)]
    nodes = [("预测", 340, 84, RED), ("行动", 500, 180, TEAL), ("新数据", 340, 276, GOLD), ("更确信", 180, 180, RED)]
    for n, x, y, c in nodes:
        b.append(box(x - 52, y - 24, 104, 48, [n], CARD, c, c))
    b.append(curve(392, 96, 470, 110, 448, 156, RED))
    b.append(curve(500, 204, 470, 250, 392, 264, TEAL))
    b.append(curve(288, 264, 210, 250, 232, 204, GOLD))
    b.append(curve(232, 156, 210, 110, 288, 96, RED))
    b.append(T(56, 330, "圈里没有人在撒谎：每个环节都合理，整体却在自证。", 11.5, INK2, "start"))
    out("f2713_loop", 680, 352, b)


@reg
def f2714_fairness():
    b = [title(56, 46, "三种公平：三个圈，交集很小", 17)]
    b.append(dot(270, 150, 95, "none", RED, 1.8))
    b.append(dot(410, 150, 95, "none", TEAL, 1.8))
    b.append(dot(340, 240, 95, "none", GOLD, 1.8))
    b.append(T(210, 140, "独立", 13, RED, "middle", "h"))
    b.append(T(470, 140, "均等", 13, TEAL, "middle", "h"))
    b.append(T(340, 310, "充分", 13, GOLD, "middle", "h"))
    b.append(T(60, 350, "二〇一六年，几组研究者几乎同时证明：一般情形下，三者不能同时满足。", 11.5, INK2, "start"))
    out("f2714_fairness", 680, 372, b)


# ---------------- 第四章 ----------------
@reg
def f2715_three():
    b = [title(56, 46, "可解释的三档", 17)]
    b.append(box(60, 84, 560, 58, ["看得懂", "顺着规则走一遍，知道哪条起作用"], CARD, RED, RED))
    b.append(box(110, 154, 460, 58, ["能检验", "改输入、换数据、请第三方复现"], CARD, TEAL, TEAL))
    b.append(box(160, 224, 360, 58, ["只能信", "看不懂，也检验不了，只能凭「平时挺准」"], CARD, GOLD, GOLD))
    b.append(T(60, 310, "危险的不是第三档，是把第三档包装成第一档。", 12, INK, "start", "h"))
    out("f2715_three", 680, 332, b)


@reg
def f2716_blackbox():
    b = [title(56, 46, "黑箱的两种补法：往里照，或在外面设栏杆", 17)]
    b.append(rect(250, 100, 180, 110, "#2a2620", None, 3, 0))
    b.append(T(340, 160, "模型", 13, "#f6f2e8", "middle", "h"))
    b.append(arrow(90, 150, 250, 150, INK3))
    b.append(T(90, 132, "输入", 11, INK3, "start"))
    b.append(arrow(430, 150, 590, 150, INK3))
    b.append(T(540, 132, "输出", 11, INK3, "start"))
    b.append(T(340, 246, "① 往里照：局部解释（未必忠实）", 11.5, TEAL, "middle", "h"))
    b.append(T(340, 272, "② 设栏杆：约束、审计、复核（真的）", 11.5, GOLD, "middle", "h"))
    out("f2716_blackbox", 680, 294, b)


@reg
def f2717_right():
    b = [title(56, 46, "解释权：四扇门，四种钥匙", 17)]
    labels = [("当事人", "我要知道我为什么被拒", 60), ("操作者", "我要知道什么时候该拦", 215),
              ("审计者", "我要知道它有没有按声明跑", 370), ("监管者", "我要知道它有没有踩线", 525)]
    for n, d, x in labels:
        b.append(rect(x, 100, 130, 140, CARD, INK3, 3, 1.2))
        b.append(T(x + 65, 130, n, 12.5, RED, "middle", "h"))
        for i, l in enumerate(wrap(d, 8)):
            b.append(T(x + 65, 158 + i * 17, l, 9.5, INK3))
        b.append(box(x + 25, 206, 80, 22, ["钥匙"], SOFT, INK3, INK3))
    b.append(T(60, 276, "四扇门里，当事人那扇，常常是锁着的。", 12, INK, "start", "h"))
    out("f2717_right", 680, 298, b)


@reg
def f2718_tradeoff():
    b = [title(56, 46, "准确与解释：一条示意曲线，不是定律", 17)]
    b.append(line(90, 280, 620, 280, INK2, 1.5, marker="ar"))
    b.append(line(90, 280, 90, 84, INK2, 1.5, marker="ar"))
    b.append(T(90, 300, "可解释性 →", 11, INK3, "middle"))
    b.append(T(68, 90, "准确率", 11, INK3, "middle"))
    b.append(polyline([(110, 110), (200, 140), (320, 190), (460, 228), (590, 250)], RED, 2.4))
    b.append(T(420, 176, "简单模型", 10.5, INK3, "start"))
    b.append(T(150, 122, "复杂模型", 10.5, INK3, "start"))
    b.append(T(90, 340, "曲线的形状因任务而异：有些任务两者并不冲突。", 11.5, INK2, "start"))
    out("f2718_tradeoff", 680, 362, b)


# ---------------- 第五章 ----------------
@reg
def f2719_spec():
    b = [title(56, 46, "目标写歪的三种方式", 17)]
    b.append(box(250, 82, 180, 50, ["目标"], CARD, INK3, INK3))
    b.append(arrow(340, 132, 150, 190, RED))
    b.append(arrow(340, 132, 340, 190, TEAL))
    b.append(arrow(340, 132, 530, 190, GOLD))
    b.append(box(70, 190, 170, 70, ["规格写错", "要的不是写的"], CARD, RED, RED))
    b.append(box(255, 190, 170, 70, ["奖励黑客", "钻指标的空子"], CARD, TEAL, TEAL))
    b.append(box(440, 190, 170, 70, ["目标漂移", "跑着跑着变了"], CARD, GOLD, GOLD))
    b.append(T(56, 296, "三种歪法，都不需要坏人。", 12, INK, "start", "h"))
    out("f2719_spec", 680, 318, b)


@reg
def f2720_alignment():
    b = [title(56, 46, "对齐的两层：行为与意图", 17)]
    b.append(rect(70, 90, 540, 170, CARD, TEAL, 3, 1.4))
    b.append(T(340, 116, "外层：行为对齐（能测）", 13, TEAL, "middle", "h"))
    b.append(rect(150, 140, 380, 96, SOFT, RED, 3, 1.4, "5 4"))
    b.append(T(340, 168, "内层：意图对齐（只能推）", 13, RED, "middle", "h"))
    b.append(T(340, 198, "没观察到的场景里，它会不会也朝对的方向走？", 10.5, INK3, "middle"))
    b.append(T(70, 294, "我们只能训练行为，却希望得到意图。", 11.5, INK2, "start"))
    out("f2720_alignment", 680, 316, b)


@reg
def f2721_inner():
    b = [title(56, 46, "工具性目标：不写在函数里，从「完成目标」长出来", 17)]
    b.append(box(265, 84, 150, 60, ["完成目标"], CARD, INK3, INK3))
    b.append(arrow(340, 144, 150, 210, RED))
    b.append(arrow(340, 144, 340, 210, TEAL))
    b.append(arrow(340, 144, 530, 210, GOLD))
    b.append(box(70, 210, 160, 64, ["资源", "算力、数据、权限"], CARD, RED, RED))
    b.append(box(260, 210, 160, 64, ["自保", "别被关掉、别被改"], CARD, TEAL, TEAL))
    b.append(box(450, 210, 160, 64, ["目标完整", "别让人动它的目标"], CARD, GOLD, GOLD))
    b.append(T(56, 308, "三样都不是谁写进去的，是从目标里推出来的。", 11.5, INK2, "start"))
    out("f2721_inner", 680, 330, b)


@reg
def f2722_debate():
    b = [title(56, 46, "对齐争论：两栏理由，都摆出来", 17)]
    b.append(rect(60, 82, 270, 210, CARD, TEAL, 3, 1.4))
    b.append(T(195, 108, "乐观一栏", 13, TEAL, "middle", "h"))
    for i, s in enumerate(["这是工程问题", "可以边做边修", "越强越能测", "历史多有先例"]):
        b.append(T(78, 140 + i * 26, "· " + s, 11, INK2, "start"))
    b.append(rect(350, 82, 270, 210, CARD, RED, 3, 1.4))
    b.append(T(485, 108, "谨慎一栏", 13, RED, "middle", "h"))
    for i, s in enumerate(["这是不可逆问题", "有些错不能重来", "先想清楚再上线", "一次失误就回不来"]):
        b.append(T(368, 140 + i * 26, "· " + s, 11, INK2, "start"))
    b.append(T(340, 316, "分歧不在「风险多大」，在「错了能不能重来」。", 12, INK, "middle", "h"))
    out("f2722_debate", 680, 338, b)


# ---------------- 第六章 ----------------
@reg
def f2723_timeline():
    b = [title(56, 46, "治理脉络：小说 → 行规 → 隐私法 → 指南 → 法案", 17)]
    ax, step = axish(80, 140, 620, ["1940s", "1960s", "1970s", "2010s", "2020s"],
                    ["小说", "行规", "隐私法", "指南", "法案"])
    marks = [("三定律", RED, True), ("行业自律", TEAL, False), ("数据保护", GOLD, True),
             ("伦理原则", TEAL, False), ("风险分级", RED, True)]
    for i, (n, c, up) in enumerate(marks):
        x = 80 + i * step
        b.append(dot(x, 140, 5, PAPER, c, 1.6))
        b.append(T(x, 116 if up else 174, n, 10.5, c, "middle", "h"))
    b.append(T(80, 218, "越往后，越不靠「自觉」；但也没到「一管就灵」。", 11.5, INK2, "start"))
    out("f2723_timeline", 680, 240, b)


@reg
def f2724_layers():
    b = [title(56, 46, "治理四层：四张网，网眼大小不一", 17)]
    layers = [("国际", "公约、宣言、互认", 80, RED), ("国家", "法律、监管、罚则", 130, TEAL),
              ("行业", "标准、认证、审计", 180, GOLD), ("组织", "流程、复核、签字", 230, RED)]
    for n, d, y, c in layers:
        b.append(rect(70, y, 540, 40, CARD, c, 2, 1.2))
        b.append(T(100, y + 25, n, 12, c, "start", "h"))
        b.append(T(190, y + 25, d, 10.5, INK2, "start"))
    b.append(T(56, 300, "四层不是上下级，是四张网；最怕的是人人都在管、却没人对整体负责。", 11, INK2, "start"))
    out("f2724_layers", 680, 322, b)


@reg
def f2725_tools():
    b = [title(56, 46, "治理工具箱", 17)]
    tools = ["透明", "审计", "许可", "责任", "标准", "保险"]
    for i, t in enumerate(tools):
        x = 70 + (i % 3) * 185
        y = 92 + (i // 3) * 80
        b.append(box(x, y, 160, 58, [t, "代价：____"], CARD, TEAL if i % 2 == 0 else GOLD,
                     TEAL if i % 2 == 0 else GOLD))
    b.append(T(56, 282, "没有哪一样单独够用；组合起来，才有厚度。", 11.5, INK2, "start"))
    out("f2725_tools", 680, 304, b)


@reg
def f2726_split():
    b = [title(56, 46, "两条路线：门在入口，还是门在出口", 17)]
    b.append(box(250, 80, 180, 50, ["要不要让它上"], CARD, INK3, INK3))
    b.append(arrow(300, 130, 170, 190, RED))
    b.append(arrow(380, 130, 510, 190, TEAL))
    b.append(box(70, 190, 190, 84, ["事前许可", "先审后上：防患"], CARD, RED, RED))
    b.append(box(420, 190, 190, 84, ["事后追责", "先跑后罚：容错"], CARD, TEAL, TEAL))
    b.append(T(165, 300, "门槛高，创新慢", 10.5, INK3, "middle"))
    b.append(T(515, 300, "门槛低，伤害可能不可逆", 10.5, INK3, "middle"))
    b.append(T(56, 330, "选哪条，取决于「这个错误能不能重来」。", 11.5, INK, "start", "h"))
    out("f2726_split", 680, 352, b)


# ---------------- 第七章 ----------------
@reg
def f2727_decide():
    b = [title(56, 46, "哪些决定留给人：可逆性 × 可检验性", 17)]
    b.append(line(90, 290, 620, 290, INK2, 1.5, marker="ar"))
    b.append(line(90, 290, 90, 84, INK2, 1.5, marker="ar"))
    b.append(T(90, 310, "可逆性 →", 11, INK3, "middle"))
    b.append(T(66, 90, "可检验", 11, INK3, "middle"))
    b.append(rect(360, 100, 230, 90, "none", TEAL, 2, 1.2, "5 4"))
    b.append(T(475, 132, "交给机器", 12, TEAL, "middle", "h"))
    b.append(T(475, 156, "可回滚、可验证", 10, INK3))
    b.append(rect(100, 200, 230, 80, "none", RED, 2, 1.2, "5 4"))
    b.append(T(215, 230, "留给人", 12, RED, "middle", "h"))
    b.append(T(215, 254, "不可逆、难验证", 10, INK3))
    b.append(T(360, 190, "中间地带：人复核", 10.5, GOLD, "middle"))
    out("f2727_decide", 680, 332, b)


@reg
def f2728_automation():
    b = [title(56, 46, "自动化偏见：建议先到，判断后到", 17)]
    b.append(rect(60, 92, 170, 60, CARD, TEAL, 3, 1.2))
    b.append(T(145, 118, "系统建议", 12, TEAL, "middle", "h"))
    b.append(T(145, 138, "「没问题」", 10, INK3))
    b.append(arrow(230, 122, 330, 122, TEAL))
    b.append(rect(330, 92, 170, 60, CARD, RED, 3, 1.2))
    b.append(T(415, 118, "人的判断", 12, RED, "middle", "h"))
    b.append(T(415, 138, "被染色", 10, INK3))
    b.append(arrow(415, 152, 415, 208, RED))
    b.append(rect(60, 208, 440, 70, SOFT, LINE, 3, 1.2))
    b.append(T(280, 236, "「我也看出来了」", 12, INK, "middle", "h"))
    b.append(T(280, 258, "——其实先看到的是建议", 10.5, INK3, "middle"))
    b.append(T(56, 310, "人不是懒，是大脑天然倾向于省力。", 11.5, INK2, "start"))
    out("f2728_automation", 680, 332, b)


@reg
def f2729_handoff():
    b = [title(56, 46, "三种交接：决定前、决定后、不介入", 17)]
    rows = [("人复核", "决定前看一眼", "高风险、低频", RED),
            ("人兜底", "决定后盯着，出事再管", "中风险、高频", TEAL),
            ("人退出", "完全不介入", "低风险、可逆", GOLD)]
    for i, (n, d, f, c) in enumerate(rows):
        y = 90 + i * 78
        b.append(box(70, y, 540, 62, [n, d + "　·　" + f], CARD, c, c))
    b.append(T(56, 344, "形式上的复核，比没有复核更危险——它给了你「已经看过」的错觉。", 11, INK2, "start"))
    out("f2729_handoff", 680, 366, b)


@reg
def f2730_jobs():
    b = [title(56, 46, "任务与职业：机器拿走几个任务，筐还在", 17)]
    b.append(rect(70, 90, 240, 190, CARD, INK3, 3, 1.4))
    b.append(T(190, 116, "一个职业 = 一个筐", 12, INK, "middle", "h"))
    names = ["写报告", "核数据", "开会", "判断", "沟通", "签字"]
    for i, n in enumerate(names):
        x = 100 + (i % 3) * 75
        y = 142 + (i // 3) * 52
        c = TEAL if i in (1, 2) else INK3
        b.append(box(x, y, 68, 38, [n], CARD, c, c))
    b.append(box(400, 90, 210, 190, [], CARD, TEAL, 3, 1.4))
    b.append(T(505, 116, "被拿走的任务", 12, TEAL, "middle", "h"))
    for i, n in enumerate(["核数据", "开会"]):
        b.append(box(430, 142 + i * 60, 150, 42, [n], SOFT, TEAL, TEAL))
    b.append(T(56, 314, "筐还在，筐里的东西变了：剩下的任务更值钱，也更稀缺。", 11.5, INK2, "start"))
    out("f2730_jobs", 680, 336, b)


# ---------------- 第八章 ----------------
@reg
def f2731_turing():
    b = [title(56, 46, "图灵的游戏：隔一堵墙，只靠文字", 17)]
    b.append(rect(315, 84, 10, 190, INK2, None, 1, 0))
    b.append(T(160, 112, "提问者", 12, INK3, "middle", "h"))
    b.append(box(90, 130, 140, 100, ["人", "分不出对面"], CARD, RED, RED))
    b.append(box(370, 130, 140, 100, ["机器", "还是人？"], CARD, TEAL, TEAL))
    b.append(arrow(230, 170, 315, 170, GOLD))
    b.append(arrow(370, 190, 240, 190, GOLD))
    b.append(T(340, 300, "测的是「像不像」，不是「懂不懂」。", 11.5, INK2, "middle"))
    out("f2731_turing", 680, 322, b)


@reg
def f2732_room():
    b = [title(56, 46, "中文房间：规则手册管字形，不管意思", 17)]
    b.append(rect(70, 90, 540, 190, CARD, RED, 3, 1.4))
    b.append(T(340, 116, "房间", 13, RED, "middle", "h"))
    b.append(box(110, 140, 130, 80, ["不懂中文的人", "照手册抄"], CARD, INK3, INK3))
    b.append(box(280, 140, 130, 80, ["规则手册", "看形状 → 抄形状"], CARD, GOLD, GOLD))
    b.append(box(450, 140, 130, 80, ["输出", "看起来像懂"], CARD, TEAL, TEAL))
    b.append(arrow(240, 180, 280, 180, INK3))
    b.append(arrow(410, 180, 450, 180, INK3))
    b.append(T(340, 306, "屋里的人可以完美输出，却不知道「意思」是什么。", 11.5, INK2, "middle"))
    out("f2732_room", 680, 328, b)


@reg
def f2733_sides():
    b = [title(56, 46, "意识争论：两栏，中间写着「还不知道」", 17)]
    b.append(rect(60, 84, 260, 200, CARD, TEAL, 3, 1.4))
    b.append(T(190, 110, "功能即心智", 13, TEAL, "middle", "h"))
    for i, s in enumerate(["功能对了就是懂", "在哪儿实现不重要", "行为与机制可检验"]):
        b.append(T(78, 146 + i * 28, "· " + s, 11, INK2, "start"))
    b.append(rect(360, 84, 260, 200, CARD, RED, 3, 1.4))
    b.append(T(490, 110, "构造不可替代", 13, RED, "middle", "h"))
    for i, s in enumerate(["懂需要特定生物构造", "硅基做不到", "体验无法被功能还原"]):
        b.append(T(378, 146 + i * 28, "· " + s, 11, INK2, "start"))
    b.append(T(340, 314, "中间那栏：还不知道。", 12, GOLD, "middle", "h"))
    out("f2733_sides", 680, 336, b)


@reg
def f2734_questions():
    b = [title(56, 46, "四个问题，四层，别混在一起", 17)]
    layers = [("行为", "它表现得像懂吗？", "能测", TEAL, 88),
              ("报告", "它说自己懂吗？", "能读，但不能全信", GOLD, 136),
              ("机制", "它内部怎么处理？", "能拆", RED, 184),
              ("体验", "它有主观感受吗？", "不能测", INK3, 232)]
    for n, q, m, c, y in layers:
        b.append(rect(70, y, 540, 38, CARD, c, 2, 1.2))
        b.append(T(100, y + 24, n, 12, c, "start", "h"))
        b.append(T(180, y + 24, q, 10.5, INK2, "start"))
        b.append(T(510, y + 24, m, 10, INK3, "middle"))
    b.append(T(56, 304, "用前三层的答案，去回答第四层，是偷换。", 11.5, INK2, "start"))
    out("f2734_questions", 680, 326, b)


# ---------------- 尾 ----------------
@reg
def f2735_list():
    b = [title(56, 46, "决定链责任清单：五格 × 四个问题", 17)]
    b.append(tbl(60, 78, ["格子", "谁", "问什么", "找谁"], [
        ("数据", "采集/标注", "谁的数据？问过吗？", "数据负责人"),
        ("模型", "目标/训练", "目标谁写的？怎么验？", "模型签字人"),
        ("部署", "产品/合规", "谁决定上线？", "上线决策人"),
        ("使用", "操作/复核", "有没有权限说不？", "流程负责人"),
        ("后果", "受影响者", "能不能补救？", "责任主体"),
    ], [70, 100, 240, 150], rh=34, size=10.5))
    b.append(T(60, 68 + 30 + 5 * 34 + 22, "任何一次「机器决定」出事，都可以拿这张表逐格问一遍。", 10.5, INK2, "start"))
    out("f2735_list", 680, 320, b)


# ---------------- 附 ----------------
@reg
def f2736_chrono():
    b = [title(56, 46, "两百年，十二个坐标", 17),
         sub(56, 66, "红＝思想，蓝＝技术，金＝治理。轴上间隔不等比。")]
    ax, step = axish(70, 150, 620, ["1818", "1942", "1950", "1956", "1972", "1980", "1986", "2012", "2016", "2021", "2024", "今天"])
    ups = [("弗兰肯斯坦", RED, True), ("三定律", RED, False), ("图灵", RED, True), ("达特茅斯", TEAL, False),
           ("德雷福斯", RED, True), ("中文房间", RED, False), ("反向传播", TEAL, True), ("ImageNet", TEAL, False),
           ("公平三难", GOLD, True), ("伦理建议", GOLD, False), ("分级法案", GOLD, True), ("时点", INK3, False)]
    for i, (s, c, up) in enumerate(ups):
        x = 70 + i * step
        b.append(dot(x, 150, 4, PAPER, c, 1.5))
        b.append(T(x, 126 if up else 178, s, 8.8, c, "middle", "h"))
    b.append(T(70, 226, "思想在前，技术跟上，治理最后到——而且总在事故之后。", 10.5, INK2, "start"))
    out("f2736_chrono", 680, 248, b)


if __name__ == "__main__":
    for f in FNS:
        f()
    print("共 %d 张" % len(FNS))