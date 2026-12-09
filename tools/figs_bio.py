# -*- coding: utf-8 -*-
"""figs_bio.py — 生物学卷全部插图（手写 SVG，按 bookkit 的图号约定）"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import *

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "biology-kids", "assets")
os.makedirs(A, exist_ok=True)

PAPER = "#f4f2e4"
INK = "#1a1f1a"
INK2 = "#454d44"
INK3 = "#838c7d"
RED = "#a2492f"
TEAL = "#2f5d43"
GOLD = "#a8822f"
LINE = "#d6d4bc"
CARD = "#fdfbf2"


import svgkit as _sk
_sk.LINE = LINE
_sk.CARD = CARD
_sk.PAPER = PAPER


def out(name, w, h, body):
    open(os.path.join(A, name + ".svg"), "w", encoding="utf-8").write(svg(w, h, body, bg=PAPER))
    print(" ", name, w, "x", h)


# ---------------- 序 ----------------
def f301():
    b = [title(70, 52, "三个尺度：同一个你，三种看法", 19),
         sub(70, 74, "每一层回答一个问题。章的顺序，就是从里往外走一圈")]
    boxes = [(170, 108, 760, 330, GOLD, "生态 · 它和谁绑在一起，谁离了谁会死", "第 七 · 八 章"),
             (250, 156, 600, 234, TEAL, "演化 · 为什么会是这样，而不是别的样子", "第 五 · 六 章"),
             (330, 204, 440, 138, RED, "机制 · 现在这一秒，身体里在做什么", "第 一 — 四 章")]
    for x, y, w, h, col, t, ch in boxes:
        b.append('<rect x="%d" y="%d" width="%d" height="%d" rx="4" fill="%s" opacity=".06" stroke="%s" stroke-width="1.4"/>'
                 % (x, y, w, h, col, col))
        b.append(T(x + w / 2, y + 28, t, 13.5, col, "middle", "h"))
        b.append(T(x + w - 16, y + h - 14, ch, 11.5, INK3, "end"))
    b.append(T(550, 478, "越往里，尺度越小：分子 → 个体 → 生态圈。三层不是三门课，是三个放大倍数。", 13, INK3))
    out("f301_three", 1060, 500, b)


def f302():
    b = [title(70, 52, "一克牙垢里的细菌，比地球上的人多", 19),
         sub(70, 74, "你身上干活的细胞，大约一半不是你的")]
    b.append(box(70, 120, 300, 190, [], accent=TEAL))
    b.append(T(220, 158, "一克牙垢", 16, INK, "middle", "h serif"))
    b.append(T(220, 196, "≈ 一千亿个细菌", 13.5, TEAL, "middle", "h"))
    b.append(T(220, 224, "量级估计", 11, INK3))
    b.append(T(220, 284, "从你牙缝里刮出来的", 11.5, INK3))
    b.append(arrow(376, 215, 470, 215, INK3, 1.6))
    b.append(T(423, 196, "比一比", 11.5, INK3))
    b.append(box(476, 120, 300, 190, [], accent=RED))
    b.append(T(626, 158, "地球上全部的人", 16, INK, "middle", "h serif"))
    b.append(T(626, 196, "≈ 80 亿", 13.5, RED, "middle", "h"))
    b.append(T(626, 224, "2020 年代的量级", 11, INK3))
    b.append(T(626, 284, "牙垢里的细菌是它的十倍还多", 11.5, INK2))
    b.append(T(70, 366, "放进你身体里再看一次：", 13.5, INK, "start", "h"))
    b.append('<rect x="70" y="386" width="440" height="34" rx="2" fill="%s" opacity=".82"/>' % TEAL)
    b.append('<rect x="510" y="386" width="440" height="34" rx="2" fill="%s" opacity=".82"/>' % GOLD)
    b.append(T(290, 408, "细菌 ≈ 39 万亿", 12.5, "#fff", "middle", "h"))
    b.append(T(730, 408, "人的细胞 ≈ 37 万亿", 12.5, "#fff", "middle", "h"))
    b.append(T(70, 452, "数字取自 2016 年的一项估算，是量级不是精确值。要点不在准，在「差不多相等」——", 12.5, INK3, "start"))
    b.append(T(70, 474, "而且大半住在你的肠子里。你不只是一个个体，还是一处住所。", 12.5, INK3, "start"))
    out("f302_microbe", 1060, 496, b)


# ---------------- 第一章 ----------------
def f303():
    b = [title(70, 52, "界线测试：什么东西算活着", 19),
         sub(70, 74, "四道关：细胞结构 · 代谢 · 自我复制 · 响应环境。七个候选，逐个过")]
    gates = ["细胞结构", "代谢", "自我复制", "响应环境"]
    cands = [("细菌", (1, 1, 1, 1)), ("藻类", (1, 1, 1, 1)), ("孢子", (1, 0.5, 0.5, 1)),
             ("病毒", (0, 0, 1, 0)), ("类病毒", (0, 0, 1, 0)), ("朊病毒", (0, 0, 1, 0)),
             ("晶体（生长）", (0, 0, 0, 0))]
    gx0, gy0, cw, chh = 320, 140, 148, 44
    for k, g in enumerate(gates):
        b.append(T(gx0 + k * cw + (cw - 6) / 2, gy0 - 16, g, 12.5, INK2, "middle", "h"))
    marks = {1: "✓", 0: "✗", 0.5: "~"}
    for r, (nm, ms) in enumerate(cands):
        y = gy0 + r * chh
        b.append(T(gx0 - 18, y + 28, nm, 13, INK, "end", "h"))
        for k, m in enumerate(ms):
            x = gx0 + k * cw
            fill = "#e4eeea" if m == 1 else ("#f3e6dd" if m == 0 else "#f3edda")
            col = TEAL if m == 1 else (RED if m == 0 else GOLD)
            b.append('<rect x="%d" y="%d" width="%d" height="%d" rx="2" fill="%s" stroke="%s" stroke-width="1"/>'
                     % (x, y, cw - 6, chh - 6, fill, LINE))
            b.append(T(x + (cw - 6) / 2, y + 29, marks[m], 15, col, "middle", "h"))
    notes = [("病毒 · 类病毒", "有说明书，没工厂：必须钻进活细胞里才复制", TEAL),
             ("朊病毒", "一段折错的蛋白质，靠把别人折成自己来「复制」", GOLD),
             ("晶体", "会「长」，但长出来的只是自己的形状，不是下一代", INK3)]
    for k, (t, s, col) in enumerate(notes):
        x = 70 + k * 330
        b.append(box(x, 470, 300, 74, [t, s], accent=col, tsize=12.5, bsize=11, align="start", pad=16))
    b.append(T(70, 574, "四道关没有一条是单独够用的。生物学对「活着」至今没有一句话定义——这本身就是答案的一部分。", 12.5, INK3, "start"))
    out("f303_test", 1060, 598, b)


def f304():
    b = [title(70, 52, "病毒：有说明书，没有工厂", 19),
         sub(70, 74, "一只噬菌体攻击细菌的全过程。它只递进去一段说明书，剩下的全是细菌代劳")]
    # 阶段一：游离的噬菌体
    b.append(T(180, 122, "① 游离", 13, INK, "middle", "h"))
    hx = 180
    b.append('<polygon points="%d,%d %d,%d %d,%d %d,%d %d,%d %d,%d" fill="#eadfcf" stroke="%s" stroke-width="1.4"/>'
             % (hx, 150, hx + 26, 165, hx + 26, 195, hx, 210, hx - 26, 195, hx - 26, 165, INK3))
    b.append('<rect x="%d" y="210" width="10" height="46" fill="#d8cdbb" stroke="%s"/>' % (hx - 5, INK3))
    for dx in (-26, -9, 9, 26):
        b.append('<path d="M%d,256 l%d,26" stroke="%s" stroke-width="1.6" fill="none"/>' % (hx, dx * 0.7, INK3))
    b.append(T(180, 310, "头里卷着 DNA", 11.5, INK3))
    b.append(arrow(300, 220, 390, 220, INK3, 1.5))
    # 阶段二：附着
    b.append(T(560, 122, "② 附着", 13, INK, "middle", "h"))
    b.append('<ellipse cx="560" cy="300" rx="130" ry="80" fill="#e8ead9" stroke="%s" stroke-width="1.4"/>' % INK3)
    b.append('<path d="M480,300 q18,-26 36,0 q18,26 36,0 q18,-26 36,0 q18,26 36,0" fill="none" stroke="%s" stroke-width="2"/>' % TEAL)
    b.append(T(560, 408, "细菌：有全套设备的细胞", 11.5, INK3))
    hx = 560
    b.append('<polygon points="%d,%d %d,%d %d,%d %d,%d %d,%d %d,%d" fill="#eadfcf" stroke="%s" stroke-width="1.4"/>'
             % (hx, 160, hx + 24, 174, hx + 24, 200, hx, 214, hx - 24, 200, hx - 24, 174, INK3))
    b.append('<rect x="%d" y="214" width="9" height="30" fill="#d8cdbb" stroke="%s"/>' % (hx - 4.5, INK3))
    for dx in (-22, 0, 22):
        b.append('<path d="M%d,244 l%d,22" stroke="%s" stroke-width="1.6" fill="none"/>' % (hx, dx * 0.8, INK3))
    b.append(arrow(720, 220, 800, 220, INK3, 1.5))
    # 阶段三：注入
    b.append(T(930, 122, "③ 注入", 13, INK, "middle", "h"))
    b.append('<ellipse cx="930" cy="300" rx="130" ry="80" fill="#e8ead9" stroke="%s" stroke-width="1.4"/>' % INK3)
    b.append('<path d="M850,300 q18,-26 36,0 q18,26 36,0 q18,-26 36,0 q18,26 36,0" fill="none" stroke="%s" stroke-width="2"/>' % TEAL)
    b.append('<path d="M930,238 q-10,20 4,34 q12,14 2,28" fill="none" stroke="%s" stroke-width="2.2" stroke-dasharray="4 3"/>' % RED)
    b.append('<polygon points="930,196 952,209 952,235 930,248 908,235 908,209" fill="none" stroke="%s" stroke-width="1.4"/>' % INK3)
    b.append(T(930, 176, "空壳留在外面", 11.5, INK3))
    b.append(T(1000, 268, "说明书进去了", 11.5, RED, "end"))
    b.append(T(70, 460, "之后细菌停止干自己的活，开始造噬菌体，造满，破掉。一只病毒从头到尾没有细胞、没有代谢——", 12.5, INK3, "start"))
    b.append(T(70, 482, "所以它算不算活的？第一章的问号，从这里开始。", 12.5, INK3, "start"))
    out("f304_virus", 1060, 504, b)


# ---------------- 第二章 ----------------
def f305():
    b = [title(70, 52, "两米的线，塞进六微米", 19),
         sub(70, 74, "一个人细胞里的 DNA 拉直约两米。塞进直径六微米的细胞核，靠四层折叠")]
    stages = [("拉直", "≈ 2 米", "一根双螺旋细线", 118, RED),
              ("缠轴", "× 7", "绕上组蛋白，像线绕轴", 88, GOLD),
              ("盘链", "× 40", "粗纤维再盘绕", 58, TEAL),
              ("折叠", "× 100", "环一层层叠起来", 32, INK3)]
    for k, (nm, fac, s, ln, col) in enumerate(stages):
        x = 70 + k * 250
        b.append(box(x, 116, 220, 60, [nm], accent=col, tsize=15))
        b.append(T(x + 110, 200, fac, 13, col, "middle", "h"))
        b.append('<path d="M%d,216 q14,26 0,52 q-14,26 0,52" fill="none" stroke="%s" stroke-width="2.4"/>' % (x + 110, col))
        b.append('<path d="M%d,216 v%d" stroke="%s" stroke-width="%s" opacity=".35"/>' % (x + 110, ln, col, 2.4))
        b.append(T(x + 110, 356, s, 11.5, INK3, "middle"))
        if k < 3:
            b.append(arrow(x + 226, 146, x + 246, 146, INK3, 1.4))
    b.append(T(70, 420, "总压缩比约一万倍。折叠不是乱塞：每一层都决定了哪段 DNA 能被读到——这就是第二章的主题。", 12.5, INK3, "start"))
    out("f305_packing", 1060, 444, b)


def f306():
    b = [title(70, 52, "中心法则：信息往哪边走", 19),
         sub(70, 74, "DNA → RNA → 蛋白质，是主干道。旁边三条小路，后来都修通了")]
    b.append(box(90, 170, 220, 90, ["DNA", "说明书原件", "留在保险柜里"], accent=INK, tsize=17, bsize=11.5))
    b.append(box(420, 170, 220, 90, ["RNA", "抄出来的工作单", "送到车间"], accent=TEAL, tsize=17, bsize=11.5))
    b.append(box(750, 170, 220, 90, ["蛋白质", "干活的机器", "酶、骨架、抗体"], accent=GOLD, tsize=17, bsize=11.5))
    b.append(arrow(314, 215, 416, 215, INK3, 2, marker="ar"))
    b.append(T(365, 198, "转录", 12.5, INK2, "middle", "h"))
    b.append(arrow(644, 215, 746, 215, INK3, 2, marker="ar"))
    b.append(T(695, 198, "翻译", 12.5, INK2, "middle", "h"))
    # 回头路
    b.append(curve(420, 236, 365, 320, 314, 236, RED, 1.6, None, "ar"))
    b.append(T(365, 330, "逆转录", 12, RED, "middle", "h"))
    b.append(T(365, 350, "HIV 用 RNA 抄回 DNA", 11, INK3))
    b.append(curve(530, 168, 530, 96, 640, 168, TEAL, 1.5, "5 4", "at"))
    b.append(T(585, 96, "RNA 自我复制", 11.5, TEAL, "middle"))
    b.append(T(585, 116, "很多 RNA 病毒走这条", 11, INK3, "middle"))
    b.append(curve(860, 262, 860, 330, 750, 262, GOLD, 1.5, "5 4", "ag"))
    b.append(T(860, 344, "蛋白质 → 折叠状态", 11.5, GOLD, "middle"))
    b.append(T(860, 364, "剪接、修饰、表观标记", 11, INK3, "middle"))
    b.append(T(70, 420, "1958 年克里克提出主干；1970 年逆转录被找到；后来剪接和表观遗传又加了几条岔路。", 12.5, INK3, "start"))
    b.append(T(70, 442, "法则说的是「信息」的走向，不是「一切物质」的走向——这个细节后来吵过很多年。", 12.5, INK3, "start"))
    out("f306_dogma", 1060, 464, b)


def f307():
    b = [title(70, 52, "同一份说明书，不同的开关", 19),
         sub(70, 74, "人和黑猩猩的基因差异约百分之一。差别不在图纸，在「哪几页被翻开」")]
    # 左：同一份 DNA
    b.append(box(90, 140, 240, 80, ["同一份 DNA", "手和鳍的图纸几乎一样"], accent=INK, tsize=14, bsize=11.5))
    b.append(arrow(334, 180, 420, 150, INK3, 1.5))
    b.append(arrow(334, 180, 420, 260, INK3, 1.5))
    # 上：手
    b.append(box(424, 100, 300, 100, ["开关 A 开 · B 关", "长出手：五指分开"], accent=RED, tsize=13, bsize=11.5))
    b.append('<path d="M760,120 l0,34 M772,112 l4,44 M784,110 l6,46 M796,112 l6,44 M806,122 l6,34" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % RED)
    # 下：鳍
    b.append(box(424, 230, 300, 100, ["开关 A 关 · B 开", "长出鳍或翅"], accent=TEAL, tsize=13, bsize=11.5))
    b.append('<path d="M760,270 q40,-18 76,0 q-38,20 -76,0 z" fill="none" stroke="%s" stroke-width="2.4"/>' % TEAL)
    # 右：开关组合
    b.append(T(90, 390, "发育学家把这叫「调控」：基因没变，读法变了。", 13, INK2, "start"))
    b.append(T(90, 414, "果蝇和人的开关名单差别很大，但名单上有几个词是共用的——同一套工具，搭出完全不同的东西。", 12.5, INK3, "start"))
    out("f307_switch", 1060, 438, b)


def f308():
    b = [title(70, 52, "折叠：一条链怎么变成一台机器", 19),
         sub(70, 74, "蛋白质不是串珠，是折出来的三维形状。形状对了，才能干活")]
    # 左：一级结构（串珠）
    b.append(T(230, 130, "① 串起来的氨基酸", 13, INK, "middle", "h"))
    xs = [110 + i * 40 for i in range(7)]
    b.append('<path d="M110,170 h240" stroke="%s" stroke-width="2"/>' % INK3)
    for i, x in enumerate(xs):
        b.append(dot(x, 170, 9, TEAL if i % 2 else GOLD, PAPER))
    b.append(T(230, 214, "顺序由 DNA 决定", 11.5, INK3))
    b.append(arrow(390, 170, 450, 170, INK3, 1.6))
    # 中：二级（螺旋与折叠片）
    b.append(T(620, 130, "② 局部先折", 13, INK, "middle", "h"))
    b.append('<path d="M480,160 q12,-22 24,0 q12,22 24,0 q12,-22 24,0 q12,22 24,0" fill="none" stroke="%s" stroke-width="3"/>' % RED)
    b.append('<path d="M600,150 l20,0 l-20,14 l20,0 l-20,14 l20,0" stroke="%s" stroke-width="3" fill="none"/>' % GOLD)
    b.append('<path d="M680,150 q12,-22 24,0 q12,22 24,0" fill="none" stroke="%s" stroke-width="3"/>' % RED)
    b.append(T(620, 214, "螺旋、折叠片", 11.5, INK3))
    b.append(arrow(750, 170, 810, 170, INK3, 1.6))
    # 右：三级（一团）
    b.append(T(930, 130, "③ 拧成整体", 13, INK, "middle", "h"))
    b.append('<path d="M870,150 q-20,30 10,40 q34,12 30,-18 q-4,-28 28,-22 q30,6 18,34 q-10,26 -34,22 q30,10 44,-8" fill="none" stroke="%s" stroke-width="2.6"/>' % TEAL)
    b.append(T(930, 250, "形状 = 功能", 11.5, INK3))
    b.append(T(70, 320, "折错一步，机器就卡住。有一类病就叫「折叠病」：", 13, INK2, "start"))
    b.append(T(70, 344, "蛋白质没折对，堆在细胞里——疯牛病、阿尔茨海默，都有这个影子。", 12.5, INK3, "start"))
    b.append(T(70, 380, "朊病毒就是极端例子：一段折错的蛋白质，能把正常的也带着折错。", 12.5, RED, "start"))
    out("f308_fold", 1060, 404, b)


# ---------------- 三 · 你会长成什么样 ----------------
def f309():
    b = [title(70, 52, "同一份说明书，两个答案", 19),
         sub(70, 74, "同卵双胞胎的基因几乎一样，性格却常有差别：说明书定的是底稿，环境负责涂改")]
    for i, (nm, d1, d2) in enumerate((("哥哥", "怕水", "学会游泳"), ("弟弟", "怕水", "一直怕水"))):
        y = 108 + i * 150
        b.append(box(70, y, 150, 96, ["基因几乎相同"], accent=RED, tsize=14))
        b.append(box(270, y, 200, 96, [nm, d1], accent=GOLD, tsize=14))
        b.append(box(520, y, 230, 96, ["环境不同", "一个下水多", "一个没下过水"], tsize=14))
        b.append(arrow(222, y + 48, 266, y + 48, INK3, 1.5))
        b.append(arrow(472, y + 48, 516, y + 48, INK3, 1.5))
        b.append(box(800, y + 8, 190, 80, ["怕不怕水"], accent=TEAL, tsize=15))
        b.append(T(895, y + 116, "一个会游了，一个还怕", 11.5, INK3))
        if i == 0:
            b.append(arrow(752, y + 48, 796, y + 48, INK3, 1.5))
    b.append(T(70, 428, "同卵双胞胎分开养：相似的比分开养的多，但远不到 100%。差的那部分，就是环境、经历和运气。", 12.5, INK3, "start"))
    b.append(T(70, 452, "所以问题不是「基因还是环境」，而是「同一个底稿，被涂改成什么样」。", 12.5, INK2, "start"))
    out("f309_twins", 1060, 472, b)


def f310():
    b = [title(70, 52, "基因 × 环境：乘法，不是加法", 19),
         sub(70, 74, "两种「更容易」叠在一起，风险会放大；缺一边，另一边就矮一截")]
    b.append(box(70, 108, 380, 110, ["环境：高脂饮食"], accent=GOLD, tsize=15))
    b.append(T(480, 170, "×", 30, INK3, "middle", "h"))
    b.append(box(510, 108, 380, 110, ["基因：易胖体质"], accent=RED, tsize=15))
    b.append(arrow(700, 226, 700, 268, INK3, 1.7))
    b.append(box(300, 276, 760, 66, ["体重上去得多，还容易带上代谢问题"], accent=TEAL, tsize=15))
    b.append(T(70, 386, "只有一边：单独一样，影响都小；两边都有：1 + 1 大于 2。", 12.5, INK2, "start"))
    b.append(T(70, 410, "反过来也一样：环境改了（比如管住嘴），基因那一半就没那么容易被读出来。", 12.5, INK3, "start"))
    out("f310_interact", 1060, 430, b)


def f311():
    b = [title(70, 52, "读出来的只是被读的那一段", 19),
         sub(70, 74, "同一个细胞核，脑细胞和肌肉细胞各读各的——说明书没变，翻页方式变了")]
    b.append(box(70, 108, 240, 120, ["同一个 DNA", "两份拷贝"], accent=RED, tsize=15))
    b.append(arrow(312, 168, 360, 168, INK3, 1.6))
    b.append(box(364, 108, 240, 52, ["脑细胞：读这段"], tsize=13))
    b.append(box(364, 184, 240, 52, ["肌肉细胞：读那段"], tsize=13))
    b.append(arrow(606, 134, 654, 134, INK3, 1.5))
    b.append(arrow(606, 210, 654, 210, INK3, 1.5))
    b.append(box(658, 108, 220, 52, ["神经元"], accent=TEAL, tsize=14))
    b.append(box(658, 184, 220, 52, ["肌纤维"], accent=TEAL, tsize=14))
    b.append(T(70, 306, "开关不在 DNA 里，在开关旁边：化学标签贴着、折叠压着，哪段被读、哪段被压住，都在变。", 12.5, INK2, "start"))
    b.append(T(70, 330, "这部分叫表观遗传——同一份说明书，不同的读法。", 12.5, INK3, "start"))
    out("f311_epigen", 1060, 350, b)


def f312():
    b = [title(70, 52, "一半一半：身高与体重", 19),
         sub(70, 74, "同卵双胞胎研究给出的量级：性状受基因影响的比例，叫遗传率")]
    rows = [("身高", 0.80), ("体重", 0.50)]
    for i, (nm, h) in enumerate(rows):
        y = 116 + i * 112
        b.append(T(250, y + 20, nm, 15, INK, "end", "h"))
        b.append('<rect x="264" y="%d" width="620" height="34" rx="4" fill="none" stroke="%s" stroke-width="1.4"/>' % (y, LINE))
        b.append('<rect x="264" y="%d" width="%d" height="34" rx="4" fill="%s"/>' % (y, int(620 * h), TEAL if h > 0.6 else GOLD))
        b.append(T(264 + 620 * h + 14, y + 23, "≈ %.0f%%" % (h * 100), 13, INK2, "start", "h"))
        b.append(T(264, y + 56, "同卵双胞胎分开养，仍然相似的程度", 11.5, INK3, "start"))
    b.append(T(70, 372, "注意：遗传率说的是「差异里有多少跟着基因走」，不是「这个人有 80% 是基因」——", 12.5, INK2, "start"))
    b.append(T(70, 396, "一个 80% 高的人，照样可以吃得更好、长得更高。", 12.5, INK3, "start"))
    out("f312_heritability", 1060, 416, b)


# ---------------- 四 · 不倒的房子 ----------------
def f313():
    b = [title(70, 52, "恒温器不是比喻，是原理", 19),
         sub(70, 74, "温度、血糖、渗透压，三条负反馈长得一模一样：偏了 → 传感器报 → 纠正 → 回到原位")]
    loops = [("体温", "偏冷 → 打颤、收血管", "37 °C 上下"), ("血糖", "偏高 → 胰岛素来收", "一条平线"), ("渗透压", "水少了 → 渴、抗尿激素", "浓度不变")]
    for i, (nm, mid, tgt) in enumerate(loops):
        y = 112 + i * 96
        b.append(T(70, y + 40, nm, 15, INK, "start", "h"))
        b.append(box(190, y, 190, 62, ["偏离"], tsize=14))
        b.append(box(410, y, 210, 62, [mid], tsize=13))
        b.append(box(650, y, 180, 62, ["纠正回来"], tsize=14))
        b.append(box(860, y, 130, 62, [tgt], accent=TEAL, tsize=13))
        b.append(arrow(382, y + 31, 406, y + 31, INK3, 1.4))
        b.append(arrow(622, y + 31, 646, y + 31, INK3, 1.4))
        b.append(arrow(832, y + 31, 856, y + 31, INK3, 1.4))
        if i == 0:
            b.append(arrow(925, y + 64, 925, y + 94, INK3, 1.4))
            b.append(curve(925, y + 94, 560, y + 108, 196, y + 64, INK3, 1.4, None, None))
    b.append(T(70, 424, "三条回路共用一句话：身体不追「更好」，只追「别偏」——偏离多少，就纠正多少。", 12.5, INK2, "start"))
    out("f313_homeo", 1060, 444, b)


def f314():
    b = [title(70, 52, "跑完五公里，体温只升了半度", 19),
         sub(70, 74, "不是身体没产热，是散热跟上了：三条回路同时开工")]
    b.append(box(70, 112, 300, 64, ["跑步：肌肉产热", "温度往上偏"], accent=RED, tsize=14))
    for i, s in enumerate(("皮肤血管扩张，散热", "出汗，蒸发带走热", "呼吸加快，带走水汽")):
        b.append(box(450, 104 + i * 62, 340, 50, [s], tsize=13))
        b.append(arrow(372, 144, 446, 129 + i * 62, INK3, 1.4))
    b.append(arrow(792, 165, 846, 165, INK3, 1.5))
    b.append(box(850, 126, 140, 78, ["回到 37 °C", "只偏了半度"], accent=TEAL, tsize=13))
    b.append(T(70, 330, "停下来之后，回路反向再走一遍：温度掉了，就少散热、多产热。", 12.5, INK2, "start"))
    b.append(T(70, 354, "负反馈的「负」，就是「反着来」：偏多少，往回修多少。", 12.5, INK3, "start"))
    out("f314_run", 1060, 374, b)


def f315():
    b = [title(70, 52, "负反馈断了，房子就晃", 19),
         sub(70, 74, "回路任何一环失灵，稳态就变成晃荡——三种常见的断法")]
    b.append(box(70, 108, 290, 60, ["胰岛素不够，或不管用"], tsize=13))
    b.append(arrow(362, 138, 406, 138, INK3, 1.4))
    b.append(box(410, 108, 320, 60, ["血糖收不回去"], accent=GOLD, tsize=14))
    b.append(arrow(732, 138, 776, 138, INK3, 1.4))
    b.append(box(780, 108, 210, 60, ["糖尿病"], accent=RED, tsize=15))
    b.append(box(70, 188, 290, 60, ["水盐调节失灵"], tsize=13))
    b.append(arrow(362, 218, 406, 218, INK3, 1.4))
    b.append(box(410, 188, 320, 60, ["浓度跟着喝的多寡晃"], accent=GOLD, tsize=13))
    b.append(arrow(732, 218, 776, 218, INK3, 1.4))
    b.append(box(780, 188, 210, 60, ["渴与尿失衡"], accent=RED, tsize=15))
    b.append(box(70, 268, 290, 60, ["发烧：调定点被上调"], tsize=13))
    b.append(arrow(362, 298, 406, 298, INK3, 1.4))
    b.append(box(410, 268, 320, 60, ["身体以为 37 °C 太冷"], accent=GOLD, tsize=13))
    b.append(arrow(732, 298, 776, 298, INK3, 1.4))
    b.append(box(780, 268, 210, 60, ["打颤、盖被子"], accent=RED, tsize=15))
    b.append(T(70, 372, "发烧不是「病在升温」，是调定点被人改了：细菌的碎片把恒温器拧到 39 °C，", 12.5, INK2, "start"))
    b.append(T(70, 396, "身体于是拼命往 39 °C 靠。打颤是纠正，不是故障。", 12.5, INK3, "start"))
    out("f315_break", 1060, 416, b)


# ---------------- 五 · 演化不是进步 ----------------
def f316():
    b = [title(70, 52, "一代一代，比例在挪", 19),
         sub(70, 74, "干旱年，小种子没了，只剩硬种子：喙深的鸟活下来，喙浅的少了")]
    years = ("第 0 年", "第 1 年", "第 3 年")
    for j, yr in enumerate(years):
        x = 70 + j * 330
        b.append(T(x + 140, 116, yr, 14, INK, "middle", "h"))
        for i in range(6):
            deep = (i < 2) if j == 0 else (i < 4) if j == 1 else (i < 5)
            bx = x + (i % 3) * 100
            by = 132 + (i // 3) * 96
            b.append(dot(bx + 38, by + 26, 17, "none", INK2))
            b.append('<path d="M%d,%d L%d,%d" stroke="%s" stroke-width="%s"/>'
                     % (bx + 54, by + 24, bx + 54 + (13 if deep else 7), by + 24 + (6 if deep else 3),
                        TEAL if deep else GOLD, 2.6 if deep else 2.2))
        b.append(T(x + 140, 344, "喙深 %d / 6" % (2 if j == 0 else 4 if j == 1 else 5), 12, INK3, "middle"))
        if j < 2:
            b.append(arrow(x + 296, 214, x + 326, 214, INK3, 1.5))
    b.append(T(70, 392, "鸟没有「决定」长深喙：深喙的在硬种子上活得好，留后代多；浅喙的留得少。", 12.5, INK2, "start"))
    b.append(T(70, 416, "一代代下来，整个种群的比例就挪了——这就是选择压。", 12.5, INK3, "start"))
    out("f316_finch", 1060, 436, b)


def f317():
    b = [title(70, 52, "洞穴里的鱼：省下来的，都还给了别人", 19),
         sub(70, 74, "黑暗洞穴里，眼睛没用还占地方——退化的眼睛背后是能量账")]
    b.append(box(70, 108, 340, 64, ["有光的祖先", "眼睛好用，看得见"], accent=TEAL, tsize=14))
    b.append(arrow(412, 140, 456, 140, INK3, 1.5))
    b.append(box(460, 108, 340, 64, ["进了洞穴", "眼睛看不见东西"], accent=GOLD, tsize=14))
    b.append(arrow(802, 140, 846, 140, INK3, 1.5))
    b.append(box(850, 108, 140, 64, ["眼睛变小", "只剩两个点"], accent=RED, tsize=13))
    b.append(box(70, 208, 340, 96, ["为什么不退化到零", "用不上还留着？"], tsize=14))
    b.append(T(70, 336, "眼睛变小省下的能量，没有凭空消失：侧线更灵、产卵更多。省下来的都还给了别的部位。", 12.5, INK2, "start"))
    b.append(T(70, 360, "演化不修「完美」，只修「够用」——黑暗里两个点的眼，已经够用了。", 12.5, INK3, "start"))
    out("f317_cave", 1060, 380, b)


def f318():
    b = [title(70, 52, "演化没有目标，也没有楼梯", 19),
         sub(70, 74, "「从低到高」是错觉：每一支只管在当前环境里够用")]
    b.append(box(70, 108, 280, 64, ["细菌", "三十几亿年"], accent=TEAL, tsize=14))
    b.append(box(400, 108, 280, 64, ["真核生物", "细胞有了内核"], accent=TEAL, tsize=14))
    b.append(box(730, 108, 260, 64, ["多细胞", "分工出现了"], accent=TEAL, tsize=14))
    b.append(arrow(352, 140, 396, 140, INK3, 1.5))
    b.append(arrow(682, 140, 726, 140, INK3, 1.5))
    b.append(T(210, 216, "不是「升级成」下一个", 11.5, INK3, "middle"))
    b.append(T(540, 216, "是「分出去」更多支", 11.5, INK3, "middle"))
    b.append(T(860, 216, "每支各走各的", 11.5, INK3, "middle"))
    b.append(box(70, 252, 920, 56, ["细菌至今没有过时：环境一变，最先适应的还是它们"], accent=GOLD, tsize=14))
    b.append(T(70, 348, "「更高级」是站在人这边往回看的说法。按这个标准，最成功的其实是细菌——", 12.5, INK2, "start"))
    b.append(T(70, 372, "活得最久、分布最广、数量最多。人只是树上的一根小枝，不是树尖。", 12.5, INK3, "start"))
    out("f318_ladder", 1060, 392, b)


def f319():
    b = [title(70, 52, "化石记录不是一条平滑的线", 19),
         sub(70, 74, "渐变论 vs 间断平衡：化石里既有慢慢挪的，也有大段时间没动静、然后一下子变样的")]
    b.append(T(110, 130, "化石", 12.5, INK3, "start"))
    b.append('<path d="M110,270 L960,270" stroke="%s" stroke-width="1.4"/>' % LINE)
    b.append('<path d="M110,270 L110,120" stroke="%s" stroke-width="1.4"/>' % LINE)
    b.append('<path d="M150,262 C300,258 430,250 560,242 C640,237 660,200 740,196 C820,192 860,188 950,184" fill="none" stroke="%s" stroke-width="2.6"/>' % TEAL)
    for i in range(7):
        b.append(dot(150 + i * 133, 262 - i * 13, 3.6, TEAL, None))
    b.append('<path d="M150,262 C300,258 430,250 560,242" fill="none" stroke="%s" stroke-width="2.2" stroke-dasharray="6 5"/>' % GOLD)
    b.append(T(330, 296, "渐变论：长时间里匀速小步", 11.5, TEAL, "middle"))
    b.append(T(700, 236, "间断平衡：大段静止，然后突变一段", 11.5, GOLD, "middle"))
    b.append(T(110, 300, "时间 →", 11.5, INK3, "start"))
    b.append(T(110, 336, "两种都对一部分：化石不完整，本身就会把「快变」看成像「慢变」。", 12.5, INK2, "start"))
    b.append(T(110, 360, "这是科学内部的争论——证据怎么读，不是信仰怎么选。", 12.5, INK3, "start"))
    out("f319_punct", 1060, 380, b)


def f320():
    b = [title(70, 52, "演化留下的痕迹：不是设计，是历史", 19),
         sub(70, 74, "打嗝、智齿、鸡皮疙瘩——身体里到处是没拆干净的旧零件")]
    rows = [("打嗝", "两栖动物祖先的呼吸节律还在", "横膈膜一抽，声门一关，就是打嗝"),
            ("智齿", "jaw 小的时候，第三磨牙没用", "颌骨变小了，智齿挤不进去"),
            ("鸡皮疙瘩", "毛多的祖先竖毛保暖", "人毛少了，竖起来只剩个疙瘩")]
    for i, (nm, why, note) in enumerate(rows):
        y = 108 + i * 74
        b.append(box(70, y, 170, 58, [nm], accent=GOLD, tsize=15))
        b.append(T(270, y + 24, why, 13, INK, "start", "h"))
        b.append(T(270, y + 48, note, 12, INK3, "start"))
    b.append(T(70, 356, "设计会一次装好；历史只能一层层往上贴。痕迹不是缺陷清单，是「曾经是谁」的清单。", 12.5, INK2, "start"))
    out("f320_trace", 1060, 376, b)


# ---------------- 六 · 合作与自私 ----------------
def f321():
    b = [title(70, 52, "帮别人，账怎么算", 19),
         sub(70, 74, "亲缘选择：帮的人少留后代，被帮的人多留——只要乘上亲缘系数，账就划得来")]
    b.append(box(70, 108, 230, 60, ["帮的人", "少留几个后代"], accent=RED, tsize=14))
    b.append(T(330, 146, "×", 26, INK3, "middle", "h"))
    b.append(box(360, 108, 230, 60, ["亲缘系数", "你们共享基因的概率"], accent=GOLD, tsize=13))
    b.append(T(620, 146, "×", 26, INK3, "middle", "h"))
    b.append(box(650, 108, 230, 60, ["被帮的人", "多留几个后代"], accent=TEAL, tsize=14))
    b.append(box(70, 208, 810, 56, ["只要乘积大于零，这笔帮助就会被基因「记」下来"], accent=TEAL, tsize=14))
    b.append(T(70, 306, "例子：工蜂不生育，帮蜂王养妹妹——工蜂和妹妹共享基因的概率，比自己和妹妹生女儿还高。", 12.5, INK2, "start"))
    b.append(T(70, 330, "帮的不是「亲戚」这个面子，是藏在亲戚身上的那份基因。", 12.5, INK3, "start"))
    out("f321_kin", 1060, 350, b)


def f322():
    b = [title(70, 52, "亲缘系数：三个百分比", 19),
         sub(70, 74, "共享多少基因，就按多少算——汉密尔顿规则 r × 收益 > 成本")]
    rows = [("亲兄弟", 0.5, "帮一把，等于替自己留了一半"),
            ("堂兄妹", 0.125, "帮不帮，要看场合"),
            ("工蜂与蜂王的女儿", 0.75, "比亲姐妹还高——蜂王的特殊交配")]
    for i, (nm, r, note) in enumerate(rows):
        y = 112 + i * 88
        b.append(T(330, y + 22, nm, 14, INK, "end", "h"))
        b.append('<rect x="344" y="%d" width="560" height="34" rx="4" fill="none" stroke="%s" stroke-width="1.4"/>' % (y, LINE))
        b.append('<rect x="344" y="%d" width="%d" height="34" rx="4" fill="%s"/>' % (y, int(560 * r), TEAL))
        b.append(T(344 + 560 * r + 14, y + 23, "%.3g" % r, 13, INK2, "start", "h"))
        b.append(T(344, y + 54, note, 11.5, INK3, "start"))
    b.append(T(70, 404, "工蜂那条 0.75 是蜂群里的特例：蜂王两次交配，工蜂的姐妹共享程度反而比她的亲姐妹更高。", 12.5, INK2, "start"))
    out("f322_kinship", 1060, 424, b)


def f323():
    b = [title(70, 52, "搭便车的人怎么办", 19),
         sub(70, 74, "合作一旦有利可图，就有人想白占——每套合作系统都带着防白占的机制")]
    b.append(box(70, 108, 420, 64, ["合作：一起干，都有好处"], accent=TEAL, tsize=14))
    b.append(arrow(492, 140, 536, 140, INK3, 1.5))
    b.append(box(540, 108, 390, 64, ["搭便车者：白拿一份，不出力"], accent=GOLD, tsize=14))
    b.append(T(70, 214, "防白占的三招：", 13.5, INK, "start", "h"))
    b.append(box(70, 236, 290, 96, ["认得出来", "反复照面，谁偷懒看得见"], tsize=13))
    b.append(box(385, 236, 290, 96, ["记得住", "你这次白拿，下次我不借"], tsize=13))
    b.append(box(700, 236, 290, 96, ["罚得起", "白占的代价高于省下的力"], tsize=13))
    b.append(T(70, 372, "吸血蝙蝠把半消化过的血分给没找到的同伴，对方下次也还——因为彼此都跑不掉。", 12.5, INK2, "start"))
    b.append(T(70, 396, "合作不是道德，是反复照面里算出来的稳定策略。", 12.5, INK3, "start"))
    out("f323_free", 1060, 416, b)


# ---------------- 七 · 一张网 ----------------
def f324():
    b = [title(70, 52, "一万斤草，喂不饱十斤鹰", 19),
         sub(70, 74, "能量金字塔：每往上一层，能留下的能量只剩十分之一上下")]
    lv = [("草", 10000, "生产者", 700), ("虫", 1000, "初级消费者", 560), ("鸟", 100, "次级消费者", 420), ("鹰", 10, "三级消费者", 280)]
    for i, (nm, v, role, w) in enumerate(lv):
        y = 108 + i * 66
        b.append('<rect x="%d" y="%d" width="%d" height="50" rx="4" fill="%s" stroke="%s" stroke-width="1.2"/>'
                 % (110, y, w, TEAL if i == 0 else GOLD if i < 3 else RED, LINE))
        b.append(T(110 + w + 18, y + 26, "%s · %s 斤" % (nm, format(v, ",")), 13.5, INK, "start", "h"))
        b.append(T(110 + w + 18, y + 48, role, 11.5, INK3, "start"))
        b.append(T(70, y + 30, str(i + 1), 12, INK3, "middle"))
    b.append(T(70, 404, "丢掉的十分之九去哪了：呼吸、运动、体温，还有没被吃掉的枝叶。", 12.5, INK2, "start"))
    b.append(T(70, 428, "所以金字塔顶永远稀薄：一只鹰背后，是几万斤草在垫底。", 12.5, INK3, "start"))
    out("f324_pyramid", 1060, 448, b)


def f325():
    b = [title(70, 52, "没有蜜蜂的果园", 19),
         sub(70, 74, "一种虫子退场，整张网跟着晃——传粉只是这张网上最显眼的一根线")]
    b.append(box(70, 108, 250, 64, ["蜜蜂少了", "花授不上粉"], accent=GOLD, tsize=14))
    b.append(arrow(322, 140, 366, 140, INK3, 1.5))
    b.append(box(370, 108, 250, 64, ["果实结得少", "种子也少"], accent=GOLD, tsize=14))
    b.append(arrow(622, 140, 666, 140, INK3, 1.5))
    b.append(box(670, 108, 320, 64, ["吃果实的鸟、土、林缘植物", "一起变少"], accent=RED, tsize=13))
    b.append(T(70, 214, "一张网的结构：", 13.5, INK, "start", "h"))
    for i, s in enumerate(("谁吃谁：能量往哪走", "谁靠谁：传粉、种子、清道夫", "谁动谁：迁徙、风、水")):
        b.append(box(70, 236 + i * 58, 560, 46, [s], tsize=13))
    b.append(box(660, 236, 330, 162, ["少一种，网晃一下", "晃多少，看它连着几根线"], accent=TEAL, tsize=14))
    b.append(T(70, 432, "关键种不是最壮的，是连得最多的——拔掉它，整张网都变形。", 12.5, INK2, "start"))
    out("f325_web", 1060, 452, b)


def f326():
    b = [title(70, 52, "共生：不是谁吃掉谁", 19),
         sub(70, 74, "内共生：一个细胞吞了另一个，没消化——两者都活下来，最后合成一个")]
    b.append(box(70, 108, 250, 64, ["一个大细胞", "古菌"], accent=RED, tsize=14))
    b.append(arrow(322, 140, 366, 140, INK3, 1.5))
    b.append(box(370, 108, 250, 64, ["吞进一个细菌", "没消化掉"], accent=GOLD, tsize=14))
    b.append(arrow(622, 140, 666, 140, INK3, 1.5))
    b.append(box(670, 108, 320, 64, ["细菌变成了线粒体", "细胞变成了真核生物"], accent=TEAL, tsize=13))
    b.append(T(70, 216, "证据还在：线粒体有自己的 DNA、自己的核糖体，跟细菌的一脉相承。", 12.5, INK2, "start"))
    b.append(T(70, 240, "你现在的每一个细胞里，都有当年那个「没被消化」的细菌的后代。", 12.5, INK3, "start"))
    out("f326_symb", 1060, 260, b)


def f327():
    b = [title(70, 52, "共生是一层一层的", 19),
         sub(70, 74, "从细胞里的线粒体，到肠道里的细菌——共生不是例外，是常态")]
    b.append(box(70, 108, 280, 64, ["细胞里", "线粒体、叶绿体"], accent=TEAL, tsize=14))
    b.append(box(390, 108, 280, 64, ["身体上", "肠道细菌、皮肤细菌"], accent=TEAL, tsize=14))
    b.append(box(710, 108, 280, 64, ["野外", "菌根、地衣、珊瑚"], accent=TEAL, tsize=14))
    b.append(T(70, 214, "地衣 = 真菌 + 藻；菌根 = 根 + 菌；珊瑚 = 虫 + 藻。", 12.5, INK2, "start"))
    b.append(T(70, 238, "界线又糊了一层：很多「个体」，其实是几个物种合租的。", 12.5, INK3, "start"))
    b.append(T(70, 292, "回到第一章：什么东西算一个生命？", 13, INK, "start", "h"))
    b.append(T(70, 316, "线粒体是生命吗？是。那它是「一个」生命吗？——看你怎么问。", 12.5, INK2, "start"))
    out("f327_layers", 1060, 336, b)


def f328():
    b = [title(70, 52, "关键种：连得最多的那根线", 19),
         sub(70, 74, "海獭—海胆—海藻：拔掉海獭，整片海藻林就没了")]
    b.append(box(70, 108, 200, 58, ["海獭"], accent=GOLD, tsize=15))
    b.append(arrow(272, 137, 316, 137, INK3, 1.5))
    b.append(box(320, 108, 200, 58, ["海胆"], accent=GOLD, tsize=15))
    b.append(arrow(522, 137, 566, 137, INK3, 1.5))
    b.append(box(570, 108, 200, 58, ["海藻林"], accent=TEAL, tsize=15))
    b.append(T(790, 145, "海獭吃海胆，海胆吃海藻", 12, INK3, "start"))
    b.append(box(70, 204, 920, 56, ["海獭少了 → 海胆疯长 → 海藻林被啃光 → 鱼、海豹、鸟全走"], accent=RED, tsize=13.5))
    b.append(T(70, 300, "海獭不是最强的，是连得最多的：拔掉它，整片林子塌掉。", 12.5, INK2, "start"))
    b.append(T(70, 324, "这种种叫关键种——它的分量不在体重，在连接数。", 12.5, INK3, "start"))
    out("f328_keystone", 1060, 344, b)


# ---------------- 八 · 我们能改到什么程度 ----------------
def f329():
    b = [title(70, 52, "剪切—粘贴—校验", 19),
         sub(70, 74, "基因编辑的三步：找到位置、切开、让细胞自己修——修的时候可能出岔")]
    steps = [("① 找到位置", "向导 RNA 带着一段配对序列，找到目标", RED),
             ("② 切开", "剪刀在目标处剪一刀", GOLD),
             ("③ 细胞自己修", "细胞把断口接上；有时递一段模板进去", TEAL)]
    for i, (nm, s, col) in enumerate(steps):
        y = 108 + i * 86
        b.append(box(70, y, 250, 60, [nm], accent=col, tsize=14))
        b.append(T(350, y + 26, s, 13, INK2, "start"))
        b.append(T(350, y + 50, "③ 的岔子最多：接歪、接错、递错模板", 11.5, INK3, "start") if i == 2 else "")
    b.append(box(70, 380, 920, 56, ["三处可能出错：找错地方（脱靶）、剪歪了、修出来的不是想要的"], accent=RED, tsize=13.5))
    b.append(T(70, 472, "精度在涨，但「涨到多准」和「准到够不够用」是两回事——后者要人来定。", 12.5, INK3, "start"))
    out("f329_edit", 1060, 492, b)


def f330():
    b = [title(70, 52, "两种编辑：改一份，还是改一车", 19),
         sub(70, 74, "体细胞：改了只影响这个人；生殖系：改了会跟着后代一路传下去")]
    b.append(box(70, 108, 440, 76, ["体细胞编辑", "改了只影响这个人本人"], accent=TEAL, tsize=15))
    b.append(T(70, 214, "例子：一个孩子的免疫细胞被编辑过，病好了——", 12.5, INK2, "start"))
    b.append(T(70, 238, "他的孩子、孙辈，细胞还是原来的细胞。", 12.5, INK3, "start"))
    b.append(box(560, 108, 430, 76, ["生殖系编辑", "改了会传下去"], accent=RED, tsize=15))
    b.append(T(560, 214, "例子：胚胎的某个基因被修好——", 12.5, INK2, "start"))
    b.append(T(560, 238, "这个改变进了他的精子或卵子，一路传给后代。", 12.5, INK3, "start"))
    b.append(box(70, 284, 920, 56, ["一个改的是「这一个」，一个改的是「这一支」——后者才需要全社会讨论"], accent=GOLD, tsize=14))
    b.append(T(70, 376, "争议不在「能不能改」，在「改到哪一层、谁说了算」。", 12.5, INK2, "start"))
    out("f330_soma", 1060, 396, b)


def f331():
    b = [title(70, 52, "治疗还是增强：一条没有刻度的线", 19),
         sub(70, 74, "修好一个缺陷叫治疗；把正常水平推得更高，叫增强——中间没有清楚的分界")]
    b.append('<path d="M120,240 L940,240" stroke="%s" stroke-width="1.6"/>' % LINE)
    b.append(T(150, 232, "治疗", 14, TEAL, "start", "h"))
    b.append(T(150, 264, "把 0 拉回正常", 11.5, INK3, "start"))
    b.append(T(880, 232, "增强", 14, RED, "end", "h"))
    b.append(T(880, 264, "把正常推得更高", 11.5, INK3, "end"))
    b.append(dot(530, 240, 7, GOLD, None))
    b.append(T(530, 210, "？", 20, GOLD, "middle", "h"))
    b.append(T(530, 292, "矮个基因：修到正常算治疗，修到两米算增强", 11.5, INK3, "middle"))
    b.append(T(70, 352, "线在哪，取决于你从哪头看：轮椅使用者眼里是治疗，", 12.5, INK2, "start"))
    b.append(T(70, 376, "「不想让孩子再矮」的父母眼里是增强。同一份技术，两种名字。", 12.5, INK3, "start"))
    out("f331_line", 1060, 396, b)


# ---------------- 尾 ----------------
def f332():
    b = [title(70, 52, "八章，一张网", 19),
         sub(70, 74, "全书回顾：三尺度 × 三章，每章回答一个问题")]
    cols = [("🟥 机制 · 现在这一秒", RED, [("一", "一条界线", "f302"), ("二", "说明书与执行者", "f305"), ("三", "你会长成什么样", "f311"), ("四", "不倒的房子", "f313")]),
            ("🟦 演化 · 为什么会这样", TEAL, [("五", "演化不是进步", "f316"), ("六", "合作与自私", "f321")]),
            ("🟨 生态 · 和谁绑在一起", GOLD, [("七", "一张网", "f325"), ("八", "我们能改到什么程度", "f329")])]
    x = 70
    for hd, col, items in cols:
        w = 210 if len(items) == 4 else 210
        b.append(box(x, 108, w, 44, [hd], accent=col, tsize=13))
        for i, (no, t, fg) in enumerate(items):
            y = 164 + i * 62
            b.append(box(x, y, w, 50, [no + " · " + t], tsize=13))
        x += w + 30
    b.append(T(70, 448, "生物学不给意义——它回答「怎么来的」，不回答「为什么活」。", 13, INK2, "start", "h"))
    b.append(T(70, 472, "意义不在这张网里，在网里的人手里。", 12.5, INK3, "start"))
    out("f332_recap", 1060, 492, b)


# ---------------- 附录 ----------------
def f333():
    b = [title(70, 52, "生物学大事年表", 19),
         sub(70, 74, "从「看见细菌」到「读懂基因」：每个点都是一次改口径")]
    events = [("1665", "胡克看见细胞"), ("1674", "列文虎克看见细菌"), ("1831", "布朗看见细胞核"),
              ("1859", "达尔文：物种起源"), ("1865", "孟德尔：遗传定律"), ("1900", "定律被重新发现"),
              ("1928", "格里菲斯：转化"), ("1944", "艾弗里：DNA 是遗传物质"), ("1953", "双螺旋"),
              ("1961", "遗传密码破译"), ("1977", "古菌被发现"), ("1983", "麦克林托克：跳跃基因"),
              ("2003", "人类基因组计划完成"), ("2012", "CRISPR 编辑")]
    b.append('<path d="M130,150 L930,150" stroke="%s" stroke-width="1.6"/>' % LINE)
    for i, (yr, ev) in enumerate(events):
        x = 130 + i * 61.5
        up = (i % 2 == 0)
        b.append(dot(x, 150, 4.5, TEAL, None))
        if up:
            b.append(line(x, 150, x, 136, LINE, 1.2, None, None))
            b.append(T(x, 128, yr, 10.5, INK2, "middle", "h"))
            b.append(T(x, 110, ev, 10, INK3, "middle"))
        else:
            b.append(line(x, 150, x, 164, LINE, 1.2, None, None))
            b.append(T(x, 176, yr, 10.5, INK2, "middle", "h"))
            b.append(T(x, 194, ev, 10, INK3, "middle"))
    b.append(T(70, 262, "1900 年那一下很关键：孟德尔 1865 年的论文压了三十五年，被重新读出来，", 12.5, INK2, "start"))
    b.append(T(70, 286, "演化才有了「怎么遗传」的答案——两个学科在这里合流。", 12.5, INK3, "start"))
    out("f333_timeline", 1060, 306, b)


def f334():
    b = [title(70, 52, "25 个问题索引", 19),
         sub(70, 74, "按章归类：每章的核心问题 + 延伸问题，翻到对应章节就能找回")]
    qs = [("序", "谁在替你活着？", "一", "什么东西算活着？"), ("二", "两米的线怎么塞进六微米？", "三", "基因决定还是环境决定？"),
          ("四", "身体怎么在变化中保持不变？", "五", "为什么「更高级」是假概念？"), ("六", "利他行为怎么活下来？", "七", "少一种虫子会怎样？"),
          ("八", "我们能改到什么程度？", "尾", "生物学能不能回答「为什么活」？")]
    for i, (c1, q1, c2, q2) in enumerate(qs):
        y = 108 + i * 62
        b.append(box(70, y, 64, 50, [c1], accent=RED, tsize=14))
        b.append(T(160, y + 32, q1, 13, INK2, "start"))
        b.append(box(560, y, 64, 50, [c2], accent=TEAL, tsize=14))
        b.append(T(650, y + 32, q2, 13, INK2, "start"))
    b.append(T(70, 436, "完整 25 问见附录正文——这里只列每章的「主问题」，其余跟着章节走。", 12.5, INK3, "start"))
    out("f334_index", 1060, 456, b)


def f335():
    b = [title(70, 52, "25 个术语", 19),
         sub(70, 74, "按三线索分组：🟥 机制 / 🟦 演化 / 🟨 生态——术语跟着问题走，不单独背")]
    terms = [("🟥", "细胞", "细胞核", "DNA", "基因", "开关", "表观遗传", "稳态", "负反馈", "恒温器"),
             ("🟦", "自然选择", "选择压", "亲缘选择", "利他", "中性漂移", "间断平衡", "关键种", "演化树"),
             ("🟨", "共生", "内共生", "线粒体", "传粉", "食物网", "微生物组", "生态位", "演化")]
    for i, (tag, *ts) in enumerate(terms):
        y = 108 + i * 96
        b.append(T(86, y + 30, tag, 14, INK3, "start"))
        for j, t in enumerate(ts):
            b.append(chip(130 + (j % 4) * 216, y + (j // 4) * 40, t, 200, 32, stroke=LINE, size=12))
    b.append(T(70, 400, "每个术语在附录里有一句话解释；先混个脸熟，读到章节里再对上号。", 12.5, INK3, "start"))
    out("f335_terms", 1060, 420, b)


def f336():
    b = [title(70, 52, "三线索索引", 19),
         sub(70, 74, "同一个问题，三条线索各给一个答案——这是全书的读法")]
    rows = [("什么东西算活着？", "🟥 细胞结构、代谢、自我复制", "🟦 从化学里长出来的一步", "🟨 和谁共生、替谁干活"),
            ("为什么会是这个样子？", "🟥 开关与表达", "🟦 选择压与历史", "🟨 环境里的邻居"),
            ("身体怎么不变？", "🟥 负反馈回路", "🟦 稳态是演化出来的", "🟨 吃进来的能量与物质")]
    for i, (q, a, bcol, c) in enumerate(rows):
        y = 108 + i * 84
        b.append(T(70, y + 30, q, 14, INK, "start", "h"))
        b.append(chip(360, y, a, 300, 34, stroke=LINE, size=11.5))
        b.append(chip(360, y + 42, bcol, 300, 34, stroke=LINE, size=11.5))
        b.append(chip(680, y, c, 300, 34, stroke=LINE, size=11.5))
    b.append(T(70, 388, "三行读下来：机制给「现在」，演化给「历史」，生态给「关系」。", 12.5, INK2, "start"))
    out("f336_lines", 1060, 408, b)


def f337():
    b = [title(70, 52, "没进正文的人", 19),
         sub(70, 74, "书里提过名字、没来得及展开的几个人——附录补一行")]
    rows = [("施莱登 & 施旺", "1838—39", "细胞学说：动物和植物都由细胞构成"),
            ("格里菲斯", "1928", "肺炎双球菌转化实验——艾弗里的前一站"),
            ("富兰克林", "1952", "照片 51 号：X 射线衍射，双螺旋的直接证据"),
            ("木村资生", "1968", "中性学说：多数突变无关紧要，靠漂变上台"),
            ("汉密尔顿", "1964", "亲缘选择：帮亲戚就是帮自己的基因"),
            ("马古利斯", "1967", "内共生学说：线粒体来自被吞的细菌"),
            ("古尔德 & 勒万廷", "1972", "间断平衡：化石里的大段静止"),
            ("威尔逊", "1975", "社会生物学：利他行为的研究引爆的争论"),
            ("麦克林托克", "1983", "跳跃基因：玉米里的「转座子」"),
            ("卡尔森", "1962", "《寂静的春天》：DDT 与一张网")]
    for i, (nm, yr, why) in enumerate(rows):
        y = 108 + i * 30
        b.append(T(90, y + 18, nm, 13, INK, "start", "h"))
        b.append(T(330, y + 18, yr, 12, INK3, "start"))
        b.append(T(430, y + 18, why, 12.5, INK2, "start"))
        if i < 9:
            b.append(line(90, y + 26, 990, y + 26, LINE, 1, None, None))
    out("f337_people", 1060, 430, b)


def f338():
    b = [title(70, 52, "从一克牙垢到一张网", 19),
         sub(70, 74, "全书的收束：细菌 → 细胞 → 个体 → 种群 → 生态，五步走完")]
    steps = [("一克牙垢", "千亿细菌", "序"), ("一个细胞", "两米 DNA + 细菌室友", "一二"),
             ("一个个体", "开关 × 环境 × 稳态", "三四"), ("一群个体", "选择压挪比例", "五六"),
             ("一张网", "共生、传粉、关键种", "七")]
    for i, (nm, s, ch) in enumerate(steps):
        x = 70 + i * 192
        b.append(box(x, 116, 170, 96, [nm, s], accent=TEAL if i < 4 else GOLD, tsize=14))
        b.append(T(x + 85, 240, ch + " 章", 11.5, INK3, "middle"))
        if i < 4:
            b.append(arrow(x + 172, 164, x + 190, 164, INK3, 1.4))
    b.append(T(70, 320, "五步里每一步都不丢东西：细胞里有细菌，个体里有细胞，种群里有个体，网里有种群。", 12.5, INK2, "start"))
    b.append(T(70, 344, "你不是站在网上看——你就是网本身。", 13, INK, "start", "h"))
    out("f338_five", 1060, 364, b)


# ---------------- 运行 ----------------
ALL = [f301, f302, f303, f304, f305, f306, f337, f338,
       f309, f310, f311, f312, f313, f314, f315, f316, f317, f318,
       f319, f320, f321, f322, f323, f324, f325, f326, f327, f328,
       f329, f330, f331, f332, f333, f334, f335, f336]

if __name__ == "__main__":
    for f in ALL:
        f()