# -*- coding: utf-8 -*-
"""figs_law.py — 法律卷《凭什么这样判？》全部插图（f1501—f1536）"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import svgkit as _sk
from svgkit import (svg, T, line, arrow, curve, box, chip, dot, title, sub, wrap,
                    axis, axisv, grid, bracket, badge)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "law-kids", "assets")
os.makedirs(A, exist_ok=True)

PAPER = "#f4f3ee"
INK = "#1c201d"; INK2 = "#464c47"; INK3 = "#868d87"
RED = "#2f5a45"; TEAL = "#7a4a2b"; GOLD = "#97772c"
LINE = "#d6d9d3"; CARD = "#fcfbf7"; SOFT = "#e9eae5"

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


def tbl(x, y, cols, rows, cw, rh=26, hh=30, size=12, col=None):
    col = col or RED
    o = [rect(x, y, sum(cw), hh, SOFT, LINE)]
    cx = x
    for i, c in enumerate(cols):
        o.append(T(cx + cw[i] / 2, y + hh / 2 + 4.5, c, size, col, "middle", "h"))
        cx += cw[i]
    for j, r in enumerate(rows):
        yy = y + hh + j * rh
        if j % 2 == 1:
            o.append(rect(x, yy, sum(cw), rh, "#f9f8f4", "none", 0))
        o.append(line(x, yy + rh, x + sum(cw), yy + rh, LINE, 0.8))
        cx = x
        for i, c in enumerate(r):
            o.append(T(cx + cw[i] / 2, yy + rh / 2 + 4.5, c, size - 0.5, INK2))
            cx += cw[i]
    o.append(rect(x, y, sum(cw), hh + len(rows) * rh, "none", LINE))
    return "\n".join(o)


def steps(x, y, items, bw=100, gap=14, h=56, col=None):
    o = []
    for i, s in enumerate(items):
        xx = x + i * (bw + gap)
        c = col[i] if isinstance(col, list) else (col or RED)
        o.append(rect(xx, y, bw, h, CARD, c, 3, 1.3))
        o.append(T(xx + bw / 2, y + h / 2 + 4, s, 11, INK, "middle", "h"))
        if i < len(items) - 1:
            o.append(arrow(xx + bw, y + h / 2, xx + bw + gap - 3, y + h / 2, INK3, 1.2))
    return "\n".join(o)


# ---------------- 序 ----------------
def f1501_three():
    b = [title(56, 50, "一次判决，要过三道关", 19),
         sub(56, 72, "事实是什么 → 该用哪条规则 → 规则怎么落到这件事上。")]
    b.append(rect(60, 106, 165, 92, CARD, TEAL, 3, 1.6))
    b.append(T(142, 138, "① 事实", 15, TEAL, "middle", "h"))
    b.append(T(142, 164, "发生了什么？", 10.5, INK3))
    b.append(rect(258, 106, 165, 92, CARD, RED, 3, 1.6))
    b.append(T(340, 138, "② 规则", 15, RED, "middle", "h"))
    b.append(T(340, 164, "哪一条适用？", 10.5, INK3))
    b.append(rect(456, 106, 165, 92, CARD, GOLD, 3, 1.6))
    b.append(T(538, 138, "③ 判决", 15, GOLD, "middle", "h"))
    b.append(T(538, 164, "该怎么处理？", 10.5, INK3))
    b.append(arrow(228, 152, 252, 152, INK3, 1.6))
    b.append(arrow(426, 152, 450, 152, INK3, 1.6))
    b.append(T(60, 232, "三道关，每一道都能出错，也都必须给理由。", 12, INK2, "start"))
    b.append(T(60, 254, "「我觉得不公平」跳过了前两道，所以它不是理由。", 12, RED, "start", "h"))
    out("f1501_three", 680, 276, b)


def f1502_map():
    b = [title(56, 46, "八章：从「哪来的」到「会不会错」", 18),
         sub(56, 66, "绿＝规则　赭＝理由　金＝程序")]
    rows = [("一", "规矩从哪来", "绿"), ("二", "它凭什么管你", "绿"), ("三", "规则怎么落地", "赭"),
            ("四", "事实怎么认定", "金"), ("五", "程序为什么啰嗦", "金"), ("六", "罚多少算公平", "赭"),
            ("七", "用谁的法", "金"), ("八", "法律会不会错", "赭")]
    for i, (n, t, c) in enumerate(rows):
        x = 60 + (i % 4) * 152
        y = 96 + (i // 4) * 84
        col = {"绿": RED, "赭": TEAL, "金": GOLD}[c]
        b.append(rect(x, y, 136, 62, CARD, col, 3, 1.6))
        b.append(badge(x + 22, y + 22, n, col, 11, 11))
        b.append(T(x + 40, y + 27, t, 11.5, INK, "start", "h"))
    out("f1502_map", 680, 272, b)


# ---------------- 一 规矩从哪来 ----------------
def f1503_layers():
    b = [title(56, 48, "习惯、道德、法律：三层重叠", 19),
         sub(56, 68, "不是三个盒子，是三层叠在一起，边界并不整齐。")]
    b.append(rect(70, 100, 540, 62, CARD, GOLD, 3, 1.2))
    b.append(T(90, 128, "习惯", 13, GOLD, "start", "h"))
    b.append(T(150, 128, "大家都这么做，不这么做会被侧目", 11, INK2, "start"))
    b.append(rect(120, 146, 440, 62, CARD, TEAL, 3, 1.2))
    b.append(T(140, 174, "道德", 13, TEAL, "start", "h"))
    b.append(T(200, 174, "应该这样，违反了会被谴责", 11, INK2, "start"))
    b.append(rect(170, 192, 340, 62, CARD, RED, 3, 1.2))
    b.append(T(190, 220, "法律", 13, RED, "start", "h"))
    b.append(T(250, 220, "必须这样，违反了会被强制", 11, INK2, "start"))
    b.append(T(56, 286, "越往里，强制力越强，适用范围越窄。", 11.5, INK2, "start"))
    out("f1503_layers", 680, 308, b)


def f1504_edge():
    b = [title(56, 48, "三者的边界在哪里", 19),
         sub(56, 68, "用四个问题切：谁定的、怎么执行、违反怎样、能不能改。")]
    b.append(tbl(56, 92, ["", "习惯", "道德", "法律"], [
        ["谁定的", "长期形成", "共同体共识", "有权机关"],
        ["怎么执行", "舆论、侧目", "谴责、疏远", "国家强制"],
        ["违反后果", "不便", "内疚、被排斥", "责任、处罚"],
        ["能不能改", "慢慢变", "争论中变", "按程序改"],
    ], [110, 160, 160, 160], rh=31, size=11.5))
    b.append(T(56, 262, "最关键的区分是第三条：法律背后有强制，另两层没有。", 11.5, RED, "start", "h"))
    out("f1504_edge", 680, 284, b)


def f1505_evolve():
    b = [title(56, 48, "从刻在石头上，到写进法典", 19),
         sub(56, 68, "一条主线：从「谁记得」到「谁都能查」。")]
    pts = [(90, "前 1750", "刻石公布", RED), (240, "前 450", "十二铜表", TEAL),
           (390, "534", "国法大全", GOLD), (540, "1804", "民法典", RED)]
    b.append(line(80, 150, 610, 150, INK2, 1.4, marker="ar"))
    for x, y, lab, c in pts:
        b.append(dot(x, 150, 5, PAPER, c, 1.8))
        b.append(T(x, 132, y, 10.5, c, "middle", "h"))
        b.append(T(x, 176, lab, 10.5, INK2, "middle"))
    b.append(T(80, 216, "每一次「写下来」，都在做同一件事：把规则从人的记忆里拿出来，放到所有人都能查的地方。", 11, INK2, "start"))
    b.append(T(80, 238, "能不能查，决定了权力能不能被约束。", 11, TEAL, "start", "h"))
    out("f1505_evolve", 680, 260, b)


def f1506_why_write():
    b = [title(56, 48, "为什么非要写下来", 19),
         sub(56, 68, "口口相传的规则，有三个绕不过去的毛病。")]
    items = [("① 记不全", "越传越短，细节先丢"),
             ("② 说不清", "「祖上就是这么办的」无法核对"),
             ("③ 改得悄悄", "谁掌握讲述，谁就能改规则")]
    for i, (h1, h2) in enumerate(items):
        y = 96 + i * 62
        b.append(rect(60, y, 560, 50, CARD, LINE, 3, 1))
        b.append(T(78, y + 30, h1, 12, RED, "start", "h"))
        b.append(T(190, y + 30, h2, 11.5, INK2, "start"))
    b.append(T(60, 300, "写下来不等于公平，但它让「改了什么」变得可查。", 11.5, TEAL, "start", "h"))
    out("f1506_why_write", 680, 322, b)


# ---------------- 二 管得着吗 ----------------
def f1507_three():
    b = [title(56, 48, "一条法律，凭什么管到你", 19),
         sub(56, 68, "三个连接点：你在它的地盘上、你是它的人、你伤了它的利益。")]
    items = [("属地", "行为发生在境内", RED), ("属人", "你是它的国民", TEAL), ("保护", "你损害了它的重大利益", GOLD)]
    for i, (h1, h2, c) in enumerate(items):
        x = 60 + i * 196
        b.append(rect(x, 100, 180, 96, CARD, c, 3, 1.4))
        b.append(T(x + 90, 132, h1, 14, c, "middle", "h"))
        b.append(T(x + 90, 162, h2, 10, INK2))
    b.append(T(60, 232, "三个连接点常常同时成立，也常常互相冲突——这就是「管辖冲突」。", 11.5, INK2, "start"))
    out("f1507_three", 680, 254, b)


def f1508_conflict():
    b = [title(56, 48, "两个国家都说管得着", 19),
         sub(56, 68, "常见的四种处理，各有代价。")]
    b.append(tbl(56, 92, ["处理方式", "做法", "代价"], [
        ["先受理", "谁先立案谁管", "抢立案"],
        ["引渡", "把人交给一方审", "政治犯常例外"],
        ["平行审判", "各审各的", "判决打架"],
        ["协商", "按条约分工", "慢，且要双方愿意"],
    ], [110, 230, 190], rh=32, size=11.5))
    b.append(T(56, 268, "没有一种能彻底解决——因为上面没有世界法院强制分配管辖权。", 11.5, INK2, "start"))
    out("f1508_conflict", 680, 290, b)


def f1509_points():
    b = [title(56, 48, "一个行为，四个连接点", 19),
         sub(56, 68, "跨境交易里，这四个点可能落在四个不同的国家。")]
    cx, cy = 340, 176
    b.append(rect(cx - 70, cy - 34, 140, 68, CARD, RED, 3, 1.5))
    b.append(T(cx, cy + 5, "一次交易", 12.5, RED, "middle", "h"))
    pts = [(120, 100, "行为人国籍", TEAL), (560, 100, "行为地", RED),
           (120, 252, "结果发生地", GOLD), (560, 252, "受害人国籍", TEAL)]
    for x, y, lab, c in pts:
        b.append(rect(x - 60, y - 18, 120, 36, CARD, c, 2, 1.1))
        b.append(T(x, y + 4, lab, 10, c, "middle", "h"))
        b.append(line(x + (60 if x < cx else -60), y + (0 if abs(y - cy) < 40 else (-18 if y < cy else 18)),
                      cx + (-70 if x < cx else 70), cy, INK3, 1, "3 3"))
    b.append(T(56, 316, "四个点落在四个国家，就有四种「凭什么管」的说法。", 11, INK2, "start"))
    out("f1509_points", 680, 338, b)


def f1510_immunity():
    b = [title(56, 48, "有些人、有些事，管不着", 19),
         sub(56, 68, "豁免不是特权，是让某些职能能运转。")]
    b.append(tbl(56, 92, ["类型", "为什么", "边界"], [
        ["外交豁免", "不然没法谈判", "商业活动常例外"],
        ["议员言论", "不然不敢发言", "会内言论，会外不算"],
        ["国家豁免", "平等者之间无管辖", "商业行为常例外"],
        ["时效", "证据会消失", "严重罪行不适用"],
    ], [110, 220, 210], rh=32, size=11.5))
    b.append(T(56, 262, "每一条豁免都有例外——因为豁免一旦无限，就等于没有法。", 11.5, TEAL, "start", "h"))
    out("f1510_immunity", 680, 284, b)


# ---------------- 三 规则落地 ----------------
def f1511_syllogism():
    b = [title(56, 46, "三段论：判决的基本骨架", 18),
         sub(56, 66, "大前提是规则，小前提是事实，结论是处理。")]
    b.append(rect(60, 96, 560, 54, CARD, RED, 3, 1.3))
    b.append(T(80, 128, "大前提：故意毁坏他人财物，应赔偿损失。", 12, RED, "start", "h"))
    b.append(rect(60, 158, 560, 54, CARD, TEAL, 3, 1.3))
    b.append(T(80, 190, "小前提：甲故意砸坏了乙的手机。", 12, TEAL, "start", "h"))
    b.append(line(60, 224, 620, 224, INK3, 1, "4 3"))
    b.append(rect(60, 236, 560, 54, CARD, GOLD, 3, 1.4))
    b.append(T(80, 268, "结论：甲应赔偿乙的损失。", 12, GOLD, "start", "h"))
    b.append(T(60, 316, "看起来简单，难的是：小前提里的「故意」怎么证明？", 11, INK2, "start"))
    out("f1511_syllogism", 680, 338, b)


def f1512_subsumption():
    b = [title(56, 48, "涵摄：把事实塞进规则里", 19),
         sub(56, 68, "规则是抽象的，事实是具体的，中间要一步步对上。")]
    b.append(steps(60, 100, ["规则要件", "拆成要素", "事实对应", "缺口判断"], 118, 18, 56,
                   [RED, RED, TEAL, GOLD]))
    b.append(tbl(56, 180, ["要件", "事实", "对得上吗"], [
        ["他人财物", "手机属于乙", "是"],
        ["故意", "聊天记录显示预谋", "较可能"],
        ["毁坏", "屏幕碎裂", "是"],
        ["损失", "维修报价 800 元", "是"],
    ], [120, 260, 120], rh=26, size=10.5))
    b.append(T(56, 330, "「较可能」那一栏，就是全案争的地方。", 11, TEAL, "start", "h"))
    out("f1512_subsumption", 680, 352, b)


def f1513_four():
    b = [title(56, 48, "四种解释方法", 19),
         sub(56, 68, "同一条规则，四种读法，可能给出四个答案。")]
    b.append(tbl(56, 92, ["方法", "看什么", "典型问题"], [
        ["文义", "字面含义、语法", "词有多义怎么办"],
        ["体系", "在整部法里的位置", "前后条冲突怎么办"],
        ["目的", "立法想解决什么", "目的过时了怎么办"],
        ["历史", "起草时的材料", "材料不全怎么办"],
    ], [90, 240, 200], rh=32, size=11.5))
    b.append(T(56, 264, "四种不是任选一种，是按顺序都走一遍，看结论是否一致。", 11.5, RED, "start", "h"))
    out("f1513_four", 680, 286, b)


def f1514_two():
    b = [title(56, 48, "同一条法条，两种读法", 19),
         sub(56, 68, "差别常常不在事实，在「这个词包不包括这种情况」。")]
    b.append(rect(60, 96, 250, 130, CARD, TEAL, 3, 1.3))
    b.append(T(185, 122, "宽解释", 12.5, TEAL, "middle", "h"))
    b.append(T(78, 150, "「车辆」包括电动车", 10.5, INK2, "start"))
    b.append(T(78, 172, "理由：目的在安全", 10.5, INK3, "start"))
    b.append(T(78, 196, "后果：管得更全，", 10.5, INK3, "start"))
    b.append(T(78, 214, "　　　但也可能过头", 10.5, INK3, "start"))
    b.append(rect(370, 96, 250, 130, CARD, RED, 3, 1.3))
    b.append(T(495, 122, "窄解释", 12.5, RED, "middle", "h"))
    b.append(T(388, 150, "「车辆」只指机动车", 10.5, INK2, "start"))
    b.append(T(388, 172, "理由：罚则要严格解释", 10.5, INK3, "start"))
    b.append(T(388, 196, "后果：界限清楚，", 10.5, INK3, "start"))
    b.append(T(388, 214, "　　　但可能漏掉风险", 10.5, INK3, "start"))
    b.append(T(60, 262, "两种都讲得通——所以判决必须写清「为什么选这一种」。", 11.5, INK2, "start"))
    out("f1514_two", 680, 284, b)


# ---------------- 四 事实 ----------------
def f1515_burden():
    b = [title(56, 48, "谁举证，谁就承担失败的风险", 19),
         sub(56, 68, "举证责任不是「谁有理谁举」，是「谁主张谁举」。")]
    b.append(tbl(56, 92, ["情形", "谁举证", "为什么"], [
        ["一般民事", "主张的一方", "谁主张谁举证"],
        ["特殊侵权", "对方（倒置）", "证据在对方手里"],
        ["刑事", "控方", "不能要求被告自证无罪"],
        ["行政", "行政机关", "它掌握材料和权力"],
    ], [110, 160, 250], rh=32, size=11.5))
    b.append(T(56, 270, "举证责任一换，胜败常常就换了——这是程序里最实质的一条。", 11.5, RED, "start", "h"))
    out("f1515_burden", 680, 292, b)


def f1516_standard():
    b = [title(56, 48, "证明标准：一道阶梯", 19),
         sub(56, 68, "不同的事，要求的确信程度不同。")]
    b.append(axis(90, 250, 610, [90, 220, 350, 480, 600],
                  ["随便猜", "有可能", "很可能", "接近确定", "排除合理怀疑"], above=False))
    b.append(line(90, 110, 600, 132, RED, 1.6, marker="ar"))
    b.append(T(96, 104, "民事：优势证据（>50%）", 10.5, TEAL, "start", "h"))
    b.append(T(430, 160, "刑事：排除合理怀疑", 10.5, RED, "start", "h"))
    b.append(T(90, 284, "标准越高，越不容易误判有罪，也越容易放过有罪的人。", 11.5, INK2, "start"))
    b.append(T(90, 306, "这是一道取舍，不是「越高越好」。", 11, INK3, "start"))
    out("f1516_standard", 680, 328, b)


def f1517_three():
    b = [title(56, 48, "一份证据要过三关", 19),
         sub(56, 68, "真实、关联、合法——缺一条就不能用。")]
    for i, (h1, h2, c) in enumerate([("真实性", "是不是原件、有没有被改", RED),
                                     ("关联性", "跟本案要证明的事有没有关系", TEAL),
                                     ("合法性", "取得方式符不符合规定", GOLD)]):
        y = 96 + i * 66
        b.append(rect(60, y, 560, 54, CARD, c, 3, 1.3))
        b.append(T(80, y + 32, h1, 12.5, c, "start", "h"))
        b.append(T(160, y + 32, h2, 11.5, INK2, "start"))
    b.append(T(60, 306, "三关里最容易出问题的是第三关：内容是真的，但取得方式违法。", 11, INK2, "start"))
    out("f1517_three", 680, 328, b)


def f1518_exclude():
    b = [title(56, 48, "非法证据为什么不能用", 19),
         sub(56, 68, "因为它真实，所以更难排除——这才是它的问题。")]
    b.append(tbl(56, 92, ["理由", "说的是", "代价"], [
        ["抑制违法取证", "不让执法者从违法中获益", "可能放过真凶"],
        ["保护基本权利", "有些手段不能用", "同上"],
        ["维护司法清白", "法院不接脏证据", "同上"],
    ], [130, 260, 160], rh=34, size=11.5))
    b.append(T(56, 246, "三条理由都指向同一个取舍：宁可放过，不可污染程序。", 11.5, RED, "start", "h"))
    b.append(T(56, 268, "不同法系对这个取舍的接受程度不同。", 11, INK3, "start"))
    out("f1518_exclude", 680, 290, b)


# ---------------- 五 程序 ----------------
def f1519_due():
    b = [title(56, 48, "正当程序：五个要素", 19),
         sub(56, 68, "「怎么办」和「办得对不对」一样重要。")]
    items = [("告知", "你知道被指控什么"), ("听证", "你有机会说话"),
             ("中立", "决定的人不偏袒"), ("证据", "你能看到对方的证据"),
             ("救济", "不服可以往上走")]
    for i, (h1, h2) in enumerate(items):
        y = 96 + i * 56
        b.append(badge(74, y + 10, i + 1, RED, 11, 10))
        b.append(T(96, y + 8, h1, 12, RED, "start", "h"))
        b.append(T(150, y + 8, h2, 11, INK2, "start"))
    b.append(T(60, 380, "五个都做到，结果未必对；但少一个，结果就很难被接受。", 11, TEAL, "start", "h"))
    out("f1519_due", 680, 402, b)


def f1520_adversarial():
    b = [title(56, 48, "两种审问方式", 19),
         sub(56, 68, "谁在查：双方各自举证，还是法庭自己查。")]
    b.append(rect(60, 96, 250, 140, CARD, TEAL, 3, 1.3))
    b.append(T(185, 122, "对抗制", 12.5, TEAL, "middle", "h"))
    for i, s in enumerate(["双方各自找证据", "法官像裁判", "强弱影响结果", "真相靠交锋"]):
        b.append(T(78, 150 + i * 22, "· " + s, 10.5, INK2, "start"))
    b.append(rect(370, 96, 250, 140, CARD, RED, 3, 1.3))
    b.append(T(495, 122, "纠问制", 12.5, RED, "middle", "h"))
    for i, s in enumerate(["法庭主动调查", "法官像调查者", "更依赖官方能力", "真相靠查证"]):
        b.append(T(388, 150 + i * 22, "· " + s, 10.5, INK2, "start"))
    b.append(T(60, 268, "对抗制怕「钱多的一方赢」，纠问制怕「查的人先入为主」。", 11, INK2, "start"))
    out("f1520_adversarial", 680, 290, b)


def f1521_appeal():
    b = [title(56, 48, "为什么要设上诉", 19),
         sub(56, 68, "一个人判，容易错；多一层，错就多一次被看见的机会。")]
    b.append(steps(60, 104, ["一审", "二审", "再审"], 150, 40, 56, [RED, TEAL, GOLD]))
    b.append(T(60, 200, "一审看事实与法律，二审看适用与程序，再审只看重大错误。", 11, INK2, "start"))
    b.append(T(60, 222, "层级越多越准，也越慢——所以要有「终审」。", 11, INK3, "start"))
    b.append(T(60, 250, "终审不是「一定对」，是「必须停」。", 11.5, RED, "start", "h"))
    out("f1521_appeal", 680, 272, b)


def f1522_cost():
    b = [title(56, 48, "程序的成本，谁来付", 19),
         sub(56, 68, "程序越完整，越不容易错，也越贵、越慢。")]
    b.append(axis(90, 226, 600, [90, 210, 330, 450, 570], ["最简", "", "标准", "", "最全"]))
    b.append('<polyline points="90,206 210,180 330,146 450,116 570,96" fill="none" stroke="%s" stroke-width="2"/>' % RED)
    b.append('<polyline points="90,110 210,132 330,158 450,182 570,200" fill="none" stroke="%s" stroke-width="2"/>' % TEAL)
    b.append(T(576, 92, "成本", 10.5, RED, "start", "h"))
    b.append(T(576, 196, "准确", 10.5, TEAL, "start", "h"))
    b.append(T(90, 256, "两条线都在上升，但边际收益递减：多加一道程序，准确提升越来越小，成本照涨。", 10.5, INK2, "start"))
    out("f1522_cost", 680, 278, b)


# ---------------- 六 罚多少 ----------------
def f1523_legality():
    b = [title(56, 48, "罪刑法定：没写就不能罚", 19),
         sub(56, 68, "这条原则解决的是「罚得有没有依据」，不是「罚得对不对」。")]
    b.append(tbl(56, 92, ["要求", "含义", "反例的后果"], [
        ["成文法", "必须写在法里", "法官凭空造罪名"],
        ["明确性", "写清楚什么算", "人人自危"],
        ["不溯及", "不能罚以前的行为", "今天合法明天犯法"],
        ["有利于被告", "有疑点按轻的算", "重判无据"],
    ], [110, 220, 210], rh=32, size=11.5))
    b.append(T(56, 268, "它保护的不是罪犯，是所有人——包括那些还没被指控的人。", 11.5, RED, "start", "h"))
    out("f1523_legality", 680, 290, b)


def f1524_proportion():
    b = [title(56, 48, "比例原则：三步检验", 19),
         sub(56, 68, "手段要管用、要必要、要不过分。")]
    b.append(steps(60, 104, ["① 适当", "② 必要", "③ 均衡"], 150, 40, 56, [RED, TEAL, GOLD]))
    b.append(T(60, 200, "① 这个手段能达到目的吗？", 11, INK2, "start"))
    b.append(T(60, 222, "② 有没有更轻的办法？", 11, INK2, "start"))
    b.append(T(60, 244, "③ 代价和收益相称吗？", 11, INK2, "start"))
    b.append(T(60, 276, "三步里任何一步不过，这个手段就站不住。", 11.5, RED, "start", "h"))
    out("f1524_proportion", 680, 298, b)


def f1525_range():
    b = [title(56, 48, "量刑：一个区间，不是一个点", 19),
         sub(56, 68, "同一条罪名，法定刑往往跨好几年——中间靠情节调。")]
    b.append(axis(90, 180, 610, [90, 200, 310, 420, 530, 600],
                  ["1 年", "3 年", "5 年", "7 年", "10 年", ""], above=True))
    b.append(rect(200, 196, 220, 26, RED, "none", 0, 0))
    b.append(T(310, 246, "法定刑区间 3—7 年", 10.5, RED, "middle", "h"))
    b.append(dot(250, 209, 5, PAPER, TEAL, 1.6))
    b.append(dot(400, 209, 5, PAPER, GOLD, 1.6))
    b.append(T(250, 268, "从轻情节", 10, TEAL, "middle"))
    b.append(T(400, 268, "从重情节", 10, GOLD, "middle"))
    b.append(T(90, 306, "区间内的位置，由情节决定；情节必须说得出、查得到。", 11, INK2, "start"))
    out("f1525_range", 680, 328, b)


def f1526_debate():
    b = [title(56, 48, "最重的刑，争论在哪", 19),
         sub(56, 68, "这本书不表态，只把两边的理由摆出来。")]
    b.append(rect(60, 96, 260, 150, CARD, TEAL, 3, 1.3))
    b.append(T(190, 122, "保留的理由", 12.5, TEAL, "middle", "h"))
    for i, s in enumerate(["最严重罪行的对应报应", "对极端犯罪的威慑",
                           "防止再犯", "部分民意支持"]):
        b.append(T(78, 152 + i * 23, "· " + s, 10.5, INK2, "start"))
    b.append(rect(360, 96, 260, 150, CARD, RED, 3, 1.3))
    b.append(T(490, 122, "废除的理由", 12.5, RED, "middle", "h"))
    for i, s in enumerate(["错判不可挽回", "威慑效果缺乏证据",
                           "国家不应杀人", "与人的尊严冲突"]):
        b.append(T(378, 152 + i * 23, "· " + s, 10.5, INK2, "start"))
    b.append(T(60, 278, "两边都能说出道理——所以这是一个价值选择，不是事实问题。", 11, INK2, "start"))
    out("f1526_debate", 680, 300, b)


# ---------------- 七 用谁的法 ----------------
def f1527_conflict_law():
    b = [title(56, 48, "两个国家的法都能用，选哪个", 19),
         sub(56, 68, "冲突法给的不是答案，是一套「怎么选」的规则。")]
    b.append(tbl(56, 92, ["连结点", "适用", "例子"], [
        ["属人", "当事人的国籍/住所地法", "婚姻、继承"],
        ["属地", "行为地/物之所在地法", "不动产、侵权"],
        ["最密切联系", "关系最集中的地方", "合同（常可选）"],
        ["当事人选择", "合同里自己约定", "商事合同"],
    ], [110, 240, 190], rh=32, size=11.5))
    b.append(T(56, 268, "选定之后还有一个问题：外国的法，本国法院要不要适用？", 11, INK2, "start"))
    b.append(T(56, 290, "多数情况适用，但如果结果违反本国基本秩序，可以排除。", 11, INK3, "start"))
    out("f1527_conflict_law", 680, 312, b)


def f1528_treaty():
    b = [title(56, 48, "条约和本国法，谁大", 19),
         sub(56, 68, "各国有不同答案，但都要解决同一个问题：冲突怎么办。")]
    b.append(tbl(56, 92, ["模式", "条约的地位", "冲突时"], [
        ["等同", "与普通法相同", "后法优先"],
        ["高于", "高于普通法", "条约优先"],
        ["低于", "低于宪法", "违宪则不能用"],
    ], [100, 250, 200], rh=34, size=11.5))
    b.append(T(56, 236, "不管哪种模式，都留了一道口子：不能违反本国最根本的规则。", 11, INK2, "start"))
    out("f1528_treaty", 680, 258, b)


def f1529_arbitration():
    b = [title(56, 48, "国际商事仲裁，为什么更常用", 19),
         sub(56, 68, "因为它的裁决，能在很多国家被执行。")]
    b.append(steps(60, 104, ["约定", "组庭", "审理", "裁决", "执行"], 100, 15, 52,
                   [RED, RED, TEAL, TEAL, GOLD]))
    b.append(T(60, 196, "关键在最后一步：一份仲裁裁决，能依据公约在多数国家申请承认与执行。", 10.5, INK2, "start"))
    b.append(T(60, 218, "法院判决反而常常卡在「承认」这一关。", 10.5, INK3, "start"))
    b.append(T(60, 246, "这就是为什么跨境合同，多半写「仲裁」而不是「诉讼」。", 11.5, RED, "start", "h"))
    out("f1529_arbitration", 680, 268, b)


def f1530_recognize():
    b = [title(56, 48, "一份外国判决，能不能用", 19),
         sub(56, 68, "要过四道检查，任何一道不过就不认。")]
    b.append(tbl(56, 92, ["检查", "问什么"], [
        ["管辖权", "那个法院有没有权审"],
        ["程序公正", "被告有没有被通知、有没有辩护"],
        ["公共秩序", "结果会不会违反本国基本秩序"],
        ["互惠", "对方国家认不认本国的判决"],
    ], [120, 420], rh=32, size=11.5))
    b.append(T(56, 250, "四道里「公共秩序」最模糊，也最常被用。", 11, INK2, "start"))
    out("f1530_recognize", 680, 272, b)


# ---------------- 八 会不会错 ----------------
def f1531_wrong():
    b = [title(56, 48, "错案的四类成因", 19),
         sub(56, 68, "不是「法官坏」，多半是几种常见机制叠加。")]
    b.append(tbl(56, 92, ["成因", "怎么发生", "哪一环能拦"], [
        ["目击错误", "紧张下认错人", "辨认程序规范"],
        ["虚假供述", "长时间讯问、压力", "全程录音录像"],
        ["鉴证瑕疵", "技术误用或夸大", "实验室独立、复核"],
        ["隐瞒有利证据", "只递对控方有利的", "全面开示义务"],
    ], [120, 230, 190], rh=32, size=11.5))
    b.append(T(56, 268, "四类都不是「有人故意害人」，而是流程有洞。", 11, INK2, "start"))
    out("f1531_wrong", 680, 290, b)


def f1532_retrial():
    b = [title(56, 48, "已经生效的判决，还能改吗", 19),
         sub(56, 68, "能，但门槛很高——因为「稳定」本身也是一种价值。")]
    b.append(steps(60, 104, ["发现新证据", "申请再审", "审查立案", "重新审理"], 118, 18, 52,
                   [TEAL, GOLD, RED, RED]))
    b.append(T(60, 196, "门槛高的理由：如果判决随时能翻，谁都不敢依靠它安排生活。", 10.5, INK2, "start"))
    b.append(T(60, 218, "门槛低的理由：如果真的错了，不翻就是持续的不正义。", 10.5, INK3, "start"))
    b.append(T(60, 246, "所以设计上通常「入口窄、通道清」：难进，但一旦进了就要认真查。", 11, RED, "start", "h"))
    out("f1532_retrial", 680, 268, b)


def f1533_radbruch():
    b = [title(56, 48, "恶法是不是法", 19),
         sub(56, 68, "拉德布鲁赫公式：极端不正义，就不算法律。")]
    b.append(rect(60, 96, 560, 52, CARD, RED, 3, 1.3))
    b.append(T(80, 128, "法律的不法：当实在法违反正义到达不可容忍的程度，它就必须让位于正义。", 11, RED, "start", "h"))
    b.append(tbl(56, 168, ["立场", "主张", "风险"], [
        ["严格实证", "只要是合法制定的，就是法", "给恶法提供服从理由"],
        ["自然法", "违反基本正义的，不是法", "谁来判断「基本正义」"],
        ["公式", "极端情形才否定效力", "「极端」的界线模糊"],
    ], [100, 240, 190], rh=30, size=11))
    b.append(T(56, 302, "这个公式是二战后审判的产物——它解决了一个真实的难题。", 10.5, INK2, "start"))
    out("f1533_radbruch", 680, 324, b)


def f1534_lag():
    b = [title(56, 48, "法总是慢半拍", 19),
         sub(56, 68, "不是立法者懒，是「改法」这件事本身有成本。")]
    b.append(axis(90, 226, 600, [90, 210, 330, 450, 570], ["问题出现", "", "社会讨论", "", "法律修改"]))
    b.append('<polyline points="90,120 210,150 330,180 450,204 570,220" fill="none" stroke="%s" stroke-width="2"/>' % RED)
    b.append('<polyline points="90,214 210,200 330,178 450,150 570,124" fill="none" stroke="%s" stroke-width="2" stroke-dasharray="4 3"/>' % TEAL)
    b.append(T(96, 114, "问题", 10.5, RED, "start", "h"))
    b.append(T(500, 118, "法律", 10.5, TEAL, "start", "h"))
    b.append(T(90, 258, "两条线的错位，就是「合法但不合理」的空间。", 11, INK2, "start"))
    out("f1534_lag", 680, 280, b)


# ---------------- 尾 / 附 ----------------
def f1535_expect():
    b = [title(56, 48, "法律真正提供的，是可预期", 19),
         sub(56, 68, "不是「好人赢」，是「大体知道会怎样」。")]
    b.append(tbl(56, 92, ["它保证", "它不保证"], [
        ["规则公开，事先能查", "结果一定合你的意"],
        ["同样的事同样处理", "每个人的处境都被照顾到"],
        ["不服可以走程序", "程序一定快"],
        ["判错了有救济通道", "一定能在你有生之年纠正"],
    ], [280, 260], rh=34, size=11.5))
    b.append(T(56, 268, "这四对，就是法律的能力边界。", 11.5, RED, "start", "h"))
    out("f1535_expect", 680, 290, b)


def f1536_chrono():
    b = [title(56, 48, "四千年，三十个坐标", 18),
         sub(56, 66, "只标规则形态与法学方法的关键节点。")]
    axis(80, 130, 610, [80, 200, 320, 440, 530, 610],
         ["前 1750", "534", "1804", "1900", "1948", "1998"], above=False)
    for x, lab, up in [(90, "刻石公布", True), (250, "国法大全", False),
                       (400, "民法典", True), (520, "人权宣言", False),
                       (590, "国际刑事法院", True)]:
        b.append(dot(x, 130, 4, PAPER, RED, 1.6))
        b.append(T(x, 112 if up else 154, lab, 9.5, RED if up else TEAL, "middle", "h"))
    b.append(T(80, 196, "轴上的间隔不等比：越近，法典越厚，争论也越细。", 11, INK2, "start"))
    out("f1536_chrono", 680, 218, b)


ALL = [f1501_three, f1502_map, f1503_layers, f1504_edge, f1505_evolve, f1506_why_write,
       f1507_three, f1508_conflict, f1509_points, f1510_immunity, f1511_syllogism, f1512_subsumption,
       f1513_four, f1514_two, f1515_burden, f1516_standard, f1517_three, f1518_exclude,
       f1519_due, f1520_adversarial, f1521_appeal, f1522_cost, f1523_legality, f1524_proportion,
       f1525_range, f1526_debate, f1527_conflict_law, f1528_treaty, f1529_arbitration, f1530_recognize,
       f1531_wrong, f1532_retrial, f1533_radbruch, f1534_lag, f1535_expect, f1536_chrono]

if __name__ == "__main__":
    for f in ALL:
        f()
    print("共", len(ALL), "张")
