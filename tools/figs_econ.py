# -*- coding: utf-8 -*-
"""figs_econ.py — 经济学卷全部插图"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import *

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "economics-kids", "assets")
os.makedirs(A, exist_ok=True)


def out(name, w, h, body):
    open(os.path.join(A, name + ".svg"), "w", encoding="utf-8").write(svg(w, h, body))
    print(" ", name, w, "x", h)


# ---------------- 序 ----------------
def f201():
    b = [title(70, 52, "三个镜头，八章就是换着看同一批事", 19),
         sub(70, 74, "同一件事，用三个镜头看，会看出三种不同的东西")]
    cols = [("激励", "谁得好处，谁担代价", "一 · 四 · 七", RED),
            ("均衡", "各打算盘，加在一起会怎样", "二 · 三 · 六", TEAL),
            ("时间", "今天划算，明天呢", "五 · 八", GOLD)]
    for i, (nm, q, ch, col) in enumerate(cols):
        x = 70 + i * 320
        b.append(box(x, 110, 290, 240, [nm, q], accent=col, tsize=26, bsize=13))
        b.append(T(x + 145, 300, "第 " + ch + " 章", 12, col, "middle", "h"))
    b.append(T(70, 404, "激励看规则，均衡看加总，时间看跨期。三条线不是三章，是三副眼镜。", 13, INK3, "start"))
    out("f201_three", 1060, 430, b)


def f202():
    b = [title(70, 50, "稀缺的三种样子", 19),
         sub(70, 72, "东西、时间、注意力——三张图，同一条规则：选了这个，那个就没了")]
    # 披萨
    cx, cy, r = 210, 250, 74
    b.append('<circle cx="%d" cy="%d" r="%d" fill="#f3ddb0" stroke="%s"/>' % (cx, cy, r, GOLD))
    for k in range(12):
        ang = k * math.pi / 6
        b.append(line(cx, cy, cx + r * math.cos(ang), cy + r * math.sin(ang), "#c9a86a", 1.2))
    b.append(T(210, 118, "一份披萨 · 12 块", 13.5, INK, "middle", "h"))
    b.append(T(210, 356, "40 个人", 13, RED, "middle", "h"))
    b.append(T(210, 380, "每人 0.3 块", 12, INK3))
    # 时间
    base = 320
    b.append(T(520, 118, "一天 · 24 小时", 13.5, INK, "middle", "h"))
    b.append('<rect x="450" y="%d" width="70" height="180" rx="2" fill="%s"/>' % (base - 180, "#dfe6e4"))
    b.append('<rect x="540" y="%d" width="70" height="225" rx="2" fill="#f0e2d6"/>' % (base - 225))
    b.append(T(485, base + 22, "有的", 11.5, INK3))
    b.append(T(575, base + 22, "想做的", 11.5, RED))
    b.append(T(520, 356, "差 6 小时", 13, RED, "middle", "h"))
    b.append(T(520, 380, "必须放弃点什么", 12, INK3))
    # 注意力
    b.append(T(860, 118, "一节课 · 40 个人", 13.5, INK, "middle", "h"))
    for i in range(40):
        x = 780 + (i % 10) * 20
        y = 150 + (i // 10) * 34
        fill = TEAL if i in (2, 13, 31) else "#e8e2d2"
        b.append('<circle cx="%d" cy="%d" r="6.5" fill="%s"/>' % (x, y, fill))
    b.append(T(860, 356, "老师只能叫到几个", 12.5, RED, "middle", "h"))
    b.append(T(860, 380, "其余的人只能等", 12, INK3))
    out("f202_searcity", 1060, 410, b)


# ---------------- 第一章 ----------------
def f203():
    b = [title(70, 50, "制针：十八道工序，十个人", 19),
         sub(70, 72, "斯密举的例子。工序为简化示意，原文说十八道")]
    steps = ["拉丝", "拉直", "切段", "磨尖", "磨头", "淬火", "镀锡", "抛光", "检验", "装盒", "包装", "入库"]
    for i, s in enumerate(steps):
        x = 70 + (i % 6) * 160
        y = 104 + (i // 6) * 56
        b.append(chip(x, y, s, 130, 34, fill="#fdfaf1", size=12.5))
        if i % 6 < 5:
            b.append(arrow(x + 134, y + 17, x + 152, y + 17, INK3, 1.2))
    b.append(T(70, 236, "每个人只做一两道，动作重复到不用想。", 12.5, INK3, "start"))
    # 对比
    b.append(T(70, 300, "一个人从头做到尾", 12.5, INK2, "start", "h"))
    b.append('<rect x="260" y="284" width="46" height="24" rx="2" fill="%s"/>' % INK3)
    b.append(T(318, 302, "一天大约 20 根", 12, INK3, "start"))
    b.append(T(70, 352, "十个人分工合作", 12.5, INK2, "start", "h"))
    b.append('<rect x="260" y="336" width="640" height="24" rx="2" fill="%s"/>' % RED)
    b.append(T(318, 354, "一天大约 48000 根（斯密的估计）", 12.5, "#fff", "start", "h"))
    b.append(T(70, 408, "差距几百倍。不是人更聪明，是工序被拆开、动作被重复、工具被专门化。", 13, INK3, "start"))
    out("f203_pins", 1060, 434, b)


def f204():
    b = [title(70, 50, "价格是信号：一端出事，另一端自己调整", 19),
         sub(70, 72, "哈耶克 1945：没有一个人知道全部情况，但每个人看得懂那个数字")]
    hub = box(420, 170, 220, 90, ["锡价上涨", "一个数字，一条消息"], accent=RED, tsize=17, bsize=12)
    b.append(hub)
    pts = [(70, 74, "焊料厂", "少用一点锡，改配方", TEAL),
           (770, 74, "罐头厂", "考虑换材料", TEAL),
           (70, 300, "回收站", "旧锡更值钱了", GOLD),
           (770, 300, "矿主", "原本不划算的矿，开了", GOLD),
           (390, 340, "替代材料", "开始有人研究", INK3)]
    for x, y, t, s, col in pts:
        b.append(box(x, y, 220, 72, [t, s], accent=col, tsize=13.5, bsize=11.5))
    b.append(arrow(292, 112, 418, 172, INK3, 1.4))
    b.append(arrow(766, 112, 642, 172, INK3, 1.4))
    b.append(arrow(292, 336, 418, 252, INK3, 1.4))
    b.append(arrow(766, 336, 642, 252, INK3, 1.4))
    b.append(arrow(500, 338, 500, 262, INK3, 1.4))
    b.append(T(70, 440, "没有人需要知道矿出了什么问题、有多少人用锡、有没有替代品。这是市场最像「智能」的地方。", 12.5, INK3, "start"))
    out("f204_signal", 1060, 466, b)


# ---------------- 第二章 ----------------
def f205():
    b = [title(70, 50, "两个水槽，一根连通管", 19),
         sub(70, 72, "价格就是水位：水往低处流，直到两边一样高")]
    # U 形槽
    b.append('<path d="M150,96 v250 h220 v-70 h320 v70 h220 v-250" fill="none" stroke="%s" stroke-width="3"/>' % INK3)
    b.append('<path d="M160,200 h440 v40 h-440 z" fill="#cfe0e0" opacity=".55"/>')
    b.append('<path d="M160,200 v140 h200 v-40 h320 v40 h200 v-140 z" fill="#cfe0e0" opacity=".55"/>')
    b.append(line(150, 200, 900, 200, TEAL, 1.6, "6 4"))
    b.append(T(70, 204, "水位 = 价格", 12.5, TEAL, "start", "h"))
    b.append(T(260, 130, "买家愿意买多少", 13, INK, "middle", "h"))
    b.append(T(260, 152, "价越低，想买越多", 11.5, INK3))
    b.append(T(800, 130, "卖家愿意卖多少", 13, INK, "middle", "h"))
    b.append(T(800, 152, "价越高，想卖越多", 11.5, INK3))
    b.append(T(530, 300, "价格太低：买家排队，卖家惜售", 11.5, RED, "middle"))
    b.append(T(530, 430, "没有人去调这个水位。每一次讨价还价，都在推它。", 12.5, INK3, "middle"))
    out("f205_tank", 1060, 458, b)


def f206():
    b = [title(70, 50, "同一天里，一把青菜的三种价格", 19),
         sub(70, 72, "菜没变，人没变；变的是「还剩多少」和「还有谁来买」")]
    x0, y0, W, H = 130, 330, 720, 210
    pts = [(0, 8), (1, 7.4), (2, 6.6), (3, 6.0), (4, 5.0), (5, 4.0)]
    xs = [x0 + i * W / 5 for i in range(6)]
    ys = [y0 - (p - 3) * H / 6 for _, p in pts]
    b.append(line(x0, y0, x0 + W + 20, y0, INK3, 1.4))
    b.append(line(x0, y0, x0, y0 - H - 10, INK3, 1.4))
    b.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="2.6"/>'
             % (" ".join("%.1f,%.1f" % (xs[i], ys[i]) for i in range(6)), RED))
    for i, (_, p) in enumerate(pts):
        b.append(dot(xs[i], ys[i], 5, RED))
        b.append(T(xs[i], ys[i] - 12, "%d 元" % p, 11.5, RED))
    for i, lab in enumerate(["8:00", "10:00", "12:00", "14:00", "16:00", "18:00"]):
        b.append(T(xs[i], y0 + 24, lab, 11.5, INK3))
    b.append(T(x0 + 40, 126, "早上：最新鲜，买家最多", 11.5, INK3, "start"))
    b.append(T(x0 + 470, 250, "收摊：留到明天就是全损", 11.5, INK3, "start"))
    b.append(T(70, 396, "价格变，常常是因为成本变——不是摊主心软。", 13, INK2, "start"))
    out("f206_day", 1060, 424, b)


def f207():
    b = [title(70, 50, "价格被摁住，缺口不会消失", 19),
         sub(70, 72, "只说「不许超过 3 块」，然后看会发生什么")]
    base = 230
    b.append(line(120, base, 940, base, INK3, 1.4))
    b.append(T(120, base + 26, "数量 →", 11.5, INK3, "start"))
    b.append(line(120, base, 120, 110, INK3, 1.4))
    b.append(T(108, 116, "价格", 11.5, INK3, "end"))
    # 需求条 & 供给条
    b.append('<rect x="250" y="%d" width="90" height="140" fill="%s" opacity=".8"/>' % (base - 140, TEAL))
    b.append(T(295, base - 152, "想买的人", 12, TEAL, "middle", "h"))
    b.append(T(295, base - 134, "很多", 11, TEAL))
    b.append('<rect x="470" y="%d" width="90" height="56" fill="%s" opacity=".8"/>' % (base - 56, GOLD))
    b.append(T(515, base - 68, "想卖的人", 12, GOLD, "middle", "h"))
    b.append(T(515, base - 50, "变少", 11, GOLD))
    # 缺口
    b.append('<path d="M560,150 h120 v80 h-120 z" fill="#f3d9d0" stroke="%s" stroke-dasharray="4 3"/>' % RED)
    b.append(T(620, 196, "缺口", 13, RED, "middle", "h"))
    b.append(T(620, 218, "钱在，货没了", 10.5, RED))
    # 上限线
    b.append(line(120, base - 100, 940, base - 100, RED, 1.6, "8 5"))
    b.append(T(930, base - 108, "限价 3 元", 12, RED, "end", "h"))
    b.append(T(70, 300, "缺口不会消失，只会换形式：", 13, INK2, "start", "h"))
    for i, t in enumerate(["排队", "限购", "熟人优先", "搭售", "黑市"]):
        b.append(chip(70 + i * 118, 316, t, 104, 30, fill="#f6ece6", stroke=RED, color=INK2))
    b.append(T(70, 384, "每一种分法都有代价，只是不写在价签上。", 12.5, INK3, "start"))
    out("f207_ceiling", 1060, 410, b)


# ---------------- 第三章 ----------------
def f208():
    b = [title(70, 50, "一个下午，四扇门", 19),
         sub(70, 72, "机会成本 = 你放弃的、价值最高的那一扇")]
    doors = [("打游戏", "快乐 8 分", RED, True), ("写作业", "少焦虑 6 分", INK3, False),
             ("练球", "技能 +1", INK3, False), ("睡一觉", "恢复 7 分", GOLD, False)]
    for i, (t, s, col, chosen) in enumerate(doors):
        x = 70 + i * 250
        b.append('<rect x="%d" y="120" width="190" height="190" rx="3" fill="%s" stroke="%s" stroke-width="%s"/>'
                 % (x, "#fdfaf1" if not chosen else "#f6ece6", col, 2.4 if chosen else 1.2))
        b.append('<circle cx="%d" cy="250" r="5" fill="%s"/>' % (x + 158, col))
        b.append(T(x + 95, 200, t, 15, INK if chosen else INK3, "middle", "h"))
        b.append(T(x + 95, 226, s, 11.5, INK3))
        b.append(T(x + 95, 286, "进去了" if chosen else "放弃", 11.5, col if chosen else INK3))
    b.append(T(70, 360, "代价不是「我花了多少」，是「我因此没得到什么」。", 13.5, INK2, "start"))
    b.append(T(70, 388, "所以选项越多，每个选择的代价越高——这也是「选择困难」的经济学解释。", 12.5, INK3, "start"))
    out("f208_doors", 1060, 414, b)


def f209():
    b = [title(70, 50, "边际台阶：每多一个，矮一截", 19),
         sub(70, 72, "总满足还在涨，但「再多一个」带来的增量在降")]
    base, vals = 330, [110, 84, 56, 26, -6]
    for i, v in enumerate(vals):
        x = 170 + i * 150
        h = abs(v)
        y = base - h if v > 0 else base
        col = TEAL if v > 0 else RED
        b.append('<rect x="%d" y="%d" width="96" height="%d" rx="2" fill="%s" opacity=".85"/>' % (x, y, h, col))
        b.append(T(x + 48, y - 10, "+%d" % v if v > 0 else "%d" % v, 12.5, col, "middle", "h"))
        b.append(T(x + 48, base + 26, "第 %d 个" % (i + 1), 12, INK3))
    b.append(line(120, base, 930, base, INK3, 1.4))
    b.append(T(70, 400, "第五个馒头带来的不是满足，是难受（负的）。", 13, INK2, "start"))
    b.append(T(70, 426, "「该做多少」的答案，永远在「再多一点的收益还抵不抵得上成本」那一格。", 12.5, INK3, "start"))
    out("f209_steps", 1060, 450, b)


def f210():
    b = [title(70, 50, "比较优势：不比谁强，比谁放弃得少", 19),
         sub(70, 72, "李嘉图 1817 的数字版：葡萄牙两样都更快，英国仍然有得做")]
    b.append('<rect x="70" y="104" width="480" height="150" rx="3" fill="#fdfaf1" stroke="%s"/>' % LINE)
    b.append(T(140, 138, "", 12))
    b.append(T(300, 138, "做 1 单位酒", 12.5, INK, "middle", "h"))
    b.append(T(470, 138, "做 1 单位布", 12.5, INK, "middle", "h"))
    b.append(T(150, 186, "葡萄牙", 13, INK2, "middle", "h"))
    b.append(T(300, 186, "80 小时", 13, TEAL, "middle", "h"))
    b.append(T(470, 186, "90 小时", 13, TEAL, "middle", "h"))
    b.append(T(150, 226, "英国", 13, INK2, "middle", "h"))
    b.append(T(300, 226, "120 小时", 13, RED, "middle", "h"))
    b.append(T(470, 226, "100 小时", 13, RED, "middle", "h"))
    b.append(T(70, 286, "换 1 单位酒，各要放弃多少布：", 13, INK2, "start", "h"))
    b.append(box(70, 300, 300, 90, ["葡萄牙：80 ÷ 90 ≈ 0.89", "放弃得更少 → 专心做酒"], accent=TEAL, tsize=13))
    b.append(box(410, 300, 300, 90, ["英国：120 ÷ 100 = 1.2", "做酒更亏 → 专心做布"], accent=RED, tsize=13))
    b.append(box(750, 300, 240, 90, ["然后交换", "两边都比自己全做更划算"], accent=GOLD, tsize=13))
    b.append(T(70, 430, "交换比例落在 0.89 和 1.2 之间，双方都能接受。", 12.5, INK3, "start"))
    out("f210_advantage", 1060, 456, b)


def f211():
    b = [title(70, 50, "沉没成本：票钱已经收不回来了", 19),
         sub(70, 72, "烂片看到二十分钟，该走还是该留")]
    b.append('<rect x="60" y="110" width="180" height="110" rx="3" fill="#fdfaf1" stroke="%s" stroke-dasharray="5 4"/>' % INK3)
    b.append(T(150, 152, "票价 80 元", 14, INK2, "middle", "h"))
    b.append(T(150, 178, "已付，收不回", 11.5, INK3))
    b.append(T(150, 200, "沉没成本", 11.5, RED, "middle", "h"))
    b.append(arrow(244, 165, 320, 165))
    b.append(box(324, 96, 250, 130, ["现在要选的", "再坐 100 分钟？"], accent=GOLD, tsize=14))
    b.append(arrow(578, 130, 660, 92))
    b.append(arrow(578, 190, 660, 230))
    b.append(box(664, 60, 330, 84, ["走：损失票钱，拿回 100 分钟"], accent=TEAL, tsize=12.5))
    b.append(box(664, 210, 330, 84, ["留：损失票钱 + 100 分钟 + 心情"], accent=RED, tsize=12.5))
    b.append(T(70, 330, "理性上比较的只有右边两项；票钱在两条路上都一样。", 13, INK2, "start"))
    b.append(T(70, 356, "但人会把票钱算进去——付得越多，越不肯承认买错。", 12.5, INK3, "start"))
    out("f211_sunk", 1060, 382, b)


def f235():
    b = [title(70, 50, "企业的边界：自己做，还是买", 19),
         sub(70, 72, "科斯 1937：用市场也有成本，公司是对这笔成本的反应")]
    b.append(line(90, 220, 970, 220, INK3, 1.6))
    b.append(T(120, 200, "自己做更省", 13, TEAL, "start", "h"))
    b.append(T(930, 200, "买更省", 13, RED, "end", "h"))
    b.append('<path d="M500,180 l0,80" stroke="%s" stroke-width="3"/>' % GOLD)
    b.append(T(500, 168, "边界", 12.5, GOLD, "middle", "h"))
    b.append(box(120, 250, 330, 100, ["内部协调成本", "开会、传达、监督、层级失真"], accent=TEAL, tsize=13))
    b.append(box(610, 250, 330, 100, ["市场交易成本", "找供应商、谈判、签约、验货、打官司"], accent=RED, tsize=13))
    b.append(T(70, 400, "边界往左移：公司变大；往右移：更多外包。两边成本谁涨得快，边界就往哪边动。", 12.5, INK3, "start"))
    out("f235_firm", 1060, 424, b)




# ---------------- 第四章 ----------------
def f212():
    b = [title(70, 50, "公地：十户人家，一片草场", 19),
         sub(70, 72, "草场是大家的，牛是自己的。每户多放一头，自己全赚，代价十家分摊")]
    # 草场
    b.append('<ellipse cx="300" cy="262" rx="210" ry="118" fill="#e8eadb" stroke="%s"/>' % INK3)
    # 牛
    import random
    random.seed(7)
    for i in range(34):
        while True:
            x = 300 + random.uniform(-170, 170)
            y = 230 + random.uniform(-80, 90)
            if ((x - 300) / 195) ** 2 + ((y - 262) / 105) ** 2 < 1:
                break
        over = i >= 30
        b.append('<circle cx="%.0f" cy="%.0f" r="7" fill="%s"/>' % (x, y, RED if over else TEAL))
    b.append(T(300, 408, "一片草场 · 原本刚好养 30 头，现在 34 头", 12, INK3, "middle"))
    b.append(dot(158, 430, 5.5, RED))
    b.append(T(170, 434, "红点是多出来的 4 头：每一头都是一次「我多放一头」", 11.5, RED, "start"))
    # 右侧账
    b.append(T(600, 118, "一户的算盘", 13.5, INK, "start", "h"))
    rows = [("我多放一头牛", "+ 一头牛的收入", TEAL),
            ("草被多吃掉一点", "− 一小片草 ÷ 10 户", RED)]
    for i, (a, c, col) in enumerate(rows):
        y = 148 + i * 52
        b.append(box(600, y, 390, 42, [a, c], accent=col, tsize=12.5, bsize=11, align="start", pad=16))
    b.append(T(600, 264, "一个人赚全部，代价分成十份 → 多放划算。", 12.5, INK2, "start", "h"))
    b.append(T(600, 288, "十个人都这么想 → 草场毁了，十家一起亏。", 12.5, RED, "start", "h"))
    b.append(T(600, 336, "哈丁 1968 把它叫「公地悲剧」，但它其实是", 12.5, INK3, "start"))
    b.append(T(600, 358, "一个算术问题：收益归一个人，成本归所有人。", 12.5, INK3, "start"))
    out("f212_commons", 1060, 452, b)


def f213():
    b = [title(70, 50, "囚徒困境：各自最好的选择，合起来最差", 19),
         sub(70, 72, "两个人都只想着自己那一格，箭头就把他们推到右下角")]
    x0, y0, cw, ch, gx, gy = 300, 140, 240, 110, 42, 42
    b.append(T(x0 + cw * 0.5, y0 - 46, "他：不合作", 12.5, INK2, "middle", "h"))
    b.append(T(x0 + cw + gx + cw * 0.5, y0 - 46, "他：合作", 12.5, INK2, "middle", "h"))
    b.append(T(x0 - 16, y0 + ch * 0.5 + 5, "我：不合作", 12.5, INK2, "end", "h"))
    b.append(T(x0 - 16, y0 + ch + gy + ch * 0.5 + 5, "我：合作", 12.5, INK2, "end", "h"))
    cells = [[("都不合作", "各 −10", RED, "#f3e6dd"), ("我不合作 · 他合作", "我 +5 · 他 −15", INK3, CARD)],
             [("我合作 · 他不合作", "我 −15 · 他 +5", INK3, CARD), ("都合作", "各 +3", TEAL, "#e4eeea")]]
    for r in range(2):
        for c in range(2):
            t, s2, col, fill = cells[r][c]
            x = x0 + c * (cw + gx)
            y = y0 + r * (ch + gy)
            b.append('<rect x="%s" y="%s" width="%s" height="%s" rx="3" fill="%s" stroke="%s" stroke-width="1.2"/>'
                     % (x, y, cw, ch, fill, LINE))
            b.append(T(x + cw / 2, y + 48, t, 13.5, INK, "middle", "h"))
            b.append(T(x + cw / 2, y + 76, s2, 12, col, "middle"))
    # 两条箭头走格子之间的缝
    b.append(arrow(x0 + cw * 0.5, y0 + ch + 4, x0 + cw * 0.5, y0 + ch + gy - 4, RED, 2))
    b.append(T(x0 + cw * 0.5 + 10, y0 + ch + 26, "我也会改主意", 11, RED, "start"))
    b.append(arrow(x0 + cw + 4, y0 + ch + gy + ch * 0.5, x0 + cw + gx - 4, y0 + ch + gy + ch * 0.5, RED, 2))
    b.append(T(x0 + cw + gx + cw + 14, y0 + ch + gy + ch * 0.5 + 5, "→ 双方都更差", 12, RED, "start", "h"))
    b.append(T(70, 424, "每一次单独看，「不合作」都更划算；所以没人能自己走出来。这不是人品问题，是结构问题。", 13, INK3, "start"))
    out("f213_prisoner", 1060, 450, b)


def f214():
    b = [title(70, 50, "外部性：账在两个人之间结，落在第三个人头上", 19),
         sub(70, 72, "买卖双方谈成了价格，可是有人没被请进这场谈判")]
    # 烟先画，压在框底下
    for i in range(3):
        b.append('<circle cx="%d" cy="%d" r="%d" fill="%s" opacity=".22"/>'
                 % (208 + i * 30, 162 - i * 12, 15 - i * 3, INK3))
    b.append(curve(300, 146, 460, 110, 660, 190, RED, 1.7))
    b.append(T(560, 112, "成本漏到了第三方", 12, RED, "middle", "h"))
    b.append(box(90, 190, 210, 100, ["工厂", "愿意按这个价生产"], accent=TEAL, tsize=15, bsize=11.5))
    b.append(box(510, 190, 210, 100, ["买家", "愿意按这个价买"], accent=TEAL, tsize=15, bsize=11.5))
    b.append(arrow(304, 240, 506, 240, TEAL, 1.8, marker="at"))
    b.append(T(405, 226, "货 + 钱", 12, TEAL, "middle", "h"))
    b.append(T(405, 264, "价格里只有这两家", 11.5, INK3))
    b.append(box(730, 190, 250, 100, ["下游的人", "不在这场交易里", "却要承担烟和水"], accent=RED, tsize=15, bsize=11.5))
    # 三种解法
    b.append(T(70, 340, "三种处理办法", 13.5, INK, "start", "h"))
    sols = [("庇古：加税", "把外部成本塞回价格里", "谁污染谁付钱", GOLD),
            ("科斯：定产权", "谁有权用这条河，讲清楚", "然后让人自己谈", TEAL),
            ("管制：直接限", "装设备、限排放", "不谈判，只执行", INK3)]
    for i, (t, s2, s3, col) in enumerate(sols):
        x = 70 + i * 330
        b.append(box(x, 360, 300, 96, [t, s2, s3], accent=col, tsize=13.5, bsize=11.5, align="start", pad=16))
    b.append(T(70, 500, "三者都不是免费的：税要人定，产权要人判，管制要人查。每一种办法自己也会被绕开。", 12.5, INK3, "start"))
    out("f214_externality", 1060, 526, b)


def f215():
    b = [title(70, 50, "规则奖励什么，就长出什么", 19),
         sub(70, 72, "同一个动作，两种奖励，两种结局——形状由激励决定，不由愿望决定")]
    # 上：补贴抓蛇
    b.append(T(70, 116, "奖励「抓蛇」", 14, RED, "start", "h"))
    steps = [("政府想少蛇", "按蛇头付赏金"), ("有人发现", "养蛇比抓蛇省事"), ("蛇变多了", "赏金撤不掉")]
    for i, (t, s) in enumerate(steps):
        x = 70 + i * 330
        b.append(box(x, 134, 300, 78, [t, s], accent=RED, tsize=13, bsize=11.5))
        if i < 2:
            b.append(arrow(x + 304, 173, x + 326, 173, INK3, 1.4))
    b.append(T(70, 232, "德里的眼镜蛇、河内的老鼠、殖民地的赏金——故事版本很多，原始文献查不到。", 11.5, INK3, "start"))
    b.append(T(70, 252, "但它描述的机制在真实政策里反复出现：补贴一种行为，就补贴了假装这种行为的人。", 11.5, INK3, "start"))
    # 下：补贴减排
    b.append(T(70, 300, "奖励「少排」", 14, TEAL, "start", "h"))
    steps2 = [("想少排一点", "按指标给好处"), ("企业发现", "改数据比改设备便宜"), ("数字变好了", "空气没变")]
    for i, (t, s) in enumerate(steps2):
        x = 70 + i * 330
        b.append(box(x, 318, 300, 78, [t, s], accent=TEAL, tsize=13, bsize=11.5))
        if i < 2:
            b.append(arrow(x + 304, 357, x + 326, 357, INK3, 1.4))
    b.append(T(70, 424, "两行的形状完全一样。差别只在：奖励的是「结果」，还是「看起来像结果」。", 13, INK3, "start"))
    out("f215_cobra", 1060, 452, b)


# ---------------- 第五章 ----------------
def f216():
    b = [title(70, 50, "锚：先看到的那个数，会留下来", 19),
         sub(70, 72, "同一件东西、同一个真实价值，先看 1000 再估，和先看 600 再估，答案不一样")]
    for i, (anchor, val, note) in enumerate([(1000, 878, "先看 1000"), (600, 712, "先看 600")]):
        x = 90 + i * 470
        b.append(T(x + 180, 116, note, 13.5, INK, "middle", "h"))
        # 刻度轴
        b.append(line(x, 250, x + 360, 250, INK3, 1.4))
        for k in range(6):
            gx = x + k * 72
            b.append(line(gx, 244, gx, 256, INK3, 1.2))
            b.append(T(gx, 274, str(600 + k * 100), 10.5, INK3))
        # 锚点
        b.append('<path d="M%s,120 v110" stroke="%s" stroke-width="2.4" stroke-dasharray="5 4"/>' % (x + 360 * (anchor - 600) / 500, GOLD))
        b.append(dot(x + 360 * (anchor - 600) / 500, 120, 6, GOLD))
        b.append(T(x + 360 * (anchor - 600) / 500, 104, "锚", 12, GOLD, "middle", "h"))
        # 估值
        ex = x + 360 * (val - 600) / 500
        b.append('<path d="M%s,186 v56" stroke="%s" stroke-width="2.6"/>' % (ex, TEAL))
        b.append(T(ex, 178, "估计 " + str(val), 12.5, TEAL, "middle", "h"))
        b.append(T(x + 180, 320, "真实价值一直在 750", 11.5, INK3))
        b.append(line(x + 108, 214, x + 108, 300, INK3, 1, "4 4"))
    b.append(T(70, 372, "两个锚都不是瞎猜的：锚把估计往自己那一侧拉，人却觉得是自己想清楚的。", 13, INK3, "start"))
    out("f216_anchor", 1060, 398, b)


def f217():
    b = [title(70, 50, "同样 100 块，丢了和捡到不是同一件事", 19),
         sub(70, 72, "卡尼曼与特沃斯基 1979：以「现在的状况」为原点，得到和失去的斜率不一样")]
    # 坐标系
    ox, oy = 420, 250
    b.append(line(ox - 330, oy, ox + 400, oy, INK3, 1.5))
    b.append(line(ox, oy + 150, ox, oy - 150, INK3, 1.5))
    b.append(T(ox + 396, oy + 24, "得失", 11.5, INK3, "end"))
    b.append(T(ox - 12, oy - 146, "感受强度", 11.5, INK3, "end"))
    b.append(T(ox + 4, oy + 22, "0", 11, INK3, "start"))
    # 得：平缓
    b.append('<path d="M%d,%d C%d,%d %d,%d %d,%d" fill="none" stroke="%s" stroke-width="3"/>'
             % (ox, oy, ox + 90, oy - 28, ox + 200, oy - 66, ox + 340, oy - 96, TEAL))
    # 失：陡
    b.append('<path d="M%d,%d C%d,%d %d,%d %d,%d" fill="none" stroke="%s" stroke-width="3"/>'
             % (ox, oy, ox - 80, oy + 52, ox - 190, oy + 104, ox - 320, oy + 132, RED))
    b.append(T(ox + 250, oy - 108, "得到 100 块", 12.5, TEAL, "middle", "h"))
    b.append(T(ox + 250, oy - 88, "高兴一阵", 11.5, INK3))
    b.append(T(ox - 230, oy + 126, "失去 100 块", 12.5, RED, "start", "h"))
    b.append(T(ox - 230, oy + 146, "难受很久", 11.5, INK3, "start"))
    # 参照：如果两边对称，失去 100 块应该落在这条水平线上
    b.append(line(ox + 200, oy - 66, ox - 210, oy - 66, GOLD, 1.1, "4 4"))
    b.append(T(ox - 214, oy - 76, "如果两边对称，失去也该在这里", 11, GOLD, "start"))
    b.append(line(ox - 200, oy - 66, ox - 200, oy + 104, GOLD, 1.1, "4 4"))
    b.append(T(ox - 194, oy + 24, "多出来的难受", 11, GOLD, "start"))
    b.append(T(ox - 194, oy + 44, "（大约多一倍）", 10.5, GOLD, "start"))
    b.append(T(70, 430, "同额度的失去，感受大约是得到的 2 倍上下。所以人为了躲开损失，会去做明知不划算的事。", 13, INK3, "start"))
    out("f217_loss", 1060, 456, b)


def f218():
    b = [title(70, 50, "心理账户：钱是一样的，抽屉不是", 19),
         sub(70, 72, "同一笔钱，放进修车抽屉和放进奖金抽屉，花起来完全两样")]
    b.append(T(70, 106, "一个月 3000 块", 13, INK2, "start", "h"))
    # 主钱包
    b.append('<rect x="70" y="126" width="140" height="220" rx="8" fill="#efe6d2" stroke="%s" stroke-width="1.6"/>' % INK3)
    b.append(T(140, 366, "工资", 12, INK3))
    # 抽屉
    draws = [("房租", 900, TEAL), ("吃饭", 700, TEAL), ("攒着", 800, GOLD), ("随手花", 600, RED)]
    x = 248
    for name, amt, col in draws:
        h = amt / 4.2
        b.append('<rect x="%d" y="%d" width="88" height="%d" rx="3" fill="%s" opacity=".18" stroke="%s"/>'
                 % (x, 346 - h, h, col, col))
        b.append(T(x + 44, 346 - h - 10, name, 12, col, "middle", "h"))
        b.append(T(x + 44, 366, str(amt), 11.5, INK3))
        x += 104
    b.append(T(700, 200, "规则的怪处", 13, INK, "start", "h"))
    obs = ["攒着的 800 舍不得动", "随手花的 600 花得很快", "同一块钱，标签不同"]
    for i, s in enumerate(obs):
        b.append(T(700, 230 + i * 28, "· " + s, 12, INK2, "start"))
    b.append(T(700, 336, "月底不够时，人很少去「攒着」", 12, INK3, "start"))
    b.append(T(700, 358, "那个抽屉借钱——因为那是另一个账户。", 12, INK3, "start"))
    out("f218_account", 1060, 402, b)


def f219():
    b = [title(70, 50, "助推：不改选项，只改摆放", 19),
         sub(70, 72, "塞勒与桑斯坦 2008：默认值不是中立的，它已经在替人做决定")]
    b.append(T(70, 112, "食堂里的两种摆法", 13.5, INK, "start", "h"))
    # A 默认
    b.append(box(70, 134, 420, 210, [], accent=RED, stroke=LINE))
    b.append(T(280, 164, "A 薯条在前", 13, RED, "middle", "h"))
    rows = [("薯条", 62, RED), ("炸鸡", 26, GOLD), ("沙拉", 12, TEAL)]
    for i, (nm, w, col) in enumerate(rows):
        y = 196 + i * 48
        b.append(T(100, y + 15, nm, 12, INK2, "start"))
        b.append('<rect x="150" y="%d" width="%d" height="22" rx="2" fill="%s" opacity=".55"/>' % (y, w * 4, col))
        b.append(T(160 + w * 4, y + 15, str(w) + "%", 11.5, INK3, "start"))
    # B 默认
    b.append(box(560, 134, 420, 210, [], accent=TEAL, stroke=LINE))
    b.append(T(770, 164, "B 沙拉在前", 13, TEAL, "middle", "h"))
    rows2 = [("沙拉", 58, TEAL), ("炸鸡", 28, GOLD), ("薯条", 14, RED)]
    for i, (nm, w, col) in enumerate(rows2):
        y = 196 + i * 48
        b.append(T(590, y + 15, nm, 12, INK2, "start"))
        b.append('<rect x="640" y="%d" width="%d" height="22" rx="2" fill="%s" opacity=".55"/>' % (y, w * 4, col))
        b.append(T(650 + w * 4, y + 15, str(w) + "%", 11.5, INK3, "start"))
    b.append(T(70, 386, "菜没变，价没变，人也没被说服。只有顺序变了，选择就变了——这叫助推。", 13, INK3, "start"))
    b.append(T(70, 412, "它也可以是坏事：同一个手法，被用来让人多买、多借、多停留。", 13, RED, "start"))
    out("f219_nudge", 1060, 438, b)


# ---------------- 第六章 ----------------
def f220():
    b = [title(70, 50, "一个家庭的三十年账本", 19),
         sub(70, 72, "从 ×1 出发，往右是变贵，往左是变便宜。同一份收入，买到的东西换了一批")]
    cx = 560
    b.append(line(cx, 108, cx, 356, INK3, 1.4))
    b.append(T(cx, 380, "×1（三十年前的价格）", 11.5, INK3, "middle"))
    rows = [("家庭年收入", 6, TEAL, "涨了 6 倍"),
            ("一套房", 15, RED, "涨了 15 倍"),
            ("大学四年学费", 10, RED, "涨了 10 倍"),
            ("一顿家常饭", 8, RED, "涨了 8 倍"),
            ("一部手机", -20, TEAL, "便宜了 20 倍")]
    for i2, (nm, k, col, note) in enumerate(rows):
        y = 132 + i2 * 46
        b.append(T(300, y + 5, nm, 12.5, INK2, "end", "h"))
        w = abs(k) * 11
        if k > 0:
            b.append('<rect x="%d" y="%d" width="%d" height="18" rx="2" fill="%s" opacity=".45"/>'
                     % (cx + 4, y - 4, w, col))
        else:
            b.append('<rect x="%d" y="%d" width="%d" height="18" rx="2" fill="%s" opacity=".45"/>'
                     % (cx - 4 - w, y - 4, w, col))
        b.append(T(880, y + 5, note, 11.5, col, "start"))
    b.append(T(70, 412, "收入涨 6 倍，房子涨 15 倍：账本上每一行都在动，动的速度不一样。", 12.5, INK3, "start"))
    b.append(T(70, 436, "手机那一头方向相反——有些东西反而越来越便宜。", 12.5, INK3, "start"))
    out("f220_ledger", 1060, 462, b)


def f221():
    b = [title(70, 50, "GDP：从所有交易到一个人的份额", 19),
         sub(70, 72, "四道筛子。每过一道，数字变小，含义变准")]
    steps = [("所有买卖", "菜、房、课、理发、修车", INK3),
             ("只算最终产品", "面粉不算，面包算", TEAL),
             ("只算境内生产", "外国公司在国内开的厂，算", TEAL),
             ("扣掉物价上涨", "名义 → 实际", GOLD)]
    for i2, (t, s2, col) in enumerate(steps):
        x = 70 + i2 * 210
        b.append(box(x, 120, 190, 100, [t, s2], accent=col, tsize=13.5, bsize=11.5))
        b.append(T(x + 95, 246, "第" + "一二三四"[i2] + "道", 11, col))
        if i2 < 3:
            b.append(arrow(x + 194, 170, x + 202, 170, INK3, 1.4))
    # 人均
    b.append(box(70, 286, 420, 96, ["再除以人口", "同样的总量，人多就薄", "所以看「人均」比看总量有用"], accent=RED, tsize=14, bsize=11.5, align="start", pad=18))
    b.append(arrow(560, 334, 660, 334, RED, 1.8, marker="ar"))
    b.append(box(670, 286, 320, 96, ["人均实际 GDP", "一个国家里，平均一个人", "一年产出多少东西"], accent=RED, tsize=14, bsize=11.5, align="start", pad=18))
    # 不算的三样
    b.append(T(70, 428, "GDP 算不到的：家里的做饭和打扫、二手买卖、黑市交易、没人付钱的照顾。", 12.5, INK3, "start"))
    out("f221_gdp", 1060, 454, b)


def f222():
    b = [title(70, 50, "通胀：钱变薄，不是一个东西变贵", 19),
         sub(70, 72, "一整篮东西的价格在往上走，才叫通胀。单样东西涨价只是那样东西的事")]
    # 一篮子
    b.append(T(70, 110, "一篮子东西", 13, INK, "start", "h"))
    items = [("面包", 1.0), ("鸡蛋", 1.0), ("公交", 1.0), ("房租", 1.0), ("学费", 1.0), ("手机费", 1.0)]
    for i2, (nm, _) in enumerate(items):
        x = 70 + i2 * 66
        b.append(chip(x, 126, nm, 58, 28, CARD, size=11))
    # 两条价格路径
    b.append(line(90, 300, 970, 300, INK3, 1.4))
    b.append(line(90, 300, 90, 200, INK3, 1.4))
    b.append(T(96, 194, "价格指数", 11, INK3, "start"))
    b.append(T(90, 322, "第 1 年", 11, INK3))
    b.append(T(970, 322, "第 30 年", 11, INK3, "end"))
    pts = [(90, 296), (200, 290), (320, 278), (440, 268), (560, 250), (680, 236), (800, 222), (970, 204)]
    d = "M" + " L".join("%d,%d" % pp for pp in pts)
    b.append('<path d="%s" fill="none" stroke="%s" stroke-width="2.4"/>' % (d, RED))
    b.append(T(700, 200, "平均每年约 3%", 12, RED, "start", "h"))
    b.append(T(700, 220, "三十年后，大概 ×2.4", 11.5, INK3, "start"))
    # 谁受损 / 谁受益
    b.append(T(70, 372, "同样一场通胀", 13, INK, "start", "h"))
    b.append(box(70, 388, 420, 90, ["受损：钱放着的人", "存款、固定退休金、借出去的钱"], accent=RED, tsize=13, bsize=11.5, align="start", pad=16))
    b.append(box(560, 388, 430, 90, ["受益：欠钱的人", "债还是那个数，钱变薄了"], accent=TEAL, tsize=13, bsize=11.5, align="start", pad=16))
    out("f222_inflation", 1060, 496, b)


def f223():
    b = [title(70, 50, "十个人，两座城：平均一样，形状完全不同", 19),
         sub(70, 72, "两座城的总收入都是 700，平均值都是 70。差别不在总数，在排列")]
    TY, SC = 300, 0.6
    for i2, (nm, vals, col, gi) in enumerate([
            ("A 城 · 比较平", [58, 62, 64, 66, 70, 72, 74, 76, 78, 80], TEAL, "0.06"),
            ("B 城 · 很悬殊", [15, 20, 25, 30, 35, 45, 60, 90, 150, 230], RED, "0.47")]):
        x0 = 70 + i2 * 510
        b.append(T(x0, 124, nm, 13.5, col, "start", "h"))
        b.append(T(x0 + 380, 124, "平均 70 · 基尼 " + gi, 11.5, INK3, "end"))
        for k, v in enumerate(vals):
            h = v * SC
            x = x0 + k * 38
            b.append('<rect x="%d" y="%.0f" width="26" height="%.0f" rx="1.5" fill="%s" opacity=".42"/>'
                     % (x, TY - h, h, col))
        b.append(line(x0, TY, x0 + 380, TY, INK3, 1.4))
        b.append(T(x0 + 190, TY + 22, "从最穷排到最富 →", 11, INK3, "middle"))
        b.append(T(x0 + 190, TY + 44, "第 5 个人的收入：" + ("70" if i2 == 0 else "35"), 11, col, "middle"))
    b.append(T(70, 396, "总收入、平均数、人数全部一样。可 B 城的中位数只有 A 城的一半，最低的那个人的收入只有 15。", 12.5, INK2, "start"))
    b.append(T(70, 420, "真实国家的基尼多在 0.25—0.6 之间。0.3 左右算平，0.5 附近算很悬殊。", 12.5, INK3, "start"))
    out("f223_gini", 1060, 446, b)


# ---------------- 第七章 ----------------
def f224():
    b = [title(70, 50, "两只手：什么时候该换手", 19),
         sub(70, 72, "不是「要市场还是要政府」，是「这件事上，谁的手更不容易出错」")]
    b.append(box(70, 108, 430, 210, [], accent=TEAL, stroke=LINE))
    b.append(T(285, 138, "市场这只手", 15, TEAL, "middle", "h serif"))
    mk = ["价格：把分散的信息压成一个数", "竞争：逼着人改进", "退出：不满意可以换一家", "分散决策：不需要谁全知道"]
    for k, t in enumerate(mk):
        b.append(T(96, 172 + k * 32, "· " + t, 12, INK2, "start"))
    b.append(box(560, 108, 430, 210, [], accent=RED, stroke=LINE))
    b.append(T(775, 138, "政府这只手", 15, RED, "middle", "h serif"))
    gv = ["收税与支出：把钱换个地方花", "监管：禁止、限量、定标准", "货币：利率与货币量", "强制：有些不参与也得参与"]
    for k, t in enumerate(gv):
        b.append(T(586, 172 + k * 32, "· " + t, 12, INK2, "start"))
    # 换手条件
    b.append(line(530, 128, 530, 306, INK3, 1.2, "4 4"))
    b.append(T(530, 116, "换手", 11.5, INK3, "middle", "h"))
    b.append(T(70, 360, "市场办不好的四件事", 13.5, INK, "start", "h"))
    bad = [("垄断", "一家独大，价格它说了算"), ("外部性", "成本落在没参与交易的人头上"),
           ("公共品", "没法收费，没人愿意提供"), ("信息不对称", "一方看不见另一方")]
    for k, (t, s2) in enumerate(bad):
        x = 70 + k * 245
        b.append(box(x, 378, 226, 84, [t, s2], accent=GOLD, tsize=13, bsize=11))
    b.append(T(70, 492, "政府办不好的四件事：知道得太少、激励不对、被利益方俘获、动手太慢。两边都会错，问题只是哪种错更可承受。", 12.5, INK3, "start"))
    out("f224_hands", 1060, 518, b)


def f225():
    b = [title(70, 50, "乘数：一笔钱转几手，变成几笔钱", 19),
         sub(70, 72, "政府花 100 修一段路，这 100 块不会停在那里")]
    steps = [("政府修路支出", 100, "工人拿到工资 100"),
             ("工人花掉七成", 70, "菜店、房东、公交"),
             ("他们再花七成", 49, "又一批人拿到"),
             ("再花七成", 34, "……"),
             ("一直加下去", 24, "总和约 333")]
    for k, (nm, v, note) in enumerate(steps):
        y = 112 + k * 62
        b.append(T(70, y + 20, nm, 12.5, INK2, "start", "h"))
        b.append('<rect x="270" y="%d" width="%d" height="26" rx="2" fill="%s" opacity=".4"/>'
                 % (y + 4, v * 3.4, TEAL))
        b.append(T(280 + v * 3.4, y + 22, str(v), 12, TEAL, "start", "h"))
        b.append(T(660, y + 22, note, 11.5, INK3, "start"))
    b.append(line(270, 100, 270, 424, INK3, 1.2, "4 4"))
    b.append(T(70, 452, "如果每转一手花掉七成，100 块最后变出约 333 块的总支出（100 ÷ 0.3）。这个倍数就叫乘数。", 12.5, INK3, "start"))
    b.append(T(70, 476, "反过来也成立：大家集体省钱的时侯，总支出会缩得更快——这叫节俭悖论。", 12.5, RED, "start"))
    out("f225_cycle", 1060, 500, b)


def f226():
    b = [title(70, 50, "四类东西：能不能拦住不付钱的人", 19),
         sub(70, 72, "横轴：拦得住吗（排他性）；纵轴：一个人用了，别人还能不能用（竞争性）")]
    x0, y0, cw, ch = 330, 130, 300, 150
    labs = [[("私人物品", "面包、鞋、手机", "市场能提供", TEAL),
             ("俱乐部物品", "有线电视、收费停车场", "能收费，但会挤", GOLD)],
            [("公共资源", "渔场、草场、地下水", "不收钱，会被用光", GOLD),
             ("公共品", "路灯、国防、基础研究", "市场不愿提供", RED)]]
    for r in range(2):
        for c in range(2):
            t, s2, s3, col = labs[r][c]
            x, y = x0 + c * (cw + 8), y0 + r * (ch + 8)
            b.append('<rect x="%d" y="%d" width="%d" height="%d" rx="3" fill="%s" stroke="%s" stroke-width="1.2"/>'
                     % (x, y, cw, ch, CARD, LINE))
            b.append('<path d="M%d,%d v%d" stroke="%s" stroke-width="3.5" stroke-linecap="round"/>'
                     % (x + 2, y + 10, ch - 20, col))
            b.append(T(x + cw / 2, y + 54, t, 15, INK, "middle", "h"))
            b.append(T(x + cw / 2, y + 84, s2, 12, INK2))
            b.append(T(x + cw / 2, y + 112, s3, 11.5, col))
    b.append(T(x0 + cw / 2, y0 - 18, "拦不住", 12, INK3, "middle", "h"))
    b.append(T(x0 + cw + 8 + cw / 2, y0 - 18, "拦得住（能收费）", 12, INK3, "middle", "h"))
    b.append(T(x0 - 20, y0 + ch / 2, "用了别人就少", 12, INK3, "end", "h", rot=90))
    b.append(T(x0 - 20, y0 + ch + 8 + ch / 2, "用了不碍别人", 12, INK3, "end", "h", rot=90))
    b.append(T(70, 470, "右上和左下最麻烦：一个能收费但会挤，一个不收钱就会被用光。右下那个，谁都想搭便车。", 12.5, INK3, "start"))
    out("f226_public", 1060, 496, b)


def f227():
    b = [title(70, 50, "央行手里两个旋钮", 19),
         sub(70, 72, "一个管钱的价格（利率），一个管钱的数量。拧哪个，链条都往同一个方向走")]
    b.append(box(70, 130, 210, 96, ["利率", "借钱的价格"], accent=TEAL, tsize=15, bsize=11.5))
    b.append(box(70, 260, 210, 96, ["货币量", "市面上有多少钱"], accent=GOLD, tsize=15, bsize=11.5))
    mid = box(420, 176, 200, 130, ["总需求", "想花、想投的钱"], accent=RED, tsize=15, bsize=11.5)
    b.append(mid)
    b.append(arrow(284, 178, 416, 216, INK3, 1.6))
    b.append(arrow(284, 308, 416, 266, INK3, 1.6))
    b.append(T(350, 158, "加息 → 变少", 11, TEAL))
    b.append(T(350, 342, "收水 → 变少", 11, GOLD))
    outs = [("物价", "需求弱 → 涨得慢", 130), ("就业", "需求弱 → 招人少", 224), ("增长", "需求弱 → 产出低", 318)]
    for nm, s2, y in outs:
        b.append(box(720, y, 270, 84, [nm, s2], accent=INK3, tsize=13.5, bsize=11.5))
        b.append(arrow(624, 241, 716, y + 42, INK3, 1.4))
    b.append(T(70, 420, "反方向也一样：降息、放水，链条倒着走。麻烦在于每一步都有时滞，而且效果多大、多久，谁也说不准。", 12.5, INK3, "start"))
    out("f227_bank", 1060, 446, b)

# ---------------- 第八章 ----------------
def f228():
    b = [title(70, 50, "预测的误差带：越远越宽", 19),
         sub(70, 72, "十年后的数，不是「一个数加一点误差」，是「一大片可能」")]
    # 图例
    b.append(line(70, 100, 112, 100, TEAL, 1.2, "5 4"))
    b.append(T(120, 104, "误差带（可能的范围）", 11.5, INK3, "start"))
    b.append(line(320, 100, 362, 100, RED, 2.4))
    b.append(T(370, 104, "中心预测", 11.5, INK3, "start"))
    b.append(dot(470, 100, 5, RED, PAPER))
    b.append(T(484, 104, "后来真实发生的", 11.5, INK3, "start"))
    ox, oy = 140, 404
    b.append(line(ox, oy, 980, oy, INK3, 1.4))
    b.append(line(ox, oy, ox, 132, INK3, 1.4))
    b.append(T(ox - 10, 128, "GDP", 11.5, INK3, "end"))
    for k in range(6):
        x = ox + k * 168
        b.append(line(x, oy, x, oy + 6, INK3, 1.2))
        b.append(T(x, oy + 26, ("今年" if k == 0 else str(k * 2) + " 年后"), 11, INK3))
    # 扇形：从起点张开
    b.append('<path d="M%d,%d L%d,%d L%d,%d Z" fill="%s" opacity=".14"/>'
             % (ox, 366, 980, 150, 980, 330, TEAL))
    b.append('<path d="M%d,%d L%d,%d" stroke="%s" stroke-width="1.2" stroke-dasharray="5 4" opacity=".9"/>'
             % (ox, 366, 980, 150, TEAL))
    b.append('<path d="M%d,%d L%d,%d" stroke="%s" stroke-width="1.2" stroke-dasharray="5 4" opacity=".9"/>'
             % (ox, 366, 980, 330, TEAL))
    b.append('<path d="M%d,%d L%d,%d" stroke="%s" stroke-width="2.4"/>'
             % (ox, 366, 980, 240, RED))
    b.append(T(700, 250, "越往后，带子越宽", 11.5, TEAL, "middle", "h"))
    for x, y in [(290, 350), (450, 312), (610, 186), (790, 268)]:
        b.append(dot(x, y, 5, RED, PAPER))
    b.append(T(70, 458, "真实值通常在带子里，但常常不在中间——而且几次都往同一边偏。", 12.5, INK3, "start"))
    out("f228_forecast", 1060, 484, b)


def f229():
    b = [title(70, 50, "2008：每一环单独看都合理", 19),
         sub(70, 72, "六步，每一步都有一个说得通的理由。加在一起，是没人算过的整体风险")]
    steps = [("① 放贷", "房价一直涨，贷给还款弱的人也不怕"),
             ("② 打包", "几千笔贷款捆成一个证券，风险被分散"),
             ("③ 评级", "历史数据说这档很安全，给 AAA"),
             ("④ 加杠杆", "这么「安全」的资产，借钱多买几份"),
             ("⑤ 房价转跌", "抵押品不值钱，开始断供"),
             ("⑥ 链条断开", "谁也不知道对手手里有什么")]
    for k, (t, s2) in enumerate(steps):
        x = 70 + (k % 3) * 340
        y = 116 + (k // 3) * 168
        col = RED if k >= 4 else TEAL
        b.append(box(x, y, 300, 130, [t, s2], accent=col, tsize=14, bsize=11.5, align="start", pad=18))
        if k % 3 < 2:
            b.append(arrow(x + 304, y + 65, x + 332, y + 65, INK3, 1.4))
    b.append(T(70, 470, "风险不是被忽略了，是被切碎、分散，然后没有人对整体负责。", 12.5, INK3, "start"))
    out("f229_crisis", 1060, 496, b)


def f230():
    b = [title(70, 50, "不是一门课，是几门：学派之争", 19),
         sub(70, 72, "同一个问题，五种回答。它们不是谁对谁错，是盯住了不同的东西")]
    b.append(line(90, 132, 970, 132, INK3, 1.4))
    b.append(T(90, 116, "更多交给市场", 11.5, TEAL, "start", "h"))
    b.append(T(970, 116, "更多交给政府", 11.5, RED, "end", "h"))
    pos = [(120, "古典 · 新古典", "市场自己会清", TEAL),
           (310, "货币主义", "管住货币，别乱动", TEAL),
           (490, "凯恩斯主义", "需求不足时有人花", GOLD),
           (670, "行为经济学", "人会系统性算错", GOLD),
           (850, "发展经济学", "看具体摩擦，做实验", RED)]
    for x, nm, s2, col in pos:
        b.append(dot(x, 132, 6, col))
        b.append(T(x, 162, nm, 12.5, col, "middle", "h"))
        b.append(T(x, 182, s2, 11, INK3, "middle"))
    b.append(T(70, 246, "一个具体的分歧：最低工资提高，会怎样？", 13.5, INK, "start", "h"))
    views = [("教科书模型", "劳动力也是商品／价高了，买的人就少／→ 就业减少", RED),
             ("新证据", "雇主有一点定价权／涨一点未必裁员／→ 影响很小", TEAL),
             ("都对的边界", "涨得少、涨得慢，影响小／涨得猛，影响大／→ 幅度决定结论", GOLD)]
    for k, (t, s2, col) in enumerate(views):
        x = 70 + k * 330
        b.append(box(x, 264, 300, 122, [t] + s2.split("／"), accent=col, tsize=13, bsize=11, align="start", pad=16))
    b.append(T(70, 420, "分歧不是这门学科的失败。它同时给出几种解释，然后让证据去淘汰——慢，但比一个声音可靠。", 12.5, INK3, "start"))
    out("f230_schools", 1060, 446, b)


def f231():
    b = [title(70, 50, "算不到的三件事", 19),
         sub(70, 72, "不是「还没算」，是结构上就算不准")]
    cx, cy = 270, 262
    b.append('<circle cx="%d" cy="%d" r="150" fill="%s" opacity=".09" stroke="%s"/>' % (cx, cy, RED, RED))
    b.append('<circle cx="%d" cy="%d" r="100" fill="%s" opacity=".13" stroke="%s"/>' % (cx, cy, GOLD, GOLD))
    b.append('<circle cx="%d" cy="%d" r="50" fill="%s" opacity=".18" stroke="%s"/>' % (cx, cy, TEAL, TEAL))
    b.append(T(cx, cy - 3, "已知", 13, TEAL, "middle", "h"))
    b.append(T(cx, cy + 18, "算得准", 10.5, INK3))
    b.append(T(cx, cy - 70, "知道不知道", 12, GOLD, "middle", "h"))
    b.append(T(cx, cy + 172, "不知道不知道", 12, RED, "middle", "h"))
    rows = [("已知的未知", "范围知道，结果不知道", "「明年通胀是 2% 还是 3%」", GOLD),
            ("未知的未知", "连「会发生什么」都想不到", "「2008 年之前，没人想过这一种」", RED),
            ("预测会改变被预测的", "一说「要涨」，人就开始抢", "「预报本身成了事件」", INK3)]
    for k, (t, s2, s3, col) in enumerate(rows):
        y = 236 + k * 84
        b.append(box(480, y, 510, 74, [t + " · " + s2, s3], accent=col, tsize=12.5, bsize=11, align="start", pad=16))
    b.append(T(70, 510, "第三类最麻烦：经济里的人和天气不一样，他们听得见预报，还会按预报行动。", 12.5, INK3, "start"))
    out("f231_blind", 1060, 536, b)


# ---------------- 附录：六页曲线 ----------------
def f232():
    b = [title(70, 50, "供给与需求：两条线，一个交点", 19),
         sub(70, 72, "这条交叉图是经济学的标志。它其实就是第二章那两个水槽，换了一种画法")]
    ox, oy = 150, 400
    b.append(line(ox, oy, 900, oy, INK3, 1.6, marker="ar"))
    b.append(line(ox, oy, ox, 120, INK3, 1.6, marker="ar"))
    b.append(T(ox - 14, 126, "价格", 12.5, INK2, "end", "h"))
    b.append(T(910, oy + 6, "数量", 12.5, INK2, "start", "h"))
    # 需求：左上到右下
    b.append('<path d="M220,150 L820,370" stroke="%s" stroke-width="2.6"/>' % TEAL)
    b.append(T(810, 396, "需求", 12.5, TEAL, "end", "h"))
    b.append(T(600, 322, "价高就少买", 11.5, TEAL, "start"))
    # 供给：左下到右上
    b.append('<path d="M220,370 L820,150" stroke="%s" stroke-width="2.6"/>' % RED)
    b.append(T(818, 142, "供给", 12.5, RED, "end", "h"))
    b.append(T(600, 190, "价高就多卖", 11.5, RED, "start"))
    # 交点
    ex, ey = 520, 260
    b.append(line(ex, ey, ex, oy, INK3, 1.1, "4 4"))
    b.append(line(ex, ey, ox, ey, INK3, 1.1, "4 4"))
    b.append(dot(ex, ey, 6, GOLD, PAPER))
    b.append(T(ox + 8, ey - 10, "均衡价格 P*", 12, GOLD, "start", "h"))
    b.append(T(ex, oy + 24, "Q", 12, GOLD))
    b.append(T(70, 452, "交点不是「公平的价格」，是「这个价上，想买的量和想卖的量正好相等」。价格偏离，就会有人排队或者有货剩下，", 12.5, INK3, "start"))
    b.append(T(70, 476, "然后被推回来——这就是第二章说的「水位自己找平」。", 12.5, INK3, "start"))
    out("f232_curve", 1060, 502, b)


def f233():
    b = [title(70, 50, "弹性：同样的涨价，反应不一样", 19),
         sub(70, 72, "需求曲线的斜度，表示「价格变一点，数量变多少」。必需品陡，可替代的平")]
    for k, (nm, note, steep, col) in enumerate([
            ("必需品 · 缺弹性", "涨价也得买：药、盐、上学", True, RED),
            ("可替代 · 有弹性", "涨价就换：某个牌子的饮料", False, TEAL)]):
        ox, oy = 90 + k * 520, 380
        b.append(line(ox, oy, ox + 380, oy, INK3, 1.4, marker="ar"))
        b.append(line(ox, oy, ox, 140, INK3, 1.4, marker="ar"))
        b.append(T(ox, 126, nm, 13, col, "start", "h"))
        if steep:
            b.append('<path d="M%d,160 L%d,360" stroke="%s" stroke-width="2.6"/>' % (ox + 210, ox + 130, col))
        else:
            b.append('<path d="M%d,170 L%d,340" stroke="%s" stroke-width="2.6"/>' % (ox + 90, ox + 340, col))
        b.append(T(ox + 190, oy + 26, note, 11.5, INK3, "middle"))
    b.append(T(70, 430, "弹性 = 数量变化的百分比 ÷ 价格变化的百分比。算出来大于 1 叫有弹性，小于 1 叫缺弹性。", 12.5, INK2, "start"))
    b.append(T(70, 454, "它决定一件很实际的事：涨价能不能多收钱。缺弹性的东西涨价，总收入会变多；有弹性的东西涨价，人跑光了，总收入反而变少。", 12.5, INK3, "start"))
    out("f233_elastic", 1060, 480, b)


def f234():
    b = [title(70, 50, "限价：谁得到了好处，谁承担了代价", 19),
         sub(70, 72, "把价格按在均衡点下面，买卖的量会少一截。那一截，就是谁都没拿到的东西")]
    ox, oy = 150, 400
    b.append(line(ox, oy, 900, oy, INK3, 1.6, marker="ar"))
    b.append(line(ox, oy, ox, 130, INK3, 1.6, marker="ar"))
    b.append(T(ox - 14, 136, "价格", 12.5, INK2, "end", "h"))
    b.append(T(910, oy + 6, "数量", 12.5, INK2, "start", "h"))
    b.append('<path d="M220,160 L820,370" stroke="%s" stroke-width="2.6"/>' % TEAL)
    b.append('<path d="M220,370 L820,160" stroke="%s" stroke-width="2.6"/>' % RED)
    b.append(T(812, 396, "需求", 12, TEAL, "end", "h"))
    b.append(T(818, 152, "供给", 12, RED, "end", "h"))
    # 均衡
    ex, ey = 520, 265
    b.append(dot(ex, ey, 5.5, GOLD, PAPER))
    # 限价线
    cy = 320
    b.append(line(150, cy, 900, cy, GOLD, 2, "6 4"))
    b.append(T(170, cy - 12, "限价（低于均衡）", 11.5, GOLD, "start", "h"))
    # 两个交点 x
    import math
    # 需求线 y=160+ (x-220)*(210/600); 供给线 y=370-(x-220)*(210/600)
    def xd(y):
        return 220 + (y - 160) * 600.0 / 210
    def xs(y):
        return 220 + (370 - y) * 600.0 / 210
    qd, qs2 = xd(cy), xs(cy)
    b.append(line(qd, cy, qd, oy, INK3, 1, "3 3"))
    b.append(line(qs2, cy, qs2, oy, INK3, 1, "3 3"))
    b.append(T(qs2, oy + 22, "想卖的", 11, INK3))
    b.append(T(qd, oy + 22, "想买的", 11, INK3))
    # 缺口 + 无谓损失
    b.append('<path d="M%d,%d L%d,%d L%d,%d Z" fill="%s" opacity=".2"/>' % (qs2, cy, qd, cy, ex, ey, RED))
    b.append(T((qs2 + qd) / 2, 313, "这一段，谁都没拿到", 11, RED, "middle", "h"))
    b.append(T(70, 452, "限价让「买到的人」付得更少，代价是「想买却买不到的人」变多，还有质量下降、排队、走后门。", 12.5, INK3, "start"))
    b.append(T(70, 476, "红色那个三角，叫无谓损失：本来双方都能占到的好处，因为交易没发生，永久消失了。", 12.5, INK3, "start"))
    out("f234_surplus", 1060, 502, b)


# ---------------- 尾声 ----------------
def f236():
    b = [title(70, 50, "带走三样东西", 19),
         sub(70, 72, "全书八章，如果只记得三句话，就记这三句")]
    cards = [("机会成本", "我放弃了什么？", "那个东西值多少？", TEAL, "第三章"),
             ("边际", "再多一个，值不值？", "看下一个，不看平均", GOLD, "第三章"),
             ("加总", "每个人都这么做，", "合起来会变成什么样？", RED, "第一 · 四 · 七章")]
    for k, (nm, q1, q2, col, ch) in enumerate(cards):
        x = 70 + k * 330
        b.append(box(x, 118, 300, 210, [], accent=col, stroke=LINE))
        b.append(T(x + 150, 156, nm, 22, col, "middle", "h serif"))
        b.append(line(x + 60, 176, x + 240, 176, LINE, 1.2))
        b.append(T(x + 150, 216, q1, 12.5, INK2))
        b.append(T(x + 150, 242, q2, 12.5, INK2))
        b.append(T(x + 150, 300, ch, 11.5, INK3))
    out("f236_recap", 1060, 348, b)

for f in (f201, f202, f203, f204, f205, f206, f207, f208, f209, f210, f211,
          f212, f213, f214, f215, f216, f217, f218, f219,
          f220, f221, f222, f223,
          f224, f225, f226, f227,
          f228, f229, f230, f231, f235,
          f232, f233, f234, f236):
    f()
