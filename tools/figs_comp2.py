# -*- coding: utf-8 -*-
"""figs_comp2.py — 计算机下卷《一条消息是怎么送到的？》全部插图（f2501—f2536）"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import svgkit as _sk
from svgkit import (svg, T, line, arrow, curve, box, chip, dot, title, sub, wrap,
                    axis, axisv, grid, bracket, badge)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "comp2-kids", "assets")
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
def f2501_map():
    b = [title(56, 46, "一条消息的全程旅行", 18),
         sub(56, 66, "八章 = 旅程的八段。红＝结构，蓝＝秩序，金＝信任与规模。")]
    steps = [(55, "地址", "找到它", RED), (130, "拆包", "切成小块", TEAL), (205, "路由", "逐跳问路", TEAL),
             (280, "协议", "说好规矩", TEAL), (355, "冗余", "断了再走", RED), (430, "加密", "谁也看不懂", GOLD),
             (505, "互联", "多方共治", RED), (580, "规模", "十亿人", GOLD)]
    for x, s1, s2, c in steps:
        b.append(rect(x, 92, 62, 66, CARD, c, 3, 1.3))
        b.append(T(x + 31, 118, s1, 12, c, "middle", "h"))
        b.append(T(x + 31, 140, s2, 8.5, INK2, "middle"))
    for i in range(7):
        b.append(arrow(steps[i][0] + 62, 125, steps[i + 1][0], 125, INK3, 1.4))
    b.append(rect(55, 180, 612, 66, CARD, LINE, 3))
    b.append(T(71, 206, "你的手指按下发送 → 十几台机器接力 → 对方屏幕亮起。", 12.5, INK, "start"))
    b.append(T(71, 232, "全程不到一秒。这本书把这一秒拆成八步，每步一段历史。", 12.5, GOLD, "start"))
    b.append(T(60, 268, "全程的检验：读完能对着流程图，讲出每一段「如果没人管会怎样」。", 12, TEAL, "start", "h"))
    out("f2501_map", 680, 292, b)


@reg
def f2502_postcard():
    b = [title(56, 46, "网络的两种性格：电路交换 vs 分组交换", 18),
         sub(56, 66, "占一条专线（打电话），还是切块拼车（寄包裹）？")]
    b.append(rect(60, 92, 280, 150, CARD, TEAL, 3, 1.4))
    b.append(T(200, 118, "电路交换（老电话）", 13, TEAL, "middle", "h"))
    for i, s in enumerate(["先拨通，占一条专线", "全程独占，说话不分块", "对方不接，占线重拨", "安静、准时、浪费"]):
        b.append(T(74, 148 + i * 26, "· " + s, 11, INK2, "start"))
    b.append(rect(370, 92, 250, 150, CARD, RED, 3, 1.4))
    b.append(T(495, 118, "分组交换（包裹）", 13, RED, "middle", "h"))
    for i, s in enumerate(["切成小包，各自上路", "线路共享，谁用谁付", "到达可能乱序", "拥挤、灵活、省线"]):
        b.append(T(384, 148 + i * 26, "· " + s, 11, INK2, "start"))
    b.append(T(60, 274, "互联网选了后者——为什么拆开反而更快，第二章细讲。", 12.5, INK, "start"))
    b.append(T(60, 298, "先把两种性格记牢：占线与拼车，是网络的全部家风。", 12.5, RED, "start", "h"))
    out("f2502_postcard", 680, 322, b)


# ---------------- 一 地址 ----------------
@reg
def f2503_address():
    b = [title(56, 46, "地址：一串数怎么定位一台机器", 18),
         sub(56, 66, "像门牌：前段是街区，后段是门号。")]
    b.append(rect(80, 96, 520, 60, SOFT, LINE, 3))
    for i, s in enumerate(["110", "00000101", "00101100", "00000001"]):
        x = 100 + i * 125
        b.append(rect(x, 104, 110, 44, CARD, TEAL, 2, 1.3))
        b.append(T(x + 55, 131, s, 11.5, TEAL, "middle", "h"))
    b.append(T(180, 178, "前段：在哪个网络（街区）", 11.5, TEAL, "middle"))
    b.append(T(470, 178, "后段：是哪台机器（门号）", 11.5, TEAL, "middle"))
    b.append(T(60, 214, "人类记不住这串数——于是有了名字系统（下一节）。", 12, INK2, "start"))
    b.append(T(60, 240, "地址的规矩全书只用一条：先定位，再说话。", 12.5, RED, "start", "h"))
    b.append(T(60, 266, "地址不够用了怎么办？加位数——新的、更长的地址已运行多年。", 11.5, TEAL, "start"))
    out("f2503_address", 680, 290, b)


@reg
def f2504_dns():
    b = [title(56, 46, "名字系统：查号台的接力", 18),
         sub(56, 66, "你写名字，机器查地址——查询像一棵树从顶问到底。")]
    nodes = [(300, 92, "根"), (160, 152, "国家级"), (440, 152, "机构级"),
             (90, 220, "本地"), (330, 220, "本地")]
    for x, y, s in nodes:
        b.append(dot(x, y, 7, CARD, TEAL, 0))
        b.append(T(x, y - 14, s, 10.5, TEAL, "middle", "h"))
    b.append(line(300, 92, 160, 152, INK3, 1.4)); b.append(line(300, 92, 440, 152, INK3, 1.4))
    b.append(line(160, 152, 90, 220, INK3, 1.4)); b.append(line(160, 152, 330, 220, INK3, 1.4))
    b.append(T(490, 230, "查询顺序：", 11.5, INK2, "start"))
    for i, s in enumerate(["① 问根：谁管这一类？", "② 问分支：谁管这一段？", "③ 问到底：地址给我"]):
        b.append(T(490, 254 + i * 22, s, 10.5, INK2, "start"))
    b.append(T(60, 268, "每一级都有缓存（问过就记住）——全世界的查号台分工合作。", 12, INK2, "start"))
    b.append(T(60, 292, "波斯特尔的处世格言挂在门口：对实现保守，对别人宽容。", 12, GOLD, "start", "h"))
    out("f2504_dns", 680, 316, b)


@reg
def f2505_at():
    b = [title(56, 46, "一个符号的发明：@", 18),
         sub(56, 66, "「人名 @ 机器名」——地址第一次长出了语法。")]
    b.append(T(340, 130, "user @ host", 20, RED, "middle", "h"))
    b.append(T(340, 160, "人名 在 哪台机器", 12, INK2, "middle"))
    b.append(T(60, 200, "它解决了什么：两个机器各有名单，@ 指明「去哪台机器找这个人」——", 12, INK, "start"))
    b.append(T(76, 226, "邮件从此能跨机器转发，人名不用全局唯一。", 12, INK2, "start"))
    b.append(T(60, 254, "汤姆林森挑 @ 的理由朴素：键盘上它最少用在人名里。", 12, TEAL, "start"))
    b.append(T(60, 280, "一个符号后来长成了全球身份的半个标签——好发明都很小。", 12.5, RED, "start", "h"))
    out("f2505_at", 680, 304, b)


@reg
def f2506_vision():
    b = [title(56, 46, "先知与立项：网络的两张纸", 18),
         sub(56, 66, "1962 的愿景与 1966 的立项——间隔四年，距离二十年。")]
    b.append(rect(70, 96, 260, 130, CARD, TEAL, 3, 1.4))
    b.append(T(200, 122, "1962 愿景备忘录", 13, TEAL, "middle", "h"))
    for i, s in enumerate(["人机共生", "机器间互相连接", "「星际网络」的想象", "没人当真，先记下来"]):
        b.append(T(84, 152 + i * 24, "· " + s, 10.5, INK2, "start"))
    b.append(rect(370, 96, 240, 130, CARD, RED, 3, 1.4))
    b.append(T(490, 122, "1966 立项便签", 13, RED, "middle", "h"))
    for i, s in enumerate(["三台终端三套口令", "「太蠢了，连起来」", "四台机器先试", "预算十九万美元"]):
        b.append(T(384, 152 + i * 24, "· " + s, 10.5, INK2, "start"))
    b.append(T(60, 254, "愿景负责方向，立项负责日期——大工程的两张纸缺一不可。", 12.5, INK, "start"))
    b.append(T(60, 280, "泰勒的立项理由值得抄下：不是技术远见，是「蠢」看得见。", 12.5, RED, "start", "h"))
    out("f2506_vision", 680, 304, b)


# ---------------- 二 拆包 ----------------
@reg
def f2507_packet():
    b = [title(56, 46, "拆包：一条消息的旅行方式", 18),
         sub(56, 66, "长消息切成几十个小包，各自上路，到齐再拼。")]
    b.append(rect(70, 96, 180, 40, SOFT, LINE, 3))
    b.append(T(160, 121, "原消息（比如一张图）", 11, INK2, "middle"))
    for i in range(6):
        b.append(rect(70 + i * 30, 148, 26, 34, CARD, TEAL if i % 2 == 0 else RED, 2, 1.2))
        b.append(T(83 + i * 30, 170, str(i + 1), 10, INK2, "middle"))
    b.append(T(60, 210, "每个包带着三样东西上路：", 12, INK, "start"))
    for i, s in enumerate(["目的地地址（去哪）", "序号（我是第几块）", "校验（路上有没有坏）"]):
        b.append(T(76, 234 + i * 24, "· " + s, 11, INK2, "start"))
    b.append(T(60, 316, "到齐后按序号拼回——乱序到达不怕，丢包可以重发。", 12, TEAL, "start", "h"))
    b.append(T(60, 340, "拆包是整张互联网的原子动作：记住它。", 12.5, RED, "start", "h"))
    out("f2507_packet", 680, 364, b)


@reg
def f2508_efficiency():
    b = [title(56, 46, "为什么拆开反而更快", 18),
         sub(56, 66, "占线拼车之争的算术：独占 vs 共享的线路利用率。")]
    rows = [["独占专线", "说话间隙全浪费", "低（常低于一成）"],
            ["分组拼车", "空隙给别人用", "高（可到九成上下）"],
            ["代价", "要排队、会乱序", "用规矩解决（第四、五章）"]]
    b.append(tbl(60, 92, ["模式", "线路的空闲时间", "利用率"], rows, [130, 220, 220]))
    b.append(T(60, 226, "直觉误区：「拆开=更折腾」。算术说反了：", 12.5, INK, "start"))
    b.append(T(76, 252, "通话大部分时间在听——独占的线路九成时间空转；", 12, INK2, "start"))
    b.append(T(76, 276, "切块之后，空隙全部出租，同一根线装下更多对话。", 12, INK2, "start"))
    b.append(T(60, 306, "巴兰与戴维斯在两个大陆各自想通——好主意不怕异地同时出生。", 12.5, TEAL, "start", "h"))
    out("f2508_efficiency", 680, 330, b)


@reg
def f2509_reassembly():
    b = [title(56, 46, "乱序到达，怎么拼回", 18),
         sub(56, 66, "序号是拼图的编号——到齐、排序、校验、拼接。")]
    b.append(T(90, 110, "到达顺序（乱了）：3 1 4 2", 12, RED, "start"))
    for i, s in enumerate(["① 每个包自带序号", "② 攒齐后按序号排队", "③ 校验每个包完好", "④ 拼接交付"]):
        b.append(T(90, 146 + i * 30, s, 11.5, INK2, "start"))
    b.append(rect(360, 100, 260, 40, SOFT, LINE, 3))
    b.append(T(490, 125, "重排后：1 2 3 4 → 原消息", 12, TEAL, "middle", "h"))
    b.append(T(60, 282, "序号还带来一个礼物：丢了第几包，一目了然——", 12, INK, "start"))
    b.append(T(60, 306, "点名缺席，就能精准重发（第五章的伏笔）。", 12, TEAL, "start"))
    b.append(T(60, 332, "「乱序不怕」是分组交换敢拼车的底气。", 12.5, RED, "start", "h"))
    out("f2509_reassembly", 680, 356, b)


@reg
def f2510_hops():
    b = [title(56, 46, "一跳一跳：消息的接力赛", 18),
         sub(56, 66, "包不认识终点，它只认识下一站——接力到站为止。")]
    nodes = [(80, 140, "你的机器"), (200, 140, "路由器"), (320, 140, "路由器"),
             (440, 140, "路由器"), (560, 140, "对方机器")]
    for i, (x, y, s) in enumerate(nodes):
        c = RED if i in (0, 4) else TEAL
        b.append(rect(x - 50, y - 24, 100, 48, CARD, c, 3, 1.4))
        b.append(T(x, y, s, 11, c, "middle", "h"))
        if i:
            b.append(arrow(x - 62, y, x - 52, y, INK2, 1.6))
    for i, s in enumerate(["第 1 跳", "第 2 跳", "第 3 跳"]):
        b.append(T(260 + i * 120, 108, s, 10, INK3, "middle"))
    b.append(T(60, 210, "每一跳的决策只有一句：这个包，下一个交给谁。", 12.5, INK, "start"))
    b.append(T(60, 236, "谁交给他？第三章：路由表——一张不断更新的「邻居问路手册」。", 12, INK2, "start"))
    b.append(T(60, 262, "跳数有上限（防迷路绕圈），路线可换（防断线）。", 12, TEAL, "start"))
    out("f2510_hops", 680, 286, b)


# ---------------- 三 路由 ----------------
@reg
def f2511_router():
    b = [title(56, 46, "路由表：邻居问路手册", 18),
         sub(56, 66, "每台路由器维护一张表：去哪个方向，走哪个口。")]
    b.append(tbl(70, 92, ["目的地（前缀）", "下一跳", "走哪个口"], [
        ["街区 A", "邻居 1", "北口"],
        ["街区 B", "邻居 2", "东口"],
        ["其他一切", "默认网关", "上联"],
    ], [190, 150, 150]))
    b.append(T(60, 216, "表的生成方式两种：", 12.5, INK, "start"))
    for i, s in enumerate(["静态：人手写死（小网络）", "动态：路由器互相通报，自动学习（大网络）"]):
        b.append(T(76, 242 + i * 26, "· " + s, 11.5, INK2, "start"))
    b.append(T(60, 296, "表错了会怎样？包去了错的方向——所以表要「互相核对、快速过期」。", 12, TEAL, "start", "h"))
    b.append(T(60, 322, "路由器不关心包的内容，只关心地址——它读不到你的信。", 12.5, RED, "start"))
    out("f2511_router", 680, 346, b)


@reg
def f2512_firstnode():
    b = [title(56, 46, "第一个节点的清晨", 18),
         sub(56, 66, "1969 年秋：两台机器之间，第一条「网」通了。")]
    b.append(rect(90, 110, 200, 80, CARD, TEAL, 3, 1.5))
    b.append(T(190, 142, "加州的机器", 12.5, TEAL, "middle", "h"))
    b.append(T(190, 164, "发送第一个字母", 10.5, INK2, "middle"))
    b.append(rect(390, 110, 200, 80, CARD, RED, 3, 1.5))
    b.append(T(490, 142, "北方的机器", 12.5, RED, "middle", "h"))
    b.append(T(490, 164, "接收并回传", 10.5, INK2, "middle"))
    b.append(arrow(290, 150, 390, 150, INK2, 2))
    b.append(T(340, 138, "专线", 10, INK3, "middle"))
    b.append(T(60, 222, "计划发送「LOGIN」，发到第三个字母，系统崩溃——", 12, INK, "start"))
    b.append(T(76, 248, "但前两个字母已经过去了：网络史上第一句「半句话」。", 12, TEAL, "start"))
    b.append(T(60, 276, "四台机器连成 ARPANET 的第一天，没人知道它会长成什么。", 12, INK2, "start"))
    out("f2512_firstnode", 680, 300, b)


@reg
def f2513_queue():
    b = [title(56, 46, "排队论：包在路口等灯", 18),
         sub(56, 66, "克莱因罗克把「等待」变成公式——堵车可以预判。")]
    b.append(T(340, 110, "包到达率 ↑ → 队列长度暴涨", 12.5, RED, "middle"))
    pts = [(90, 230), (170, 232), (250, 226), (330, 214), (400, 186), (450, 140), (480, 96)]
    b.append(polyline(pts, RED, 2.4))
    axish(80, 250, 620, ["", "", "", ""], [""])
    b.append(T(90, 272, "流量低：排队可控", 10.5, TEAL, "start"))
    b.append(T(430, 272, "逼近容量：等待指数上升", 10.5, RED, "start"))
    b.append(T(60, 300, "理论早已备好（电话网的排队论），等分组网来认领——", 12, INK2, "start"))
    b.append(T(60, 326, "理论等工程，工程等规模：第八章的拥塞控制由此出发。", 12.5, GOLD, "start", "h"))
    out("f2513_queue", 680, 350, b)


@reg
def f2514_trace():
    b = [title(56, 46, "路径是活的：两次发送，两条路", 18),
         sub(56, 66, "同一目的地，先后两个包可能走完全不同的线。")]
    b.append(rect(80, 100, 180, 50, CARD, RED, 3, 1.4))
    b.append(T(170, 130, "出发", 12, RED, "middle", "h"))
    b.append(rect(420, 100, 180, 50, CARD, TEAL, 3, 1.4))
    b.append(T(510, 130, "到达", 12, TEAL, "middle", "h"))
    curve(260, 112, 350, 70, 420, 112, TEAL, 1.8, marker="ar")
    curve(260, 138, 350, 190, 420, 138, GOLD, 1.8, marker="ar")
    b.append(T(345, 62, "路线 A（上）", 10.5, TEAL, "middle"))
    b.append(T(345, 206, "路线 B（下）", 10.5, GOLD, "middle"))
    b.append(T(60, 250, "为什么换路？某段拥堵、某段检修——路由表在更新。", 12, INK2, "start"))
    b.append(T(60, 276, "乱序由此更常见：两条路快慢不同——序号机制（第二章）兜底。", 12, INK2, "start"))
    b.append(T(60, 304, "网络没有「固定的路」，只有「当下的路」——它是活的地图。", 12.5, RED, "start", "h"))
    out("f2514_trace", 680, 328, b)


# ---------------- 四 协议 ----------------
@reg
def f2515_handshake():
    b = [title(56, 46, "先打招呼：三次握手", 18),
         sub(56, 66, "说话之前，双方先把「听得到吗」确认三轮。")]
    b.append(rect(80, 100, 180, 60, CARD, RED, 3, 1.4))
    b.append(T(170, 135, "你", 14, RED, "middle", "h"))
    b.append(rect(420, 100, 180, 60, CARD, TEAL, 3, 1.4))
    b.append(T(510, 135, "对方", 14, TEAL, "middle", "h"))
    b.append(arrow(260, 112, 420, 112, INK2, 1.7)); b.append(T(340, 104, "① 我要说话（听得到吗）", 10, INK2, "middle"))
    b.append(arrow(420, 136, 260, 136, INK2, 1.7)); b.append(T(340, 128, "② 听得到（你呢？）", 10, INK2, "middle"))
    b.append(arrow(260, 158, 420, 158, INK2, 1.7)); b.append(T(340, 150, "③ 我也听得到——开讲", 10, INK2, "middle"))
    b.append(T(60, 196, "三轮缺一不可：少了 ②，你不知道对方是否真能回话。", 12, INK, "start"))
    b.append(T(60, 222, "对话结束同样要道别（四次挥手）——网络讲究有始有终。", 12, INK2, "start"))
    b.append(T(60, 250, "协议的本质第一次亮相：把「礼貌」写成机器能执行的步骤。", 12.5, RED, "start", "h"))
    out("f2515_handshake", 680, 274, b)


@reg
def f2516_ack():
    b = [title(56, 46, "确认与重传：收到了要说收到", 18),
         sub(56, 66, "每收一包回一句「ACK 到手」——没等到就重发。")]
    b.append(rect(80, 96, 240, 130, CARD, TEAL, 3, 1.4))
    b.append(T(200, 122, "顺利时", 13, TEAL, "middle", "h"))
    for i, s in enumerate(["发 1 → 回「1 到」", "发 2 → 回「2 到」", "发 3 → 回「3 到」", "窗口滑动，越走越快"]):
        b.append(T(94, 150 + i * 24, "· " + s, 10.5, INK2, "start"))
    b.append(rect(360, 96, 260, 130, CARD, RED, 3, 1.4))
    b.append(T(490, 122, "丢包时", 13, RED, "middle", "h"))
    for i, s in enumerate(["发 2，没等到「2 到」", "等一小会儿（超时）", "重发 2", "还没回音？退避，再等等"]):
        b.append(T(374, 150 + i * 24, "· " + s, 10.5, INK2, "start"))
    b.append(T(60, 254, "「等多久再重发」是门手艺：太急会雪上加霜，太慢干等——", 12, INK, "start"))
    b.append(T(60, 280, "本章只讲机制；第六章之后你会看到这些机制怎么组成信任。", 12, INK2, "start"))
    b.append(T(60, 308, "确认与重传，是「不可靠线路上的可靠对话」的全部秘密。", 12.5, TEAL, "start", "h"))
    out("f2516_ack", 680, 332, b)


@reg
def f2517_layers2():
    b = [title(56, 46, "协议分层：信封套信封", 18),
         sub(56, 66, "每一层只干一件事，套起来的信封各有各的地址。")]
    envs = [("应用层", "内容：「你好」", RED), ("传输层", "顺序与确认", TEAL),
            ("网络层", "全局地址与路由", GOLD), ("链路层", "这一段路怎么走", TEAL)]
    for i, (s1, s2, c) in enumerate(envs):
        x = 70 + i * 30
        y = 96 + i * 34
        b.append(rect(x, y, 480 - i * 60, 40, CARD, c, 3, 1.3))
        b.append(T(320, y + 25, s1 + " ｜ " + s2, 11.5, c, "middle", "h"))
    b.append(T(60, 250, "寄信人从里往外套信封；收信人从外往里拆——上册第五章的分层塔，在这里再盖一遍。", 11.5, INK2, "start"))
    b.append(T(60, 276, "分层的报酬：换一段路（链路层）不影响内容（应用层）。", 12, INK2, "start"))
    b.append(T(60, 304, "瑟夫与卡恩的设计原则：层与层之间只换信封，不拆信纸。", 12.5, RED, "start", "h"))
    out("f2517_layers2", 680, 328, b)


@reg
def f2518_rfc():
    b = [title(56, 46, "规矩怎么写下来：征求意见稿", 18),
         sub(56, 66, " RFC：一张「欢迎批评」的告示，长成了宪法库。")]
    b.append(rect(70, 96, 540, 100, SOFT, LINE, 4))
    for i, s in enumerate(["① 有人把一个想法写成简短的草案；",
                           "② 编号发布，任何人可以读、可以批评、可以照着实现；",
                           "③ 实现多了、批评稳了，草案长成标准——全程留痕。"]):
        b.append(T(90, 128 + i * 26, s, 11.5, INK2, "start"))
    b.append(T(60, 222, "波斯特尔当了二十多年编辑，编号从 1 排到几千。", 12, INK2, "start"))
    b.append(T(60, 248, "这套流程的深意：标准的权威不来自盖章，来自被实现。", 12.5, TEAL, "start"))
    b.append(T(60, 274, "「征求意见」四个字，是互联网最古老的制度发明。", 12.5, GOLD, "start", "h"))
    out("f2518_rfc", 680, 298, b)


# ---------------- 五 冗余 ----------------
@reg
def f2519_mesh():
    b = [title(56, 46, "渔网式结构：剪破一角，其余照用", 18),
         sub(56, 66, "星形（一棵树）与网状（一张渔网）的抗毁对照。")]
    b.append(rect(70, 96, 250, 150, CARD, RED, 3, 1.4))
    b.append(T(195, 122, "星形：中心一坏全瘫", 12.5, RED, "middle", "h"))
    dot(195, 160, 9, CARD, RED, 0)
    for x, y in [(120, 210), (195, 216), (270, 210)]:
        b.append(line(195, 160, x, y, INK3, 1.4))
        dot(x, y, 6, CARD, TEAL, 0)
    b.append(rect(370, 96, 240, 150, CARD, TEAL, 3, 1.4))
    b.append(T(490, 122, "网状：条条路有备用", 12.5, TEAL, "middle", "h"))
    for x, y in [(410, 200), (490, 200), (570, 200), (450, 150), (530, 150)]:
        dot(x, y, 6, CARD, TEAL, 0)
    for a, b2 in [((410, 200), (450, 150)), ((450, 150), (490, 200)), ((490, 200), (530, 150)),
                  ((530, 150), (570, 200)), ((410, 200), (490, 200)), ((450, 150), (570, 200))]:
        b.append(line(a[0], a[1], b2[0], b2[1], INK3, 1.2))
    b.append(T(60, 274, "巴兰的设计初衷是抗毁，落地后成了日用：断一段，流量自动绕路。", 12, INK, "start"))
    b.append(T(60, 300, "渔网贵在「多接几根线」——冗余是有价格的（第八章再算）。", 12, INK2, "start"))
    out("f2519_mesh", 680, 324, b)


@reg
def f2520_telegraph():
    b = [title(56, 46, "祖先的功课：电报的中继与重发", 18),
         sub(56, 66, "电线抢在马蹄前面的时代，网络的两个老问题已经出现。")]
    b.append(rect(70, 96, 250, 130, CARD, TEAL, 3, 1.4))
    b.append(T(195, 122, "电报（1844）", 13, TEAL, "middle", "h"))
    for i, s in enumerate(["信号传远会衰减", "每隔一段设中继站", "编码：点与划", "出错重发整句"]):
        b.append(T(84, 150 + i * 24, "· " + s, 10.5, INK2, "start"))
    b.append(rect(360, 96, 250, 130, CARD, RED, 3, 1.4))
    b.append(T(485, 122, "互联网继承了什么", 13, RED, "middle", "h"))
    for i, s in enumerate(["中继 → 路由器", "编码 → 数字包", "重发 → 确认重传", "线路共享 → 分组"]):
        b.append(T(374, 150 + i * 24, "· " + s, 10.5, INK2, "start"))
    b.append(T(60, 254, "一百八十年前的难题清单，与今天高度重合——", 12.5, INK, "start"))
    b.append(T(60, 280, "网络的问题从来不是新问题，是换了速度的老问题。", 12.5, RED, "start", "h"))
    out("f2520_telegraph", 680, 304, b)


@reg
def f2521_freq():
    b = [title(56, 46, "无线的智慧：跳频", 18),
         sub(56, 66, "信号在一个频点会被堵死——那就让信号不断换频道。")]
    freqs = [(110, "频点 1"), (230, "频点 2"), (350, "频点 3"), (470, "频点 4"), (590, "频点 5")]
    for x, s in freqs:
        b.append(line(x, 110, x, 210, LINE, 6))
        b.append(T(x, 228, s, 10, INK3, "middle"))
    path = [(110, 190), (230, 150), (350, 180), (470, 130), (590, 165)]
    b.append(polyline(path, RED, 2.4))
    for x, y in path:
        dot(x, y, 5, PAPER, RED, 0)
    b.append(T(60, 264, "发送与接收按同一张「换频道清单」同步跳——", 12, INK, "start"))
    b.append(T(60, 290, "干扰者堵住一个频点，信号已经在下一个频点。", 12, INK2, "start"))
    b.append(T(60, 318, "拉玛的钢琴卷筒专利（1942），是今天无线网络的老祖先之一——", 12, TEAL, "start"))
    b.append(T(60, 344, "抗干扰=分散风险：与第二章「拆包」同一哲学。", 12.5, RED, "start", "h"))
    out("f2521_freq", 680, 368, b)


@reg
def f2522_worm():
    b = [title(56, 46, "1988 年的一夜：规模误判的代价", 18),
         sub(56, 66, "一段想「数一数网有多大」的程序，复制过了头。")]
    b.append(rect(70, 96, 540, 110, SOFT, LINE, 4))
    for i, s in enumerate(["① 一个学生写了段程序，想在全网复制少量副本做统计；",
                           "② 代码里防复制的判断有一个漏洞，在某些机器上失控狂增；",
                           "③ 一夜之间数千台机器瘫痪——当年全网的规模，就这么大。"]):
        b.append(T(90, 128 + i * 26, s, 11.5, INK2, "start"))
    b.append(T(60, 234, "事件的两件遗产：应急响应组织成立（电话热线模式沿用至今）；", 12, INK, "start"))
    b.append(T(60, 260, "「无害的意图」挡不住有害的后果——写网络程序要为最坏情形设计。", 12, INK2, "start"))
    b.append(T(60, 288, "尺度不是细节：上册第六章的溢出，在这一夜长出了社会版。", 12.5, RED, "start", "h"))
    out("f2522_worm", 680, 312, b)


# ---------------- 六 加密 ----------------
@reg
def f2523_lockbox():
    b = [title(56, 46, "公开的锁，私有的钥匙", 18),
         sub(56, 66, "非对称加密：锁可以送给任何人，钥匙只留一把。")]
    b.append(rect(80, 96, 240, 140, CARD, TEAL, 3, 1.4))
    b.append(T(200, 122, "对称时代（此前）", 13, TEAL, "middle", "h"))
    for i, s in enumerate(["双方用同一把钥匙", "钥匙怎么送过去？", "路上一丢，全盘皆输", "送钥匙是死结"]):
        b.append(T(94, 150 + i * 24, "· " + s, 10.5, INK2, "start"))
    b.append(rect(360, 96, 240, 140, CARD, RED, 3, 1.4))
    b.append(T(480, 122, "非对称时代（1976）", 13, RED, "middle", "h"))
    for i, s in enumerate(["公钥=挂锁，随便发", "私钥=钥匙，自己留", "别人用你的锁上锁", "只有你的钥匙能开"]):
        b.append(T(374, 150 + i * 24, "· " + s, 10.5, INK2, "start"))
    b.append(T(60, 264, "「公开的锁」把钥匙分发这个死结，从物理问题变成了数学问题——", 12, INK, "start"))
    b.append(T(60, 290, "锁好造、钥匙难配对：背后是一道单向的数学难题。", 12.5, RED, "start", "h"))
    out("f2523_lockbox", 680, 314, b)


@reg
def f2524_dh():
    b = [title(56, 46, "当众商量秘密：颜色混合的比喻", 18),
         sub(56, 66, "窃听者看完全程，还是配不出那个共同色。")]
    steps = [("双方各选私有色", "黄与蓝（各自保密）", RED), ("各混合公共色", "都掺入同一个公开色", TEAL),
             ("互相交换混合物", "当众传递，不 secret", GOLD), ("再各自掺入私有色", "得到同一个共同色", RED),
             ("窃听者手里只有", "公共色与两次中间色", INK3)]
    for i, (s1, s2, c) in enumerate(steps):
        y = 96 + i * 44
        b.append(rect(70, y, 460, 36, CARD, c, 3, 1.2))
        b.append(T(300, y + 24, s1 + " ｜ " + s2, 11, c if c != INK3 else INK3, "middle", "h" if i < 4 else ""))
    b.append(T(60, 316, "数学版：公开的大数做底，各自的秘密做指数——从混合物反推秘密，难如登天。", 12, INK2, "start"))
    b.append(T(60, 342, "第六章的钥匙协商从此不需要先见面——网络时代的信任起点。", 12.5, RED, "start", "h"))
    out("f2524_dh", 680, 366, b)


@reg
def f2525_hash():
    b = [title(56, 46, "哈希：给数据按指纹", 18),
         sub(56, 66, "任意长度的输入，压成固定长度的指纹——改一个字，指纹全变。")]
    b.append(rect(80, 96, 500, 46, SOFT, LINE, 3))
    b.append(T(330, 124, "一段文字 →（指纹函数）→ 一串固定长度的数", 12.5, TEAL, "middle", "h"))
    b.append(T(60, 172, "指纹的三个性质：", 12, INK, "start"))
    for i, s in enumerate(["同一段文字，指纹永远相同", "差一个标点，指纹面目全非",
                           "从指纹反推原文，做不到"]):
        b.append(T(76, 196 + i * 26, "· " + s, 11.5, INK2, "start"))
    b.append(T(60, 284, "用法：先发指纹，再发正文——收方算一遍对得上，就知道没被改动。", 12, INK2, "start"))
    b.append(T(60, 310, "第八章的「账本指纹」（把哈希叠成树）从这里出发。", 12, TEAL, "start"))
    b.append(T(60, 338, "指纹不是加密（不可逆），是完整性的工具。", 12.5, RED, "start", "h"))
    out("f2525_hash", 680, 362, b)


@reg
def f2526_https():
    b = [title(56, 46, "一次安全对话的全流程", 18),
         sub(56, 66, "协商钥匙 → 交换数据 → 指纹校验——三步走完。")]
    steps = [("① 亮证件", "对方出示证书（身份）", TEAL), ("② 当众协商", "Diffie-Hellman 出共同钥匙", GOLD),
             ("③ 改用对称", "钥匙在手，快加密传数据", RED), ("④ 指纹随行", "每段数据带哈希，防改", TEAL)]
    for i, (s1, s2, c) in enumerate(steps):
        x = 60 + i * 150
        b.append(rect(x, 96, 136, 96, CARD, c, 3, 1.4))
        b.append(T(x + 68, 124, s1, 12.5, c, "middle", "h"))
        for k, seg in enumerate(wrap(s2, 13)[:2]):
            b.append(T(x + 68, 148 + k * 20, seg, 9.5, INK2, "middle"))
    b.append(T(60, 226, "流程里藏着一手「接力」：非对称贵而安全，对称快而需钥匙——", 12, INK, "start"))
    b.append(T(60, 252, "先用非对称商量出对称钥匙，再换成快车道。两代技术各干擅长的事。", 12, INK2, "start"))
    b.append(T(60, 280, "齐默尔曼的立场在此兑现：这套流程今天默认开启，不再昂贵。", 12.5, TEAL, "start", "h"))
    out("f2526_https", 680, 304, b)


# ---------------- 七 互联 ----------------
@reg
def f2527_internet():
    b = [title(56, 46, "互联网不是一张网：是网的网", 18),
         sub(56, 66, "各家各管一段，彼此说同一种「网际语言」。")]
    nets = [("家庭网络", TEAL), ("公司网络", GOLD), ("校园网络", RED), ("移动网络", TEAL)]
    for i, (s, c) in enumerate(nets):
        x = 60 + i * 150
        b.append(rect(x, 96, 130, 60, CARD, c, 3, 1.3))
        b.append(T(x + 65, 131, s, 12, c, "middle", "h"))
    b.append(line(190, 126, 210, 126, INK2, 2)); b.append(line(340, 126, 360, 126, INK2, 2))
    b.append(line(490, 126, 510, 126, INK2, 2))
    b.append(rect(230, 190, 220, 50, SOFT, RED, 3, 1.5))
    b.append(T(340, 220, "网际层：统一地址与语言", 12, RED, "middle", "h"))
    for i in range(4):
        x = 125 + i * 150
        b.append(line(x, 156, 340, 190, INK3, 1.3))
    b.append(T(60, 268, "瑟夫与卡恩的设计赌注：不统一硬件，只统一语言——", 12, INK, "start"))
    b.append(T(60, 294, "任何网络只要会说「网际话」，就能接入。1972 年演示：货车载机在两种网络间穿行，都听懂了。", 11.5, INK2, "start"))
    b.append(T(60, 322, "「网的网」从此不挑成员——互联网的开放性写在出生证上。", 12.5, RED, "start", "h"))
    out("f2527_internet", 680, 346, b)


@reg
def f2528_ethernet():
    b = [title(56, 46, "局域网：一栋楼里的礼貌", 18),
         sub(56, 66, "同一根线大家共用——怎么防止同时开口？")]
    b.append(T(340, 108, "一条总线，几台机器，随时都想说话", 12, INK2, "middle"))
    for i in range(5):
        x = 110 + i * 115
        dot(x, 140, 8, CARD, TEAL, 0)
        b.append(T(x, 166, "机器 " + str(i + 1), 9.5, INK3, "middle"))
    b.append(line(90, 140, 590, 140, INK2, 2.4))
    b.append(T(60, 208, "规矩（听-说-让）：", 12.5, INK, "start"))
    for i, s in enumerate(["开口前先听：有人在说就等；", "两人同时开口（撞上了）：各自停一下，",
                           "各自随机等一段再试——随机量不同，总会错开。"]):
        b.append(T(76, 234 + i * 26, "· " + s, 11.5, INK2, "start"))
    b.append(T(60, 322, "梅特卡夫定律顺便出场：网络的价值随接入数的平方增长——", 12, INK, "start"))
    b.append(T(60, 348, "这也是为什么「所有人都用同一个标准」如此难以撼动。", 12, TEAL, "start"))
    out("f2528_ethernet", 680, 372, b)


@reg
def f2529_web():
    b = [title(56, 46, "万维网：给每份文档一个门牌", 18),
         sub(56, 66, "超链接让文档互相指路——「引用」变成了「点击」。")]
    docs = [(110, 110, "文档 A"), (340, 96, "文档 B"), (540, 130, "文档 C"), (240, 200, "文档 D"), (470, 210, "文档 E")]
    for x, y, s in docs:
        b.append(rect(x, y, 100, 40, CARD, TEAL, 3, 1.3))
        b.append(T(x + 50, y + 25, s, 11, TEAL, "middle", "h"))
    for a, b2 in [((160, 110), (340, 96)), ((390, 96), (540, 130)), ((160, 130), (240, 200)),
                  ((290, 200), (470, 210)), ((340, 136), (240, 200))]:
        b.append(arrow(a[0], a[1], b2[0], b2[1], GOLD, 1.6))
    b.append(T(60, 274, "链接的发明没有创造新内容——它创造了内容之间的路。", 12.5, INK, "start"))
    b.append(T(60, 300, "1991 年公布时附带三样赠品：免费使用、开放标准、不收专利费。", 12, INK2, "start"))
    b.append(T(60, 328, "开放的决定让万维网长成了「大家的网」—— generosity 也是设计。", 12.5, RED, "start", "h"))
    out("f2529_web", 680, 352, b)


@reg
def f2530_open():
    b = [title(56, 46, "开放的两种立场", 18),
         sub(56, 66, "自由软件与开源协作——同根的两枝。")]
    b.append(rect(70, 96, 250, 140, CARD, RED, 3, 1.4))
    b.append(T(195, 122, "自由软件（1985）", 13, RED, "middle", "h"))
    for i, s in enumerate(["自由=运行、研究、修改、再分发", "用许可证把自由写死", "「自由」先于「方便」"]):
        b.append(T(84, 150 + i * 30, "· " + s, 10.5, INK2, "start"))
    b.append(rect(360, 96, 250, 140, CARD, TEAL, 3, 1.4))
    b.append(T(485, 122, "开源协作（1991—）", 13, TEAL, "middle", "h"))
    for i, s in enumerate(["0.01 版发布：先能用", "全球志愿者接力修补", "版本发布即邀请"]):
        b.append(T(374, 150 + i * 30, "· " + s, 10.5, INK2, "start"))
    b.append(T(60, 254, "两枝合流成今天互联网的底座：大量核心系统是公开代码。", 12.5, INK, "start"))
    b.append(T(60, 280, "公开带来双面性：人人可查（安全）也人人可读（攻击面）——", 12, INK2, "start"))
    b.append(T(60, 306, "第六章的密码学早有结论：安全靠数学，不靠保密。", 12.5, TEAL, "start", "h"))
    out("f2530_open", 680, 330, b)


# ---------------- 八 规模 ----------------
@reg
def f2531_congestion():
    b = [title(56, 46, "拥塞：好心重传挤塌了桥", 18),
         sub(56, 66, "丢包越多越重发，越重发越丢——反馈失控的雪崩。")]
    pts = [(90, 230), (180, 226), (270, 214), (350, 180), (420, 130), (470, 84)]
    b.append(polyline(pts, RED, 2.4))
    axish(80, 250, 620, ["", "", "", ""], [""])
    b.append(T(90, 272, "轻载：人人愉快", 10.5, TEAL, "start"))
    b.append(T(420, 272, "过载：有效 throughput 反而下降", 10.5, RED, "start"))
    b.append(T(60, 300, "解药是让发送方「听见拥塞」：丢包=红灯，放慢一点；", 12, INK, "start"))
    b.append(T(60, 326, "收到确认=绿灯，慢慢加速——网络自己学会了踩刹车。", 12.5, TEAL, "start", "h"))
    b.append(T(60, 354, "全局的纪律：个体的重传自由，必须给整体的畅通让路。", 12, INK2, "start"))
    out("f2531_congestion", 680, 378, b)


@reg
def f2532_cache():
    b = [title(56, 46, "缓存的哲学：就近放副本", 18),
         sub(56, 66, "热门的东西搬到离你近的地方——上册的梯子长进了网络。")]
    b.append(rect(70, 96, 200, 60, CARD, RED, 3, 1.4))
    b.append(T(170, 131, "源头（很远）", 12.5, RED, "middle", "h"))
    b.append(rect(240, 200, 200, 60, CARD, GOLD, 3, 1.4))
    b.append(T(340, 235, "区域副本（较近）", 12.5, GOLD, "middle", "h"))
    b.append(rect(430, 110, 190, 60, CARD, TEAL, 3, 1.4))
    b.append(T(525, 145, "你的附近（最近）", 12.5, TEAL, "middle", "h"))
    b.append(arrow(270, 150, 300, 200, INK3, 1.6)); b.append(arrow(440, 220, 470, 160, INK3, 1.6))
    b.append(T(60, 288, "第二次访问直接拿近处副本——源头的压力被「分销」掉了。", 12, INK, "start"))
    b.append(T(60, 314, "副本的代价：内容会旧——于是有「过期时间」的约定。", 12, INK2, "start"))
    b.append(T(60, 342, "「就近副本」是十亿人规模的唯一解法：不搬数据，搬数据的位置。", 12.5, TEAL, "start", "h"))
    out("f2532_cache", 680, 366, b)


@reg
def f2533_cap():
    b = [title(56, 46, "大规模的三选二", 18),
         sub(56, 66, "一致性、可用、容许分区——布鲁尔的三角。")]
    b.append(poly([(340, 88), (480, 250), (200, 250)], SOFT, LINE, 2))
    for x, y, s, c in [(340, 76, "一致性", RED), (492, 262, "可用性", TEAL), (190, 262, "容许分区", GOLD)]:
        b.append(T(x, y, s, 14, c, "middle", "h"))
    b.append(T(340, 168, "网络一断，", 12, INK2, "middle"))
    b.append(T(340, 190, "三样只能保两样", 12, INK2, "middle"))
    b.append(T(60, 296, "分区（机器之间失联）在真实世界必然发生——所以实际是在", 12, INK, "start"))
    b.append(T(60, 322, "「保一致（宁可不服务）」与「保可用（宁可给旧数据）」之间选。", 12, INK2, "start"))
    b.append(T(60, 350, "上册的「不可能三角」亲戚：大规模系统的每一步都是取舍。", 12.5, GOLD, "start", "h"))
    out("f2533_cap", 680, 374, b)


@reg
def f2534_merkle():
    b = [title(56, 46, "账本的指纹树", 18),
         sub(56, 66, "每页算指纹，相邻指纹再算指纹——树根就是全书指纹。")]
    leaves = [(90, 210), (210, 210), (330, 210), (450, 210)]
    mids = [(150, 150), (390, 150)]
    root = [(270, 96)]
    for i, (x, y) in enumerate(leaves):
        rect(x - 30, y - 16, 60, 32, CARD, TEAL, 2, 1.2)
        T(x, y, "页" + str(i + 1), 10.5, TEAL, "middle", "h")
    for i, (x, y) in enumerate(mids):
        rect(x - 34, y - 16, 68, 32, CARD, GOLD, 2, 1.2)
        T(x, y, "指纹" + str(i + 1), 10.5, GOLD, "middle", "h")
    rect(root[0][0] - 40, root[0][1] - 18, 80, 36, CARD, RED, 2, 1.4)
    T(root[0][0], root[0][1], "总指纹", 11.5, RED, "middle", "h")
    for x, y in leaves:
        b.append(line(x, y - 16, 150 if x < 270 else 390, 134, INK3, 1.2))
    b.append(line(150, 134, 270, 114, INK3, 1.2)); b.append(line(390, 134, 270, 114, INK3, 1.2))
    b.append(T(60, 262, "改任何一页，总指纹必变——千里之外也能一眼验出被动过。", 12, INK, "start"))
    b.append(T(60, 288, "这就是分布式系统「互相对账」的通用工具：信任靠算术，不靠客套。", 12.5, RED, "start", "h"))
    b.append(T(60, 316, "树的结构让它高效：只重算受影响的那条支路。", 12, INK2, "start"))
    out("f2534_merkle", 680, 340, b)


# ---------------- 尾 ----------------
@reg
def f2535_give():
    b = [title(56, 48, "计算机下能给你的，和你别向它要的", 17)]
    b.append(rect(60, 80, 280, 170, CARD, TEAL, 3, 1.4))
    b.append(T(200, 106, "可以带走", 13.5, TEAL, "middle", "h"))
    for i, s in enumerate(["一条消息的八段旅程", "拆包-寻路-收包-组装", "协议=写下来的礼貌", "公开的锁与哈希指纹", "规模=取舍的三角"]):
        b.append(T(74, 136 + i * 26, "· " + s, 11.5, INK2, "start"))
    b.append(rect(370, 80, 280, 170, CARD, RED, 3, 1.4))
    b.append(T(510, 106, "别向它要", 13.5, RED, "middle", "h"))
    for i, s in enumerate(["绝对不丢的传输", "绝对看不见的通信", "「网上会消失」的幻想", "网络作为道德主体", "万能的防黑客"]):
        b.append(T(384, 136 + i * 26, "· " + s, 11.5, INK2, "start"))
    b.append(T(60, 286, "网上发出去的东西，收不回来——副本的哲学是这一册的收束。", 12.5, INK, "start"))
    b.append(T(60, 310, "发消息之前想三秒，比任何技术都管用。", 12.5, GOLD, "start", "h"))
    out("f2535_give", 680, 332, b)


@reg
def f2536_chrono():
    b = [title(56, 48, "两百年，十四个坐标", 17),
         sub(56, 66, "从电报到万维网——每格都在把距离变短。")]
    ax, step = axish(80, 150, 620, ["1844", "1942", "1962", "1969", "1971", "1974", "1991", "今天"])
    ups = [("电报", True), ("跳频专利", False), ("愿景备忘录", True), ("ARPANET", False),
           ("电子邮件@", True), ("TCP/IP", False), ("万维网", True), ("无处不在", False)]
    for i, (s, up) in enumerate(ups):
        x = 80 + i * step
        b.append(dot(x, 150, 4, PAPER, RED if up else TEAL, 1.6))
        b.append(T(x, 128 if up else 176, s, 9.5, RED if up else TEAL, "middle", "h"))
    for i, s in enumerate(["1976 公钥", "1988 蠕虫", "2000 CAP"]):
        b.append(T(160 + i * 180, 216, s, 9.5, GOLD, "middle", "h"))
    b.append(T(80, 240, "金色的是规矩与教训：网络的问题从来不是新问题。", 11, INK2, "start"))
    b.append(T(80, 260, "轴上间隔不等比：越近，事件越密。", 10.5, INK3, "start"))
    out("f2536_chrono", 680, 284, b)


if __name__ == "__main__":
    for f in FNS:
        f()
    print("共 %d 张" % len(FNS))
