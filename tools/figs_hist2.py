# -*- coding: utf-8 -*-
"""figs_hist2.py — 历史中卷《历史学家怎么解释一件大事？》全部插图（f1601—f1636）"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import svgkit as _sk
from svgkit import (svg, T, line, arrow, curve, box, chip, dot, title, sub, wrap,
                    axis, axisv, grid, bracket, badge)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "hist2-kids", "assets")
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
    for i in range(len(ticks)):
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
def f1601_map():
    b = [title(56, 46, "一条线：原因 → 触发 → 反事实 → 分期 → 结构与个人 → 数字 → 比较 → 竞争", 15)]
    names = ["原因", "触发", "反事实", "分期", "结构", "数字", "比较", "竞争"]
    for i, n in enumerate(names):
        x = 34 + i * 79
        c = RED if i in (0, 1, 4) else (TEAL if i in (3, 7) else GOLD)
        b.append(box(x, 84, 66, 50, [n], CARD, c, c))
        if i < 7:
            b.append(arrow(x + 66, 109, x + 79, 109, INK3))
    b.append(T(34, 172, "八章追八个解释动作；红＝因果，蓝＝框架，金＝假设与边界。", 10.5, INK2, "start"))
    out("f1601_map", 680, 194, b)


@reg
def f1602_layers():
    b = [title(56, 46, "原因的四个层次", 17)]
    rows = [("直接原因", "有人做了什么", RED, 88), ("条件", "有这些东西在", TEAL, 146),
            ("结构", "长期的样子", GOLD, 204), ("观念", "人们怎么想", INK3, 262)]
    for n, d, c, y in rows:
        b.append(rect(70, y, 540, 46, CARD, c, 2, 1.2))
        b.append(T(100, y + 29, n, 12, c, "start", "h"))
        b.append(T(240, y + 29, d, 10.5, INK2, "start"))
    b.append(T(56, 342, "越往下越慢、越难改，也越难证；四层各管一段，不分主次。", 10.5, INK2, "start"))
    out("f1602_layers", 680, 364, b)


@reg
def f1603_chain():
    b = [title(56, 46, "因果链：往下问，原因就多", 17)]
    b.append(box(90, 92, 200, 54, ["面包为什么贵？", "收成"], CARD, RED, RED))
    b.append(arrow(190, 146, 190, 182, INK3))
    b.append(box(90, 182, 200, 54, ["收成为什么差？", "天气"], CARD, GOLD, GOLD))
    b.append(arrow(290, 210, 350, 210, INK3))
    b.append(box(350, 182, 230, 54, ["天气之外，还缺什么？", "人口 / 赋税"], CARD, TEAL, TEAL))
    b.append(T(56, 280, "每多问一层，原因就多一层；「真正原因」是切出来的，不是捡到的。", 10.5, INK2, "start"))
    out("f1603_chain", 680, 302, b)


@reg
def f1604_net():
    b = [title(56, 46, "因果的三张网", 17)]
    b.append(box(60, 92, 170, 100, ["共同作用", "A、B 缺一不可"], CARD, RED, RED))
    b.append(box(255, 92, 170, 100, ["互相加强", "A↔B 正反馈"], CARD, TEAL, TEAL))
    b.append(box(450, 92, 170, 100, ["偶然性", "那天恰好……"], CARD, GOLD, GOLD))
    b.append(T(56, 232, "历史事件往往同时落在这三张网上；只抓一张，结论就不完整。", 10.5, INK2, "start"))
    out("f1604_net", 680, 254, b)


# ---------------- 第一章 ----------------
@reg
def f1605_match():
    b = [title(56, 46, "导火索与干柴", 17)]
    b.append(box(90, 110, 150, 80, ["导火索", "定「时点」"], CARD, RED, RED))
    b.append(box(440, 110, 150, 80, ["干柴", "定「规模」"], CARD, TEAL, TEAL))
    b.append(arrow(240, 150, 320, 150, INK3))
    b.append(box(320, 120, 100, 60, ["大火"], CARD, GOLD, GOLD))
    b.append(arrow(440, 150, 420, 150, INK3))
    b.append(T(56, 236, "缺一样，火都不会大：没有火柴，干柴不动；没有干柴，火柴只闪一下。", 10.5, INK2, "start"))
    out("f1605_match", 680, 258, b)


@reg
def f1606_necessary():
    b = [title(56, 46, "三个圈：必要 / 充分 / 触发", 17)]
    b.append(dot(300, 160, 80, "none", RED, 1.8))
    b.append(dot(400, 160, 80, "none", TEAL, 1.8))
    b.append(dot(350, 230, 80, "none", GOLD, 1.8))
    b.append(T(240, 140, "必要", 11, RED, "middle", "h"))
    b.append(T(460, 140, "充分", 11, TEAL, "middle", "h"))
    b.append(T(350, 300, "触发", 11, GOLD, "middle", "h"))
    b.append(T(56, 340, "真正要看的，是三圈交叉那一小块——事件总落在那里。", 10.5, INK2, "start"))
    out("f1606_necessary", 680, 362, b)


@reg
def f1607_narrative():
    b = [title(56, 46, "叙事的引力", 17)]
    b.append(box(70, 100, 160, 70, ["有人名"], CARD, RED, RED))
    b.append(box(260, 100, 160, 70, ["有冲突"], CARD, GOLD, GOLD))
    b.append(box(450, 100, 160, 70, ["有结局"], CARD, TEAL, TEAL))
    b.append(arrow(340, 190, 340, 232, INK3))
    b.append(box(240, 232, 200, 50, ["被记住 → 被当成原因"], CARD, INK3, INK3))
    b.append(T(56, 318, "越像故事的解释，越容易被记住，也越容易被当成本质原因。", 10.5, INK2, "start"))
    out("f1607_narrative", 680, 340, b)


@reg
def f1608_counter():
    b = [title(56, 46, "反事实：改一个条件，推演结果", 17)]
    b.append(box(70, 100, 200, 80, ["现实：有 X"], CARD, TEAL, TEAL))
    b.append(box(70, 200, 200, 80, ["假设：没有 X"], CARD, RED, RED))
    b.append(arrow(270, 140, 380, 140, INK3))
    b.append(box(380, 100, 200, 80, ["结果 A"], CARD, TEAL, TEAL))
    b.append(arrow(270, 240, 380, 240, INK3))
    b.append(box(380, 200, 200, 80, ["结果 B"], CARD, RED, RED))
    b.append(T(56, 320, "A 与 B 的差距，就是 X 的「分量」。", 10.5, INK2, "start"))
    out("f1608_counter", 680, 342, b)


# ---------------- 第二章 ----------------
@reg
def f1609_weight():
    b = [title(56, 46, "称重：拆掉 X，看结果掉多少", 17)]
    b.append(dot(120, 220, 60, "none", TEAL, 1.8))
    b.append(T(120, 225, "有 X", 11, TEAL, "middle", "h"))
    b.append(dot(300, 220, 40, "none", RED, 1.8))
    b.append(T(300, 225, "无 X", 11, RED, "middle", "h"))
    b.append(arrow(380, 220, 520, 220, INK3))
    b.append(box(520, 190, 120, 60, ["掉多少"], CARD, GOLD, GOLD))
    b.append(T(56, 300, "掉得越多，X 越关键；掉得少，X 就不是「关键条件」。", 10.5, INK2, "start"))
    out("f1609_weight", 680, 322, b)


@reg
def f1610_bounds():
    b = [title(56, 46, "反事实的四条边界", 17)]
    rows = [("只改一个变量", 88), ("改动要「可能」", 146), ("其他条件不变", 204), ("结论要可检验", 262)]
    for n, y in rows:
        b.append(rect(70, y, 540, 46, CARD, LINE, 2, 1.2))
        b.append(T(100, y + 29, "·", 14, RED, "start", "h"))
        b.append(T(120, y + 29, n, 11.5, INK, "start"))
    b.append(T(56, 342, "越界一条，反事实就从「分析」掉成「小说」。", 10.5, INK2, "start"))
    out("f1610_bounds", 680, 364, b)


@reg
def f1611_pitfall():
    b = [title(56, 46, "反事实的两种坏用法", 17)]
    b.append(box(70, 100, 250, 110, ["后见之明", "用已知结果评判当时"], CARD, RED, RED))
    b.append(box(360, 100, 250, 110, ["把假设当结论", "推理冒充证据"], CARD, GOLD, GOLD))
    b.append(T(56, 240, "两种坏用法的共同点：把「推演」当成「证明」。", 10.5, INK2, "start"))
    out("f1611_pitfall", 680, 262, b)


@reg
def f1612_period():
    b = [title(56, 46, "分期：同一段过去，几种切法", 17)]
    b.append(line(80, 130, 600, 130, INK2, 1.5, marker="ar"))
    b.append(T(80, 110, "朝代", 10.5, RED, "start", "h"))
    for i, n in enumerate(["隋", "唐", "宋", "元", "明", "清"]):
        b.append(T(120 + i * 80, 160, n, 10, INK2, "middle"))
    b.append(line(80, 210, 600, 210, INK2, 1.5, marker="ar"))
    b.append(T(80, 190, "制度", 10.5, TEAL, "start", "h"))
    for i, n in enumerate(["门阀", "科第", "军制变", "近代"]):
        b.append(T(150 + i * 120, 240, n, 10, INK2, "middle"))
    b.append(T(56, 290, "同一张图，切法不同，段落不同——切法本身就是一种解释。", 10.5, INK2, "start"))
    out("f1612_period", 680, 312, b)


# ---------------- 第三章 ----------------
@reg
def f1613_lines():
    b = [title(56, 46, "四把刀，切同一段历史", 17)]
    cols = [("朝代", RED, 60), ("制度", TEAL, 200), ("经济", GOLD, 340), ("观念", INK3, 480)]
    for n, c, x in cols:
        b.append(rect(x, 90, 120, 160, CARD, c, 3, 1.2))
        b.append(T(x + 60, 118, n, 11.5, c, "middle", "h"))
        for i in range(4):
            b.append(line(x + 20, 150 + i * 26, x + 100, 150 + i * 26, LINE, 1))
    b.append(T(56, 282, "刀不同，切出来的段落也不同；没有「唯一正确」的切法。", 10.5, INK2, "start"))
    out("f1613_lines", 680, 304, b)


@reg
def f1614_frames():
    b = [title(56, 46, "两种问法：衰落，还是转型？", 17)]
    b.append(box(70, 100, 250, 100, ["问法一", "为什么衰落了？"], CARD, RED, RED))
    b.append(box(360, 100, 250, 100, ["问法二", "新的是什么？"], CARD, TEAL, TEAL))
    b.append(T(56, 230, "框架一变，注意力一变，结论跟着变。", 10.5, INK2, "start"))
    out("f1614_frames", 680, 252, b)


@reg
def f1615_person_structure():
    b = [title(56, 46, "两种解释：个人与结构", 17)]
    b.append(box(70, 100, 240, 120, ["个人视角", "关键时刻的选择"], CARD, RED, RED))
    b.append(box(370, 100, 240, 120, ["结构视角", "长期条件与趋势"], CARD, TEAL, TEAL))
    b.append(T(56, 250, "一个看「谁做了什么」，一个看「条件允不允许」。", 10.5, INK2, "start"))
    out("f1615_person_structure", 680, 272, b)


@reg
def f1616_evidence():
    b = [title(56, 46, "两种证据", 17)]
    b.append(box(60, 100, 260, 110, ["个人视角的证据", "命令、日记、会议记录"], CARD, RED, RED))
    b.append(box(360, 100, 260, 110, ["结构视角的证据", "统计数、制度条文、趋势"], CARD, TEAL, TEAL))
    b.append(T(56, 240, "两边都有材料——争的不是「有没有证据」，是「哪层更算数」。", 10.5, INK2, "start"))
    out("f1616_evidence", 680, 262, b)


# ---------------- 第四章 ----------------
@reg
def f1617_bed():
    b = [title(56, 46, "河床与水：结构画河道，个人推水流", 17)]
    b.append(poly([(80, 140), (140, 200), (300, 220), (520, 200), (600, 140)], None, TEAL, 2))
    b.append(poly([(80, 140), (140, 200), (300, 220), (520, 200), (600, 140), (600, 230), (80, 230)], SOFT, None, 1))
    b.append(polyline([(140, 196), (260, 206), (380, 210), (520, 198)], TEAL, 2.4))
    b.append(T(340, 246, "河道 = 结构", 10.5, TEAL, "middle", "h"))
    b.append(T(56, 288, "河床决定水往哪流；哪一瓢先冲过去，是偶然的。", 10.5, INK2, "start"))
    out("f1617_bed", 680, 310, b)


@reg
def f1618_names():
    b = [title(56, 46, "有名与无名", 17)]
    b.append(box(70, 90, 180, 90, ["指挥者", "被记住"], CARD, RED, RED))
    b.append(box(280, 90, 330, 90, ["造船 / 海图 / 补给 / 水兵", "没名字"], CARD, INK3, INK3))
    b.append(T(56, 208, "战功记在一个人账上，背后是一整条没有名字的生产线。", 10.5, INK2, "start"))
    out("f1618_names", 680, 230, b)


@reg
def f1619_quant():
    b = [title(56, 46, "量化的三种活", 17)]
    b.append(box(70, 100, 160, 90, ["数清楚", "最稳"], CARD, TEAL, TEAL))
    b.append(box(260, 100, 160, 90, ["算关系", "进一步"], CARD, GOLD, GOLD))
    b.append(box(450, 100, 160, 90, ["做反事实", "最险"], CARD, RED, RED))
    b.append(T(56, 218, "越往上，越依赖假设；假设越多，越容易被推倒。", 10.5, INK2, "start"))
    out("f1619_quant", 680, 240, b)


# ---------------- 第五章 ----------------
@reg
def f1620_three():
    b = [title(56, 46, "量化三档：描述 → 相关 → 反事实", 17)]
    for i, (n, c, y) in enumerate([("描述", TEAL, 100), ("相关", GOLD, 170), ("反事实", RED, 240)]):
        b.append(rect(120, y, 440, 50, CARD, c, 2, 1.2))
        b.append(T(150, y + 30, n, 11.5, c, "start", "h"))
    b.append(T(56, 316, "三档都要做，但要知道自己在哪一档。", 10.5, INK2, "start"))
    out("f1620_three", 680, 338, b)


@reg
def f1621_pitfall():
    b = [title(56, 46, "数字的三个软肋", 17)]
    b.append(box(60, 92, 170, 100, ["谁数的", "征税≠普查"], CARD, RED, RED))
    b.append(box(255, 92, 170, 100, ["口径变没变", "两把尺子"], CARD, TEAL, TEAL))
    b.append(box(450, 92, 170, 100, ["空白算不算零", "没被记 ≠ 没有"], CARD, GOLD, GOLD))
    b.append(T(56, 232, "读历史统计，先问「怎么算的」，再问「想说明什么」。", 10.5, INK2, "start"))
    out("f1621_pitfall", 680, 254, b)


@reg
def f1622_corr():
    b = [title(56, 46, "相关 ≠ 因果", 17)]
    b.append(box(70, 100, 140, 70, ["A"], CARD, RED, RED))
    b.append(box(470, 100, 140, 70, ["B"], CARD, TEAL, TEAL))
    b.append(box(270, 100, 140, 70, ["C"], CARD, GOLD, GOLD))
    b.append(arrow(210, 120, 270, 120, INK3))
    b.append(arrow(410, 120, 470, 120, INK3))
    b.append(curve(340, 170, 340, 210, 340, 210, LINE, 1.4, "4 4"))
    b.append(T(56, 250, "A、B 一起动，可能是 A→B、B→A，也可能有 C 同时影响两者。", 10.5, INK2, "start"))
    out("f1622_corr", 680, 272, b)


# ---------------- 第六章 ----------------
@reg
def f1623_compare():
    b = [title(56, 46, "比较的两种问法", 17)]
    b.append(box(70, 100, 250, 100, ["「为什么这里没有 X」", "默认 X 是常态"], CARD, RED, RED))
    b.append(box(360, 100, 250, 100, ["「为什么那里有 X」", "需要解释特殊性"], CARD, TEAL, TEAL))
    b.append(T(56, 230, "同一个现象，问法一换，答案方向就换了。", 10.5, INK2, "start"))
    out("f1623_compare", 680, 252, b)


@reg
def f1624_pitfalls():
    b = [title(56, 46, "缺席问题的三个坑", 17)]
    b.append(box(60, 92, 180, 100, ["默认基准", "「本该有」是谁定的"], CARD, RED, RED))
    b.append(box(250, 92, 180, 100, ["结果导向", "先知结果再找缺"], CARD, GOLD, GOLD))
    b.append(box(440, 92, 180, 100, ["不同当落后", "两条路≠一个赛跑"], CARD, TEAL, TEAL))
    b.append(T(56, 232, "先问「为什么那里有」，再问「为什么这里没有」。", 10.5, INK2, "start"))
    out("f1624_pitfalls", 680, 254, b)


@reg
def f1625_method():
    b = [title(56, 46, "比较四步", 17)]
    steps = [("选对象", 60, RED), ("定指标", 200, TEAL), ("列条件", 340, GOLD), ("认起跑线", 480, INK3)]
    for i, (n, x, c) in enumerate(steps):
        b.append(box(x, 100, 120, 60, [n], CARD, c, c))
        if i < 3:
            b.append(arrow(x + 120, 130, x + 140, 130, INK3))
    b.append(T(60, 206, "四步都走完，比较才有信息量。", 10.5, INK2, "start"))
    out("f1625_method", 680, 228, b)


@reg
def f1626_great():
    b = [title(56, 46, "「大分流」的争论", 17)]
    b.append(box(70, 100, 250, 120, ["一派", "18 世纪两边差不多，分流在 19 世纪"], CARD, TEAL, TEAL))
    b.append(box(360, 100, 250, 120, ["另一派", "更早就分开了"], CARD, RED, RED))
    b.append(T(56, 252, "分歧不在「有没有证据」，在「哪个时点、哪项指标算数」。", 10.5, INK2, "start"))
    out("f1626_great", 680, 274, b)


# ---------------- 第七章 ----------------
@reg
def f1627_arena():
    b = [title(56, 46, "擂台：不是谁对谁错", 17)]
    b.append(rect(70, 100, 250, 120, CARD, RED, 3, 1.4))
    b.append(T(195, 130, "解释 A", 12, RED, "middle", "h"))
    for i, s in enumerate(["覆盖这一段", "却处理不好那一段"]):
        b.append(T(90, 162 + i * 24, "· " + s, 10, INK2, "start"))
    b.append(rect(360, 100, 250, 120, CARD, TEAL, 3, 1.4))
    b.append(T(485, 130, "解释 B", 12, TEAL, "middle", "h"))
    for i, s in enumerate(["覆盖那一段", "却处理不好这一段"]):
        b.append(T(380, 162 + i * 24, "· " + s, 10, INK2, "start"))
    b.append(T(56, 252, "两网覆盖不同区域；先看谁管哪一段。", 10.5, INK2, "start"))
    out("f1627_arena", 680, 274, b)


@reg
def f1628_rulers():
    b = [title(56, 46, "五把尺子", 17)]
    names = ["覆盖面", "简洁", "可检验", "反例", "竞争性"]
    for i, n in enumerate(names):
        x = 60 + i * 120
        b.append(box(x, 100, 100, 80, [n], CARD, TEAL if i % 2 == 0 else GOLD, TEAL if i % 2 == 0 else GOLD))
    b.append(T(56, 214, "没有一把能一票通过；要用一起用，看总分。", 10.5, INK2, "start"))
    out("f1628_rulers", 680, 236, b)


@reg
def f1629_fork():
    b = [title(56, 46, "分叉点：往下的材料才分得出高下", 17)]
    b.append(dot(340, 96, 8, CARD, INK2, 1.6))
    b.append(T(340, 78, "两种解释都同意", 10, INK3))
    b.append(line(340, 100, 220, 150, INK3, 1.4))
    b.append(line(340, 100, 460, 150, INK3, 1.4))
    b.append(dot(220, 158, 7, CARD, RED, 1.6))
    b.append(dot(460, 158, 7, CARD, TEAL, 1.6))
    b.append(T(220, 186, "解释 A", 10.5, RED, "middle", "h"))
    b.append(T(460, 186, "解释 B", 10.5, TEAL, "middle", "h"))
    b.append(T(56, 232, "分歧点上的材料，比共识材料更有价值。", 10.5, INK2, "start"))
    out("f1629_fork", 680, 254, b)


@reg
def f1630_coexist():
    b = [title(56, 46, "并存：A 管一段，B 管一段", 17)]
    b.append(rect(70, 100, 520, 40, CARD, RED, 2, 1.2))
    b.append(T(330, 126, "A 解释覆盖", 10.5, RED, "middle"))
    b.append(rect(70, 148, 520, 40, CARD, TEAL, 2, 1.2))
    b.append(T(330, 174, "B 解释覆盖", 10.5, TEAL, "middle"))
    b.append(rect(230, 196, 200, 40, "none", INK3, 2, 1.2, "4 4"))
    b.append(T(330, 222, "尚无定论", 10, INK3, "middle"))
    b.append(T(56, 268, "并存不是和稀泥：各管一段，边界要标清。", 10.5, INK2, "start"))
    out("f1630_coexist", 680, 290, b)


# ---------------- 第八章 ----------------
@reg
def f1631_give():
    b = [title(56, 46, "历史中能给你的：三个动作、两条边界", 17)]
    b.append(rect(60, 84, 270, 150, CARD, TEAL, 3, 1.4))
    b.append(T(195, 110, "可以带走", 12, TEAL, "middle", "h"))
    for i, s in enumerate(["拆原因", "摆对手", "标边界"]):
        b.append(T(80, 144 + i * 28, "· " + s, 10.5, INK2, "start"))
    b.append(rect(350, 84, 270, 150, CARD, RED, 3, 1.4))
    b.append(T(485, 110, "别向它要", 12, RED, "middle", "h"))
    for i, s in enumerate(["唯一答案", "「历史早已证明」", "无主的因果"]):
        b.append(T(370, 144 + i * 28, "· " + s, 10.5, INK2, "start"))
    b.append(T(60, 266, "解释没有唯一，但有更好更差。", 11, INK, "start", "h"))
    out("f1631_give", 680, 288, b)


# ---------------- 附 ----------------
@reg
def f1632_chrono():
    b = [title(56, 46, "解释手艺的坐标", 17),
         sub(56, 66, "红＝叙事，蓝＝方法，金＝比较。轴上间隔不等比。")]
    ax, step = axish(70, 140, 620, ["前150", "1824", "1857", "1870s", "1918", "1929", "1964", "1976", "1979", "2000", "2010s", "今天"])
    ups = [("循环论", RED, True), ("兰克", TEAL, False), ("文化史", RED, True), ("专业史", TEAL, False),
           ("没落", RED, True), ("年鉴", TEAL, False), ("计量", TEAL, True), ("微观", RED, False),
           ("叙事复兴", RED, True), ("大分流", GOLD, False), ("数字人文", GOLD, True), ("时点", INK3, False)]
    for i, (s, c, up) in enumerate(ups):
        x = 70 + i * step
        b.append(dot(x, 140, 4, PAPER, c, 1.5))
        b.append(T(x, 116 if up else 168, s, 8.8, c, "middle", "h"))
    b.append(T(70, 210, "方法几次转向：叙事 → 科学化 → 结构性 → 叙事回归 → 数字与全球。", 10, INK2, "start"))
    out("f1632_chrono", 680, 232, b)



# ---------------- 补充：序 2 / 一 4 / 二 4 / 四 4 ----------------
@reg
def f1633_order():
    b = [title(56, 46, "同一批材料，四种排序", 17)]
    b.append(box(70, 96, 540, 44, ["按时间近：导火索在前"], CARD, RED, RED))
    b.append(box(70, 152, 540, 44, ["按影响大：结构性因素在前"], CARD, TEAL, TEAL))
    b.append(box(70, 208, 540, 44, ["按可改变：决策与选择在前"], CARD, GOLD, GOLD))
    b.append(box(70, 264, 540, 44, ["按解释力：能覆盖最多材料者在前"], CARD, INK3, INK3))
    b.append(T(56, 344, "排序标准不同，「主因」就不同；先问标准，再问答案。", 10.5, INK2, "start"))
    out("f1633_order", 680, 366, b)


@reg
def f1634_sort():
    b = [title(56, 46, "原因排序的三种结果", 17)]
    b.append(tbl(60, 84, ["标准", "选出的主因", "代价"], [
        ("时间最近", "导火索", "解释不了规模"),
        ("影响最大", "结构因素", "解释不了时点"),
        ("最能指导", "决策选择", "容易变替罪羊"),
    ], [140, 160, 200], rh=32, hh=30, size=11))
    b.append(T(60, 250, "三条标准都是正当的，代价不同。", 10.5, INK2, "start"))
    out("f1634_sort", 680, 272, b)


@reg
def f1635_necessary():
    b = [title(56, 46, "「真正原因」要过三问", 17)]
    b.append(box(70, 100, 250, 70, ["① 说的是哪种条件？"], CARD, RED, RED))
    b.append(box(70, 186, 250, 70, ["② 有没有混淆规模与时点？"], CARD, TEAL, TEAL))
    b.append(box(70, 272, 250, 70, ["③ 排序标准是什么？"], CARD, GOLD, GOLD))
    b.append(box(380, 150, 230, 150, ["三问都过", "才配叫「解释」"], CARD, INK3, INK3))
    b.append(T(56, 372, "三问有一问答不上，这条「原因」就只是「一条线索」。", 10.5, INK2, "start"))
    out("f1635_necessary", 680, 394, b)


@reg
def f1636_period_choice():
    b = [title(56, 46, "选一把尺子，等于选一个问题", 17)]
    b.append(box(70, 96, 170, 70, ["朝代尺"], CARD, RED, RED))
    b.append(box(255, 96, 170, 70, ["制度尺"], CARD, TEAL, TEAL))
    b.append(box(440, 96, 170, 70, ["观念尺"], CARD, GOLD, GOLD))
    b.append(T(70, 200, "→ 问「政权怎么换」", 10.5, RED, "start"))
    b.append(T(255, 200, "→ 问「规则怎么变」", 10.5, TEAL, "start"))
    b.append(T(440, 200, "→ 问「人怎么想」", 10.5, GOLD, "start"))
    b.append(T(56, 246, "尺子不是「对错」，是「问法」；问法不同，材料也跟着不同。", 10.5, INK2, "start"))
    out("f1636_period_choice", 680, 268, b)


if __name__ == "__main__":
    for f in FNS:
        f()
    print("共 %d 张" % len(FNS))