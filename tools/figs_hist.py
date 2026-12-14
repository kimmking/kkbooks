# -*- coding: utf-8 -*-
"""figs_hist.py — 历史卷《你怎么知道唐朝发生过什么？》全部插图（f1301—f1336）"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import svgkit as _sk
from svgkit import (svg, T, line, arrow, curve, box, chip, dot, title, sub, wrap,
                    axis, axisv, grid, bracket, badge)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "hist-kids", "assets")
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


def tbl(x, y, cols, rows, cw, rh=26, hh=30, size=12, col=None):
    """表：cols 表头，rows 二维，cw 每列宽。"""
    col = col or TEAL
    o = [rect(x, y, sum(cw), hh, SOFT, LINE)]
    cx = x
    for i, c in enumerate(cols):
        o.append(T(cx + cw[i] / 2, y + hh / 2 + 4.5, c, size, col, "middle", "h"))
        cx += cw[i]
    for j, r in enumerate(rows):
        yy = y + hh + j * rh
        if j % 2 == 1:
            o.append(rect(x, yy, sum(cw), rh, "#faf6ea", "none", 0))
        o.append(line(x, yy + rh, x + sum(cw), yy + rh, LINE, 0.8))
        cx = x
        for i, c in enumerate(r):
            o.append(T(cx + cw[i] / 2, yy + rh / 2 + 4.5, c, size - 0.5, INK2))
            cx += cw[i]
    o.append(rect(x, y, sum(cw), hh + len(rows) * rh, "none", LINE))
    return "\n".join(o)


def tl(x0, y, x1, pts, size=11):
    """时间轴：pts=[(位置比例, 上/下文字, 标签)]"""
    o = [line(x0, y, x1, y, INK2, 1.4, marker="ar")]
    for i, (p, up, lab) in enumerate(pts):
        xx = x0 + (x1 - x0) * p
        o.append(dot(xx, y, 4, PAPER, RED, 1.6))
        o.append(T(xx, y - 10 if up else y + 18, lab, size, RED if up else TEAL, "middle", "h"))
    return "\n".join(o)


# ---------------- 序 ----------------
def f1301_three():
    b = [title(56, 50, "一片竹简，怎么变成一本史书", 19),
         sub(56, 72, "全书图腾：材料 → 记录 → 编订。每过一道手，都能丢东西，也能留下证据。")]
    xs = [(70, "材料", "竹简 / 器物 / 墓志", RED),
          (250, "记录", "史官 / 私人 / 档案", TEAL),
          (430, "编订", "纪传 / 编年 / 断代", GOLD)]
    for x, h1, h2, c in xs:
        b.append(rect(x, 110, 160, 96, CARD, c, 3, 1.6))
        b.append(T(x + 80, 142, h1, 16, c, "middle", "h"))
        b.append(T(x + 80, 172, h2, 11.5, INK3))
    b.append(arrow(232, 158, 246, 158, INK3, 1.6))
    b.append(arrow(412, 158, 426, 158, INK3, 1.6))
    b.append(T(76, 240, "每过一道手，都可能：删、改、抄错、佚失", 12, INK2, "start"))
    b.append(T(76, 262, "所以「史书上写着」只是起点，不是结论。", 12, RED, "start", "h"))
    b.append(line(70, 282, 610, 282, LINE, 0.8))
    b.append(T(70, 306, "这本书只做一件事：给每一个「书上写着」标一个可靠度。", 12.5, INK2, "start"))
    out("f1301_three", 680, 330, b)


def f1302_map():
    b = [title(56, 46, "八章：一条链，三种颜色", 18),
         sub(56, 66, "红＝证据（怎么知道）　青＝叙事（谁在讲）　金＝边界（不知道的部分）")]
    rows = [("一", "谁在写", "青"), ("二", "实物能说多少", "红"), ("三", "三种说法", "红"),
            ("四", "数字可疑", "红"), ("五", "少掉的人", "金"), ("六", "时间怎么排", "青"),
            ("七", "会不会重演", "金"), ("八", "谁的历史", "金")]
    for i, (n, t, c) in enumerate(rows):
        x = 60 + (i % 4) * 152
        y = 100 + (i // 4) * 84
        col = {"红": RED, "青": TEAL, "金": GOLD}[c]
        b.append(rect(x, y, 136, 62, CARD, col, 3, 1.6))
        b.append(badge(x + 22, y + 22, n, col, 11, 11))
        b.append(T(x + 40, y + 27, t, 12.5, INK, "start", "h"))
    b.append(T(60, 274, "顺序不是历史顺序，是「从材料到判断」的顺序。", 11.5, INK3, "start"))
    out("f1302_map", 680, 296, b)


# ---------------- 一 谁在写 ----------------
def f1303_who():
    b = [title(56, 50, "四种记录者，四种位置", 19),
         sub(56, 72, "同一件事，坐在哪儿决定了能看见什么、敢写什么。")]
    items = [("史官", "在朝，按制度记\n受「不虚美不隐恶」约束", RED),
             ("私人", "在野，随笔记\n更敢写，也更偏", TEAL),
             ("档案", "在衙门，为办事记\n数字最细，视角最窄", GOLD),
             ("碑刻", "在墓前/路口，给公众看\n只写体面话", INK3)]
    for i, (h1, h2, c) in enumerate(items):
        x = 60 + (i % 2) * 300
        y = 104 + (i // 2) * 104
        b.append(rect(x, y, 280, 88, CARD, c, 3, 1.4))
        b.append(T(x + 18, y + 26, h1, 14, c, "start", "h"))
        for j, ln in enumerate(h2.split("\n")):
            b.append(T(x + 18, y + 48 + j * 18, ln, 11.5, INK2, "start"))
    out("f1303_who", 680, 320, b)


def f1304_chain():
    b = [title(56, 48, "一道诏令，怎么传到我们手里", 19),
         sub(56, 68, "每一层都留下痕迹，也都能动手脚。")]
    lay = [("起居注", "当场记，一般不公开", 470, 92),
           ("实录", "新朝开局时编前朝", 370, 122),
           ("正史", "再隔几十年定稿", 270, 152)]
    for i, (nm, d, w, x) in enumerate(lay):
        y = 108 + i * 74
        b.append(rect(x, y, w, 56, CARD, [RED, TEAL, GOLD][i], 3, 1.5))
        b.append(T(x + 18, y + 24, nm, 13.5, [RED, TEAL, GOLD][i], "start", "h"))
        b.append(T(x + 18, y + 43, d, 11, INK3, "start"))
        if i < 2:
            b.append(arrow(x + 30, y + 56, x - 40, y + 74, INK3, 1.4))
    b.append(T(60, 344, "越往后，材料越全，也越经过筛选——「全」和「真」不是一回事。", 12, INK2, "start"))
    out("f1304_chain", 680, 366, b)


def f1305_two():
    b = [title(56, 48, "同一天，两种记法", 19),
         sub(56, 68, "不是谁撒谎，是位置不同、目标不同。")]
    b.append(tbl(56, 88, ["", "甲书", "乙书"], [
        ["事由", "奉诏讨逆", "被迫起兵"],
        ["兵力", "十万", "数千"],
        ["结果", "克之", "城陷"],
        ["死者", "不载", "数千人"],
    ], [92, 240, 240], rh=30, size=11.5))
    b.append(T(56, 300, "四行里没有一句是编的——但两段话给人的印象完全不同。", 12, INK2, "start"))
    b.append(T(56, 322, "读史第一课：先看这段是谁、在什么位置上写的。", 12, RED, "start", "h"))
    out("f1305_two", 680, 344, b)


def f1306_motive():
    b = [title(56, 48, "写的人想要什么", 19),
         sub(56, 68, "动机不一定是坏心：表功、辩护、劝谏、留名，都会改笔。")]
    b.append(tbl(56, 92, ["动机", "典型动作", "留下的破绽"], [
        ["表功", "夸大己方、缩小损失", "数字前后不一致"],
        ["辩护", "把决定写成被迫", "同一事两处矛盾"],
        ["劝谏", "借古讽今、加重后果", "因果太整齐"],
        ["留名", "只写体面事", "细节空、套话多"],
    ], [110, 210, 210], rh=30, size=11.5))
    b.append(T(56, 268, "破绽不是罪证，是提示：这一段要另找材料核。", 12, TEAL, "start", "h"))
    out("f1306_motive", 680, 290, b)


# ---------------- 二 实物 ----------------
def f1307_three_kind():
    b = [title(56, 48, "三类材料，各能回答什么", 19),
         sub(56, 68, "文字说「谁想干什么」，实物说「实际发生了什么」，口述说「人怎么记得」。")]
    b.append(tbl(56, 92, ["材料", "强项", "弱项"], [
        ["文字", "意图、制度、人名", "易改、易佚、易美化"],
        ["实物", "年代、工艺、数量", "不说话，解释靠人"],
        ["口述", "感受、细节、民间记忆", "会变形，时间越久越糊"],
    ], [90, 240, 240], rh=34, size=11.5))
    b.append(T(56, 238, "三者对得上，结论才站得住；只有一种，就只能说「可能」。", 12, RED, "start", "h"))
    out("f1307_three_kind", 680, 262, b)


def f1308_slip():
    b = [title(56, 48, "一片竹简能说多少话", 19),
         sub(56, 68, "它一般不告诉你「为什么」，但它能告诉你「确实有这件事」。")]
    b.append(rect(180, 96, 130, 190, "#f7f1e0", "#b9a887", 1, 1.6))
    for i in range(9):
        b.append(line(196, 118 + i * 18, 294, 118 + i * 18, "#ddd0b4", 0.8))
    for i in range(6):
        b.append(T(245, 132 + i * 18, "日月朔　甲子", 9.5, "#9a8b6d"))
    b.append(T(245, 264, "（示意）", 10, INK3))
    b.append(T(340, 116, "能回答", 12.5, TEAL, "start", "h"))
    for i, s in enumerate(["某年某月发生了某事", "有哪些官职、地名", "赋税、户籍的数字", "当时的用字与书法"]):
        b.append(T(340, 138 + i * 22, "· " + s, 11.5, INK2, "start"))
    b.append(T(340, 250, "不能回答", 12.5, RED, "start", "h"))
    for i, s in enumerate(["为什么这么做", "当事人怎么想"]):
        b.append(T(340, 272 + i * 22, "· " + s, 11.5, INK2, "start"))
    out("f1308_slip", 680, 310, b)


def f1309_strata():
    b = [title(56, 48, "地层：谁压在谁上面", 19),
         sub(56, 68, "考古断代的第一条铁律：没被扰动过的堆积，下面的早、上面的晚。")]
    for i in range(5):
        y = 250 - i * 32
        cols = [SOFT, "#eee4cd", "#e8dfc6", "#e2d8bd", "#dcd0b2"]
        b.append(rect(90, y, 300, 32, cols[i], "#c9bfa5", 0, 1))
        b.append(T(104, y + 21, ["表土（扰动）", "晚期堆积", "含瓷片", "含陶片、灰坑", "生土"][i], 11, INK2, "start"))
    b.append(T(84, 104, "晚", 11, INK3, "end"))
    b.append(T(84, 268, "早", 11, INK3, "end"))
    b.append(T(420, 120, "被挖破的地层", 12, RED, "start", "h"))
    b.append(T(420, 142, "＝ 有晚期活动，", 11.5, INK2, "start"))
    b.append(T(420, 160, "　 这一段的年代", 11.5, INK2, "start"))
    b.append(T(420, 178, "　 只能定上限。", 11.5, INK2, "start"))
    b.append(T(420, 214, "层位不乱，才谈得上", 11.5, TEAL, "start", "h"))
    b.append(T(420, 232, "「同出即同时」。", 11.5, TEAL, "start"))
    out("f1309_strata", 680, 308, b)


def f1310_c14():
    b = [title(56, 48, "碳十四：能测什么，测不了什么", 19),
         sub(56, 68, "半衰期 5,730 年；大约 5 万年以外就不灵了。")]
    b.append(axis(90, 250, 600, [90, 190, 290, 390, 490, 590],
                  ["现在", "1 万年", "2 万年", "3 万年", "4 万年", "5 万年"], above=False))
    pts = []
    for i in range(61):
        t = i / 60
        x = 90 + t * 500
        y = 100 + 140 * (1 - 0.5 ** (t * 8.5)) if False else 100 + 140 * (1 - 2 ** (-t * 8.5))
        pts.append((x, y))
    b.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="2"/>'
             % (" ".join("%.1f,%.1f" % p for p in pts), RED))
    b.append(T(300, 128, "剩余比例", 11.5, RED, "start", "h"))
    b.append(line(470, 96, 470, 254, INK3, 1.2, "4 3"))
    b.append(T(474, 110, "约 4 万年后", 11, INK3, "start"))
    b.append(T(474, 128, "误差大到没法用", 11, INK3, "start"))
    b.append(T(90, 296, "它给的是「距今多少年」的区间，不是一个精确的年份。", 11.5, INK2, "start"))
    b.append(T(90, 316, "要落到具体哪一年，还得靠文献、器型、钱币、年号。", 11.5, TEAL, "start", "h"))
    out("f1310_c14", 680, 338, b)


# ---------------- 三 三种说法 ----------------
def f1311_cross():
    b = [title(56, 46, "同一件事，三本书", 18),
         sub(56, 66, "大体一致、细节不同——这是最常见的状态。")]
    b.append(tbl(56, 86, ["", "甲", "乙", "丙"], [
        ["时间", "六月", "六月", "七月"],
        ["地点", "宫城北门", "玄武门", "北门"],
        ["主谋", "一人", "两人", "不载"],
        ["结果", "事成", "事成", "事成"],
        ["后续", "大赦", "大赦", "不载"],
    ], [86, 150, 150, 150], rh=30, size=11.5))
    b.append(T(56, 296, "一致的部分可以放心用；不一致的部分，正是要追的地方。", 12, RED, "start", "h"))
    b.append(T(56, 318, "「都有」不等于「都对」，「不同」也不等于「有人撒谎」。", 11.5, INK3, "start"))
    out("f1311_cross", 680, 340, b)


def f1312_four():
    b = [title(56, 48, "两份材料打架，先问四个问题", 19),
         sub(56, 68, "顺序很重要：先问来源，再问独立性，然后问动机，最后找旁证。")]
    qs = [("一", "谁更近？", "时间近、地点近的一方，通常更可靠", RED),
          ("二", "谁独立？", "两条独立来源一致，价值远大于互相抄的两条", TEAL),
          ("三", "谁有动机？", "得利的一方，叙述要打折", GOLD),
          ("四", "有旁证吗？", "实物、第三方记录能侧面支持哪一边", INK3)]
    for i, (n, q, d, c) in enumerate(qs):
        y = 100 + i * 62
        b.append(badge(72, y + 10, n, c, 12, 11))
        b.append(T(96, y + 15, q, 13.5, c, "start", "h"))
        b.append(T(96, y + 38, d, 11.5, INK2, "start"))
    b.append(T(56, 372, "四个问题都过了，才轮到「我相信哪个」。", 12, INK2, "start"))
    out("f1312_four", 680, 394, b)


def f1313_single():
    b = [title(56, 48, "孤证为什么不能定案", 19),
         sub(56, 68, "不是不信它，是没法检验它。")]
    b.append(rect(70, 96, 170, 130, CARD, INK3, 3, 1.2, "dash"))
    b.append(T(155, 128, "一条材料", 13, INK2, "middle", "h"))
    b.append(T(155, 154, "只能自证", 11.5, INK3))
    b.append(T(155, 176, "错和对都看不出来", 11.5, INK3))
    b.append(rect(300, 96, 170, 130, CARD, TEAL, 3, 1.4))
    b.append(T(385, 128, "三条独立材料", 13, TEAL, "middle", "h"))
    b.append(T(385, 154, "互相对得上", 11.5, INK2))
    b.append(T(385, 176, "错的概率相乘", 11.5, INK2))
    b.append(rect(530, 96, 110, 130, CARD, RED, 3, 1.4))
    b.append(T(585, 128, "结论", 13, RED, "middle", "h"))
    b.append(T(585, 154, "可以说", 11.5, INK2))
    b.append(T(585, 176, "「很可能」", 11.5, INK2))
    b.append(T(56, 262, "孤证不立，不是说它一定错，是说它「不可检验」。", 12, INK2, "start"))
    b.append(T(56, 284, "可检验，比「听起来有道理」重要得多。", 12, RED, "start", "h"))
    out("f1313_single", 680, 306, b)


def f1314_forgery():
    b = [title(56, 48, "伪造的书，也有用处", 19),
         sub(56, 68, "假的东西不会凭空出现——它一定反映了造它的那个时代。")]
    b.append(tbl(56, 90, ["问法", "能得到的答案"], [
        ["它讲的事是真的吗", "通常不能，除非另有旁证"],
        ["它是什么时候造的", "能——用纸、字、避讳、内容"],
        ["为什么要造", "能——反映当时的争论与需求"],
        ["它被谁相信过", "能——看它被引用、抄录的次数"],
    ], [220, 340], rh=32, size=11.5))
    b.append(T(56, 264, "辨伪的目的，不是把材料扔掉，是把它放回正确的位置。", 12, TEAL, "start", "h"))
    out("f1314_forgery", 680, 286, b)


# ---------------- 四 数字 ----------------
def f1315_number():
    b = [title(56, 48, "史书里的数，三种常见变形", 19),
         sub(56, 68, "不是造假，多半是习惯：整数、夸胜、单位不一。")]
    items = [("取整", "「十余万」常是 8—12 万", "看有没有第二个数可以比"),
             ("夸胜", "战果按「应该」写，不按「数」写", "看敌方记载与后勤"),
             ("单位变", "亩、石、里，各朝不一样", "必须换算，不能直接比")]
    for i, (h1, h2, h3) in enumerate(items):
        y = 96 + i * 76
        b.append(rect(60, y, 560, 62, CARD, LINE, 3, 1))
        b.append(T(78, y + 26, h1, 13, RED, "start", "h"))
        b.append(T(78, y + 47, h2, 11.5, INK2, "start"))
        b.append(T(430, y + 26, "怎么查", 11, INK3, "start"))
        b.append(T(430, y + 47, h3, 10.5, INK3, "start"))
    b.append(T(60, 340, "一个数能不能用，取决于它跟哪个数比。", 12, TEAL, "start", "h"))
    out("f1315_number", 680, 362, b)


def f1316_pop():
    b = [title(56, 48, "人口曲线上的三个坑", 19),
         sub(56, 68, "户籍数不等于人口数：逃户、隐户、依附民，都不在册。")]
    b.append(axis(90, 250, 600, [90, 200, 310, 420, 530],
                  ["2 年", "1578", "1685", "1790", "1850"], above=False))
    pts = [(90, 200), (200, 190), (310, 150), (420, 110), (530, 96)]
    b.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="2"/>'
             % (" ".join("%d,%d" % p for p in pts), TEAL))
    for x, y in pts:
        b.append(dot(x, y, 4, PAPER, TEAL, 1.6))
    b.append(T(96, 190, "册籍口径变", 10.5, RED, "start"))
    b.append(T(316, 142, "摊丁入亩", 10.5, RED, "start"))
    b.append(T(424, 102, "统计口径扩", 10.5, RED, "start"))
    b.append(T(90, 284, "曲线陡升，可能只是「登记的人变多了」，不是「生的人变多了」。", 11.5, INK2, "start"))
    out("f1316_pop", 680, 306, b)


def f1317_unit():
    b = [title(56, 48, "一亩不是一亩", 19),
         sub(56, 68, "同一个字，不同朝代差好几倍——不换算就没法比。")]
    b.append(tbl(56, 92, ["单位", "大致变化", "直接用会怎样"], [
        ["亩", "历代亩制不同，差到数倍", "产量对比全错"],
        ["石 / 斗", "容量与重量两套系统", "赋税数额对不上"],
        ["里", "历代里长不同", "行军速度算不出来"],
        ["尺", "秦汉尺与今尺差约 1/4", "器物尺寸误判"],
    ], [100, 250, 210], rh=32, size=11.5))
    b.append(T(56, 268, "读古代数字的第一动作：先问「这是哪一套单位」。", 12, RED, "start", "h"))
    out("f1317_unit", 680, 290, b)


def f1318_army():
    b = [title(56, 48, "「百万大军」怎么核", 19),
         sub(56, 68, "不靠嘴，靠后勤反算：人要吃、马要料、粮要运。")]
    b.append(tbl(56, 92, ["项目", "一个兵一天", "十万人一个月"], [
        ["口粮", "约 2 升", "约 6,000 石"],
        ["民夫（运粮）", "按路途 1:3 起", "路上吃掉大头"],
        ["马料", "约 5 升 + 草", "骑兵比例决定总量"],
        ["损耗", "路远则耗高", "千里运粮常十不存一"],
    ], [130, 190, 230], rh=30, size=11.5))
    b.append(T(56, 264, "所以「百万」通常是把民夫、随军家属、号称都算进去了。", 11.5, INK2, "start"))
    b.append(T(56, 286, "反算法不能定准确数，但能定「不可能超过多少」。", 12, TEAL, "start", "h"))
    out("f1318_army", 680, 308, b)


# ---------------- 五 少掉的人 ----------------
def f1319_density():
    b = [title(56, 46, "列传里都有谁", 18),
         sub(56, 66, "一部正史的人物分布，就是一张「谁值得记」的地图。")]
    b.append(axisv(110, 250, 92, [92, 132, 172, 212, 250], ["", "", "", "", ""]))
    g = [("帝王", 34, RED), ("宰辅", 26, RED), ("文臣", 20, TEAL),
         ("武将", 14, TEAL), ("隐逸", 6, GOLD), ("列女", 5, GOLD),
         ("工商", 2, INK3), ("平民", 1, INK3)]
    for i, (nm, v, c) in enumerate(g):
        x = 130 + i * 62
        h = v * 4.6
        b.append(rect(x, 246 - h, 38, h, c, "none", 0, 0))
        b.append(T(x + 19, 262, nm, 10.5, INK2))
        b.append(T(x + 19, 244 - h, str(v), 10, c, "middle", "h"))
    b.append(T(56, 292, "不是这些人不重要，是「被写下来」这件事本身有筛选。", 11.5, INK2, "start"))
    out("f1319_density", 680, 312, b)


def f1320_silent():
    b = [title(56, 48, "四类沉默的人", 19),
         sub(56, 68, "他们不是不存在，是没有留下「自己的说法」。")]
    items = [("女性", "多由男性代写，活动被记成「某人之妻」"),
             ("平民", "只在户籍、赋役、灾荒里成批出现"),
             ("边疆与少数民族", "多由中原史官转述，语言与立场隔一层"),
             ("工匠与商人", "技术上极重要，名字极少留下")]
    for i, (h1, h2) in enumerate(items):
        y = 100 + i * 60
        b.append(rect(60, y, 560, 48, CARD, LINE, 3, 1))
        b.append(T(78, y + 21, h1, 12.5, RED, "start", "h"))
        b.append(T(230, y + 21, h2, 11.5, INK2, "start"))
    b.append(T(60, 352, "补的办法：墓志、契约、账册、口述、考古——找「非官方渠道」。", 11.5, TEAL, "start", "h"))
    out("f1320_silent", 680, 374, b)


def f1321_epitaph():
    b = [title(56, 48, "同一个人，两个版本", 19),
         sub(56, 68, "墓志写给家族看，正史写给朝廷看；两处都真，两处都挑。")]
    b.append(tbl(56, 92, ["", "墓志", "正史"], [
        ["生卒", "精确到日", "常只记年"],
        ["官职", "把所有虚衔都列上", "只记实职"],
        ["过错", "基本不写", "可能写"],
        ["家世", "往上追很多代", "看是否重要"],
    ], [90, 220, 220], rh=30, size=11.5))
    b.append(T(56, 268, "两版对读，能看出「一个人怎样被两种制度记住」。", 12, INK2, "start"))
    b.append(T(56, 290, "这也是一种史料：它暴露了当时的体面标准。", 12, GOLD, "start", "h"))
    out("f1321_epitaph", 680, 312, b)


def f1322_oral():
    b = [title(56, 48, "口述史：记得清的和记不清的", 19),
         sub(56, 68, "记忆不会平均衰退，它按「重要性」和「讲述次数」保留。")]
    b.append(tbl(56, 92, ["内容", "几十年后", "为什么"], [
        ["情绪与场景", "很清楚", "反复讲述，被加固"],
        ["日期与顺序", "容易错", "无固定锚点"],
        ["数字", "常被取整", "记忆不存精确量"],
        ["不愿提的事", "系统性缺失", "回避，或从未讲过"],
    ], [140, 150, 230], rh=32, size=11.5))
    b.append(T(56, 274, "所以口述史要问「他为什么这样讲」，不只问「他讲了什么」。", 11.5, RED, "start", "h"))
    out("f1322_oral", 680, 296, b)


# ---------------- 六 时间 ----------------
def f1323_era():
    b = [title(56, 48, "同一个年份，四种写法", 19),
         sub(56, 68, "换算不是算术题，是找对齐点。")]
    b.append(tbl(56, 92, ["系统", "写法", "起点"], [
        ["干支", "甲子、乙丑……", "60 年一轮，无绝对起点"],
        ["年号", "贞观元年、天宝三载", "每位皇帝改元"],
        ["公元", "618 年", "传教士定的基准"],
        ["民国 / 其他", "元年、xxx 年", "政权更替重设"],
    ], [110, 230, 210], rh=32, size=11.5))
    b.append(T(56, 280, "对齐点找错一年，整条推论就歪一年——这是硬功夫。", 12, RED, "start", "h"))
    out("f1323_era", 680, 302, b)


def f1324_calendar():
    b = [title(56, 48, "历法差一天，会差出什么", 19),
         sub(56, 68, "对农时、祭祀、赋税期限，一天都是事。")]
    b.append(tbl(56, 92, ["事", "差一天的后果"], [
        ["农时", "播种窗口错过，产量差一档"],
        ["祭祀", "日期错＝礼制错，可能被弹劾"],
        ["赋税", "起征日错，账目对不上"],
        ["军事", "约期错，会师失败"],
    ], [120, 400], rh=32, size=11.5))
    b.append(T(56, 262, "所以古人反复改历——不是爱算，是必须准。", 11.5, INK2, "start"))
    out("f1324_calendar", 680, 284, b)


def f1325_dating():
    b = [title(56, 48, "定一个年代，要几种手段一起上", 19),
         sub(56, 68, "单一手段只给区间，交叉之后才敢写「某年」。")]
    items = [("层位", 96, "相对早晚"), ("器型", 148, "文化归属"),
             ("碳十四", 200, "绝对区间"), ("文献", 252, "精确年份")]
    for i, (nm, x, d) in enumerate(items):
        b.append(rect(x, 110, 108, 70, CARD, [RED, GOLD, TEAL, INK3][i], 3, 1.4))
        b.append(T(x + 54, 138, nm, 13, [RED, GOLD, TEAL, INK3][i], "middle", "h"))
        b.append(T(x + 54, 160, d, 10.5, INK2))
        if i < 3:
            b.append(arrow(x + 108, 145, x + 144, 145, INK3, 1.2))
    b.append(T(60, 214, "四种手段的可靠区间重叠处，才是可以写进书的年代。", 12, INK2, "start"))
    b.append(T(60, 236, "重叠不了，就写「约」——写「约」不丢人，硬写才丢人。", 12, RED, "start", "h"))
    out("f1325_dating", 680, 258, b)


def f1326_timeline():
    b = [title(56, 48, "同一件事，四个日期", 19),
         sub(56, 68, "纪年、干支、公元、西历换算，四套系统经常对不齐。")]
    tl(80, 150, 610, [(0.0, True, "贞观元年"), (0.33, False, "丁亥"),
                      (0.66, True, "627 年"), (1.0, False, "西历 2 月")], 11)
    b.append(T(80, 210, "四行材料如果只写其中一种，就得靠别的材料去对齐。", 11.5, INK2, "start"))
    b.append(T(80, 232, "对不齐的，标「约」；对得齐的，才是硬结论。", 11.5, TEAL, "start", "h"))
    out("f1326_timeline", 680, 254, b)


# ---------------- 七 重演 ----------------
def f1327_three_uses():
    b = [title(56, 48, "「以史为鉴」的三种用法", 19),
         sub(56, 68, "三种的可靠度差很多，混着用最容易出错。")]
    b.append(tbl(56, 92, ["用法", "在做什么", "可靠度"], [
        ["类比", "这件事像那件事", "低：表面像，机制常不同"],
        ["规律", "反复出现的结构", "中：要给机制，不只看次数"],
        ["教训", "某类做法的代价", "较高：具体、可核"],
    ], [110, 280, 180], rh=34, size=11.5))
    b.append(T(56, 238, "「像」是最弱的证据，「因为」才是。", 12, RED, "start", "h"))
    out("f1327_three_uses", 680, 260, b)


def f1328_analogy():
    b = [title(56, 48, "类比什么时候失效", 19),
         sub(56, 68, "两件事表面像，但关键变量不同，结论就不能搬。")]
    b.append(rect(70, 96, 210, 120, CARD, TEAL, 3, 1.4))
    b.append(T(175, 124, "甲事件", 13, TEAL, "middle", "h"))
    for i, s in enumerate(["技术条件 A", "人口规模 B", "外部环境 C"]):
        b.append(T(86, 150 + i * 22, "· " + s, 11, INK2, "start"))
    b.append(rect(300, 96, 210, 120, CARD, RED, 3, 1.4))
    b.append(T(405, 124, "乙事件", 13, RED, "middle", "h"))
    for i, s in enumerate(["技术条件 A′", "人口规模 B′", "外部环境 C′"]):
        b.append(T(316, 150 + i * 22, "· " + s, 11, INK2, "start"))
    b.append(T(540, 150, "三个都不同", 11.5, RED, "middle", "h"))
    b.append(T(540, 170, "就不能类比", 11.5, RED, "middle"))
    b.append(T(70, 248, "判断标准：不是「像不像」，是「起作用的那个变量像不像」。", 12, INK2, "start"))
    out("f1328_analogy", 680, 270, b)


def f1329_braudel():
    b = [title(56, 48, "三层时间：事件只是最上面一层", 19),
         sub(56, 68, "布罗代尔：地理的时间以世纪计，社会的时间以十年计，事件以天计。")]
    for i, (nm, d, c, h) in enumerate([("事件", "一天到一月：政变、战役、条约", RED, 34),
                                       ("局势", "十年到百年：人口、价格、风气", TEAL, 34),
                                       ("结构", "几百年：地理、气候、生产方式", GOLD, 34)]):
        y = 100 + i * 66
        b.append(rect(70, y, 520, h + 26, CARD, c, 3, 1.4))
        b.append(T(88, y + 22, nm, 12.5, c, "start", "h"))
        b.append(T(160, y + 22, d, 11.5, INK2, "start"))
    b.append(T(70, 320, "只看见事件，就会把「偶然」当「原因」。", 11.5, INK2, "start"))
    b.append(T(70, 342, "往下看一层，很多「突然」其实是「早就」。", 12, RED, "start", "h"))
    out("f1329_braudel", 680, 364, b)


def f1330_law():
    b = [title(56, 48, "历史有规律吗", 19),
         sub(56, 68, "说「有」，就得说清：什么条件下成立、错了怎么算。")]
    b.append(tbl(56, 92, ["说法", "能检验吗", "评价"], [
        ["「分久必合」", "不能，没有时限", "像谚语，不像规律"],
        ["「人口压力引发动乱」", "能，可找反例", "有条件，可讨论"],
        ["「技术决定制度」", "部分能", "常被夸大，需限定"],
    ], [220, 160, 190], rh=34, size=11.5))
    b.append(T(56, 238, "一条「规律」如果不能被反例推翻，它就不是规律，是信念。", 12, RED, "start", "h"))
    out("f1330_law", 680, 260, b)


# ---------------- 八 谁的历史 ----------------
def f1331_frames():
    b = [title(56, 48, "三种框，三种切法", 19),
         sub(56, 68, "同一段过去，换个框，主角和因果都会变。")]
    items = [("国别史", "以政权为单元\n边界清楚，易漏外部", TEAL),
             ("全球史", "以交流为单元\n看得见互动，易失细节", RED),
             ("区域史", "以地理/文化为单元\n贴地面，难比较", GOLD)]
    for i, (h1, h2, c) in enumerate(items):
        x = 60 + i * 196
        b.append(rect(x, 100, 180, 130, CARD, c, 3, 1.4))
        b.append(T(x + 90, 128, h1, 13.5, c, "middle", "h"))
        for j, ln in enumerate(h2.split("\n")):
            b.append(T(x + 90, 158 + j * 20, ln, 11, INK2))
    b.append(T(60, 264, "没有哪个框「客观」——只有哪个框更适合回答你这个问题。", 11.5, INK2, "start"))
    out("f1331_frames", 680, 286, b)


def f1332_memory():
    b = [title(56, 48, "记住与忘掉，都是选择", 19),
         sub(56, 68, "纪念物立起来，档案也可能被销毁——两边同时发生。")]
    b.append(rect(70, 96, 240, 150, CARD, TEAL, 3, 1.3))
    b.append(T(190, 122, "被保存", 12.5, TEAL, "middle", "h"))
    for i, s in enumerate(["纪念碑、博物馆", "教科书、纪念日", "公开档案、家谱"]):
        b.append(T(86, 150 + i * 24, "· " + s, 11, INK2, "start"))
    b.append(rect(370, 96, 240, 150, CARD, RED, 3, 1.3))
    b.append(T(490, 122, "被丢掉", 12.5, RED, "middle", "h"))
    for i, s in enumerate(["战火、搬迁、潮湿", "政权更替时的清理", "没人整理，自然散佚"]):
        b.append(T(386, 150 + i * 24, "· " + s, 11, INK2, "start"))
    b.append(T(70, 278, "所以「史料少」不等于「当时事情少」。", 12, INK2, "start"))
    out("f1332_memory", 680, 300, b)


def f1333_textbook():
    b = [title(56, 48, "教科书里的页数，就是一次投票", 19),
         sub(56, 68, "谁占的页多，谁就被认为是「重要」——这是最直白的筛选。")]
    items = [("王朝政治", 42, RED), ("思想文化", 22, TEAL), ("经济社会", 16, GOLD),
             ("对外交流", 12, INK3), ("科技", 8, INK3)]
    y = 96
    for nm, v, c in items:
        b.append(T(70, y + 16, nm, 11.5, INK2, "start"))
        b.append(rect(180, y + 4, v * 8, 18, c, "none", 0, 0))
        b.append(T(190 + v * 8, y + 17, "%d%%" % v, 10.5, c, "start", "h"))
        y += 34
    b.append(T(70, 290, "换个国家的教科书，这张图会完全不同——两边都不是「真相」。", 11.5, INK2, "start"))
    out("f1333_textbook", 680, 312, b)


def f1334_digital():
    b = [title(56, 48, "把十万本书一起读", 19),
         sub(56, 68, "数字方法能看见「词频」和「模式」，看不见「意思」。")]
    b.append(tbl(56, 92, ["能做", "不能做"], [
        ["某词在几百年里的用法变化", "判断一段话是真心还是反讽"],
        ["人物共现网络、地理分布", "解释为什么这样写"],
        ["文本相似度、作者归属", "替代对具体语境的理解"],
    ], [280, 260], rh=36, size=11.5))
    b.append(T(56, 236, "它是放大镜，不是替代品。", 12, TEAL, "start", "h"))
    out("f1334_digital", 680, 258, b)


# ---------------- 尾 / 附 ----------------
def f1335_grade():
    b = [title(56, 50, "全书只教一个动作：标可靠度", 19),
         sub(56, 72, "每读完一段材料，问自己：这句我放在哪一档？")]
    rows = [("A 确信", "多源独立、互相印证、有实物", TEAL),
            ("B 倾向", "单一可靠来源，或多数一致", GOLD),
            ("C 不知道", "孤证、晚出、来源不明", RED)]
    for i, (k, d, c) in enumerate(rows):
        y = 104 + i * 66
        b.append(rect(60, y, 560, 52, CARD, c, 3, 1.4))
        b.append(T(80, y + 32, k, 13, c, "start", "h"))
        b.append(T(190, y + 32, d, 11.5, INK2, "start"))
    b.append(T(60, 330, "C 档不是失败，是诚实。承认不知道，才有下一步。", 12, INK2, "start"))
    out("f1335_grade", 680, 352, b)


def f1336_chrono():
    b = [title(56, 48, "三千年，三十个坐标", 18),
         sub(56, 66, "只标能对得上的节点；对不上的，轴上不画。")]
    tl(80, 130, 610, [(0.02, True, "前 104"), (0.18, False, "82"), (0.32, True, "710"),
                      (0.46, False, "1084"), (0.60, True, "1776"), (0.74, False, "1928"),
                      (0.88, True, "1975"), (0.98, False, "2020")], 10.5)
    b.append(T(80, 190, "轴上的间隔不是等比的：越近，材料越多，能定得越细。", 11.5, INK2, "start"))
    b.append(T(80, 212, "这也是历史学的形状——不是一条匀速的线。", 11, INK3, "start"))
    out("f1336_chrono", 680, 234, b)


ALL = [f1301_three, f1302_map, f1303_who, f1304_chain, f1305_two, f1306_motive,
       f1307_three_kind, f1308_slip, f1309_strata, f1310_c14, f1311_cross, f1312_four,
       f1313_single, f1314_forgery, f1315_number, f1316_pop, f1317_unit, f1318_army,
       f1319_density, f1320_silent, f1321_epitaph, f1322_oral, f1323_era, f1324_calendar,
       f1325_dating, f1326_timeline, f1327_three_uses, f1328_analogy, f1329_braudel,
       f1330_law, f1331_frames, f1332_memory, f1333_textbook, f1334_digital,
       f1335_grade, f1336_chrono]

if __name__ == "__main__":
    for f in ALL:
        f()
    print("共", len(ALL), "张")
