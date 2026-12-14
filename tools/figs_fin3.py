# -*- coding: utf-8 -*-
"""figs_fin3.py — 金融下卷《泡沫为什么总会破？》全部插图（f2301—f2336）"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import svgkit as _sk
from svgkit import (svg, T, line, arrow, curve, box, chip, dot, title, sub, wrap,
                    axis, axisv, grid, bracket, badge)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "fin3-kids", "assets")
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
def f2301_map():
    b = [title(56, 46, "八章：从一朵花到一套规矩", 18),
         sub(56, 66, "红＝狂热机制，蓝＝传染传导，金＝规矩修补。")]
    steps = [(60, "郁金香", RED), (140, "1720", RED), (220, "1929", TEAL), (300, "2008", TEAL),
             (380, "共同机制", RED), (455, "传染", TEAL), (530, "监管", GOLD), (605, "预警", GOLD)]
    for x, s, c in steps:
        b.append(rect(x, 92, 66, 44, SOFT, c, 3, 1.4))
        b.append(T(x + 33, 119, s, 11.5, c, "middle", "h"))
    for i in range(7):
        x = steps[i][0]
        b.append(line(x + 66, 114, x + 80, 114, steps[i][2], 1.6, marker="ar"))
    for i, (x, s, c) in enumerate(steps):
        b.append(T(x + 33, 152, str(i + 1), 10, INK3, "middle"))
    b.append(rect(60, 186, 611, 66, CARD, LINE, 3))
    b.append(T(76, 212, "四个现场讲完，抽出同一副骨架：便宜的钱 → 押注未来 → 预期互咬 → 一起撤。", 12.5, INK, "start"))
    b.append(T(76, 238, "每次崩盘后，社会补一块规矩——这本书同时讲崩盘和补锅。", 12, GOLD, "start"))
    out("f2301_map", 680, 276, b)


@reg
def f2302_shape():
    b = [title(56, 46, "泡沫的形状：先想好它在图上长什么样", 18),
         sub(56, 66, "金德尔伯格的五阶段。凡泡沫，大致都走这条弧线。")]
    pts = [(80, 250), (150, 246), (230, 252), (310, 236), (370, 205), (430, 120), (470, 70), (500, 96), (540, 190), (580, 235), (620, 240)]
    b.append(polyline(pts, RED, 2.4))
    labels = [(80, 268, "潜伏", INK3), (230, 270, "假性起步", INK3), (370, 225, "狂热", RED), (470, 60, "顶点", RED), (620, 258, "崩盘", TEAL)]
    for x, y, s, c in labels:
        b.append(T(x, y, s, 11, c, "middle", "h"))
    for x in (430, 500):
        b.append(line(x, 100, x, 270, INK3, 1, dash="3 3"))
    b.append(T(60, 292, "「顶点之后不是回到从前，而是回到一个更低、更诚实的水位。」", 11.5, INK2, "start"))
    out("f2302_shape", 680, 314, b)


# ---------------- 一 郁金香 ----------------
@reg
def f2303_tulip_timeline():
    b = [title(56, 46, "1636—1637：一朵花的五个月", 18),
         sub(56, 66, "涨幅口径取当时的传说价，量级是示意。")]
    ax, step = axish(80, 150, 620, ["1636.6", "9 月", "11 月", "1637.1", "2 月初", "2 月 5 日", "2 月末"])
    b.append(T(80, 190, "球茎开始在酒馆里按「株」挂牌", 11, INK2, "start"))
    b.append(T(200, 130, "期货化：花还在地里，合同先飞", 11, TEAL, "start"))
    b.append(T(330, 190, "全民进场：布商、律师、鞋匠", 11, INK2, "start"))
    b.append(T(430, 130, "顶点：一株球茎传说抵一栋屋", 11, RED, "start"))
    b.append(T(560, 190, "2 月 5 日拍卖会流拍", 11, RED, "start", "h"))
    b.append(T(560, 210, "价格一路无人接盘", 11, TEAL, "start"))
    dot(590, 150, 5, RED, RED, 0)
    b.append(T(80, 246, "崩塌只用了一个星期；合同还在，买家没了。", 12, RED, "start", "h"))
    b.append(T(80, 268, "注意：荷兰经济并没有因此崩溃——泡沫小，腿脚快。", 11.5, INK2, "start"))
    out("f2303_tulip_timeline", 680, 292, b)


@reg
def f2304_bulb_price():
    b = [title(56, 46, "一株球茎「值」什么：传说价对照", 18),
         sub(56, 66, "顶点传闻价 × 顶点参照物，均取当时文献里的上限，供量级感受。")]
    rows = [["一株 Semper Augustus", "传说上万荷兰盾", "半座临河宅邸"],
            ["一辆不错的马车", "几百荷兰盾", "同年同款"],
            ["熟练工匠年入", "约三百荷兰盾", "十年不吃不喝"],
            ["阿姆斯特丹运河屋", "数千至上万盾", "一株花换半栋"]]
    b.append(tbl(60, 92, ["东西", "价格", "换算"], rows, [200, 200, 190]))
    b.append(T(60, 240, "量级对照是示意；学界对个别成交是否真实发生仍有争论。", 11, INK3, "start"))
    b.append(T(60, 262, "要点不是「花多贵」，是参照物被人当真了——", 12, INK, "start"))
    b.append(T(60, 284, "当花开始按「房子」计价，花就不再是花，是筹码。", 12, RED, "start", "h"))
    out("f2304_bulb_price", 680, 306, b)


@reg
def f2305_flora_trade():
    b = [title(56, 46, "花还在地里，合同先飞了", 18),
         sub(56, 66, "郁金香交易的两种形态：看得见的花，和看不见的承诺。")]
    b.append(rect(60, 92, 270, 150, CARD, TEAL, 3, 1.4))
    b.append(T(195, 118, "现货（秋冬季）", 13, TEAL, "middle", "h"))
    b.append(T(80, 146, "挖出来的球茎，一手交钱一手交货", 11, INK2, "start"))
    b.append(T(80, 168, "买的是「实物」，价格随行就市", 11, INK2, "start"))
    b.append(T(80, 190, "规模有限：地里就那些花", 11, INK2, "start"))
    b.append(T(80, 216, "像买布、买奶酪", 11, INK3, "start"))
    b.append(rect(370, 92, 270, 150, CARD, RED, 3, 1.4))
    b.append(T(505, 118, "期货（春夏之交）", 13, RED, "middle", "h"))
    b.append(T(390, 146, "花还在地里，先签来年交割的合同", 11, INK2, "start"))
    b.append(T(390, 168, "合同可以加价转手，几道手都到不了花", 11, INK2, "start"))
    b.append(T(390, 190, "保证金极薄，甚至口头成交", 11, INK2, "start"))
    b.append(T(390, 216, "像买「明年的花」这个念头", 11, INK3, "start"))
    b.append(arrow(330, 167, 370, 167, RED, 2))
    b.append(T(350, 152, "升级", 10.5, RED, "middle"))
    b.append(T(60, 272, "狂热的燃料正是期货化：交易对象从花变成了「再转手能赚多少」的承诺。", 12, RED, "start", "h"))
    out("f2305_flora_trade", 680, 296, b)


@reg
def f2306_myth_check():
    b = [title(56, 46, "先把故事讲完，再对一遍证据", 18),
         sub(56, 66, "「郁金香狂热」里哪些经得起档案核对，哪些是后人的加工。")]
    rows = [["水手误吞球茎坐牢", "流传最广", "仅麦基一处孤证，无档案佐证"],
            ["贵族典当家产买花", "常见转述", "确有大额交易，个案与系统之分"],
            ["球茎期货大规模交易", "档案支持", "文化馆档：确有合约与转手"],
            ["泡沫拖垮荷兰经济", "教材常见", "荷兰黄金年代照常繁荣，泡沫规模有限"],
            ["2 月流拍后崩盘", "档案支持", "拍卖中断与价格跳水有据可查"]]
    b.append(tbl(60, 92, ["情节", "流传程度", "证据状况"], rows, [210, 130, 250]))
    b.append(T(60, 276, "麦基 1841 年的书写得动人，但他是从二手材料里挑最抓人的——", 12, INK, "start"))
    b.append(T(60, 298, "「证据 → 推论 → 标边界」这把尺子，历史册教过，在这里必须用。", 12, TEAL, "start", "h"))
    out("f2306_myth_check", 680, 322, b)


# ---------------- 二 1720 ----------------
@reg
def f2307_two_bubbles():
    b = [title(56, 46, "1720 年的两场实验：同一套药方，两个国家", 18),
         sub(56, 66, "左边法国密西西比（约翰·劳），右边英国南海。")]
    rows = [["药方", "印钞银行 + 殖民公司", "承接国债的公司"],
            ["燃料", "钞票与股价互相抬", "分期付款买股票"],
            ["顶点", "股价一年翻二十倍上下", "一年涨近十倍"],
            ["崩法", "纸币挤兑，股价跟崩", "高档出货，消息走漏"],
            ["后遗症", "法国半个世纪不敢提「纸」", "英国慢火重建信用"]]
    b.append(tbl(60, 92, ["", "密西西比（法）", "南海（英）"], rows, [110, 235, 235]))
    b.append(T(60, 276, "药方一样、剂量不同：一个把印钞机和股价焊在一起（更猛），", 12, INK, "start"))
    b.append(T(60, 298, "一个只借了半个印钞机（稍缓）。崩的原理完全一致。", 12, RED, "start", "h"))
    out("f2307_two_bubbles", 680, 322, b)


@reg
def f2308_law_system():
    b = [title(56, 46, "约翰·劳的闭环：转得越快，崩得越响", 18),
         sub(56, 66, "纸币、国债、股价咬成一个圈——每一环都在给下一环打气。")]
    boxes = [(80, 96, "印钞银行", "发纸币换国债", RED),
             (280, 96, "殖民公司", "接管国债换股权", TEAL),
             (480, 96, "股价预期", "殖民地的黄金梦", GOLD),
             (280, 210, "回笼纸币", "买股票=买未来", RED)]
    for x, y, s1, s2, c in boxes:
        b.append(rect(x, y, 150, 62, CARD, c, 3, 1.5))
        b.append(T(x + 75, y + 26, s1, 13, c, "middle", "h"))
        b.append(T(x + 75, y + 48, s2, 10.5, INK2, "middle"))
    b.append(arrow(230, 127, 280, 127, RED, 1.8))
    b.append(arrow(430, 127, 480, 127, TEAL, 1.8))
    b.append(arrow(555, 158, 555, 226, GOLD, 1.8))
    b.append(arrow(480, 241, 430, 241, RED, 1.8))
    b.append(arrow(280, 241, 155, 241, TEAL, 1.8))
    b.append(arrow(155, 210, 155, 158, RED, 1.8))
    b.append(T(60, 292, "闭环的隐患只有一个：预期得一直涨。某天预期停了，四环一起倒转。", 12, RED, "start", "h"))
    out("f2308_law_system", 680, 314, b)


@reg
def f2309_bubbleact():
    b = [title(56, 46, "泡沫法案：灭火的火柴", 18),
         sub(56, 66, "1720 年 6 月英国立法限制无特许权公司——本意降温，实际引爆。")]
    b.append(rect(60, 92, 170, 120, CARD, TEAL, 3, 1.4))
    b.append(T(145, 118, "之前", 12.5, TEAL, "middle", "h"))
    for i, s in enumerate(["上百个影子公司在募资", "南海自己也在放款给它们", "彼此抬轿，一起涨"]):
        b.append(T(74, 148 + i * 26, "· " + s, 10.5, INK2, "start"))
    b.append(rect(280, 92, 120, 120, CARD, GOLD, 3, 1.4))
    b.append(T(340, 118, "6 月立法", 12.5, GOLD, "middle", "h"))
    b.append(T(292, 148, "无特许权公司", 10.5, INK2, "start"))
    b.append(T(292, 168, "一律取缔", 10.5, INK2, "start"))
    b.append(rect(430, 92, 170, 120, CARD, RED, 3, 1.4))
    b.append(T(515, 118, "之后", 12.5, RED, "middle", "h"))
    for i, s in enumerate(["小公司被迫解散", "借出去的钱要收回", "抛售传染到南海自己"]):
        b.append(T(444, 148 + i * 26, "· " + s, 10.5, INK2, "start"))
    b.append(arrow(230, 152, 280, 152, GOLD, 1.8))
    b.append(arrow(400, 152, 430, 152, RED, 1.8))
    b.append(T(60, 248, "教训：紧缩可以灭火，也可能把火引到最大的那栋楼上——", 12, INK, "start"))
    b.append(T(60, 270, "要看清楚钱从哪里流向哪里，再决定什么时候拉闸。", 12, RED, "start"))
    out("f2309_bubbleact", 680, 296, b)


@reg
def f2310_aftermath():
    b = [title(56, 46, "崩盘之后：两个国家的分岔路", 18),
         sub(56, 66, "同样一场崩盘，处置不同，信用的重建速度完全不同。")]
    b.append(rect(60, 92, 270, 170, CARD, TEAL, 3, 1.4))
    b.append(T(195, 118, "英国：快刀与追责", 13, TEAL, "middle", "h"))
    for i, s in enumerate(["董事财产充公赔偿股东", "南海案写入议会记录", "沃波尔接管收拾残局", "二十年后国债信用恢复"]):
        b.append(T(74, 150 + i * 27, "· " + s, 11, INK2, "start"))
    b.append(rect(370, 92, 270, 170, CARD, RED, 3, 1.4))
    b.append(T(505, 118, "法国：一朝被蛇咬", 13, RED, "middle", "h"))
    for i, s in enumerate(["约翰·劳连夜出逃", "「银行」与「纸」成脏词", "半个世纪拒绝纸币试验", "金融创新长期停滞"]):
        b.append(T(384, 150 + i * 27, "· " + s, 11, INK2, "start"))
    b.append(T(60, 288, "崩盘的代价不只在于亏掉的钱，还在于「再也不敢」——", 12, INK, "start"))
    b.append(T(60, 310, "过度惩罚让市场长出恐惧，恐惧也是要付利息的。", 12, TEAL, "start", "h"))
    out("f2310_aftermath", 680, 332, b)


# ---------------- 三 1929 ----------------
@reg
def f2311_dow():
    b = [title(56, 46, "1925—1932：一场完整的过山车", 18),
         sub(56, 66, "道琼斯工业指数（示意刻度）：381 → 41。")]
    pts = [(80, 240), (130, 236), (180, 220), (230, 196), (280, 170), (330, 140), (380, 96), (400, 78)]
    b.append(polyline(pts, RED, 2.4))
    crash = [(400, 78), (420, 120), (440, 104), (460, 150), (480, 130), (520, 200), (560, 232), (600, 244), (620, 248)]
    b.append(polyline(crash, TEAL, 2.4))
    b.append(T(400, 62, "381", 11, RED, "middle", "h"))
    b.append(T(620, 264, "41", 11, TEAL, "middle", "h"))
    for x, s in [(280, "1928 狂热"), (398, "1929.9 顶"), (470, "1930 反弹"), (560, "1932 谷底")]:
        b.append(T(x, 270, s, 10, INK3, "middle"))
    b.append(T(80, 296, "四年涨三倍，两年跌九成。中间每一次「见底了」，都只是中场休息。", 12, INK2, "start"))
    out("f2311_dow", 680, 318, b)


@reg
def f2312_margin():
    b = [title(56, 46, "一成保证金：十倍杠杆的算术", 18),
         sub(56, 66, "1929 年买股票，一成现钱就能下单——其余 broker 垫。")]
    b.append(rect(60, 96, 280, 140, CARD, TEAL, 3, 1.4))
    b.append(T(200, 122, "涨的时候", 13, TEAL, "middle", "h"))
    b.append(T(76, 150, "自己 10 元，借 90 元，买 100 元", 11, INK2, "start"))
    b.append(T(76, 174, "涨 10%：赚 10 元 = 本金的 100%", 11, INK2, "start"))
    b.append(T(76, 198, "「涨就是对的」成为共识", 11, INK2, "start"))
    b.append(T(76, 222, "更多人借钱进场", 11, INK3, "start"))
    b.append(rect(360, 96, 280, 140, CARD, RED, 3, 1.4))
    b.append(T(500, 122, "跌的时候", 13, RED, "middle", "h"))
    b.append(T(376, 150, "跌 10%：本金清零，券商催款", 11, INK2, "start"))
    b.append(T(376, 174, "卖股补保证金 → 股价再跌", 11, INK2, "start"))
    b.append(T(376, 198, "强制平仓机器自动运转", 11, INK2, "start"))
    b.append(T(376, 222, "暴跌自我加速", 11, INK3, "start"))
    b.append(T(60, 268, "杠杆不改变方向，只改变速度：它把「跌一点」翻译成「必须马上卖」。", 12, RED, "start", "h"))
    out("f2312_margin", 680, 292, b)


@reg
def f2313_goldchain():
    b = [title(56, 46, "金本位的绞索：一国感冒，全球肺炎", 18),
         sub(56, 66, "钉住黄金=钉住彼此：紧缩按固定汇率原样传染。")]
    nodes = [(80, 100, "美国紧缩", RED), (280, 100, "黄金流入", GOLD), (480, 100, "他国被迫紧缩", RED)]
    for x, y, s, c in nodes:
        b.append(rect(x, y, 130, 54, CARD, c, 3, 1.5))
        b.append(T(x + 65, y + 33, s, 12.5, c, "middle", "h"))
    b.append(arrow(210, 127, 280, 127, GOLD, 1.8))
    b.append(arrow(410, 127, 480, 127, RED, 1.8))
    b.append(arrow(545, 154, 545, 196, RED, 1.8))
    b.append(rect(430, 196, 230, 54, CARD, TEAL, 3, 1.5))
    b.append(T(545, 218, "他国失业上升、贸易萎缩", 12, TEAL, "middle"))
    b.append(T(545, 240, "→ 进口美国货更少", 11, INK2, "middle"))
    b.append(arrow(430, 223, 300, 223, TEAL, 1.8))
    b.append(rect(70, 196, 230, 54, CARD, TEAL, 3, 1.5))
    b.append(T(185, 218, "美国出口下滑，萧条加深", 12, TEAL, "middle"))
    b.append(T(185, 240, "→ 再紧缩，循环一圈", 11, INK2, "middle"))
    b.append(T(60, 288, "埃希格林：谁先离开金本位，谁先复苏——「黄金镣铐」松开的顺序就是复苏的顺序。", 12, TEAL, "start", "h"))
    out("f2313_goldchain", 680, 314, b)


@reg
def f2314_policy():
    b = [title(56, 46, "两种应对：看着办 vs 直接上手术台", 18),
         sub(56, 66, "1930 与 1933 之后的政策风格对照（概要，非评级）。")]
    rows = [["银行倒闭", "袖手旁观，任其出清", "存款保险，先止血"],
            ["货币", "守住金本位不动", "贬值、脱离金本位"],
            ["财政", "平衡预算优先", "公共工程先干活"],
            ["失业", "等市场自己修复", "以工代赈"],
            ["结果", "萧条加深四年", "逐步回血，仍有反复"]]
    b.append(tbl(60, 92, ["", "1930—1932", "1933 之后"], rows, [110, 230, 230]))
    b.append(T(60, 276, "对照的关键不是「谁更英明」，是止血时机：", 12, INK, "start"))
    b.append(T(60, 298, "信用崩了不止血，血会自己流干——伯南克的后半生就在研究这一行。", 12, TEAL, "start", "h"))
    out("f2314_policy", 680, 322, b)


# ---------------- 四 2008 ----------------
@reg
def f2315_cdo():
    b = [title(56, 46, "一条次贷的五层包装", 18),
         sub(56, 66, "贷款越包越远，人人只看见上一环——链条越长，谁也不知道底层是什么。")]
    steps = [("购房者", "低首付按揭", RED), ("放贷机构", "「发型」贷款就卖", RED),
             ("投行", "打包成 MBS/CDO", TEAL), ("评级", "贴上 AAA 标签", GOLD),
             ("全球买家", "以为是安全资产", TEAL)]
    for i, (s1, s2, c) in enumerate(steps):
        x = 60 + i * 118
        b.append(rect(x, 96, 106, 84, CARD, c, 3, 1.4))
        b.append(T(x + 53, 122, s1, 12.5, c, "middle", "h"))
        b.append(T(x + 53, 146, s2, 9.5, INK2, "middle"))
        if i:
            b.append(arrow(x - 12, 138, x - 2, 138, INK3, 1.6))
    b.append(rect(60, 200, 572, 44, SOFT, LINE, 3))
    b.append(T(76, 227, "每一环都在做「合理」的事：贷款卖掉=风险转移，分散=低风险，AAA=可信。", 11.5, INK2, "start"))
    b.append(T(60, 274, "全链只缺一件事：有人持续还款。房价一停涨，第一环漏水，五层一起泡汤。", 12, RED, "start", "h"))
    out("f2315_cdo", 680, 296, b)


@reg
def f2316_ratings():
    b = [title(56, 46, "AAA 是怎么变成垃圾的", 18),
         sub(56, 66, "同一批资产的评级变化（示意）：标签没变，世界变了。")]
    rows = [["2006 年中", "AAA", "「分散得很好，历史违约率极低」"],
            ["2007 年中", "AA / A", "「房价走弱，下调观察」"],
            ["2007 年末", "BBB 以下", "「模型基于的历史区间失效」"],
            ["2008 年", "CCC / 违约", "「实质性损失」"]]
    b.append(tbl(60, 92, ["时点", "评级", "口径"], rows, [110, 110, 340]))
    b.append(T(60, 246, "评级滞后不是懒惰：模型的「历史数据」里根本没装进「全国房价一起跌」这个情形。", 12, INK, "start"))
    b.append(T(60, 268, "这就是塔勒布说的：风险模型最怕的，是从没发生过的那种发生。", 12, RED, "start", "h"))
    out("f2316_ratings", 680, 292, b)


@reg
def f2317_repo():
    b = [title(56, 46, "没有队伍的挤兑", 18),
         sub(56, 66, "2008 年的银行不缺储户，缺的是愿意隔夜借钱给它的同行。")]
    b.append(rect(60, 92, 270, 150, CARD, TEAL, 3, 1.4))
    b.append(T(195, 118, "传统挤兑 1933", 13, TEAL, "middle", "h"))
    for i, s in enumerate(["储户排队取现", "报纸拍照，人人看得见", "几天到几周", "柜台是跑道"]):
        b.append(T(74, 150 + i * 27, "· " + s, 11, INK2, "start"))
    b.append(rect(370, 92, 270, 150, CARD, RED, 3, 1.4))
    b.append(T(505, 118, "回购挤兑 2008", 13, RED, "middle", "h"))
    for i, s in enumerate(["同行不再续借隔夜钱", "电子竞价，几分钟清空", "一夜之间", "银行自己是取款人"]):
        b.append(T(384, 150 + i * 27, "· " + s, 11, INK2, "start"))
    b.append(T(60, 274, "戈顿：挤兑没有消失，只是搬进了不排队的房间——", 12, INK, "start"))
    b.append(T(60, 296, "所以 2008 的恐慌更像一场断电，而不是一场火灾：瞬间、安静、全面。", 12, RED, "start"))
    out("f2317_repo", 680, 318, b)


@reg
def f2318_cost():
    b = [title(56, 46, "危机的账单（美国，示意口径）", 18),
         sub(56, 66, "取大致量级感受，各机构口径略有出入。")]
    items = [("失业率", "5% → 10%", 150, RED), ("房价", "峰值跌约三成", 120, RED),
             ("家庭财富", "蒸发约八分之一", 170, RED), ("财政救助", "数千亿美元级", 200, TEAL)]
    for i, (nm, v, hh, c) in enumerate(items):
        x = 70 + i * 145
        b.append(rect(x, 250 - hh, 90, hh, SOFT, c, 2, 1.2))
        b.append(T(x + 45, 262, nm, 11.5, INK2, "middle", "h"))
        b.append(T(x + 45, 250 - hh - 10, v, 10, c, "middle"))
    b.append(T(60, 296, "量级是示意；重点看形状：救助的钱是几十年的税，跌掉的财富是一代人的家底。", 11.5, INK2, "start"))
    out("f2318_cost", 680, 318, b)


# ---------------- 五 共同机制 ----------------
@reg
def f2319_minsky():
    b = [title(56, 46, "明斯基三态：好日子怎么把人变大胆", 18),
         sub(56, 66, "借款人三种还法——每一种都比上一种更依赖「明天照常」。")]
    cols = [("对冲型", "现金流够还本息", "最稳", TEAL),
            ("投机型", "现金流只够还利息", "赌续借", GOLD),
            ("庞氏型", "连利息都靠新借", "赌涨价", RED)]
    for i, (s1, s2, s3, c) in enumerate(cols):
        x = 60 + i * 195
        b.append(rect(x, 96, 175, 130, CARD, c, 3, 1.5))
        b.append(T(x + 87, 124, s1, 14, c, "middle", "h"))
        b.append(T(x + 87, 152, s2, 11, INK2, "middle"))
        b.append(T(x + 87, 176, s3, 11, INK3, "middle"))
        b.append(T(x + 87, 204, "占比如此演进 →", 10.5, INK3, "middle"))
    for x in (235, 430):
        b.append(arrow(x - 8, 161, x + 8, 161, RED, 1.8))
    b.append(T(60, 254, "繁荣持续越久，庞氏型的占比越高——系统对「利率照旧、资产照涨」的依赖越深。", 12, INK, "start"))
    b.append(T(60, 276, "于是稳定本身成了不稳定之源：越是岁月静好，越是在积累断崖。", 12, RED, "start", "h"))
    out("f2319_minsky", 680, 298, b)


@reg
def f2320_fivestage():
    b = [title(56, 46, "「这次不一样」：每场泡沫的口头禅", 18),
         sub(56, 66, "四场崩盘的顶点说辞对照——说辞不同，语法相同。")]
    rows = [["1637", "「新品种球茎独一无二」", "稀有即价值"],
            ["1720", "「殖民地金银 + 国债一次解决」", "故事宏大"],
            ["1929", "「永久繁荣的高原」", "新时代"],
            ["2008", "「全国房价从不普跌」", "历史样本"],
            ["共同点", "拿「新」解释「贵」", "语法一致"]]
    b.append(tbl(60, 92, ["年份", "顶点说辞", "句式"], rows, [80, 300, 190]))
    b.append(T(60, 276, "加尔布雷思把这句话称为金融史上最昂贵的四个词。", 12, INK, "start"))
    b.append(T(60, 298, "听见它不需要专业知识——需要的只是警觉。", 12, RED, "start", "h"))
    out("f2320_fivestage", 680, 322, b)


@reg
def f2321_feedback():
    b = [title(56, 46, "托底循环：每一次救市，都埋下一颗种子", 18),
         sub(56, 66, "风险被接住 → 大胆加倍 → 更大的风险 → 更不得不接。")]
    steps = [(80, "危机发生", RED), (215, "央行救场", TEAL), (350, "市场松口气", GOLD), (485, "杠杆回升", RED)]
    for x, s, c in steps:
        b.append(rect(x, 100, 115, 50, CARD, c, 3, 1.4))
        b.append(T(x + 57, 130, s, 12.5, c, "middle", "h"))
    b.append(arrow(195, 125, 215, 125, INK2, 1.7))
    b.append(arrow(330, 125, 350, 125, INK2, 1.7))
    b.append(arrow(465, 125, 485, 125, INK2, 1.7))
    curve(600, 125, 640, 190, 560, 205, RED, 1.8, marker="ar")
    b.append(T(560, 228, "下一轮更大", 11, RED, "middle", "h"))
    b.append(T(80, 190, "1998 LTCM 救了 → 2000 互联网泡沫更大", 11.5, INK2, "start"))
    b.append(T(80, 214, "2001 放水救了 → 2008 房贷泡沫更大", 11.5, INK2, "start"))
    b.append(T(60, 268, "救市没有错——见死不救更糟。难的是救完之后的收与管，", 12, INK, "start"))
    b.append(T(60, 290, "「格林斯潘卖权」：市场把托底当成免费的保险，风险定价从此失真。", 12, RED, "start"))
    out("f2321_feedback", 680, 314, b)


@reg
def f2322_anatomy():
    b = [title(56, 46, "泡沫解剖：五个器官", 18),
         sub(56, 66, "四场崩盘器官俱全，只差大小——识别泡沫就是数器官。")]
    organs = [("便宜的钱", "利率低、贷款易", RED), ("新故事", "「这次不一样」", GOLD),
              ("杠杆", "借钱放大收益", TEAL), ("新买家", "上一个人赚了", RED),
              ("轻监管", "规则慢半拍", GOLD)]
    for i, (s1, s2, c) in enumerate(organs):
        x = 60 + i * 113
        b.append(rect(x, 96, 103, 90, CARD, c, 3, 1.4))
        b.append(T(x + 51, 124, s1, 12.5, c, "middle", "h"))
        b.append(T(x + 51, 150, s2, 9.5, INK2, "middle"))
        b.append(T(x + 51, 170, "✓", 13, c, "middle"))
    b.append(T(60, 226, "五个器官齐全，泡沫只是时间问题；", 12.5, INK, "start"))
    b.append(T(60, 250, "缺任何一个——钱不便宜、故事不新、杠杆不足——都只是普通波动。", 12.5, INK, "start"))
    b.append(T(60, 276, "这张图是第八章清单的原型：数器官，不猜顶点。", 11.5, TEAL, "start", "h"))
    out("f2322_anatomy", 680, 298, b)


# ---------------- 六 传染 ----------------
@reg
def f2323_chain():
    b = [title(56, 46, "恐慌的接力棒", 18),
         sub(56, 66, "银行之间的账，比银行与储户之间的账更密——倒下的姿势也如此。")]
    nodes = [("A 银行", "缺钱抛资产", RED), ("资产价格", "全市场下跌", TEAL),
             ("B 银行", "抵押品缩水", RED), ("C 银行", "抽回拆借", RED), ("流动性", "全场蒸发", GOLD)]
    for i, (s1, s2, c) in enumerate(nodes):
        x = 55 + i * 118
        b.append(rect(x, 100, 106, 70, CARD, c, 3, 1.4))
        b.append(T(x + 53, 128, s1, 12.5, c, "middle", "h"))
        b.append(T(x + 53, 150, s2, 9.5, INK2, "middle"))
        if i:
            b.append(arrow(x - 12, 135, x - 2, 135, INK3, 1.6))
    b.append(T(60, 216, "传染不是流言，是资产负债表：", 12.5, INK, "start"))
    for i, s in enumerate(["一家抛售，价格跌；", "价格跌，别家抵押品缩水；",
                           "缩水触发追加保证金，又被迫抛售。"]):
        b.append(T(76, 244 + i * 24, "· " + s, 11.5, INK2, "start"))
    b.append(T(60, 318, "链条闭环那天，恐慌不再需要理由——它自己就是理由。", 12, RED, "start", "h"))
    out("f2323_chain", 680, 340, b)


@reg
def f2324_two_runs():
    b = [title(56, 46, "挤兑的两条跑道", 18),
         sub(56, 66, "有形柜台与无形回路：同一个心理，两套物理。")]
    b.append(rect(60, 92, 280, 160, CARD, TEAL, 3, 1.4))
    b.append(T(200, 118, "跑道一：储户", 13, TEAL, "middle", "h"))
    for i, s in enumerate(["门槛低，谁都参与", "速度慢，要排队", "看得见，容易上头条", "1907 / 1933 的主角"]):
        b.append(T(74, 150 + i * 27, "· " + s, 11, INK2, "start"))
    b.append(rect(370, 92, 280, 160, CARD, RED, 3, 1.4))
    b.append(T(510, 118, "跑道二：同业", 13, RED, "middle", "h"))
    for i, s in enumerate(["门槛高，全是机构", "速度快，秒级", "看不见，新闻里只有数字", "2008 的主角"]):
        b.append(T(384, 150 + i * 27, "· " + s, 11, INK2, "start"))
    b.append(T(60, 286, "两条跑道通向同一扇门：短期资金说走就走，", 12, INK, "start"))
    b.append(T(60, 308, "银行赖以生存的「不会所有人同时来取」，两条跑道都能打破。", 12, RED, "start", "h"))
    out("f2324_two_runs", 680, 330, b)


@reg
def f2325_speed():
    b = [title(56, 46, "恐慌提速史", 18),
         sub(56, 66, "传导工具换代，恐慌的时速换代——制度也要跟着换。")]
    items = [("马车时代", "以天计", "1792/1825"), ("电报", "以小时计", "1857/1873"),
             ("电话+电传", "以分钟计", "1907/1929"), ("电子屏", "以秒计", "1987/2008")]
    for i, (nm, sp, yr) in enumerate(items):
        x = 60 + i * 145
        b.append(rect(x, 96, 130, 100, CARD, TEAL if i < 2 else RED, 3, 1.4))
        b.append(T(x + 65, 124, nm, 12.5, INK, "middle", "h"))
        b.append(T(x + 65, 150, sp, 12, GOLD, "middle"))
        b.append(T(x + 65, 174, yr, 10, INK3, "middle"))
    b.append(T(60, 232, "工具变快，制度就得变硬：", 12.5, INK, "start"))
    for i, s in enumerate(["1840s：英格兰银行确立「最后贷款人」守则；", "1907：催生美联储；", "1988：全球统一的资本规矩（巴塞尔）。"]):
        b.append(T(76, 262 + i * 24, "· " + s, 11.5, INK2, "start"))
    b.append(T(60, 338, "恐慌永远比制度快半步——制度的历史，就是追赶的历史。", 12, GOLD, "start", "h"))
    out("f2325_speed", 680, 360, b)


@reg
def f2326_firewall():
    b = [title(56, 46, "防火墙四件套：危机教会人的四件事", 18),
         sub(56, 66, "每一件都对应一种传染路径——补丁跟着漏洞走。")]
    walls = [("存款保险", "堵储户挤兑", TEAL), ("最后贷款人", "堵流动性枯竭", RED),
             ("资本要求", "堵损失放大", GOLD), ("断路器", "堵价格螺旋", TEAL)]
    for i, (s1, s2, c) in enumerate(walls):
        x = 60 + i * 145
        b.append(rect(x, 96, 130, 96, CARD, c, 3, 1.5))
        b.append(T(x + 65, 126, s1, 13, c, "middle", "h"))
        b.append(T(x + 65, 152, s2, 10.5, INK2, "middle"))
        b.append(T(x + 65, 176, "↓ 漏洞", 10, INK3, "middle"))
    b.append(T(60, 232, "防火墙不是防泡沫——泡沫照样起；", 12.5, INK, "start"))
    b.append(T(60, 256, "它防的是「一场泡沫烧穿整个系统」。这两个目标常常被混为一谈。", 12.5, INK, "start"))
    b.append(T(60, 282, "2008 恰恰烧穿了没装墙的那条跑道：同业回购。", 12, RED, "start", "h"))
    out("f2326_firewall", 680, 304, b)


# ---------------- 七 监管 ----------------
@reg
def f2327_regrowth():
    b = [title(56, 46, "监管生长表：每场危机留下一块规矩", 18),
         sub(56, 66, "规矩不是天生的，是账单换来的。")]
    rows = [["1792", "美国第一次恐慌", "州银行宪章收紧"],
            ["1907", "尼克伯克信托挤兑", "催生美联储（1913）"],
            ["1929—33", "大崩盘与银行潮", "SEC、格拉斯-斯蒂格尔、存款保险"],
            ["1987", "程序化抛售股灾", "布雷迪报告、断路器"],
            ["2008", "全球金融危机", "巴塞尔 III、压力测试、系统重要性机构"]]
    b.append(tbl(60, 92, ["年份", "危机", "长出的规矩"], rows, [90, 200, 280]))
    b.append(T(60, 272, "诺斯：制度的变迁是慢变量，但它决定快变量的振幅。", 12, INK, "start"))
    b.append(T(60, 294, "每一次「再也不许了」都真心实意——然后被记忆的半衰期慢慢稀释。", 12, GOLD, "start", "h"))
    out("f2327_regrowth", 680, 318, b)


@reg
def f2328_glasssteagall():
    b = [title(56, 46, "格拉斯-斯蒂格尔：把赌桌和保险柜分开", 18),
         sub(56, 66, "1933 年的拆分：商业银行拿存款，投资银行去冒险。")]
    b.append(rect(60, 92, 250, 150, CARD, TEAL, 3, 1.4))
    b.append(T(185, 118, "商业银行", 13.5, TEAL, "middle", "h"))
    for i, s in enumerate(["吸收存款、发放贷款", "受存款保险保护", "不碰承销与自营投机", "稳"]):
        b.append(T(74, 150 + i * 27, "· " + s, 11, INK2, "start"))
    b.append(rect(370, 92, 250, 150, CARD, RED, 3, 1.4))
    b.append(T(495, 118, "投资银行", 13.5, RED, "middle", "h"))
    for i, s in enumerate(["承销、经纪、自营", "不享受存款保险", "风险自己担", "险"]):
        b.append(T(384, 150 + i * 27, "· " + s, 11, INK2, "start"))
    b.append(line(345, 92, 345, 242, GOLD, 2.5))
    b.append(T(345, 80, "墙", 12, GOLD, "middle", "h"))
    b.append(T(60, 278, "墙在 1999 年被拆（时过境迁、边界模糊），2008 年后又被以新形式砌回——", 12, INK, "start"))
    b.append(T(60, 300, "砌墙、拆墙、再砌：监管从来不是一劳永逸，是持续的修理。", 12, GOLD, "start", "h"))
    out("f2328_glasssteagall", 680, 322, b)


@reg
def f2329_sec():
    b = [title(56, 46, "SEC 的三件工具", 18),
         sub(56, 66, "1934 年成立的证券监管机构，管的是「说真话」，不是「保证赚」。")]
    tools = [("注册", "发债发股先报备", TEAL), ("披露", "定期公开真实账目", GOLD),
             ("反欺诈", "造假要坐牢", RED)]
    for i, (s1, s2, c) in enumerate(tools):
        x = 60 + i * 195
        b.append(rect(x, 96, 175, 110, CARD, c, 3, 1.5))
        b.append(T(x + 87, 126, s1, 14, c, "middle", "h"))
        b.append(T(x + 87, 154, s2, 11, INK2, "middle"))
        b.append(T(x + 87, 178, "对投资者", 10, INK3, "middle"))
    b.append(T(60, 240, "请注意边界：SEC 不审查「值不值得买」，只审查「说没说真话」。", 12.5, INK, "start"))
    b.append(T(60, 264, "它把骗局赶出市场，不把亏损赶出市场——", 12, TEAL, "start"))
    b.append(T(60, 288, "亏损是投资的一部分，骗局不是。这条边界后来被全世界抄写。", 12, TEAL, "start", "h"))
    out("f2329_sec", 680, 312, b)


@reg
def f2330_basel():
    b = [title(56, 46, "巴塞尔三版：给全球银行定「垫子厚度」", 18),
         sub(56, 66, "资本要求（示意口径）：损失来了，先用自己的垫子顶着。")]
    for i, (nm, hh, s, c) in enumerate([("巴塞尔 I  1988", 60, "信用风险 8%", TEAL),
                                        ("巴塞尔 II  2004", 90, "风险自评", GOLD),
                                        ("巴塞尔 III  2010", 150, "更厚垫子+流动性", RED)]):
        x = 90 + i * 170
        b.append(rect(x, 250 - hh, 130, hh, SOFT, c, 2, 1.3))
        b.append(T(x + 65, 268, nm, 11.5, INK2, "middle", "h"))
        b.append(T(x + 65, 250 - hh - 10, s, 10, c, "middle"))
    b.append(T(60, 298, "垫子越厚，银行越扛得住亏——但放贷能力也越受限：", 12, INK, "start"))
    b.append(T(60, 320, "安全与活跃是一对永久矛盾，巴塞尔的每一次改版都是重新找平衡。", 12, GOLD, "start"))
    out("f2330_basel", 680, 342, b)


# ---------------- 八 预测 ----------------
@reg
def f2331_indicators():
    b = [title(56, 46, "哪些信号真的有用", 18),
         sub(56, 66, "学界检验过的领先指标对照（概要）。")]
    rows = [["信贷/GDP 缺口", "较高", "泡沫期信贷偏离常态的幅度"],
            ["资产价格远离历史均值", "较高", "涨得离谱本身就是信号"],
            ["新入场者比例", "中等", "新手占比骤升常在顶段"],
            ["媒体热度", "较低", "热度高说明泡沫已大"],
            ["具体时点", "极低", "没有任何指标能给出日子"]]
    b.append(tbl(60, 92, ["信号", "预警力", "说明"], rows, [200, 100, 270]))
    b.append(T(60, 272, "全部指标的共同短板：能告诉你「天气闷热」，", 12, INK, "start"))
    b.append(T(60, 294, "不能告诉你「雷什么时候落」。诊断与预报是两种精度。", 12, RED, "start", "h"))
    out("f2331_indicators", 680, 318, b)


@reg
def f2332_nineoffive():
    b = [title(56, 46, "「预测了过去五次衰退里的九次」", 18),
         sub(56, 66, "萨缪尔森这句玩笑的读法：报警器太灵敏，也不行。")]
    for i, (nm, hh, c) in enumerate([("报错的警铃", 90, GOLD), ("漏掉的警铃", 150, RED), ("想要的精度", 120, TEAL)]):
        x = 90 + i * 170
        b.append(rect(x, 250 - hh, 130, hh, SOFT, c, 2, 1.3))
        b.append(T(x + 65, 268, nm, 12, INK2, "middle", "h"))
    b.append(T(60, 298, "警铃太灵敏 → 天天狼来了 → 没人再信；警铃太迟钝 → 危机来了没准备。", 12, INK, "start"))
    b.append(T(60, 320, "所以宏观审慎不追求「报准哪一天」，追求「别让窟窿太大」。", 12, TEAL, "start", "h"))
    out("f2332_nineoffive", 680, 342, b)


@reg
def f2333_checklist():
    b = [title(56, 46, "泡沫清单：六个问题数一数", 18),
         sub(56, 66, "第五章解剖图的用法版——听见热门事，逐条打勾。")]
    qs = [("钱便宜吗", "贷款好借、利率低"), ("故事新吗", "「这次不一样」"),
          ("杠杆高吗", "借钱买入成风"), ("新手多吗", "身边人开始谈论"),
          ("价格离谱吗", "远超历史与租金"), ("监管在吗", "规则跟不上创新")]
    for i, (s1, s2) in enumerate(qs):
        x = 60 + (i % 3) * 200
        y = 96 + (i // 3) * 96
        b.append(rect(x, y, 180, 80, CARD, RED if i > 3 else TEAL, 3, 1.4))
        b.append(T(x + 90, y + 30, str(i + 1) + ". " + s1, 13, INK, "middle", "h"))
        b.append(T(x + 90, y + 56, s2, 10.5, INK2, "middle"))
    b.append(T(60, 300, "打勾 0—2：大概率是正常波动；3—4：留意仓位；5—6：历史书同款现场，保持距离。", 12, RED, "start", "h"))
    out("f2333_checklist", 680, 322, b)


@reg
def f2334_limits():
    b = [title(56, 46, "为什么时点无法预测", 18),
         sub(56, 66, "同样的病因，崩在哪一天取决于一条看不见的引信。")]
    b.append(rect(60, 92, 572, 60, SOFT, LINE, 3))
    b.append(T(76, 118, "病因（可查）：杠杆、估值、庞氏占比、新买家……都是慢变量，公开数据可跟踪。", 11.5, INK2, "start"))
    b.append(T(76, 140, "引信（不可查）：某个具体时点谁先抽贷、哪条消息捅破哪层窗户纸。", 11.5, RED, "start"))
    b.append(T(60, 186, "慢变量决定「会不会」，引信决定「哪一天」——", 12.5, INK, "start"))
    for i, s in enumerate(["明斯基：不稳定积累时没人报警，因为每个人都按自己的理性行事；",
                           "塔勒布：与其预测，不如让自己活在「崩了也站得住」的结构里。"]):
        b.append(T(76, 214 + i * 26, "· " + s, 11.5, INK2, "start"))
    b.append(T(60, 278, "这本书教的是数慢变量；谁要是向你推销「引信时刻表」，先让他把上一单亮出来。", 12, GOLD, "start", "h"))
    out("f2334_limits", 680, 300, b)


# ---------------- 尾 ----------------
@reg
def f2335_give():
    b = [title(56, 48, "金融下能给你的，和你别向它要的", 17)]
    b.append(rect(60, 80, 280, 170, CARD, TEAL, 3, 1.4))
    b.append(T(200, 106, "可以带走", 13.5, TEAL, "middle", "h"))
    for i, s in enumerate(["泡沫解剖五器官", "传染的两条跑道", "明斯基三态的眼力", "监管生长的对照表", "六问清单"]):
        b.append(T(74, 136 + i * 26, "· " + s, 11.5, INK2, "start"))
    b.append(rect(370, 80, 280, 170, CARD, RED, 3, 1.4))
    b.append(T(510, 106, "别向它要", 13.5, RED, "middle", "h"))
    for i, s in enumerate(["下一次崩盘的日子", "稳赚不赔的逃顶术", "对任何当下市场的判断", "对具体人物的评价", "万能指标"]):
        b.append(T(384, 136 + i * 26, "· " + s, 11.5, INK2, "start"))
    b.append(T(60, 286, "四个现场、五副器官、两张跑道、六问清单——", 12.5, INK, "start"))
    b.append(T(60, 310, "认得出形状的人，不需要预言。", 12.5, GOLD, "start", "h"))
    out("f2335_give", 680, 332, b)


@reg
def f2336_chrono():
    b = [title(56, 48, "四百年，二十四个坐标", 17),
         sub(56, 66, "只标与「狂热—崩盘—补锅」有关的节点。")]
    ax, step = axish(80, 150, 620, ["1637", "1720", "1873", "1929", "1987", "2008"])
    ups = [("1637 郁金香", True), ("1720 南海", False), ("1873 铁路", True),
           ("1929 大崩盘", False), ("1987 黑色星期一", True), ("2008 全球危机", False)]
    for i, (s, up) in enumerate(ups):
        x = 80 + i * step
        b.append(dot(x, 150, 4, PAPER, RED if up else TEAL, 1.6))
        b.append(T(x, 128 if up else 176, s, 9.5, RED if up else TEAL, "middle", "h"))
    for i, s in enumerate(["1933 格拉斯-斯蒂格尔", "1934 SEC", "1988 巴塞尔", "2010 巴塞尔 III"]):
        b.append(T(80 + i * 140, 216, s, 9.5, GOLD, "middle", "h"))
    b.append(T(80, 238, "金色的是崩盘后长出的规矩：每次补一块，拼起来就是今天的金融法墙。", 11, INK2, "start"))
    b.append(T(80, 258, "轴上间隔不等比：越近，事件越密。", 10.5, INK3, "start"))
    out("f2336_chrono", 680, 280, b)


if __name__ == "__main__":
    for f in FNS:
        f()
    print("共 %d 张" % len(FNS))
