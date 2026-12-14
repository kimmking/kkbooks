# -*- coding: utf-8 -*-
"""figs_fin2.py — 金融中卷《明天的价格今天怎么定？》全部插图（f2201—f2236）"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import svgkit as _sk
from svgkit import (svg, T, line, arrow, curve, box, chip, dot, title, sub, wrap,
                    axis, axisv, grid, bracket, badge)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "fin2-kids", "assets")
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
    o = []
    for i, (nm, v, c) in enumerate(items):
        xx = x + i * (cw + gap)
        hh = h * v / maxv
        o.append(rect(xx, y + h - hh, cw, hh, c, "none", 0, 0))
        o.append(T(xx + cw / 2, y + h + 16, nm, size, INK2))
    return "\n".join(o)


# ---------------- 序 ----------------
def f2201_map():
    b = [title(56, 46, "八章：从一次报价到一整套体系", 18),
         sub(56, 66, "红＝定价　蓝＝时间　金＝分散")]
    rows = [("一", "价格怎么被发现", "红"), ("二", "风险能不能拆开卖", "金"),
            ("三", "分散是不是免费", "金"), ("四", "钱怎么越过国境", "蓝"),
            ("五", "预期怎么自己实现", "红"), ("六", "周期是怎么回事", "蓝"),
            ("七", "价格能预测吗", "红"), ("八", "谁在市场里干活", "金")]
    for i, (n, t, c) in enumerate(rows):
        x = 60 + (i % 4) * 152
        y = 98 + (i // 4) * 84
        col = {"红": RED, "蓝": TEAL, "金": GOLD}[c]
        b.append(rect(x, y, 136, 62, CARD, col, 3, 1.6))
        b.append(badge(x + 24, y + 20, n, col, 11, 10.5))
        b.append(T(x + 38, y + 44, t, 11, INK, "start", "h"))
    out("f2201_map", 680, 274, b)


def f2202_stock():
    b = [title(56, 48, "一张股票后面站着什么", 19),
         sub(56, 68, "工厂 → 未来的利润 → 今天的一个价。三层之间全是预期。")]
    for i, (h1, h2, c) in enumerate([("实实在在的", "厂房、设备、人", TEAL), ("还没发生的", "明年、后年的利润", GOLD), ("今天看到的", "屏幕上的一个价", RED)]):
        x = 70 + i * 200
        b.append(rect(x, 100, 160, 100, CARD, c, 3, 1.6))
        b.append(T(x + 80, 130, h1, 13.5, c, "middle", "h"))
        b.append(T(x + 80, 154, h2, 10.5, INK2, "middle"))
        b.append(T(x + 80, 180, ["看得见摸得着", "全靠猜，全靠信", "天天在变"][i], 9.5, INK3, "middle"))
    b.append(arrow(232, 150, 268, 150, INK3)); b.append(arrow(432, 150, 468, 150, INK3))
    b.append(T(70, 232, "越往右，越靠近你；越往左，越靠近真相——定价就是往回走一遍。", 12, RED, "start", "h"))
    out("f2202_stock", 680, 252, b)


# ---------------- 一 价格是怎么被发现的 ----------------
def f2203_auction():
    b = [title(56, 48, "四种拍卖，四种说话方式", 19),
         sub(56, 68, "规则一变，报价的诚实程度就变。")]
    b.append(tbl(56, 96, ["规则", "怎么出价", "谁最吃亏"], [
        ["英式（加价）", "举牌往上喊", "低估的人眼睁睁看着被抢走"],
        ["荷式（减价）", "灯一路往下跳", "犹豫的人错过底价"],
        ["首价密封", "写好一价同时开", "出高的人多付冤枉钱"],
        ["次价密封", "写好一价，次高价成交", "可以照实写：出真话不吃亏"],
    ], [120, 170, 250], rh=36, size=11.5))
    b.append(T(56, 248, "最后一行的结论拿了诺贝尔奖：好规则让真话浮上来。", 11.5, RED, "start", "h"))
    out("f2203_auction", 680, 268, b)


def f2204_orderbook():
    b = [title(56, 48, "订单簿：价是怎么「吵」出来的", 19),
         sub(56, 68, "左边想卖，右边想买，中间差的那一档就是成交处。")]
    for i, p in enumerate([104, 128, 152]):
        b.append(rect(90, p, 180, 20, SOFT, RED, 2))
        b.append(T(100, p + 14, "卖 " + str(103 - i) + " 元 × " + str(10 + i * 10) + " 手", 10.5, RED, "start"))
    b.append(rect(270, 104, 4, 68, INK3, "none", 0, 0))
    for i, p in enumerate([104, 128, 152]):
        b.append(rect(410, p, 180, 20, SOFT, TEAL, 2))
        b.append(T(420, p + 14, "买 " + str(99 - i) + " 元 × " + str(30 - i * 10) + " 手", 10.5, TEAL, "start"))
    b.append(T(380, 92, "差 1 元：没人成交", 10.5, INK3, "middle"))
    b.append(T(380, 196, "有新买者出 101 元 → 跳过差价，立刻成交", 11.5, RED, "middle", "h"))
    b.append(T(60, 226, "价格不是谁定的，是两边报价相撞的那一声响。", 12, INK2, "start"))
    out("f2204_orderbook", 680, 246, b)


def f2205_marginal():
    b = [title(56, 48, "边际定价：最后一口定全价", 19),
         sub(56, 68, "决定水价的，不是第一杯解的渴，是最后一杯的急。")]
    bars(80, 96, [("第 1 杯", 100, RED), ("第 2 杯", 62, RED), ("第 3 杯", 38, GOLD), ("第 4 杯", 22, GOLD), ("第 5 杯", 10, TEAL)], cw=60, gap=22, h=110)
    b.append(T(142, 82, "渴极了", 10, INK3)); b.append(T(404, 182, "不太渴", 10, INK3))
    b.append(T(80, 240, "同一种东西，不同的人、不同的时刻，值不同——成交价落在边际那一档。", 11.5, INK2, "start"))
    out("f2205_marginal", 680, 260, b)


def f2206_equilibrium():
    b = [title(56, 48, "一般均衡：所有市场同时落座", 19),
         sub(56, 68, "粮价动了会推布价，布价动了又回头推粮价。")]
    import math
    for i, (x, y, lab) in enumerate([(200, 140, "粮市"), (480, 140, "布市"), (340, 230, "工钱"), (340, 80, "利息")]):
        b.append(rect(x - 66, y - 24, 132, 48, CARD, TEAL, 3, 1.5))
        b.append(T(x, y + 6, lab, 13, TEAL, "middle", "h"))
    for x1, y1, x2, y2 in [(266, 140, 414, 140), (414, 164, 372, 206), (308, 206, 266, 164), (322, 104, 240, 118), (358, 104, 440, 118)]:
        b.append(line(x1, y1, x2, y2, LINE, 1.4, marker=None))
    b.append(T(60, 274, "一个市场的变化会一圈圈推到所有市场——均衡是全体同时安静下来。", 12, RED, "start", "h"))
    out("f2206_equilibrium", 680, 294, b)


# ---------------- 二 风险能不能拆开卖 ----------------
def f2207_pieces():
    b = [title(56, 48, "风险切薄了才敢接", 19),
         sub(56, 68, "一人扛一艘船的风险扛不动；一百人各扛一板，就扛得动。")]
    b.append(rect(70, 96, 200, 110, CARD, RED, 3, 1.6))
    b.append(T(170, 126, "不切", 13.5, RED, "middle", "h"))
    for i, l in enumerate(wrap("船主一人扛：一条船沉了，全家破产。没人敢接。", 13)):
        b.append(T(90, 152 + i * 17, l, 10.5, INK2, "start"))
    b.append(rect(410, 96, 200, 110, CARD, TEAL, 3, 1.6))
    b.append(T(510, 126, "切成一百份", 13.5, TEAL, "middle", "h"))
    for i, l in enumerate(wrap("一百个货主各担一份：谁家都伤不到筋骨，有人愿意接。", 13)):
        b.append(T(430, 152 + i * 17, l, 10.5, INK2, "start"))
    b.append(arrow(272, 151, 408, 151, INK3))
    b.append(T(70, 232, "保险、期货、期权，全是「切」的手艺——切的对象各不相同。", 12, RED, "start", "h"))
    out("f2207_pieces", 680, 252, b)


def f2208_insurance():
    b = [title(56, 48, "大数定律的直觉：人多出准", 19),
         sub(56, 68, "一个人哪年出事没法说，一千个人哪年出几个，很能说。")]
    axis(80, 200, 620, [80, 230, 380, 530, 620], ["1 人", "10 人", "100 人", "1000 人", "10000 人"], above=False)
    bars(90, 96, [("年赔付波动", 90, RED), ("", 55, RED), ("", 30, GOLD), ("", 16, TEAL), ("", 10, TEAL)], cw=88, gap=26, h=100)
    b.append(T(134, 84, "极端", 10, INK3)); b.append(T(482, 184, "几乎可以预算", 10, TEAL, "middle", "h"))
    b.append(T(80, 236, "参保的人越多，赔付越像一张确定的账单——保险公司的底气全在这。", 11.5, INK2, "start"))
    out("f2208_insurance", 680, 256, b)


def f2209_option():
    b = [title(56, 48, "期权：把「权利」单卖", 19),
         sub(56, 68, "买家买的是权利不是义务；卖家收钱担义务。")]
    b.append(rect(60, 96, 280, 116, CARD, TEAL, 3, 1.6))
    b.append(T(200, 124, "买家：付一笔小钱", 13.5, TEAL, "middle", "h"))
    for i, l in enumerate(wrap("买到「将来按约定价买」的权利。行情不利，最多损失那笔小钱；行情有利，赚头不封顶。", 15)):
        b.append(T(80, 150 + i * 17, l, 10.5, INK2, "start"))
    b.append(rect(340, 96, 280, 116, CARD, GOLD, 3, 1.6))
    b.append(T(480, 124, "卖家：收一笔小钱", 13.5, GOLD, "middle", "h"))
    for i, l in enumerate(wrap("收下权利费，担起「对方要买就得卖」的义务。行情大动，赔起来不封顶。", 15)):
        b.append(T(360, 150 + i * 17, l, 10.5, INK2, "start"))
    b.append(T(60, 240, "权利与义务拆开卖，是金融里最干净的一次分工。", 12, RED, "start", "h"))
    out("f2209_option", 680, 260, b)


def f2210_payoff():
    b = [title(56, 48, "一张看涨期权的损益", 19),
         sub(56, 68, "亏损有地板，收益没天花板——代价是先付的权利金。")]
    axis(80, 200, 620, [80, 230, 380, 530, 620], ["大跌", "低于约定价", "约定价", "大涨", ""], above=False)
    pts = [(80, 176), (300, 176), (380, 150), (620, 60)]
    b.append(polyline(pts, RED, 2))
    b.append(line(80, 176, 620, 176, LINE, 1.2, dash="5 3", marker=None))
    b.append(T(180, 192, "最多亏权利金", 10, TEAL, "middle", "h"))
    b.append(T(540, 74, "赚头不封顶", 10, RED, "middle", "h"))
    b.append(dot(380, 150, 4, PAPER, RED, 1.6))
    b.append(T(380, 136, "回本点", 10, INK3, "middle"))
    b.append(T(80, 236, "示意：不含权利金利息等细节，形状本身才是重点。", 10.5, INK3, "start"))
    out("f2210_payoff", 680, 256, b)


# ---------------- 三 分散是不是免费的午餐 ----------------
def f2211_corr():
    b = [title(56, 48, "相关性决定分散的成色", 19),
         sub(56, 68, "一起涨跌的篮子，放多少个都等于一个篮子。")]
    b.append(rect(60, 96, 270, 116, CARD, RED, 3, 1.6))
    b.append(T(195, 124, "同涨同跌（相关性高）", 12.5, RED, "middle", "h"))
    for i, l in enumerate(wrap("两个篮子其实是一条绳上的：一只摔了另一只跟着摔。分散是假的。", 15)):
        b.append(T(80, 150 + i * 17, l, 10.5, INK2, "start"))
    b.append(rect(350, 96, 270, 116, CARD, TEAL, 3, 1.6))
    b.append(T(485, 124, "一涨一跌（相关性低）", 12.5, TEAL, "middle", "h"))
    for i, l in enumerate(wrap("一只摔时另一只稳住——总账被抹平。分散是真的。", 15)):
        b.append(T(370, 150 + i * 17, l, 10.5, INK2, "start"))
    b.append(T(60, 240, "马科维茨的贡献：把「搭配」变成可算的东西。", 12, INK2, "start"))
    out("f2211_corr", 680, 260, b)


def f2212_portfolio():
    b = [title(56, 48, "篮子越多，波动越平", 19),
         sub(56, 68, "从 1 只到 20 只（相关性低时），波动一路下滑。")]
    axis(80, 210, 620, [80, 230, 380, 530, 620], ["1 只", "5 只", "10 只", "20 只", "市场"], above=False)
    pts = [(95, 96), (245, 128), (395, 148), (545, 162), (610, 168)]
    b.append(polyline(pts, RED, 2))
    for x, y in pts:
        b.append(dot(x, y, 4, PAPER, RED, 1.6))
    b.append(T(120, 84, "波动（风险）", 10.5, RED, "middle", "h"))
    b.append(T(80, 240, "下滑最快的段在前几只：分散的第一批篮子最值钱。", 11.5, INK2, "start"))
    out("f2212_portfolio", 680, 260, b)


def f2213_sharpe():
    b = [title(56, 48, "夏普的线：风险有价", 19),
         sub(56, 68, "从「白拿的无风险收益」出发，往上是一条补偿的斜线。")]
    axis(80, 210, 620, [80, 350, 620], ["零风险", "一点点波动", "大波动"], above=False)
    b.append(polyline([(80, 150), (620, 84)], TEAL, 2))
    b.append(dot(80, 150, 4.5, PAPER, TEAL, 1.6))
    b.append(T(80, 134, "无风险收益", 10.5, TEAL, "start", "h"))
    b.append(T(420, 108, "波动每多一分，补偿多一分", 10.5, TEAL, "middle", "h"))
    b.append(T(80, 240, "线上的每一个点都是一个组合：想多赚，先量一量自己扛得住几分波动。", 11.5, INK2, "start"))
    out("f2213_sharpe", 680, 260, b)


def f2214_kelly():
    b = [title(56, 48, "凯利的提醒：优势也会被押没", 19),
         sub(56, 68, "押太少浪费机会，押太多一次出局。")]
    axis(80, 210, 620, [80, 230, 380, 530, 620], ["押 10%", "押 25%", "押 50%", "押 75%", "全押"], above=False)
    pts = [(95, 170), (245, 110), (395, 92), (545, 150), (610, 196)]
    b.append(polyline(pts, RED, 2))
    for x, y in pts:
        b.append(dot(x, y, 4, PAPER, RED, 1.6))
    b.append(T(395, 76, "长期增速的峰：押得恰到好处", 10.5, RED, "middle", "h"))
    b.append(T(80, 240, "示意：胜率赔率固定时，长期增长随押注比例先升后坠。", 10.5, INK3, "start"))
    out("f2214_kelly", 680, 260, b)


# ---------------- 四 钱怎么越过国境 ----------------
def f2215_fx():
    b = [title(56, 48, "汇率：两张货币的兑换台", 19),
         sub(56, 68, "汇率不是价格表上的一个数，是两国出价相撞的响。")]
    b.append(rect(70, 100, 240, 106, CARD, RED, 3, 1.6))
    b.append(T(190, 128, "想要外币的人", 13.5, RED, "middle", "h"))
    for i, l in enumerate(wrap("进口商、出境游客、买外国资产的人——他们拿本币换外币。", 15)):
        b.append(T(90, 154 + i * 17, l, 10.5, INK2, "start"))
    b.append(rect(370, 100, 240, 106, CARD, TEAL, 3, 1.6))
    b.append(T(490, 128, "想要本币的人", 13.5, TEAL, "middle", "h"))
    for i, l in enumerate(wrap("出口商、入境游客、投资本国的人——他们拿外币换本币。", 15)):
        b.append(T(390, 154 + i * 17, l, 10.5, INK2, "start"))
    b.append(arrow(312, 153, 368, 153, INK3))
    b.append(T(340, 92, "汇率", 12, GOLD, "middle", "h"))
    b.append(T(70, 232, "谁的需求压过谁，汇率就往哪边走。", 12, INK2, "start"))
    out("f2215_fx", 680, 252, b)


def f2216_bop():
    b = [title(56, 48, "国际收支：一张对折的大表", 19),
         sub(56, 68, "经常账户管货与劳务，资本账户管投资与借款。")]
    b.append(rect(60, 96, 280, 116, CARD, TEAL, 3, 1.6))
    b.append(T(200, 124, "经常账户", 13.5, TEAL, "middle", "h"))
    for i, l in enumerate(wrap("卖出去的货、运过去的劳务、收到的利息——当期「挣」的部分。", 15)):
        b.append(T(80, 150 + i * 17, l, 10.5, INK2, "start"))
    b.append(rect(340, 96, 280, 116, CARD, GOLD, 3, 1.6))
    b.append(T(480, 124, "资本账户", 13.5, GOLD, "middle", "h"))
    for i, l in enumerate(wrap("买进来的债券、投进来的工厂、借来的钱——跨期「借」的部分。", 15)):
        b.append(T(360, 150 + i * 17, l, 10.5, INK2, "start"))
    b.append(T(60, 240, "两栏加总必须对上：今天的逆差，就是别人今天借你的顺差。", 12, RED, "start", "h"))
    out("f2216_bop", 680, 260, b)


def f2217_bretton():
    b = [title(56, 48, "布雷顿森林的塔", 19),
         sub(56, 68, "各国货币钉美元，美元钉黄金：一座三层塔。")]
    b.append(rect(230, 84, 220, 46, CARD, GOLD, 3, 1.8))
    b.append(T(340, 112, "黄金：35 美元一盎司（承诺）", 12, GOLD, "middle", "h"))
    b.append(rect(230, 138, 220, 46, CARD, RED, 3, 1.8))
    b.append(T(340, 166, "美元：储备货币", 12, RED, "middle", "h"))
    for i in range(4):
        b.append(rect(110 + i * 124, 192, 104, 40, CARD, TEAL, 3, 1.4))
        b.append(T(162 + i * 124, 216, ["各国 A", "各国 B", "各国 C", "各国 D"][i], 11, TEAL, "middle", "h"))
    for i in range(4):
        b.append(line(162 + i * 124, 192, 320 if i < 2 else 360, 184, LINE, 1.3, marker=None))
    b.append(T(80, 252, "塔能站住，靠最上层的承诺撑得住——1971 年，承诺撤了。", 12, RED, "start", "h"))
    out("f2217_bretton", 680, 272, b)


def f2218_triffin():
    b = [title(56, 48, "特里芬难题：一个死循环", 19),
         sub(56, 68, "世界越需要美元，美元就越往外流；流得越多，承诺越悬。")]
    for i, (h1, h2, c) in enumerate([("世界要用美元结算", "美元必须流出美国", TEAL), ("流出越多，境外美元越多", "兑现黄金的潜在压力越大", GOLD), ("承诺越悬，信心越薄", "塔基松动，塔顶告急", RED)]):
        y = 96 + i * 56
        b.append(rect(90 + i * 20, y, 500, 44, CARD, c, 3, 1.4))
        b.append(T(110 + i * 20, y + 26, h1, 12, c, "start", "h"))
        b.append(T(330 + i * 20, y + 26, h2, 10.5, INK2, "start"))
    b.append(T(90, 264, "矛盾无解，只能拆塔——1971 年拆的正是塔顶的黄金承诺。", 12, RED, "start", "h"))
    out("f2218_triffin", 680, 284, b)


# ---------------- 五 预期怎么自己实现 ----------------
def f2219_mrmarket():
    b = [title(56, 48, "市场先生的两次报价", 19),
         sub(56, 68, "同一家工厂，同一个月，两种价——都是他报的。")]
    b.append(rect(60, 96, 270, 116, CARD, RED, 3, 1.6))
    b.append(T(195, 124, "心情差的那天", 13, RED, "middle", "h"))
    for i, l in enumerate(wrap("报价腰斩：「工厂要完了」。听故事的人，好像也说得通。", 15)):
        b.append(T(80, 150 + i * 17, l, 10.5, INK2, "start"))
    b.append(rect(350, 96, 270, 116, CARD, TEAL, 3, 1.6))
    b.append(T(485, 124, "心情好的那天", 13, TEAL, "middle", "h"))
    for i, l in enumerate(wrap("报价翻倍：「前途无量」。换个故事，也说得通。", 15)):
        b.append(T(370, 150 + i * 17, l, 10.5, INK2, "start"))
    b.append(T(60, 240, "工厂没变，变的是故事——格雷厄姆说：这是他的脾气，不是你的错。", 12, INK2, "start"))
    out("f2219_mrmarket", 680, 260, b)


def f2220_loop():
    b = [title(56, 48, "自我实现：预言怎么成真", 19),
         sub(56, 68, "预期 → 行动 → 现实 → 更强的预期，一圈比一圈紧。")]
    for i, (h1, c) in enumerate([("预期涨价", RED), ("抢在涨价前买", GOLD), ("真的涨价了", TEAL), ("预期更笃定", RED)]):
        x = 70 + i * 146
        b.append(rect(x, 106, 124, 52, CARD, c, 3, 1.5))
        b.append(T(x + 62, 136, h1, 11.5, c, "middle", "h"))
        if i < 3:
            b.append(arrow(x + 126, 132, x + 144, 132, INK3))
    b.append(curve(600, 160, 340, 226, 132, 160, INK3, 1.6, dash="5 3"))
    b.append(T(340, 226, "转回第一格：一圈比一圈紧", 11, INK3, "middle"))
    b.append(T(70, 252, "这个环没有固定的第一格——它可以从传言开始，也可以从一条真消息开始。", 12, INK2, "start"))
    out("f2220_loop", 680, 272, b)


def f2221_narrative():
    b = [title(56, 48, "故事的传染曲线", 19),
         sub(56, 68, "故事跟传染病一样传播：听说的人越多，信的人越多。")]
    import math
    axis(80, 210, 620, [80, 230, 380, 530, 620], ["冒头", "发酵", "人人都在讲", "见顶", "退潮"], above=False)
    pts = []
    for i in range(41):
        t = i / 40
        x = 80 + t * 540
        y = 210 - (math.exp(-((t - 0.42) ** 2) / 0.06)) * 140
        pts.append((x, y))
    b.append(polyline(pts, RED, 2))
    b.append(T(450, 110, "讲的人密度", 10.5, RED, "middle", "h"))
    b.append(T(80, 240, "希勒的提醒：价格的高峰，常和「人人都在讲」重合——故事到了饱和点。", 11.5, INK2, "start"))
    out("f2221_narrative", 680, 260, b)


def f2222_lifecycle():
    b = [title(56, 48, "一辈子摊平：生命周期的账", 19),
         sub(56, 68, "年轻借、中年存、老年花——用预期收入安排今天。")]
    axis(80, 210, 620, [80, 230, 380, 530, 620], ["20 岁", "35 岁", "50 岁", "65 岁", "80 岁"], above=False)
    pts = [(95, 176), (245, 128), (395, 92), (545, 108), (610, 140)]
    b.append(polyline(pts, TEAL, 2, dash="6 3"))
    b.append(polyline([(95, 196), (245, 168), (395, 140), (545, 158), (610, 186)], GOLD, 1.6, dash="2 3"))
    b.append(T(100, 86, "收入曲线", 10.5, TEAL, "start", "h"))
    b.append(T(100, 200, "消费曲线", 10.5, GOLD, "start", "h"))
    b.append(T(80, 240, "收入起伏大，消费被熨平——中间那段差额，就是储蓄的来处。", 11.5, INK2, "start"))
    out("f2222_lifecycle", 680, 260, b)


# ---------------- 六 周期是怎么回事 ----------------
def f2223_juglar():
    b = [title(56, 48, "朱格拉中周期：十年一个呼吸", 19),
         sub(56, 68, "繁荣 → 过热 → 收缩 → 复苏，周而复始。")]
    axis(80, 210, 620, [80, 215, 350, 485, 620], ["繁荣", "过热", "收缩", "复苏", "繁荣"], above=False)
    pts = [(95, 120), (230, 84), (365, 150), (500, 178), (610, 120)]
    b.append(polyline(pts, RED, 2))
    for x, y in pts:
        b.append(dot(x, y, 4, PAPER, RED, 1.6))
    b.append(T(300, 95, "信心最满", 10.5, RED, "middle", "h"))
    b.append(T(500, 196, "出清最狠", 10.5, TEAL, "middle", "h"))
    b.append(T(80, 240, "朱格拉的发现：危机不是事故，是循环的一个固定相位。", 11.5, INK2, "start"))
    out("f2223_juglar", 680, 260, b)


def f2224_kondratiev():
    b = [title(56, 48, "长波：五十年一波的技术换血", 19),
         sub(56, 68, "蒸汽 → 铁路 → 电气 → 汽车 → 信息技术：每一波都重塑价格。")]
    axis(80, 210, 620, [80, 230, 380, 530, 620], ["1780s", "1840s", "1890s", "1940s", "1970s"], above=False)
    pts = [(95, 170), (245, 110), (395, 170), (545, 110), (610, 150)]
    b.append(polyline(pts, TEAL, 2))
    for x, y in pts:
        b.append(dot(x, y, 4, PAPER, TEAL, 1.6))
    b.append(T(100, 94, "上升段：新技术铺开", 10, TEAL, "start", "h"))
    b.append(T(300, 200, "下降段：旧产能出清", 10, INK3, "start"))
    b.append(T(80, 240, "长波争了几十年：存在有数据，成因仍在吵——记住「有波」，别急着押「第几波」。", 10.5, INK2, "start"))
    out("f2224_kondratiev", 680, 260, b)


def f2225_lags():
    b = [title(56, 48, "周期为什么难治：三段时滞", 19),
         sub(56, 68, "认出来要时间，拍板要时间，药效要时间。")]
    for i, (h1, h2, c) in enumerate([("认知时滞", "数据要等，口径要核", RED), ("决策时滞", "要开会，要权衡", GOLD), ("生效时滞", "传导要几个月到一两年", TEAL)]):
        x = 70 + i * 200
        b.append(rect(x, 100, 160, 100, CARD, c, 3, 1.6))
        b.append(T(x + 80, 130, h1, 13, c, "middle", "h"))
        b.append(T(x + 80, 154, h2, 10, INK2, "middle"))
    b.append(arrow(232, 150, 268, 150, INK3)); b.append(arrow(432, 150, 468, 150, INK3))
    b.append(T(70, 232, "三段加起来，药到病除变成「药到病缓」——周期因此一次次走过头。", 12, RED, "start", "h"))
    out("f2225_lags", 680, 252, b)


def f2226_granger():
    b = [title(56, 48, "先于，不等于导致", 19),
         sub(56, 68, "公鸡总在日出前叫——但太阳不是它叫起来的。")]
    axis(80, 180, 620, [80, 230, 380, 530, 620], ["第 1 月", "第 2 月", "第 3 月", "第 4 月", ""], above=False)
    pts_a = [(95, 150), (245, 138), (395, 120), (545, 100)]
    pts_b = [(95, 170), (245, 158), (395, 146), (545, 130)]
    b.append(polyline(pts_a, RED, 2))
    b.append(polyline(pts_b, TEAL, 2, dash="6 3"))
    b.append(T(110, 136, "指标 A（先动）", 10.5, RED, "start", "h"))
    b.append(T(110, 186, "指标 B（后动）", 10.5, TEAL, "start", "h"))
    b.append(T(80, 236, "格兰杰因果只说「先后」，不说「因果」——把先后当因果，冤案就是这么来的。", 11.5, INK2, "start"))
    out("f2226_granger", 680, 256, b)


# ---------------- 七 价格能预测吗 ----------------
def f2227_walk():
    b = [title(56, 48, "随机游走：醉汉的脚印", 19),
         sub(56, 68, "每一步的方向和上一步无关——猜下一步，胜率一半。")]
    import math, random
    random.seed(7)
    pts = [(80, 150)]
    x, y = 80, 150
    for i in range(27):
        x += 20
        y += random.choice([-16, -9, 9, 16])
        y = max(60, min(196, y))
        pts.append((x, y))
    b.append(polyline(pts, RED, 1.8))
    b.append(T(80, 236, "这不是随机画的段子——它是用固定规则模拟出的「无消息市场」。", 11.5, INK2, "start"))
    b.append(T(80, 256, "巴歇利耶 1900 年先想到它；人们花了七十年才承认它当真。", 11.5, INK3, "start"))
    out("f2227_walk", 680, 276, b)


def f2228_emh():
    b = [title(56, 48, "有效市场的三档", 19),
         sub(56, 68, "信息被消化得越干净，靠信息赢的余地越小。")]
    for i, (h1, h2, c) in enumerate([("弱式", "历史价格已被消化——看图表赢不了", TEAL), ("半强式", "公开消息也已被消化——看新闻赢不了", GOLD), ("强式", "连内幕都已消化——几乎没余地", RED)]):
        y = 96 + i * 54
        b.append(rect(90 + i * 20, y, 500, 42, CARD, c, 3, 1.4))
        b.append(T(110 + i * 20, y + 26, h1, 12.5, c, "start", "h"))
        b.append(T(230 + i * 20, y + 26, h2, 10.5, INK2, "start"))
    b.append(T(90, 268, "法玛的三档是一把尺子，不是判决书——市场在几档之间来回，正是本章的看点。", 11.5, RED, "start", "h"))
    out("f2228_emh", 680, 288, b)


def f2229_vote():
    b = [title(56, 48, "投票机与称重机", 19),
         sub(56, 68, "短期价格跟着情绪跑，长期价格贴着价值走。")]
    axis(80, 210, 620, [80, 230, 380, 530, 620], ["第 1 年", "第 2 年", "第 3 年", "第 5 年", "第 10 年"], above=False)
    pts_v = [(95, 150), (245, 142), (395, 132), (545, 122), (610, 116)]
    b.append(polyline(pts_v, TEAL, 2, dash="6 3"))
    pts_p = [(95, 150), (170, 100), (245, 160), (320, 90), (395, 155), (470, 110), (545, 130), (610, 122)]
    b.append(polyline(pts_p, RED, 1.6))
    b.append(T(120, 136, "价值（虚线）", 10.5, TEAL, "start", "h"))
    b.append(T(120, 96, "价格（实线）：绕来绕去", 10.5, RED, "start", "h"))
    b.append(T(80, 240, "巴菲特引格雷厄姆：短期是投票机，长期是称重机——两台机器是同一台。", 11, INK2, "start"))
    out("f2229_vote", 680, 260, b)


def f2230_survivor():
    b = [title(56, 48, "连续猜对的人：运气还是本事", 19),
         sub(56, 68, "一千人抛硬币，七轮之后总会剩几个「全对」的。")]
    axis(80, 200, 620, [80, 230, 380, 530, 620], ["1000 人", "500 人", "250 人", "125 人", "63 人"], above=False)
    bars(90, 96, [("剩余人数", 100, RED), ("", 50, RED), ("", 25, GOLD), ("", 13, GOLD), ("", 6, TEAL)], cw=88, gap=26, h=100)
    for i, v in enumerate([100, 50, 25, 13, 6]):
        b.append(T(134 + i * 114, 96 + 100 - v * 100 / 100 - 12, str(int(v)), 10, INK3, "middle"))
    b.append(T(80, 240, "剩下的几位不是神仙——样本够大，必然有人一路对到底。看「幸存者」之前，先看分母。", 11, INK2, "start"))
    out("f2230_survivor", 680, 260, b)


# ---------------- 八 谁在市场里干活 ----------------
def f2231_players():
    b = [title(56, 48, "市场的分工图", 19),
         sub(56, 68, "你以为在跟「市场」交易，其实是在跟一串人打交道。")]
    b.append(rect(250, 88, 180, 48, CARD, RED, 3, 1.6))
    b.append(T(340, 116, "你（投资者）", 12.5, RED, "middle", "h"))
    b.append(rect(70, 170, 130, 48, CARD, TEAL, 3, 1.4))
    b.append(T(135, 198, "经纪：代下单", 11, TEAL, "middle", "h"))
    b.append(rect(215, 170, 130, 48, CARD, TEAL, 3, 1.4))
    b.append(T(280, 198, "做市：报买卖价", 11, TEAL, "middle", "h"))
    b.append(rect(360, 170, 130, 48, CARD, TEAL, 3, 1.4))
    b.append(T(425, 198, "清算：担保成交", 11, TEAL, "middle", "h"))
    b.append(rect(505, 170, 130, 48, CARD, GOLD, 3, 1.4))
    b.append(T(570, 198, "指数：编标尺", 11, GOLD, "middle", "h"))
    b.append(line(300, 136, 135, 170, LINE, 1.3, marker=None))
    b.append(line(340, 136, 280, 170, LINE, 1.3, marker=None))
    b.append(line(380, 136, 425, 170, LINE, 1.3, marker=None))
    b.append(line(410, 136, 570, 170, LINE, 1.3, marker=None))
    b.append(T(70, 244, "每一环都收一小笔费用——费用不大，复利惊人（下一张图）。", 12, INK2, "start"))
    out("f2231_players", 680, 264, b)


def f2232_index():
    b = [title(56, 48, "指数基金：买下整个市场", 19),
         sub(56, 68, "不挑股票，只按标尺全部拿一点——挑错的风险就没了。")]
    b.append(tbl(56, 96, ["", "主动挑选", "指数持有"], [
        ["动作", "研究、选股、换仓", "照标尺全买"],
        ["费用", "研究费+换手费", "几乎只有管理费"],
        ["输赢", "可能赢市场也可能输", "拿到市场平均"],
    ], [110, 210, 210], rh=36, size=11.5))
    b.append(T(56, 248, "「平均」听起来平淡，长期看它跑赢大多数会挑的人——原因在下一条。", 11.5, TEAL, "start", "h"))
    out("f2232_index", 680, 268, b)


def f2233_costs():
    b = [title(56, 48, "1% 的年费，30 年吃掉多少", 19),
         sub(56, 68, "费用不大，但它每年都从复利的本钱上切一刀。")]
    axis(80, 210, 620, [80, 230, 380, 530, 620], ["0 年", "10 年", "20 年", "30 年", "40 年"], above=False)
    pts_a = [(95, 170), (245, 148), (395, 122), (545, 92), (610, 78)]
    pts_b = [(95, 170), (245, 156), (395, 140), (545, 122), (610, 110)]
    b.append(polyline(pts_a, TEAL, 2))
    b.append(polyline(pts_b, RED, 2, dash="6 3"))
    b.append(T(120, 158, "无费用（示意）", 10.5, TEAL, "start", "h"))
    b.append(T(240, 172, "年费 1%（示意）", 10.5, RED, "start", "h"))
    b.append(T(80, 240, "同样的收益假设，四十年后两条线差出一大截——差的正是被切走的那一截。", 11, INK2, "start"))
    out("f2233_costs", 680, 260, b)


def f2234_auction2():
    b = [title(56, 48, "把拍卖设计用到真金白银上", 19),
         sub(56, 68, "频谱拍卖：规则改一版，同样的资源卖得更多。")]
    bars(90, 100, [("旧规则", 45, RED), ("新规则（同步加价）", 82, TEAL)], cw=120, gap=60, h=110, size=11)
    b.append(T(230, 86, "示意：机制升级后收入与匹配质量双双上升", 10.5, INK3, "middle"))
    b.append(T(80, 246, "米尔格罗姆们的活儿：给看不见的无线电频谱找一个「吵出真话」的会场。", 11.5, INK2, "start"))
    out("f2234_auction2", 680, 266, b)


# ---------------- 尾 ----------------
def f2235_give():
    b = [title(56, 48, "金融中能给你的，和你别向它要的", 19),
         sub(56, 68, "它给概率和结构，不给确定性和预告。")]
    b.append(rect(60, 100, 270, 150, CARD, TEAL, 3, 1.6))
    b.append(T(195, 128, "它能给", 14, TEAL, "middle", "h"))
    for i, l in enumerate(["一套拆风险的手艺", "看懂报价的几层透镜", "分散与费用的账本", "判断「谁在说话」的尺子"]):
        b.append(T(80, 158 + i * 24, "· " + l, 11, INK2, "start"))
    b.append(rect(350, 100, 270, 150, CARD, RED, 3, 1.6))
    b.append(T(485, 128, "它不能给", 14, RED, "middle", "h"))
    for i, l in enumerate(["明天的确切价格", "稳赚的组合", "永远有效的规律", "替你扛住的亏损"]):
        b.append(T(370, 158 + i * 24, "· " + l, 11, INK2, "start"))
    b.append(T(60, 274, "本册不给投资建议；所有算例均为虚构示意，不构成对任何当下市场的判断。", 11.5, RED, "start", "h"))
    out("f2235_give", 680, 294, b)


# ---------------- 附 ----------------
def f2236_chrono():
    b = [title(56, 48, "三百年，三十个坐标", 18),
         sub(56, 66, "只标与「定价」有关的节点。")]
    axis(80, 130, 620, [80, 200, 320, 440, 530, 620],
         ["1738", "1900", "1952", "1973", "1976", "2020"], above=False)
    for x, lab, up in [(95, "丹尼尔·伯努利", True), (210, "巴歇利耶", False), (330, "马科维茨", True),
                       (450, "期权定价", False), (540, "第一只指数基金", True), (615, "拍卖诺奖", False)]:
        b.append(dot(x, 130, 4, PAPER, RED, 1.6))
        b.append(T(x, 112 if up else 154, lab, 9.5, RED if up else TEAL, "middle", "h"))
    b.append(T(80, 196, "轴上的间隔不等比：离今天越近，工具越多，争论也越细。", 11, INK2, "start"))
    out("f2236_chrono", 680, 218, b)


ALL = [f2201_map, f2202_stock, f2203_auction, f2204_orderbook, f2205_marginal, f2206_equilibrium,
       f2207_pieces, f2208_insurance, f2209_option, f2210_payoff,
       f2211_corr, f2212_portfolio, f2213_sharpe, f2214_kelly,
       f2215_fx, f2216_bop, f2217_bretton, f2218_triffin,
       f2219_mrmarket, f2220_loop, f2221_narrative, f2222_lifecycle,
       f2223_juglar, f2224_kondratiev, f2225_lags, f2226_granger,
       f2227_walk, f2228_emh, f2229_vote, f2230_survivor,
       f2231_players, f2232_index, f2233_costs, f2234_auction2,
       f2235_give, f2236_chrono]

if __name__ == "__main__":
    for f in ALL:
        f()
    print("共", len(ALL), "张")
