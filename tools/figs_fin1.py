# -*- coding: utf-8 -*-
"""figs_fin1.py — 金融上卷《钱为什么不能多印一点？》全部插图（f2101—f2136）"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import svgkit as _sk
from svgkit import (svg, T, line, arrow, curve, box, chip, dot, title, sub, wrap,
                    axis, axisv, grid, bracket, badge)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "fin1-kids", "assets")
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
        yy = y + hh + j * rh
        o.append(rect(x, yy, sum(cw), rh, None, LINE))
        xx = x
        for i, cell in enumerate(r):
            o.append(T(xx + cw[i] / 2, yy + rh / 2 + 5, cell, size, INK2))
            xx += cw[i]
    return "\n".join(o)


def bars(x, y, items, cw=52, gap=14, maxv=100, h=110, size=10.5):
    for i, (nm, v, c) in enumerate(items):
        xx = x + i * (cw + gap)
        hh = h * v / maxv
        o = rect(xx, y + h - hh, cw, hh, c, "none", 0, 0)
        o += T(xx + cw / 2, y + h + 16, nm, size, INK2)
    return "\n".join(o)


# ---------------- 序 ----------------
def f2101_map():
    b = [title(56, 46, "八章：钱从哪里来，怎么坏，谁兜底", 18),
         sub(56, 66, "红＝信用　蓝＝时间　金＝风险")]
    rows = [("一", "从贝壳到一张纸", "红"), ("二", "凭什么信一张纸", "红"),
            ("三", "借今天，还明天", "蓝"), ("四", "银行凭什么敢放贷", "红"),
            ("五", "钱怎么坏掉", "红"), ("六", "印钞机两难", "蓝"),
            ("七", "钱的价钱", "蓝"), ("八", "恶性通胀现场", "金")]
    for i, (n, t, c) in enumerate(rows):
        x = 60 + (i % 4) * 152
        y = 98 + (i // 4) * 84
        col = {"红": RED, "蓝": TEAL, "金": GOLD}[c]
        b.append(rect(x, y, 136, 62, CARD, col, 3, 1.6))
        b.append(badge(x + 24, y + 20, n, col, 11, 10.5))
        b.append(T(x + 38, y + 44, t, 11, INK, "start", "h"))
    out("f2101_map", 680, 274, b)


def f2102_shell():
    b = [title(56, 48, "钱的三个身体", 19),
         sub(56, 68, "东西本身值钱 → 东西代表值钱 → 一句话代表值钱。")]
    xs = [(60, "商品货币", "贝壳、铜钱、银元", "它自己就有用", RED),
          (270, "代表货币", "存银票、兑换券", "仓库里有真东西", TEAL),
          (480, "信用货币", "今天的纸币、存款", "只靠大家都认", GOLD)]
    for x, h1, h2, h3, c in xs:
        b.append(rect(x, 106, 140, 108, CARD, c, 3, 1.6))
        b.append(T(x + 70, 136, h1, 14, c, "middle", "h"))
        b.append(T(x + 70, 160, h2, 10.5, INK2, "middle"))
        b.append(T(x + 70, 192, h3, 10.5, INK3, "middle"))
    b.append(arrow(202, 160, 268, 160, INK3))
    b.append(arrow(412, 160, 478, 160, INK3))
    b.append(T(60, 246, "每一次换身体，跟「东西」的距离都更远一步，跟「认账的人」的距离都更近一步。", 12, RED, "start", "h"))
    out("f2102_shell", 680, 268, b)


# ---------------- 一 从贝壳到一张纸 ----------------
def f2103_forms():
    b = [title(56, 48, "称量 → 铸币 → 纸 → 记账", 19),
         sub(56, 68, "麻烦越来越少，信任的要求越来越高。")]
    axis(70, 210, 620, [70, 220, 370, 520, 620],
         ["称量时代", "铸币时代", "纸币时代", "记账时代", "今天"], above=False)
    items = [(70, "每次都得称重验成色", RED), (220, "刻印替你验：数个数就行", TEAL),
             (370, "国家背书：认字不认金属", GOLD), (520, "看不见的钱：账上的数", RED)]
    for x, lab, c in items:
        b.append(dot(x, 210, 5, PAPER, c, 1.6))
        for i, l in enumerate(wrap(lab, 11)):
            b.append(T(x, 176 - i * 16, l, 10.5, c, "middle", "h"))
    b.append(T(70, 248, "越往右，越省事；也越往右，越依赖「背书的人说话算话」。", 11.5, INK2, "start"))
    out("f2103_forms", 680, 266, b)


def f2104_jiaozi():
    b = [title(56, 48, "交子：一张存款凭证的两段人生", 19),
         sub(56, 68, "先是十六家的收据，后来成了官方的法定货币。")]
    b.append(rect(60, 96, 260, 118, CARD, TEAL, 3, 1.6))
    b.append(T(190, 122, "第一段：民间凭证", 13, TEAL, "middle", "h"))
    for i, l in enumerate(wrap("商人把钱存进铺子，拿一张收据。在益州街上，收据可以直接当钱花。", 16)):
        b.append(T(80, 148 + i * 17, l, 10.5, INK2, "start"))
    b.append(rect(360, 96, 260, 118, CARD, RED, 3, 1.6))
    b.append(T(490, 122, "第二段：官方接管", 13, RED, "middle", "h"))
    for i, l in enumerate(wrap("十六户联保、有准备金、限额发行。谁滥发，官府查谁。", 16)):
        b.append(T(380, 148 + i * 17, l, 10.5, INK2, "start"))
    b.append(arrow(322, 155, 358, 155, INK3))
    b.append(T(60, 246, "凭证变成货币的关键一步：从「这笔钱是我的」变成「这张纸大家认」。", 12, RED, "start", "h"))
    out("f2104_jiaozi", 680, 266, b)


def f2105_three_kind():
    b = [title(56, 48, "三种货币，三种死法", 19),
         sub(56, 68, "每一种钱都有它撑不住的时候。")]
    b.append(tbl(56, 92, ["类型", "值钱靠什么", "什么时候出事"], [
        ["商品货币", "材料本身", "不够用：挖不出那么多金银"],
        ["代表货币", "仓库里的准备", "挤兑：大家同时来兑"],
        ["信用货币", "大家都认", "信用没了：认的人变少"],
    ], [110, 200, 230], rh=34, size=11.5))
    b.append(T(56, 232, "今天的钱是第三种：它最灵活，也最怕「没人认」。", 11.5, RED, "start", "h"))
    out("f2105_three_kind", 680, 254, b)


def f2106_mint():
    b = [title(56, 48, "一枚铸币的三重身份", 19),
         sub(56, 68, "金属的分量、写明的面值、盖章的人。")]
    for i, (h1, h2, c) in enumerate([("金属分量", "本身值多少", TEAL), ("面值", "写明值多少", GOLD), ("背书者", "谁保证它真是这么多", RED)]):
        x = 70 + i * 200
        b.append(rect(x, 100, 160, 96, CARD, c, 3, 1.6))
        b.append(T(x + 80, 132, h1, 14, c, "middle", "h"))
        b.append(T(x + 80, 158, h2, 10.5, INK2, "middle"))
        b.append(T(x + 80, 178, {0: "熔了卖也值这个数", 1: "铜钱上写着「当十」", 2: "官府铸印，敢造假有罪"}[i], 9.5, INK3, "middle"))
    b.append(T(60, 228, "三重身份离得越远，钱越「先进」，也越依赖第三重——背书者说话算话。", 12, RED, "start", "h"))
    out("f2106_mint", 680, 250, b)


# ---------------- 二 凭什么信一张纸 ----------------
def f2107_credit_net():
    b = [title(56, 48, "信用是一张网，不是一个点", 19),
         sub(56, 68, "你认这张纸没用，卖菜的也认，它才是钱。")]
    for x, y, lab in [(140, 124, "卖菜的"), (540, 124, "米铺"), (140, 216, "药铺"), (540, 216, "房东"),
                      (340, 96, "当铺"), (340, 232, "工钱发放")]:
        b.append(line(340 + (58 if x > 340 else -58) * 0.8, 162 - (44 if y < 162 else -44) * 0.7, x, y, LINE, 1.3, marker=None))
        b.append(T(x, y - 16, lab, 11, TEAL, "middle", "h"))
    b.append(dot(340, 162, 26, CARD, RED, 2))
    b.append(T(340, 167, "这张纸", 12, RED, "middle", "h"))
    b.append(T(60, 274, "认的人越多，这张纸越像钱；只要有一条线断了，它的「钱性」就打折。", 12, RED, "start", "h"))
    out("f2107_credit_net", 680, 292, b)


def f2108_gresham():
    b = [title(56, 48, "劣币驱逐良币：不是坏人多，是账算得清", 19),
         sub(56, 68, "两种钱法定面值一样，谁花好钱谁是傻瓜。")]
    b.append(rect(60, 100, 260, 120, CARD, RED, 3, 1.6))
    b.append(T(190, 126, "被剪边的钱", 13, RED, "middle", "h"))
    for i, l in enumerate(wrap("分量轻，面值一样。花出去不亏——所有人都抢着先花它。", 15)):
        b.append(T(80, 152 + i * 17, l, 10.5, INK2, "start"))
    b.append(rect(360, 100, 260, 120, CARD, TEAL, 3, 1.6))
    b.append(T(490, 126, "足值的钱", 13, TEAL, "middle", "h"))
    for i, l in enumerate(wrap("分量足，面值一样。花出去亏——都被熔掉、藏起来、扣下了。", 15)):
        b.append(T(380, 152 + i * 17, l, 10.5, INK2, "start"))
    b.append(arrow(322, 160, 358, 160, RED))
    b.append(T(490, 238, "良币的去向：熔化、窖藏、外流", 11.5, TEAL, "middle", "h"))
    b.append(T(60, 262, "同一句法定面值，喂出了相反的结局——差别只在人们各自的算盘。", 12, INK2, "start"))
    out("f2108_gresham", 680, 282, b)


def f2109_three_layer():
    b = [title(56, 48, "信用的三层楼", 19),
         sub(56, 68, "一句话的承诺，得有东西垫着才站得稳。")]
    layers = [("承诺", "「这纸我认，来兑就给」", RED), ("抵押", "仓库里的粮、库房里的金、税收的预期", TEAL), ("背书", "谁担保承诺不落空：官府、家族、法条", GOLD)]
    for i, (h1, h2, c) in enumerate(layers):
        y = 96 + i * 62
        b.append(rect(90 + i * 26, y, 500, 50, CARD, c, 3, 1.4))
        b.append(T(110 + i * 26, y + 26, h1, 13.5, c, "start", "h"))
        b.append(T(230 + i * 26, y + 26, h2, 11, INK2, "start"))
    b.append(T(90, 292, "查任何一种钱，都查这三层：承诺谁说的？垫的是什么？谁担保？", 12, RED, "start", "h"))
    out("f2109_three_layer", 680, 312, b)


def f2110_trust_fall():
    b = [title(56, 48, "信用崩塌是一条陡坡", 19),
         sub(56, 68, "认的人减一成，价值掉三成；再减，就不是钱了。")]
    axis(80, 230, 620, [80, 220, 360, 500, 620], ["都认", "起疑", "挑人认", "抢着扔", "废纸"], above=False)
    pts = [(80, 90), (220, 108), (360, 150), (500, 196), (620, 214)]
    b.append(polyline(pts, RED, 2))
    for x, y in pts:
        b.append(dot(x, y, 4.5, PAPER, RED, 1.6))
    b.append(T(350, 76, "价值", 11, INK3, "middle", "h"))
    b.append(T(60, 258, "朱元璋的宝钞、约翰·劳的纸币，都走过这条坡——只是速度不同。", 12, RED, "start", "h"))
    out("f2110_trust_fall", 680, 278, b)


# ---------------- 三 借今天的钱还明天的 ----------------
def f2111_timevalue():
    b = [title(56, 48, "今天的一百，和一年后的一百", 19),
         sub(56, 68, "同是数字一百，不是同一个东西。")]
    b.append(rect(70, 110, 240, 110, CARD, TEAL, 3, 1.6))
    b.append(T(190, 140, "今天的一百", 14, TEAL, "middle", "h"))
    for i, l in enumerate(wrap("现在就能用：买粮、进货、救急。", 15)):
        b.append(T(90, 166 + i * 17, l, 10.5, INK2, "start"))
    b.append(rect(370, 110, 240, 110, CARD, GOLD, 3, 1.6))
    b.append(T(490, 140, "一年后的一百", 14, GOLD, "middle", "h"))
    for i, l in enumerate(wrap("要等：等的时候有风险，也错过今天的机会。", 15)):
        b.append(T(390, 166 + i * 17, l, 10.5, INK2, "start"))
    b.append(arrow(312, 165, 368, 165, INK3))
    b.append(T(340, 100, "中间差的就是利息", 11.5, RED, "middle", "h"))
    b.append(T(70, 246, "利息不是贪心费，是「等待」的价钱。", 12, RED, "start", "h"))
    out("f2111_timevalue", 680, 266, b)


def f2112_compound():
    b = [title(56, 48, "复利：前十年不起眼，后十年吓人", 19),
         sub(56, 68, "一百块，年息一成，存四十年。")]
    import math
    axis(80, 230, 620, [80, 215, 350, 485, 620], ["0", "10 年", "20 年", "30 年", "40 年"], above=False)
    pts = []
    for t in range(41):
        x = 80 + t * (540 / 40)
        v = 100 * (1.1 ** t)
        y = 230 - min(v, 4200) / 4200 * 150
        pts.append((x, y))
    b.append(polyline(pts, RED, 2))
    for t in (10, 20, 30, 40):
        x = 80 + t * (540 / 40)
        v = int(100 * (1.1 ** t))
        y = 230 - min(v, 4200) / 4200 * 150
        b.append(dot(x, y, 4, PAPER, RED, 1.6))
        b.append(T(x, y - 10, f"{v} 块", 10, RED, "middle", "h"))
    b.append(T(80, 258, "曲线前半段平得让人失望，后半段陡得让人不敢信——这就是「利滚利」的形状。", 11.5, INK2, "start"))
    out("f2112_compound", 680, 278, b)


def f2113_interest_why():
    b = [title(56, 48, "利息的三个来源", 19),
         sub(56, 68, "借方付的三笔钱，各买了一样东西。")]
    for i, (h1, h2, c) in enumerate([("风险", "可能还不上——补赔率", RED), ("机会", "这笔钱本来能干别的——补错过的", TEAL), ("通胀", "还的时候钱可能变毛——补缩水", GOLD)]):
        x = 70 + i * 200
        b.append(rect(x, 100, 160, 100, CARD, c, 3, 1.6))
        b.append(T(x + 80, 130, h1, 14, c, "middle", "h"))
        b.append(T(x + 80, 154, h2, 10, INK2, "middle"))
    b.append(T(70, 232, "三样加在一起，才是「利息」这个数的全部来历。", 12, RED, "start", "h"))
    out("f2113_interest_why", 680, 252, b)


def f2114_two_ledgers():
    b = [title(56, 48, "同一笔借款的两本账", 19),
         sub(56, 68, "你的负债，是别人的资产——钱在账本之间流动。")]
    b.append(tbl(56, 96, ["借方的账", "贷方的账"], [
        ["＋现金一百（今天）", "－现金一百"],
        ["－现金一百一十（明年）", "＋现金一百一十"],
        ["净付十块：买「现在用」", "净得十块：卖「等待」"],
    ], [280, 280], rh=34, size=11.5))
    b.append(T(56, 232, "借贷不是一方赢一方输，是两边各买了一样东西：一个买现在，一个买未来。", 11.5, TEAL, "start", "h"))
    out("f2114_two_ledgers", 680, 254, b)


# ---------------- 四 银行凭什么敢放贷 ----------------
def f2115_balance():
    b = [title(56, 48, "银行的两本账：左边欠，右边讨", 19),
         sub(56, 68, "存款是银行欠你的，贷款是别人欠银行的。")]
    b.append(rect(60, 96, 280, 44, SOFT, RED, 3, 1.4))
    b.append(T(200, 122, "负债：储户的存款（欠储户）", 12.5, RED, "middle", "h"))
    b.append(rect(60, 142, 280, 90, CARD, RED, 2, 1.1))
    for i, l in enumerate(["张家的活期存款", "李家的定期存款", "王家的定期存款"]):
        b.append(T(80, 164 + i * 22, "· " + l, 11, INK2, "start"))
    b.append(rect(340, 96, 280, 44, SOFT, TEAL, 3, 1.4))
    b.append(T(480, 122, "资产：放出去的贷款（别人欠银行）", 12.5, TEAL, "middle", "h"))
    b.append(rect(340, 142, 280, 90, CARD, TEAL, 2, 1.1))
    for i, l in enumerate(["粮行的流动贷款", "铁匠铺的设备贷款", "准备金（现金）"]):
        b.append(T(360, 164 + i * 22, "· " + l, 11, INK2, "start"))
    b.append(T(60, 258, "银行的全部手艺，就是让这两栏对得上——并且永远敢被人来兑。", 12, RED, "start", "h"))
    out("f2115_balance", 680, 278, b)


def f2116_multiplier():
    b = [title(56, 48, "一百块怎么变成四百块存款", 19),
         sub(56, 68, "准备金率两成：钱每转一圈，账上就多一笔。")]
    xs = [(70, "储户 A\n存 100", RED), (230, "银行留 20\n放贷 80", TEAL), (390, "借款人 B\n又存 80", GOLD), (550, "再留 16\n放贷 64", TEAL)]
    for x, lab, c in xs:
        for i, l in enumerate(lab.split("\n")):
            b.append(T(x, 130 + i * 18, l, 11.5, c, "middle", "h" if i == 0 else ""))
    b.append(arrow(140, 126, 225, 126, INK3)); b.append(arrow(300, 126, 385, 126, INK3)); b.append(arrow(460, 126, 545, 126, INK3))
    b.append(T(70, 186, "账上的存款合计：100 + 80 + 64 + …… 存款总额被「转圈」放大了，", 11.5, INK2, "start"))
    b.append(T(70, 206, "但每一笔存款都对应一笔别人的债——放大的是账，不是现钱。", 11.5, RED, "start", "h"))
    out("f2116_multiplier", 680, 226, b)


def f2117_run():
    b = [title(56, 48, "挤兑：慢一天，就死了", 19),
         sub(56, 68, "银行敢放贷，赌的是不会所有人同一天来取。")]
    axis(80, 200, 620, [80, 245, 410, 575, 620], ["风声", "第 1 天", "第 2 天", "第 3 天", ""], above=False)
    bars(90, 90, [("排队人数", 30, RED), ("", 62, RED), ("", 88, RED), ("", 100, RED)], cw=88, gap=26, h=100)
    b.append(T(134, 150, "30 人", 10, INK3)); b.append(T(248, 118, "62 人", 10, INK3))
    b.append(T(362, 92, "88 人", 10, INK3)); b.append(T(476, 80, "全城", 10, RED))
    b.append(T(80, 236, "谣言不需要是真的，只需要「大家都信大家都信」——队伍自己会长。", 12, RED, "start", "h"))
    out("f2117_run", 680, 256, b)


def f2118_mismatch():
    b = [title(56, 48, "银行的两句承诺天生打架", 19),
         sub(56, 68, "对储户说随时取，对借款人说三年还。")]
    b.append(rect(60, 100, 270, 110, CARD, RED, 3, 1.6))
    b.append(T(195, 128, "对储户：随取随兑", 13, RED, "middle", "h"))
    for i, l in enumerate(wrap("活期存款随时要现钱——所以银行手里必须留一块现的。", 16)):
        b.append(T(80, 154 + i * 17, l, 10.5, INK2, "start"))
    b.append(rect(350, 100, 270, 110, CARD, TEAL, 3, 1.6))
    b.append(T(485, 128, "对借款人：三年慢慢还", 13, TEAL, "middle", "h"))
    for i, l in enumerate(wrap("贷款三年才回款——放出去的钱一时半会儿收不回。", 16)):
        b.append(T(370, 154 + i * 17, l, 10.5, INK2, "start"))
    b.append(T(60, 244, "「短负债、长资产」这道缝，就是每一次银行危机的裂缝。", 12, RED, "start", "h"))
    out("f2118_mismatch", 680, 264, b)


# ---------------- 五 硬币缺角，纸币变毛 ----------------
def f2119_clip():
    b = [title(56, 48, "一枚硬币的两本账", 19),
         sub(56, 68, "剪掉的是边，掉的是信用。")]
    b.append(tbl(56, 96, ["", "足值币", "剪边币"], [
        ["金属分量", "10 克", "7 克"],
        ["法定面值", "10 文", "10 文"],
        ["商人敢收吗", "抢着收", "按 7 文算"],
    ], [140, 200, 200], rh=32, size=11.5))
    b.append(T(56, 232, "面值是官定的，分量是真实的——两本账差多少，市场就折价多少。", 11.5, RED, "start", "h"))
    out("f2119_clip", 680, 254, b)


def f2120_badmoney():
    b = [title(56, 48, "良币的三个去向", 19),
         sub(56, 68, "坏钱留在市面上转，好钱悄悄消失。")]
    b.append(rect(60, 96, 200, 60, CARD, RED, 3, 1.5))
    b.append(T(160, 122, "劣币", 13, RED, "middle", "h"))
    b.append(T(160, 142, "留在流通里", 10.5, INK2, "middle"))
    b.append(rect(420, 96, 200, 60, CARD, TEAL, 3, 1.5))
    b.append(T(520, 122, "良币", 13, TEAL, "middle", "h"))
    b.append(T(520, 142, "退出流通", 10.5, INK2, "middle"))
    b.append(arrow(262, 126, 418, 126, INK3))
    for i, l in enumerate(["熔成金属卖料", "藏进地窖保命", "运出国境换银"]):
        b.append(T(520, 176 + i * 20, "→ " + l, 10.5, TEAL, "middle"))
    b.append(T(60, 248, "流通里的钱越来越差，物价越来越乱——劣币没有赢，只是所有人一起变穷。", 11.5, RED, "start", "h"))
    out("f2120_badmoney", 680, 268, b)


def f2121_edict():
    b = [title(56, 48, "戴克里先的限价敕令：按不住的弹簧", 19),
         sub(56, 68, "301 年的一道敕令，管不住钱变毛。")]
    axis(80, 200, 620, [80, 220, 360, 500, 620], ["敕令前", "敕令颁布", "黑市", "商品消失", "废除"], above=False)
    pts = [(80, 170), (220, 96), (360, 74), (500, 60), (620, 78)]
    b.append(polyline(pts, RED, 2))
    for x, y in pts:
        b.append(dot(x, y, 4.5, PAPER, RED, 1.6))
    b.append(T(110, 110, "物价（越高越糟）", 11, RED, "start", "h"))
    b.append(T(80, 236, "管价管得住标签，管不住标签背后那枚越来越轻的硬币。", 12, RED, "start", "h"))
    out("f2121_edict", 680, 256, b)


def f2122_quality():
    b = [title(56, 48, "两千年：钱的成色起起落落", 19),
         sub(56, 68, "每一段稳定，背后都有人守规矩；每一段崩坏，都有人在占便宜。")]
    axis(70, 220, 620, [70, 190, 310, 430, 550, 620],
         ["秦汉", "唐", "宋元", "明清", "近代", "今"], above=False)
    seg = [(70, 190, 82, RED), (190, 310, 96, TEAL), (310, 430, 70, RED), (430, 550, 92, TEAL), (550, 620, 80, GOLD)]
    for x0, x1, v, c in seg:
        b.append(rect(x0, 220 - v, x1 - x0, v, c, "none", 0, 0.25))
    b.append(T(70, 250, "示意：成色与信用的大势（不是逐年的精确数据）", 10.5, INK3, "start"))
    b.append(T(70, 270, "宋元那一段的凹陷，正是纸币第一次大规模上场又大规模失信的地方。", 11.5, RED, "start", "h"))
    out("f2122_quality", 680, 290, b)


# ---------------- 六 印钞机能解决什么 ----------------
def f2123_goldstd():
    b = [title(56, 48, "金本位：一句随时可兑的承诺", 19),
         sub(56, 68, "纸币值钱，因为柜台后面站着黄金。")]
    b.append(rect(80, 100, 220, 110, CARD, RED, 3, 1.6))
    b.append(T(190, 128, "纸币", 14, RED, "middle", "h"))
    b.append(T(190, 152, "「凭票即兑」四个字", 10.5, INK2, "middle"))
    b.append(rect(380, 100, 220, 110, CARD, GOLD, 3, 1.6))
    b.append(T(490, 128, "黄金", 14, GOLD, "middle", "h"))
    b.append(T(490, 152, "仓库里的准备", 10.5, INK2, "middle"))
    b.append(arrow(302, 148, 378, 148, TEAL))
    b.append(T(340, 136, "兑", 12, TEAL, "middle", "h"))
    b.append(arrow(378, 170, 302, 170, INK3, 1.3))
    b.append(T(340, 188, "存", 12, INK3, "middle", "h"))
    b.append(T(80, 244, "代价：钱多少被金矿卡死——金子不够，经济就要跟着勒紧裤腰带。", 12, TEAL, "start", "h"))
    out("f2123_goldstd", 680, 264, b)


def f2124_cbtri():
    b = [title(56, 48, "央行站在三角形的中间", 19),
         sub(56, 68, "三方都想让它偏心，它偏谁都要付代价。")]
    pts = [(340, 90, "政府：要增长\n要就业\n别加息", RED),
           (170, 230, "商业银行：要低息\n要宽松\n别收紧", TEAL),
           (510, 230, "储户与公众：要币值稳\n别让我的钱变毛", GOLD)]
    for x, y, lab, c in pts:
        b.append(rect(x - 92, y - 34, 184, 68, CARD, c, 3, 1.5))
        for i, l in enumerate(lab.split("\n")):
            b.append(T(x, y - 18 + i * 17, l, 10.5, c, "middle", "h" if i == 0 else ""))
    b.append(poly([(340, 128), (250, 196), (430, 196)], SOFT, INK3, 1.4, dash="4 3"))
    b.append(T(340, 180, "央行", 13, INK, "middle", "h"))
    out("f2124_cbtri", 680, 292, b)


def f2125_infdef():
    b = [title(56, 48, "同一台印钞机的两种病", 19),
         sub(56, 68, "钱追货：货少钱多，物价涨；货多钱少，物价跌。")]
    axisv(80, 210, 92, (206, 150, 98), ("通缩", "合适", "通胀"))
    b.append(T(84, 96, "物价", 10, INK3, "start", "h"))
    for i, (nm, v, c) in enumerate([("钱多货少", 78, RED), ("钱货相称", 46, TEAL), ("钱少货多", 20, GOLD)]):
        b.append(rect(140 + i * 150, 210 - v, 96, v, c, "none", 0, 0.3))
        b.append(T(188 + i * 150, 226, nm, 11, INK2, "middle", "h"))
    b.append(T(80, 256, "通胀偷走攒钱的人，通缩拖垮借钱的人——两头都不好过。", 12, RED, "start", "h"))
    out("f2125_infdef", 680, 276, b)


def f2126_golddates():
    b = [title(56, 48, "金本位的三百年：立起来，又拆掉", 19),
         sub(56, 68, "它管住了印钞机，也卡住了救急的手。")]
    axis(80, 200, 620, [80, 220, 360, 500, 620],
         ["1717", "1870s", "1929", "1944", "1971"], above=False)
    marks = [(80, "牛顿定金银比价", True), (220, "金本位鼎盛", True), (360, "大萧条：挤兑黄金", False),
             (500, "布雷顿森林：美元挂钩金", True), (620, "脱钩：承诺终止", False)]
    for x, lab, up in marks:
        b.append(dot(x, 200, 4.5, PAPER, RED, 1.6))
        b.append(T(x, 178 if up else 224, lab, 10, RED if up else TEAL, "middle", "h"))
    b.append(T(80, 252, "1971 年之后，全世界的钱都成了纯信用货币——柜台后面没有金子了。", 11.5, RED, "start", "h"))
    out("f2126_golddates", 680, 272, b)


# ---------------- 七 钱的价钱 ----------------
def f2127_rent():
    b = [title(56, 48, "利率是钱的租金", 19),
         sub(56, 68, "房子按天租，钱按年租——租金高低说明它有多紧俏。")]
    b.append(tbl(56, 96, ["", "房子", "钱"], [
        ["租出去的", "一套房", "一笔款"],
        ["租金高低看", "地段紧不紧", "借钱的人多不多"],
        ["谁定租金", "房东与租客", "央行、银行与市场"],
    ], [140, 200, 200], rh=32, size=11.5))
    b.append(T(56, 232, "利率低，说明钱好借；利率高，说明钱紧——它是钱市况的温度计。", 11.5, TEAL, "start", "h"))
    out("f2127_rent", 680, 254, b)


def f2128_transmit():
    b = [title(56, 48, "加息怎么一路传到菜市场", 19),
         sub(56, 68, "央行动一格，后面每一格都要跟着动。")]
    chain = [("央行加息", RED), ("银行跟着涨", TEAL), ("贷款变贵", TEAL), ("少借钱少扩张", TEAL), ("物价降温", GOLD)]
    for i, (lab, c) in enumerate(chain):
        x = 60 + i * 132
        b.append(rect(x, 110, 116, 56, CARD, c, 3, 1.5))
        b.append(T(x + 58, 142, lab, 11.5, c, "middle", "h"))
        if i < 4:
            b.append(arrow(x + 118, 138, x + 130, 138, INK3))
    b.append(T(60, 200, "传到菜市场要几个月到一两年——央行像在浴缸里调水温，拧了龙头，水半天才变。", 11.5, INK2, "start"))
    b.append(T(60, 224, "这也解释了为什么央行总说「前瞻」：它今天拧的，是一年后的水。", 11.5, RED, "start", "h"))
    out("f2128_transmit", 680, 246, b)


def f2129_cumulative():
    b = [title(56, 48, "维克塞尔的滚雪球", 19),
         sub(56, 68, "利率低于它该有的水平，涨价一圈一圈滚下去。")]
    axis(80, 200, 620, [80, 220, 360, 500, 620], ["利率偏低", "企业多借钱", "订单变多", "抢人抢料涨价", "预期涨价"], above=False)
    pts = [(95, 150), (235, 138), (375, 122), (515, 100), (600, 80)]
    b.append(polyline(pts, RED, 2))
    for x, y in pts:
        b.append(dot(x, y, 4.5, PAPER, RED, 1.6))
    b.append(T(150, 96, "物价一圈比一圈高", 11, RED, "start", "h"))
    b.append(T(80, 236, "转下去的唯一出口：把利率提到它该有的水平——雪球才会停。", 12, TEAL, "start", "h"))
    out("f2129_cumulative", 680, 256, b)


def f2130_volcker():
    b = [title(56, 48, "1979—1982：先把痛受完", 19),
         sub(56, 68, "利率上到两位数，通胀才肯低头。")]
    axis(80, 210, 620, [80, 215, 350, 485, 620], ["1979", "1980", "1981", "1982", "1983"], above=False)
    rate = [(80, 60), (215, 130), (350, 150), (485, 120), (620, 70)]
    infl = [(80, 120), (215, 150), (350, 90), (485, 60), (620, 55)]
    b.append(polyline(rate, TEAL, 2))
    b.append(polyline(infl, RED, 2, dash="6 3"))
    for x, y in rate:
        b.append(dot(x, y, 4, PAPER, TEAL, 1.6))
    for x, y in infl:
        b.append(dot(x, y, 4, PAPER, RED, 1.6))
    b.append(T(80, 258, "利率（实线）", 10, TEAL, "start", "h"))
    b.append(T(200, 258, "通胀（虚线）", 10, RED, "start", "h"))
    b.append(T(80, 278, "示意：利率先顶上去，通胀随后回落——中间那两年，是跟着来的衰退。", 11, INK2, "start"))
    out("f2130_volcker", 680, 296, b)


# ---------------- 八 恶性通胀时，人们怎么办 ----------------
def f2131_prices():
    b = [title(56, 48, "魏玛 1923：一天一个价", 19),
         sub(56, 68, "面包标价牌一天改几次，最后用粉笔写。")]
    rows = [["1918 年", "约 1 马克"], ["1922 年", "约 200 马克"], ["1923 年初", "约 2 万马克"], ["1923 年 11 月", "约 2 亿马克"]]
    b.append(tbl(160, 88, ["时间", "一条面包"], rows, [160, 240], rh=34, size=12, col=RED))
    b.append(T(160, 266, "量级对比是示意（各家统计略有出入），方向没有争议：指数级。", 10.5, INK3, "start"))
    b.append(T(160, 288, "钱变成按小时贬值的库存，谁都不想再多拿一分钟。", 12, RED, "start", "h"))
    out("f2131_prices", 680, 306, b)


def f2132_velocity():
    b = [title(56, 48, "钱跑得越快，塌得越快", 19),
         sub(56, 68, "通胀预期让人抢着把钱变成东西。")]
    for i, (h1, h2, c) in enumerate([("预期：明天更毛", "拿到钱立刻花掉", RED), ("商家：今天不收", "标价一日数改", GOLD), ("循环加速", "贬值越快，花钱越急", TEAL)]):
        x = 70 + i * 200
        b.append(rect(x, 100, 160, 100, CARD, c, 3, 1.6))
        b.append(T(x + 80, 128, h1, 12, c, "middle", "h"))
        b.append(T(x + 80, 152, h2, 10, INK2, "middle"))
    b.append(T(70, 232, "印钞是踩油门，预期是松刹车——两个一起松，就刹不住了。", 12, RED, "start", "h"))
    out("f2132_velocity", 680, 252, b)


def f2133_substitute():
    b = [title(56, 48, "钱失灵时，人们换什么当钱", 19),
         sub(56, 68, "香烟、外币、实物：都是「大家都认」的替代品。")]
    b.append(tbl(56, 96, ["替代物", "为什么能顶上", "短处"], [
        ["外币", "别国央行替它兜底", "汇率剧烈波动"],
        ["香烟、白酒", "标准化、人人要", "不便存、会变质"],
        ["实物实物互换", "不经过钱，直接换", "找回「你想要我有」太难"],
    ], [150, 210, 180], rh=36, size=11.5))
    b.append(T(56, 244, "三条路殊途同归：都在重新回答「谁认账」这个老问题。", 11.5, RED, "start", "h"))
    out("f2133_substitute", 680, 266, b)


def f2134_three():
    b = [title(56, 48, "三次恶性通胀，三个教训", 19),
         sub(56, 68, "场景不同，机制相同：只发不收，预期踩踏。")]
    b.append(tbl(56, 96, ["现场", "起因", "收场"], [
        ["魏玛 1923", "战债与滥印", "地租马克：以土地作抵重立信用"],
        ["法币与金圆券", "战争财政", "发行失控，信用耗尽，改革失败"],
        ["津巴布韦 2008", "印钞弥补缺口", "放弃本币，改用外币"],
    ], [170, 160, 230], rh=40, size=11.5, col=RED))
    b.append(T(56, 252, "共同点：发钞方便，收回难；信用一旦开始塌，速度只会越来越快。", 11.5, INK2, "start", "h"))
    out("f2134_three", 680, 274, b)


# ---------------- 尾 ----------------
def f2135_give():
    b = [title(56, 48, "金融能给你的，和你别向它要的", 19),
         sub(56, 68, "它是一本账本，不是一根魔杖。")]
    b.append(rect(60, 100, 270, 150, CARD, TEAL, 3, 1.6))
    b.append(T(195, 128, "它能给", 14, TEAL, "middle", "h"))
    for i, l in enumerate(["一套记账的语言", "看懂承诺与抵押的眼力", "识别「谁认账」的习惯", "对数字保持警惕的手艺"]):
        b.append(T(80, 158 + i * 24, "· " + l, 11, INK2, "start"))
    b.append(rect(350, 100, 270, 150, CARD, RED, 3, 1.6))
    b.append(T(485, 128, "它不能给", 14, RED, "middle", "h"))
    for i, l in enumerate(["暴富的捷径", "明天的价格", "替你做的决定", "永不失灵的信用"]):
        b.append(T(370, 158 + i * 24, "· " + l, 11, INK2, "start"))
    b.append(T(60, 274, "本册不给任何投资建议；所有案例都是历史，不构成对当下市场的判断。", 11.5, RED, "start", "h"))
    out("f2135_give", 680, 294, b)


# ---------------- 附 ----------------
def f2136_chrono():
    b = [title(56, 48, "五千年，三十个坐标", 18),
         sub(56, 66, "只标与「钱凭什么值钱」有关的节点。")]
    axis(80, 130, 620, [80, 200, 320, 440, 530, 620],
         ["前 630", "1024", "1694", "1873", "1944", "1971"], above=False)
    for x, lab, up in [(95, "吕底亚铸币", True), (210, "官交子", False), (330, "英格兰银行", True),
                       (450, "金本位鼎盛", False), (540, "布雷顿森林", True), (615, "脱钩", False)]:
        b.append(dot(x, 130, 4, PAPER, RED, 1.6))
        b.append(T(x, 112 if up else 154, lab, 9.5, RED if up else TEAL, "middle", "h"))
    b.append(T(80, 196, "轴上的间隔不等比：离今天越近，事件越密，争论也越细。", 11, INK2, "start"))
    out("f2136_chrono", 680, 218, b)


ALL = [f2101_map, f2102_shell, f2103_forms, f2104_jiaozi, f2105_three_kind, f2106_mint,
       f2107_credit_net, f2108_gresham, f2109_three_layer, f2110_trust_fall,
       f2111_timevalue, f2112_compound, f2113_interest_why, f2114_two_ledgers,
       f2115_balance, f2116_multiplier, f2117_run, f2118_mismatch,
       f2119_clip, f2120_badmoney, f2121_edict, f2122_quality,
       f2123_goldstd, f2124_cbtri, f2125_infdef, f2126_golddates,
       f2127_rent, f2128_transmit, f2129_cumulative, f2130_volcker,
       f2131_prices, f2132_velocity, f2133_substitute, f2134_three,
       f2135_give, f2136_chrono]

if __name__ == "__main__":
    for f in ALL:
        f()
    print("共", len(ALL), "张")
