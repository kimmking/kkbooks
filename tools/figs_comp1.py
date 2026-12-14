# -*- coding: utf-8 -*-
"""figs_comp1.py — 计算机上卷《一台机器怎么什么都能算？》全部插图（f2401—f2436）"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import svgkit as _sk
from svgkit import (svg, T, line, arrow, curve, box, chip, dot, title, sub, wrap,
                    axis, axisv, grid, bracket, badge)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "comp1-kids", "assets")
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


def poly(pts, fill=None, stroke=None, w=1.6, dash=None, op=None):
    a = ' fill="%s" stroke="%s" stroke-width="%s"' % (fill or "none", stroke or INK2, w)
    if dash:
        a += ' stroke-dasharray="%s"' % dash
    if op:
        a += ' fill-opacity="%s"' % op
    return '<polygon points="%s"%s/>' % (" ".join("%s,%s" % p for p in pts), a)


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
def f2401_map():
    b = [title(56, 46, "全书一张图：表示 → 步骤 → 执行 → 边界", 18),
         sub(56, 66, "每一章都回到这四个词：这一章动了哪一格？代价是什么？")]
    steps = [(70, "表示", "把东西写成数", RED), (230, "步骤", "把做法写清楚", TEAL),
             (390, "执行", "让机器照做", RED), (550, "边界", "什么做不了", GOLD)]
    for x, s1, s2, c in steps:
        b.append(rect(x, 92, 130, 78, CARD, c, 3, 1.5))
        b.append(T(x + 65, 122, s1, 15, c, "middle", "h"))
        b.append(T(x + 65, 148, s2, 10.5, INK2, "middle"))
    b.append(arrow(200, 131, 230, 131, INK2, 1.8))
    b.append(arrow(360, 131, 390, 131, INK2, 1.8))
    b.append(arrow(520, 131, 550, 131, INK2, 1.8))
    b.append(T(70, 196, "一 至四章搭骨架：表示、步骤、执行、边界；", 12, INK2, "start"))
    b.append(T(70, 220, "五至八章上机器：开关、记忆、软件、可靠性——四个词各长出血肉。", 12, INK2, "start"))
    b.append(T(70, 248, "读完的检验：随便指一台会算的东西，说出它在四个词里的位置。", 12, GOLD, "start", "h"))
    out("f2401_map", 680, 276, b)


@reg
def f2402_abacus():
    b = [title(56, 46, "算盘的三件套：珠、档、口诀", 18),
         sub(56, 66, "存储、进位、程序——一台计算机需要的东西，算盘都备齐了。")]
    b.append(rect(80, 100, 400, 120, SOFT, LINE, 4))
    for i in range(7):
        b.append(line(110 + i * 55, 104, 110 + i * 55, 216, INK2, 2))
        b.append(rect(96 + i * 55, 118, 28, 26, CARD, RED, 2))
        b.append(rect(96 + i * 55, 176, 28, 34, CARD, TEAL, 2))
    b.append(line(80, 148, 480, 148, INK2, 1.2, dash="4 3"))
    b.append(T(280, 238, "上珠一顶五，下珠一当一——进位与计数都在档上", 11, INK2, "middle"))
    b.append(rect(510, 100, 120, 120, CARD, GOLD, 3, 1.4))
    b.append(T(570, 128, "口诀", 13, GOLD, "middle", "h"))
    b.append(T(570, 152, "三下五去二", 11, INK2, "middle"))
    b.append(T(570, 172, "七上二去五", 11, INK2, "middle"))
    b.append(T(570, 196, "= 程序", 12, RED, "middle", "h"))
    b.append(T(60, 274, "珠 = 存储，档 = 进位结构，口诀 = 程序，手指 = 处理器。", 12.5, INK, "start"))
    b.append(T(60, 298, "计算机的历史，就是把这四样从「人肉」搬到「机器」的历史。", 12.5, TEAL, "start", "h"))
    out("f2402_abacus", 680, 322, b)


# ---------------- 一 表示 ----------------
@reg
def f2403_binary():
    b = [title(56, 46, "十进制与二进制：同一盒糖果", 18),
         sub(56, 66, "表示法只是记数习惯——机器选二进制，是被开关逼的。")]
    b.append(T(120, 104, "十进制：13 = 1×10 + 3", 12, TEAL, "middle"))
    b.append(rect(90, 116, 60, 34, CARD, TEAL, 2, 1.3))
    b.append(rect(160, 116, 60, 34, CARD, TEAL, 2, 1.3))
    b.append(T(120, 139, "10", 13, TEAL, "middle", "h"))
    b.append(T(190, 139, "3", 13, TEAL, "middle", "h"))
    b.append(T(120, 168, "「一位」有十个花样", 10.5, INK3, "middle"))
    b.append(T(500, 104, "二进制：13 = 1101", 12, RED, "middle"))
    b.append(rect(430, 116, 52, 34, CARD, RED, 2, 1.3))
    b.append(rect(490, 116, 52, 34, CARD, RED, 2, 1.3))
    b.append(rect(550, 116, 52, 34, CARD, RED, 2, 1.3))
    b.append(rect(610, 116, 52, 34, CARD, RED, 2, 1.3))
    b.append(T(456, 139, "1", 13, RED, "middle", "h"))
    b.append(T(516, 139, "1", 13, RED, "middle", "h"))
    b.append(T(576, 139, "0", 13, RED, "middle", "h"))
    b.append(T(636, 139, "1", 13, RED, "middle", "h"))
    b.append(T(540, 168, "「一位」只有通断两个花样", 10.5, INK3, "middle"))
    b.append(T(60, 208, "每进一位，值翻一倍：1、2、4、8——13 = 8+4+1。", 12, INK2, "start"))
    b.append(T(60, 234, "机器选二进制，不是数学家的偏好：", 12, INK, "start"))
    b.append(T(76, 258, "十种稳定状态难造，通断两态是开关的本行。", 12, RED, "start"))
    b.append(T(60, 288, "进位制没有高下，只有匹配：手指选十进制，开关选二进制。", 11.5, TEAL, "start", "h"))
    out("f2403_binary", 680, 312, b)


@reg
def f2404_zero():
    b = [title(56, 46, "零的三重身份", 18),
         sub(56, 66, "「没有」如何变成数学里最重要的一个数——花了两千年。")]
    cols = [("占位符", "207 里的 0：表示这一位没有", "让进位制可行", TEAL),
            ("数", "0 是可以写进算式的东西", "0+5=5，0×9=0", RED),
            ("边界", "除法的墙：除以零没有定义", "机器必须替人挡住它", GOLD)]
    for i, (s1, s2, s3, c) in enumerate(cols):
        x = 60 + i * 195
        b.append(rect(x, 92, 175, 120, CARD, c, 3, 1.4))
        b.append(T(x + 87, 120, s1, 14, c, "middle", "h"))
        for k, seg in enumerate(wrap(s2, 15)[:2]):
            b.append(T(x + 87, 148 + k * 22, seg, 10.5, INK2, "middle"))
        b.append(T(x + 87, 196, s3, 10.5, c, "middle"))
    b.append(T(60, 246, "第三重身份最容易被忽视：计算器按「5÷0」会报错，不是死机——", 12, INK, "start"))
    b.append(T(60, 270, "是设计者替你守住了那面墙。数学里每一面墙，软件里都要有人站岗。", 12, RED, "start"))
    b.append(T(60, 296, "古代文明花两千年才接受「没有」也是一个数——抽象是练出来的。", 11.5, TEAL, "start"))
    out("f2404_zero", 680, 320, b)


@reg
def f2405_encodings():
    b = [title(56, 46, "万物皆编码：数、字、色、声", 18),
         sub(56, 66, "计算机的世界里没有「东西」，只有被约定的数。")]
    rows = [["整数", "二进制位串", "0/1 的加减"],
            ["文字", "编号表（每个字一个码）", "查表、排序、比对"],
            ["颜色", "三个 0—255 的数", "混色公式"],
            ["声音", "每秒几万个样本数", "采样与还原"],
            ["图像", "一格一个颜色数", "放大=格子变大"]]
    b.append(tbl(60, 92, ["要表示什么", "编码方式", "于是计算机能做"], rows, [130, 240, 200]))
    b.append(T(60, 278, "关键洞察：文字与图像在机器眼里和数字没有区别——", 12.5, INK, "start"))
    b.append(T(60, 302, "所谓「计算机什么都能算」，其实是「人类找到了把一切写成数的方法」。", 12.5, RED, "start", "h"))
    b.append(T(60, 328, "每一种新编码，都是一次「世界→数」的翻译条约。", 11.5, TEAL, "start"))
    out("f2405_encodings", 680, 352, b)


@reg
def f2406_overflow():
    b = [title(56, 46, "位数是预算：数轴与溢出", 18),
         sub(56, 66, "八位二进制只能数到 255——第 256 个数去哪了？")]
    ax, step = axish(80, 150, 620, ["0", "1", "127", "255", "0（溢出）", "1"], ["", "", "", "", "", ""])
    b.append(T(80, 178, "能数 0—255，共 256 个数", 11, TEAL, "start"))
    b.append(T(430, 178, "再加一，高位装不下", 11, RED, "start"))
    b.append(T(560, 130, "装不下的进位", 10.5, RED, "middle"))
    b.append(line(570, 150, 570, 118, RED, 1.4, dash="3 3"))
    b.append(T(590, 118, "被丢弃", 10.5, RED, "middle"))
    b.append(T(80, 226, "这不是故障，是预算：8 位有 256 种花样，用完为止。", 12.5, INK, "start"))
    b.append(T(80, 250, "两名程序设计者的日常功课：", 12, INK2, "start"))
    b.append(T(96, 274, "一、判断业务会不会超过预算（日期、人数、金额）；", 11.5, INK2, "start"))
    b.append(T(96, 298, "二、万一超了，机器该怎么办——报错？回卷？还是悄悄地错下去。", 11.5, INK2, "start"))
    b.append(T(60, 326, "历史上真实的事故，多半是第三种：没人想过它会超。", 12, RED, "start", "h"))
    out("f2406_overflow", 680, 350, b)


# ---------------- 二 让机器自己算 ----------------
@reg
def f2407_pascal():
    b = [title(56, 46, "齿轮加法器：进位交给机械", 18),
         sub(56, 66, "帕斯卡与莱布尼茨证明：进位不需要脑子，只需要结构。")]
    for i in range(5):
        cx = 110 + i * 90; cy = 140; r = 34
        b.append(poly([(cx, cy - r), (cx + r * 0.866, cy + r * 0.5), (cx - r * 0.866, cy + r * 0.5)],
                      CARD, TEAL, 1.6))
        b.append(T(cx, cy + 6, str(i), 13, TEAL, "middle", "h"))
        if i:
            b.append(arrow(cx - 90 + 34, cy, cx - 44, cy, RED, 1.5))
    b.append(T(290, 196, "低位转满十格，拨动高位一格——「进位」被做成机械联动", 11.5, INK2, "middle"))
    b.append(T(60, 236, "帕斯卡为税官父亲造加法器；莱布尼茨再加乘除——还造了二进制。", 12, INK, "start"))
    b.append(T(60, 262, "他们的机器不会「程序」：换一道题，就要重装齿轮。", 12, INK2, "start"))
    b.append(T(60, 288, "下一步的问题由此浮出：能不能不换机器，只换「说法」？", 12.5, RED, "start", "h"))
    out("f2407_pascal", 680, 312, b)


@reg
def f2408_jacquard():
    b = [title(56, 46, "打孔卡：织布机先想到的", 18),
         sub(56, 66, "「把指令写在一叠卡上」——纺织业 1804 年就用了。")]
    b.append(rect(70, 96, 180, 130, CARD, TEAL, 3, 1.4))
    b.append(T(160, 122, "提花织机", 13, TEAL, "middle", "h"))
    for i, s in enumerate(["卡上有孔/无孔", "控制每根线的起落", "换图案=换卡链"]):
        b.append(T(84, 152 + i * 24, "· " + s, 10.5, INK2, "start"))
    b.append(rect(280, 96, 180, 130, CARD, RED, 3, 1.4))
    b.append(T(370, 122, "打孔制表机", 13, RED, "middle", "h"))
    for i, s in enumerate(["人口普查数不过来", "卡记录「年龄/职业」", "机器按孔计数"]):
        b.append(T(294, 152 + i * 24, "· " + s, 10.5, INK2, "start"))
    b.append(rect(490, 96, 140, 130, CARD, GOLD, 3, 1.4))
    b.append(T(560, 122, "程序存储", 13, GOLD, "middle", "h"))
    for i, s in enumerate(["指令也是数据", "存进机器里", "换任务不换机器"]):
        b.append(T(504, 152 + i * 24, "· " + s, 10.5, INK2, "start"))
    b.append(arrow(250, 161, 280, 161, INK2, 1.7))
    b.append(arrow(460, 161, 490, 161, INK2, 1.7))
    b.append(T(60, 258, "从织一朵花到算一次普查，再到「指令存进内存」——", 12, INK, "start"))
    b.append(T(60, 284, "同一个念头接力了一百五十年：程序要与机器分开。", 12.5, RED, "start", "h"))
    out("f2408_jacquard", 680, 310, b)


@reg
def f2409_analytical():
    b = [title(56, 46, "分析机：五部件一台梦", 18),
         sub(56, 66, "巴贝奇 1837 年画的结构，今天每一台计算机都还认得。")]
    parts = [("存储库", "放数与中间结果", TEAL), ("运算机", "加减乘除的齿轮", RED),
             ("控制", "按卡片的指令走", GOLD), ("输入", "卡片读入", TEAL), ("输出", "打印/打孔", RED)]
    for i, (s1, s2, c) in enumerate(parts):
        x = 55 + i * 118
        b.append(rect(x, 96, 108, 84, CARD, c, 3, 1.4))
        b.append(T(x + 54, 126, s1, 13, c, "middle", "h"))
        b.append(T(x + 54, 152, s2, 9.5, INK2, "middle"))
    b.append(arrow(163, 138, 173, 138, INK3, 1.5))
    b.append(arrow(281, 138, 291, 138, INK3, 1.5))
    b.append(arrow(399, 138, 409, 138, INK3, 1.5))
    b.append(arrow(517, 138, 527, 138, INK3, 1.5))
    b.append(T(60, 216, "与现代计算机的对照：存储库=内存，运算机=处理器，控制=指令周期，", 12, INK, "start"))
    b.append(T(60, 240, "输入输出=外设。结构完全同构，只差一样：它没有电。", 12, INK2, "start"))
    b.append(T(60, 266, "洛夫莱斯为它写下程序与预言：它织的可以是数，也可以是音乐——", 12, TEAL, "start"))
    b.append(T(60, 290, "只要对象能被表示成符号。这句话比机器本身早了一百年。", 12, TEAL, "start", "h"))
    out("f2409_analytical", 680, 314, b)


@reg
def f2410_program():
    b = [title(56, 46, "第一个程序：循环是灵魂", 18),
         sub(56, 66, "洛夫莱斯注记 G：算伯努利数的步骤表——有循环，有条件。")]
    b.append(rect(70, 92, 540, 150, SOFT, LINE, 4))
    rows = ["① 取第 k 个系数", "② 做一次乘法 → 存入结果", "③ 做两次除法 → 存入",
            "④ k 加 1", "⑤ 若 k 未到末项，回到 ①"]
    for i, s in enumerate(rows):
        b.append(T(92, 118 + i * 26, s, 11.5, INK2, "start"))
    b.append(rect(300, 118, 130, 26, CARD, RED, 2, 1.2))
    b.append(T(365, 136, "重复执行", 11, RED, "middle", "h"))
    b.append(curve(430, 131, 480, 131, 480, 209, RED, 1.7, marker="ar"))
    b.append(T(490, 214, "回到开头 = 循环", 10.5, RED, "middle"))
    b.append(T(60, 272, "「循环」让几十行指令干出几百步的活——程序的杠杆由此而来。", 12, INK, "start"))
    b.append(T(60, 296, "洛夫莱斯的另一层远见：机器操作的是符号，符号不一定是数。", 12, TEAL, "start", "h"))
    out("f2410_program", 680, 320, b)


# ---------------- 三 步骤列表 ----------------
@reg
def f2411_algorithm():
    b = [title(56, 46, "什么是算法：五条底线", 18),
         sub(56, 66, "「有限步骤、每步明确」——听起来简单，卡住两千年。")]
    feats = [("有穷", "必须会停", TEAL), ("确定", "每步无歧义", RED),
             ("可行", "每步真能做", TEAL), ("输入", "从外部拿数", GOLD),
             ("输出", "给出结果", GOLD)]
    for i, (s1, s2, c) in enumerate(feats):
        x = 55 + i * 118
        b.append(rect(x, 96, 108, 84, CARD, c, 3, 1.4))
        b.append(T(x + 54, 126, s1, 15, c, "middle", "h"))
        b.append(T(x + 54, 154, s2, 10, INK2, "middle"))
    b.append(T(60, 216, "「有穷」最容易被漏：会停，也是一种设计——第四章会看到，", 12, INK, "start"))
    b.append(T(60, 240, "「会不会停」本身可以成为一个无解的问题。", 12, RED, "start"))
    b.append(T(60, 266, "菜谱不是算法，除非它精确到「谁执行都一样、并且一定会做完」。", 12, TEAL, "start", "h"))
    out("f2411_algorithm", 680, 290, b)


@reg
def f2412_flowchart():
    b = [title(56, 46, "三种积木：顺序、分支、循环", 18),
         sub(56, 66, "所有程序，不管多大，都由这三样搭成。")]
    b.append(rect(70, 96, 160, 60, CARD, TEAL, 3, 1.4))
    b.append(T(150, 122, "顺序", 14, TEAL, "middle", "h"))
    b.append(T(150, 142, "做完甲做乙", 10.5, INK2, "middle"))
    b.append(poly([(250, 106), (340, 126), (250, 146)], CARD, RED, 1.6))
    b.append(T(295, 130, "分支", 12, RED, "middle", "h"))
    b.append(T(295, 170, "看条件选路", 10.5, INK2, "middle"))
    b.append(rect(380, 96, 150, 60, CARD, GOLD, 3, 1.4))
    b.append(T(455, 122, "循环", 14, GOLD, "middle", "h"))
    b.append(T(455, 142, "满足条件再来一遍", 10.5, INK2, "middle"))
    b.append(curve(530, 126, 560, 126, 555, 90, GOLD, 1.7, marker="ar"))
    b.append(T(60, 206, "分支给程序「选择权」，循环给程序「体力」。", 12.5, INK, "start"))
    b.append(T(60, 232, "一道判断题：按成绩发等级，用哪两块积木？", 12, INK2, "start"))
    b.append(T(76, 256, "分支（各档判断）+ 顺序（依次比较）——循环用不上。", 11.5, TEAL, "start"))
    b.append(T(60, 284, "程序设计的第一课不是学语言，是学会用三块积木拼任务。", 12, RED, "start", "h"))
    out("f2412_flowchart", 680, 308, b)


@reg
def f2413_instruction():
    b = [title(56, 46, "指令周期：机器的呼吸", 18),
         sub(56, 66, "取指 → 译码 → 执行 → 取下一条。每秒几十亿次。")]
    steps = [(70, "取指", "按地址取指令", TEAL), (230, "译码", "弄清要干什么", RED),
             (390, "执行", "真去做", GOLD), (550, "下一条", "地址+1", TEAL)]
    for x, s1, s2, c in steps:
        b.append(rect(x, 96, 110, 70, CARD, c, 3, 1.4))
        b.append(T(x + 55, 124, s1, 14, c, "middle", "h"))
        b.append(T(x + 55, 148, s2, 10, INK2, "middle"))
    b.append(arrow(180, 131, 230, 131, INK2, 1.7))
    b.append(arrow(340, 131, 390, 131, INK2, 1.7))
    b.append(arrow(500, 131, 550, 131, INK2, 1.7))
    b.append(curve(605, 131, 640, 131, 630, 90, RED, 1.7, marker="ar"))
    b.append(T(60, 200, "机器不懂「意思」，只认步骤：译码是查表，执行是开关电路。", 12.5, INK, "start"))
    b.append(T(60, 226, "所谓「计算机的聪明」，全部来自三个词的循环：", 12, INK2, "start"))
    b.append(T(76, 250, "取——解码——做。每秒几十亿圈，圈圈不烦。", 12, RED, "start"))
    b.append(T(60, 280, "第四章的坏消息：这个循环永远不知道自己会不会停。", 11.5, GOLD, "start", "h"))
    out("f2413_instruction", 680, 304, b)


@reg
def f2414_complexity():
    b = [title(56, 46, "同样对，快慢天差地别", 18),
         sub(56, 66, "在一万个数里找一页：翻一页找法 vs 对半找法。")]
    rows = [["一页一页翻", "最坏一万次", "够用但慢"],
            ["对半翻（每次砍一半）", "最坏约十四次", "快出三个数量级"],
            ["冒号法（建索引）", "约一次", "先付建索引的钱"]]
    b.append(tbl(60, 92, ["办法", "最坏次数（一万条）", "评语"], rows, [180, 190, 200]))
    b.append(T(60, 262, "找法不同，答案相同——算法好坏与机器快慢是两回事：", 12.5, INK, "start"))
    b.append(T(76, 288, "慢算法跑在快机器上，还是慢；", 12, INK2, "start"))
    b.append(T(76, 312, "数据翻倍时，好算法长得慢，坏算法按倍数涨。", 12, INK2, "start"))
    b.append(T(60, 340, "第七章的软件工程与这一章合起来：先选对步骤，再谈机器。", 11.5, TEAL, "start", "h"))
    out("f2414_complexity", 680, 364, b)


# ---------------- 四 边界 ----------------
@reg
def f2415_turing():
    b = [title(56, 46, "一条纸带上的通用机器", 18),
         sub(56, 66, "图灵 1936 年的思想实验：最简单的机器，什么都算得了。")]
    b.append(rect(70, 110, 540, 44, SOFT, LINE, 3))
    cells = ["1", "0", "1", "□", "1", "□", "…"]
    for i, c in enumerate(cells):
        x = 90 + i * 75
        b.append(rect(x, 114, 62, 36, CARD, LINE, 2, 1.1))
        b.append(T(x + 31, 138, c, 12.5, INK, "middle", "h"))
    b.append(rect(255, 108, 70, 50, CARD, RED, 2.5, 1.5))
    b.append(T(290, 138, "读写头", 11.5, RED, "middle", "h"))
    b.append(T(60, 190, "规则只有三条：读当前格 → 按状态改写/移动 → 换状态。", 12.5, INK, "start"))
    b.append(T(60, 216, "惊人的结论：只要纸带够长，这台小机器能模拟任何计算——", 12.5, TEAL, "start"))
    b.append(T(76, 242, "包括你自己电脑里正在跑的一切。这叫「通用」。", 12, TEAL, "start"))
    b.append(T(60, 270, "通用性是双刃剑：能算一切，也就意味着它不挑任务的难度——", 12, INK2, "start"))
    b.append(T(76, 294, "难的任务它照样要老老实实一步步来。", 12, INK2, "start"))
    out("f2415_turing", 680, 318, b)


@reg
def f2416_halt():
    b = [title(56, 46, "停机问题：会停吗？问不出答案", 18),
         sub(56, 66, "图灵的反证：假设有个「判定器」，就能造出它注定失手的机器。")]
    b.append(rect(80, 96, 220, 70, CARD, TEAL, 3, 1.4))
    b.append(T(190, 122, "假设：判定器 H", 12.5, TEAL, "middle", "h"))
    b.append(T(190, 146, "给它程序 P，它答「会停/不停」", 10, INK2, "middle"))
    b.append(rect(380, 96, 220, 70, CARD, RED, 3, 1.4))
    b.append(T(490, 122, "构造捣乱机 Q", 12.5, RED, "middle", "h"))
    b.append(T(490, 146, "内部先问 H：P 停不停？再反着做", 10, INK2, "middle"))
    b.append(arrow(300, 131, 380, 131, INK2, 1.7))
    b.append(T(60, 196, "把 Q 自己喂给 Q：Q 停，则 Q 不停；Q 不停，则 Q 停——两头都矛盾。", 12.5, RED, "start", "h"))
    b.append(T(60, 222, "所以判定器不存在。「这程序会不会停」在原理上没有万能答案。", 12.5, INK, "start"))
    b.append(T(60, 248, "日常影子：你的电脑「转圈圈」时，没有程序能保证判断它是不是死了。", 12, TEAL, "start"))
    b.append(T(60, 274, "这不是技术不够——是逻辑证明了墙上没有门。", 12, GOLD, "start", "h"))
    out("f2416_halt", 680, 298, b)


@reg
def f2417_church():
    b = [title(56, 46, "丘奇-图灵论题：可计算的边界在哪", 18),
         sub(56, 66, "三条彼此独立的路，走到同一面墙前。")]
    cols = [("图灵机", "纸带+读写头", RED), ("λ 演算", "纯粹的替换规则", TEAL),
            ("递归函数", "从零自套娃", GOLD)]
    for i, (s1, s2, c) in enumerate(cols):
        x = 70 + i * 185
        b.append(rect(x, 92, 165, 84, CARD, c, 3, 1.4))
        b.append(T(x + 82, 120, s1, 13.5, c, "middle", "h"))
        b.append(T(x + 82, 148, s2, 10.5, INK2, "middle"))
    for i in range(2):
        b.append(arrow(235 + i * 185, 134, 255 + i * 185, 134, INK3, 1.6))
    b.append(rect(70, 196, 540, 54, SOFT, GOLD, 3, 1.4))
    b.append(T(340, 218, "三者算出的东西一模一样 → 「可计算」有了一个稳固的定义", 12, GOLD, "middle", "h"))
    b.append(T(340, 238, "论题：一切「机械可算」的，都不越过这条线", 11.5, INK2, "middle"))
    b.append(T(60, 282, "论题不是定理（「机械可算」没有形式定义），但三路同归让学界服气。", 12, INK2, "start"))
    b.append(T(60, 308, "墙内是全部计算机科学；墙外是这门学科永远的谦逊。", 12, RED, "start", "h"))
    out("f2417_church", 680, 332, b)


@reg
def f2418_bounds():
    b = [title(56, 46, "边界地图：三块领土", 18),
         sub(56, 66, "可计算的、算得慢的、原理上算不出的。")]
    b.append(rect(60, 96, 180, 140, CARD, TEAL, 3, 1.4))
    b.append(T(150, 124, "可计算·也快", 12.5, TEAL, "middle", "h"))
    for i, s in enumerate(["加减乘除", "排序、检索", "日常软件的领地"]):
        b.append(T(74, 152 + i * 26, "· " + s, 10.5, INK2, "start"))
    b.append(rect(250, 96, 180, 140, CARD, GOLD, 3, 1.4))
    b.append(T(340, 124, "可计算·太慢", 12.5, GOLD, "middle", "h"))
    for i, s in enumerate(["许多调度难题", "数据一大就爆炸", "只能近似或折中"]):
        b.append(T(264, 152 + i * 26, "· " + s, 10.5, INK2, "start"))
    b.append(rect(440, 96, 180, 140, CARD, RED, 3, 1.4))
    b.append(T(530, 124, "原理不可算", 12.5, RED, "middle", "h"))
    for i, s in enumerate(["停机问题", "某些证明问题", "再快的机器也没用"]):
        b.append(T(454, 152 + i * 26, "· " + s, 10.5, INK2, "start"))
    b.append(T(60, 272, "「越强的机器越聪明」只对到第一格边界为止；", 12.5, INK, "start"))
    b.append(T(60, 298, "第二格是工程学的主战场（快与准的折中），第三格是逻辑的墙。", 12.5, INK, "start"))
    b.append(T(60, 324, "第七册的「尺子」在这里的版本：知道墙在哪，才不浪费子弹。", 11.5, TEAL, "start", "h"))
    out("f2418_bounds", 680, 348, b)


# ---------------- 五 芯片 ----------------
@reg
def f2419_relay():
    b = [title(56, 46, "开关：计算机的第一个字", 18),
         sub(56, 66, "通电=1，断电=0——一切计算从「开与关」开始。")]
    b.append(rect(80, 96, 240, 120, CARD, TEAL, 3, 1.4))
    b.append(T(200, 122, "继电器（1930s）", 13, TEAL, "middle", "h"))
    for i, s in enumerate(["电磁铁拉一个开关", "每秒几到几十次", "声音哗啦如织布机"]):
        b.append(T(94, 150 + i * 24, "· " + s, 10.5, INK2, "start"))
    b.append(rect(360, 96, 240, 120, CARD, RED, 3, 1.4))
    b.append(T(480, 122, "真空管→晶体管", 13, RED, "middle", "h"))
    for i, s in enumerate(["真空管：每秒上万次，怕热", "晶体管：无灯丝、更小更稳", "每秒亿万次"]):
        b.append(T(374, 150 + i * 24, "· " + s, 10.5, INK2, "start"))
    b.append(T(60, 250, "换的不是原理，是开关的「手感」：越快、越小、越省电。", 12.5, INK, "start"))
    b.append(T(60, 276, "楚泽的客厅机器与今天的手机，隔了八十年、八十亿倍速度——", 12, INK2, "start"))
    b.append(T(60, 300, "中间的每一步，都只是把「开关」做得更好。", 12, TEAL, "start", "h"))
    out("f2419_relay", 680, 324, b)


@reg
def f2420_boolean():
    b = [title(56, 46, "布尔的三块积木：与、或、非", 18),
         sub(56, 66, "逻辑运算变成电路——推理第一次上了机器。")]
    gates = [("与", "两个都通才通", RED), ("或", "有一个通就通", TEAL), ("非", "反着来", GOLD)]
    for i, (s1, s2, c) in enumerate(gates):
        x = 80 + i * 190
        b.append(rect(x, 96, 160, 90, CARD, c, 3, 1.4))
        b.append(T(x + 80, 126, s1, 16, c, "middle", "h"))
        b.append(T(x + 80, 154, s2, 11, INK2, "middle"))
        b.append(T(x + 80, 176, "1/0 进出", 9.5, INK3, "middle"))
    b.append(T(60, 226, "布尔 1854 年把逻辑写成代数；八十年后，开关电路恰好说这门语言。", 12, INK, "start"))
    b.append(T(60, 252, "加法器 = 一堆「与或非」的组合；乘法 = 加法的循环……", 12, INK2, "start"))
    b.append(T(60, 278, "整台计算机 = 开关的逻辑大厦。数学先到场，机器后到来。", 12.5, TEAL, "start", "h"))
    out("f2420_boolean", 680, 302, b)


@reg
def f2421_ic():
    b = [title(56, 46, "集成电路：把一张电路图刻进硅", 18),
         sub(56, 66, "1958—1959：基尔比与诺伊斯，两条路汇成一个产业。")]
    b.append(rect(70, 96, 180, 110, CARD, GOLD, 3, 1.4))
    b.append(T(160, 122, "手工连线时代", 12.5, GOLD, "middle", "h"))
    for i, s in enumerate(["晶体管一个个焊", "接线是故障之源", "复杂度有上限"]):
        b.append(T(84, 150 + i * 24, "· " + s, 10.5, INK2, "start"))
    b.append(rect(280, 96, 180, 110, CARD, RED, 3, 1.4))
    b.append(T(370, 122, "集成电路", 12.5, RED, "middle", "h"))
    for i, s in enumerate(["电路整体刻在一块", "光刻像「印刷电路」", "复杂度解放"]):
        b.append(T(294, 150 + i * 24, "· " + s, 10.5, INK2, "start"))
    b.append(rect(490, 96, 140, 110, CARD, TEAL, 3, 1.4))
    b.append(T(560, 122, "越刻越小", 12.5, TEAL, "middle", "h"))
    for i, s in enumerate(["同面积塞更多", "更快、更省电", "摩尔记录节奏"]):
        b.append(T(504, 150 + i * 24, "· " + s, 10.5, INK2, "start"))
    b.append(arrow(250, 151, 280, 151, INK2, 1.7))
    b.append(arrow(460, 151, 490, 151, INK2, 1.7))
    b.append(T(60, 240, "摩尔在 1965 年记下一条经验曲线：单位面积的元件数逐年翻倍——", 12, INK, "start"))
    b.append(T(60, 266, "后来叫「摩尔定律」。它不是物理定律，是产业自我实现的预言：", 12, INK2, "start"))
    b.append(T(60, 292, "整个行业照着它排工期。直到物理极限慢慢逼近，节奏才开始松动。", 12, INK2, "start"))
    out("f2421_ic", 680, 316, b)


@reg
def f2422_scale():
    b = [title(56, 46, "尺度对照：房间到指甲盖", 18),
         sub(56, 66, "同为「通用计算机」，八十年的体积坐标。")]
    items = [("1941 继电器机器", "一间客厅", RED), ("1945 电子管机器", "一间大教室", RED),
             ("1960s 主机", "一排铁柜", GOLD), ("1970s 微处理器", "一块指甲盖", TEAL),
             ("今天手机芯片", "指甲盖上的指甲", TEAL)]
    for i, (nm, sz, c) in enumerate(items):
        x = 60 + i * 125
        b.append(rect(x, 96, 112, 96, CARD, c, 3, 1.4))
        b.append(T(x + 56, 122, nm.split()[0], 11, INK, "middle", "h"))
        b.append(T(x + 56, 146, nm.split()[1] if len(nm.split()) > 1 else "", 9.5, INK2, "middle"))
        b.append(T(x + 56, 172, sz, 10, c, "middle"))
    b.append(T(60, 232, "体积缩小的每一格，都来自第五章的两件事：开关更小、连线更短。", 12.5, INK, "start"))
    b.append(T(60, 258, "而能力没有变大——还是那台「什么都能算」的通用机器。", 12.5, RED, "start", "h"))
    b.append(T(60, 284, "变的只是它离你越来越近：从机房，到桌面，到口袋。", 12, TEAL, "start"))
    out("f2422_scale", 680, 308, b)


# ---------------- 六 记忆 ----------------
@reg
def f2423_memory():
    b = [title(56, 46, "记忆的梯子：快、大、便宜选两样", 18),
         sub(56, 66, "离处理器越近越快越小越贵——计算机的分层账本。")]
    levels = [("寄存器", "几十个", "飞快", TEAL), ("缓存", "几百万个", "很快", TEAL),
              ("内存", "几十亿个", "快", GOLD), ("硬盘", "万亿个", "慢但大", RED)]
    for i, (s1, s2, s3, c) in enumerate(levels):
        x = 60 + i * 148
        b.append(rect(x, 96, 132, 90, CARD, c, 3, 1.4))
        b.append(T(x + 66, 124, s1, 13.5, c, "middle", "h"))
        b.append(T(x + 66, 148, s2, 10.5, INK2, "middle"))
        b.append(T(x + 66, 170, s3, 10.5, INK3, "middle"))
    b.append(T(60, 220, "为什么分层？因为快、大、便宜三样不可兼得——要么分层，要么破产。", 12.5, INK, "start"))
    b.append(T(60, 246, "分层能成立，靠的是局部性：刚用过的东西，多半马上还会用。", 12, INK2, "start"))
    b.append(T(60, 272, "你在硬盘上找文件，机器会顺手把邻居也搬进快层——赌的就是这个。", 12, TEAL, "start", "h"))
    out("f2423_memory", 680, 296, b)


@reg
def f2424_ascii():
    b = [title(56, 46, "给每个字发一个号", 18),
         sub(56, 66, "从一百多个号到十万个号：文字的编号战争。")]
    rows = [["早期英文编号表", "约 128 个号", "英文字母+符号"],
            ["各国自建编号表", "各一套，互不兼容", "「乱码」时代"],
            ["统一编号表", "十万个号，覆盖古今文字", "一套编号走天下"]]
    b.append(tbl(60, 92, ["阶段", "规模", "特点"], rows, [190, 200, 180]))
    b.append(T(60, 262, "编号表是文化的宪法：哪个字有号、排在哪，都是决定。", 12.5, INK, "start"))
    b.append(T(60, 288, "汉字浩繁，一套表装不下全部——印刷排版系统曾是难题，", 12, INK2, "start"))
    b.append(T(76, 312, "王选用压缩与激光照排，让汉字坦然住进了数字世界。", 12, TEAL, "start"))
    b.append(T(60, 340, "今天你打的每个字背后都是一个号码——文字已经数字化两百年了。", 12, RED, "start", "h"))
    out("f2424_ascii", 680, 364, b)


@reg
def f2425_parity():
    b = [title(56, 46, "记忆会出错：查错与纠错", 18),
         sub(56, 66, "加一位「盯着」的位，错误就藏不住。")]
    b.append(rect(70, 96, 270, 120, CARD, TEAL, 3, 1.4))
    b.append(T(205, 122, "奇偶校验：查错", 13, TEAL, "middle", "h"))
    for i, s in enumerate(["数据位旁加一位", "让 1 的总数凑成奇/偶", "错一位立刻现形"]):
        b.append(T(84, 150 + i * 24, "· " + s, 10.5, INK2, "start"))
    b.append(rect(370, 96, 240, 120, CARD, RED, 3, 1.4))
    b.append(T(490, 122, "纠错码：改错", 13, RED, "middle", "h"))
    for i, s in enumerate(["多派几位「侦探」", "不只发现，还能定位", "错几位也能算回来"]):
        b.append(T(384, 150 + i * 24, "· " + s, 10.5, INK2, "start"))
    b.append(T(60, 250, "深海光缆、太空探测器、你手里的硬盘——全靠这些侦探位。", 12.5, INK, "start"))
    b.append(T(60, 276, "信息论给出上限：任何物理存储都要拿一部分容量交「保险费」。", 12, TEAL, "start", "h"))
    b.append(T(60, 300, "可靠性不是免费的——第八章为你算这笔账。", 11.5, INK3, "start"))
    out("f2425_parity", 680, 324, b)


@reg
def f2426_tradeoff():
    b = [title(56, 46, "存储的三角：快、大、便宜", 18),
         sub(56, 66, "三样最多拿两样——第三章的「不可能三角」亲戚。")]
    b.append(poly([(340, 90), (470, 250), (210, 250)], SOFT, LINE, 2))
    for x, y, s, c in [(340, 78, "快", RED), (480, 262, "大", TEAL), (200, 262, "便宜", GOLD)]:
        b.append(T(x, y, s, 15, c, "middle", "h"))
    for x, y, s in [(300, 150, "缓存"), (395, 150, "内存"), (340, 226, "硬盘")]:
        b.append(dot(x, y, 6, CARD, INK2, 0))
        b.append(T(x + 14, y + 4, s, 10.5, INK2, "start"))
    b.append(T(60, 306, "机器不能违反这个三角，但可以把三角做成梯子（分层），", 12.5, INK, "start"))
    b.append(T(60, 330, "再用「局部性」当电梯——用最少的钱，搭出接近「又快又大」的体验。", 12.5, TEAL, "start"))
    b.append(T(60, 356, "工程学的美德在此：不是消除约束，是把约束变成设计。", 12, GOLD, "start", "h"))
    out("f2426_tradeoff", 680, 380, b)


# ---------------- 七 软件 ----------------
@reg
def f2427_layers():
    b = [title(56, 46, "分层的塔：谁在替你管硬件", 18),
         sub(56, 66, "从电流到你点的一下，中间隔着五层翻译。")]
    layers = [("硬件", "开关与电路", RED), ("内核", "管内存、任务、文件", TEAL),
              ("运行环境", "给你的程序提供养分", GOLD), ("应用", "你看见的部分", TEAL),
              ("你", "点一下", RED)]
    for i, (s1, s2, c) in enumerate(layers):
        y = 96 + i * 52
        w = 560 - i * 40
        b.append(rect(60 + (560 - w) / 2, y, w, 42, CARD, c, 3, 1.3))
        b.append(T(340, y + 27, s1 + " ｜ " + s2, 12, c, "middle", "h"))
    for i in range(4):
        b.append(arrow(340, 96 + i * 52 + 42, 340, 96 + (i + 1) * 52, INK3, 1.4))
    b.append(T(60, 372, "每一层只跟邻居说话——下层不必懂上层，上层不必懂下层。", 12.5, INK, "start"))
    b.append(T(60, 396, "分层是计算机工程的第二美德（第一是抽象）：复杂被切薄了。", 12, TEAL, "start", "h"))
    out("f2427_layers", 680, 420, b)


@reg
def f2428_os():
    b = [title(56, 46, "操作系统的三份工作", 18),
         sub(56, 66, "它不生产快乐，只负责公平、安全与秩序。")]
    jobs = [("调度", "几十个程序抢一颗芯，排班表", TEAL), ("内存管理", "谁住哪、满了怎么办", RED),
             ("文件", "硬盘上的名字与抽屉", GOLD)]
    for i, (s1, s2, c) in enumerate(jobs):
        x = 60 + i * 195
        b.append(rect(x, 96, 175, 110, CARD, c, 3, 1.4))
        b.append(T(x + 87, 126, s1, 14, c, "middle", "h"))
        for k, seg in enumerate(wrap(s2, 14)[:2]):
            b.append(T(x + 87, 156 + k * 22, seg, 10.5, INK2, "middle"))
    b.append(T(60, 244, "调度最妙：一颗芯「同时」跑几十个程序，其实是飞速轮换——", 12.5, INK, "start"))
    b.append(T(60, 270, "每个程序都以为自己独占机器，这是操作系统的善意谎言。", 12.5, TEAL, "start"))
    b.append(T(60, 296, "Unix 一句口诀：每个工具只做一件事，做好它——简洁能繁衍。", 12, INK2, "start"))
    out("f2428_os", 680, 320, b)


@reg
def f2429_abstraction():
    b = [title(56, 46, "抽象：把细节关进盒子", 18),
         sub(56, 66, "会用「按钮」，不必懂「电路」——接口就是承诺。")]
    b.append(rect(80, 96, 500, 60, CARD, RED, 3, 1.5))
    b.append(T(330, 122, "接口：我承诺「按我，就有灯」", 13.5, RED, "middle", "h"))
    b.append(T(330, 142, "（怎么亮的，是我的事）", 10.5, INK3, "middle"))
    b.append(rect(80, 176, 500, 60, CARD, TEAL, 3, 1.4))
    b.append(T(330, 202, "实现：开关→电路→发光元件", 12.5, TEAL, "middle"))
    b.append(T(330, 222, "换任何一种实现，承诺不变", 10.5, INK3, "middle"))
    b.append(T(60, 272, "利斯科夫的替换原则给「承诺」立了法：换实现，不能骗调用者。", 12.5, INK, "start"))
    b.append(T(60, 298, "佩尔把它立成工程判据：把「可能变的决策」藏进模块——", 12.5, TEAL, "start"))
    b.append(T(60, 324, "于是变化被关在盒子里，不再传染全城。", 12.5, TEAL, "start", "h"))
    out("f2429_abstraction", 680, 348, b)


@reg
def f2430_reuse():
    b = [title(56, 46, "复用的谱系：从函数到生态", 18),
         sub(56, 66, "写一次，用一万次——软件产业的地基。")]
    rows = [["函数", "一段可反复调用的步骤", "1950s"],
            ["函数库", "成套的工具箱", "1950s—60s"],
            ["操作系统服务", "系统替你干的杂活", "1960s—70s"],
            ["应用与生态", "别人写好的一切", "1980s—今天"]]
    b.append(tbl(60, 92, ["层级", "内容", "时代"], rows, [170, 260, 140]))
    b.append(T(60, 236, "复用的对手是「重复发明轮子」；复用的盟友是「标准化接口」。", 12.5, INK, "start"))
    b.append(T(60, 252, "软件的历史，一半是写代码，一半是让别人不用再写这段代码——", 12.5, INK2, "start"))
    b.append(T(60, 278, "维尔特的简洁律、里奇的便携性，都是为「被复用」服务的。", 12, TEAL, "start"))
    b.append(T(60, 304, "复用也养出了新问题：别人写的代码有错怎么办？第八章接手。", 12, GOLD, "start", "h"))
    out("f2430_reuse", 680, 338, b)


# ---------------- 八 可靠性 ----------------
@reg
def f2431_bugs():
    b = [title(56, 46, "错的种类：从手误到设计", 18),
         sub(56, 66, "威尔克斯 1949 年就预言：调试将占据一生。")]
    rows = [["笔误型", "打错一个字", "机器当场拒绝，容易抓"],
            ["边界型", "恰好差一（第 0 个/最后一个）", "常态潜伏，偶尔发作"],
            ["逻辑型", "步骤本身想岔了", "程序照跑，答案错了"],
            ["并发型", "两件事抢一样东西", "时有时无，最难抓"]]
    b.append(tbl(60, 92, ["种类", "长什么样", "难缠程度"], rows, [130, 250, 190]))
    b.append(T(60, 240, "「并发」值得单独记住：单看每一步都对，合起来就是错——", 12.5, INK, "start"))
    b.append(T(60, 266, "因为它取决于谁先谁后，而顺序每天不同。", 12.5, RED, "start"))
    b.append(T(60, 292, "软件的错不改硬件，改「想法」——所以调试是思维手术。", 12, TEAL, "start", "h"))
    out("f2431_bugs", 680, 316, b)


@reg
def f2432_testing():
    b = [title(56, 46, "测试：证明「会错」容易，证明「不会错」难", 18),
         sub(56, 66, "测试像探照灯——照过的地方亮，没照过的地方未知。")]
    b.append(rect(70, 96, 540, 110, SOFT, LINE, 4))
    b.append(dot(160, 151, 26, CARD, TEAL, 0)); b.append(T(160, 155, "单件", 10.5, TEAL, "middle", "h"))
    b.append(dot(340, 151, 40, CARD, GOLD, 0)); b.append(T(340, 155, "组合", 11, GOLD, "middle", "h"))
    b.append(dot(520, 151, 52, CARD, RED, 0)); b.append(T(520, 155, "真实世界", 11, RED, "middle", "h"))
    b.append(T(340, 222, "测试金字塔：底层大量小测试，顶层少量真实演练", 12, INK2, "middle"))
    b.append(T(60, 262, "德谟克利特式的清醒：测试只能证明有错，不能证明无错。", 12.5, INK, "start"))
    b.append(T(60, 288, "所以关键系统靠的是「错了也不塌」（下一节），不是「不错」。", 12.5, TEAL, "start", "h"))
    out("f2432_testing", 680, 312, b)


@reg
def f2433_redundancy():
    b = [title(56, 46, "冗余：错了也不塌", 18),
         sub(56, 66, "备份、多数表决、优雅降级——可靠性的三板斧。")]
    tools = [("备份", "重要东西存两份", TEAL), ("多数表决", "三台机器投票", RED),
             ("优雅降级", "坏一路，关一路，保基本", GOLD)]
    for i, (s1, s2, c) in enumerate(tools):
        x = 60 + i * 195
        b.append(rect(x, 96, 175, 100, CARD, c, 3, 1.4))
        b.append(T(x + 87, 126, s1, 14, c, "middle", "h"))
        for k, seg in enumerate(wrap(s2, 13)[:2]):
            b.append(T(x + 87, 156 + k * 22, seg, 10.5, INK2, "middle"))
    b.append(T(60, 234, "飞机与航天器的哲学：假设部件会坏，设计「坏了也活着」。", 12.5, INK, "start"))
    b.append(T(60, 260, "兰迪斯说过证券法不承诺看清未来——可靠性同款：不承诺不错，", 12, INK2, "start"))
    b.append(T(60, 286, "承诺错了有人知道、知道有人处理、处理不会更糟。", 12.5, TEAL, "start", "h"))
    out("f2433_redundancy", 680, 310, b)


@reg
def f2434_ariane():
    b = [title(56, 46, "一节代码的事故：1996 年的火箭", 18),
         sub(56, 66, "旧机器上「正常」的换算，搬进新机器成了致命一步。")]
    b.append(rect(70, 96, 540, 120, SOFT, LINE, 4))
    for i, s in enumerate(["一枚火箭首飞 37 秒后自毁——损失来自一次数字溢出；",
                           "出事的代码从旧型号直接搬来：旧机器的数值永远用不到那个量级，",
                           "新机器飞得更快，数值超出了八位预算——第六章的溢出，写在天空上。"]):
        b.append(T(90, 128 + i * 26, s, 11.5, INK2, "start"))
    b.append(T(60, 248, "事故报告的三条结论值得背下来：", 12.5, INK, "start"))
    b.append(T(76, 274, "一、复用代码必须重验环境；二、溢出要有预案；三、装了监控却没装「救车」。", 12, INK2, "start"))
    b.append(T(60, 302, "「算得快就一定对吗」的答案是：算得越快，错得越快——", 12.5, RED, "start", "h"))
    b.append(T(60, 328, "可靠性不是附录，是设计的一部分。", 12.5, RED, "start", "h"))
    out("f2434_ariane", 680, 352, b)


# ---------------- 尾 ----------------
@reg
def f2435_give():
    b = [title(56, 48, "计算机上能给你的，和你别向它要的", 17)]
    b.append(rect(60, 80, 280, 170, CARD, TEAL, 3, 1.4))
    b.append(T(200, 106, "可以带走", 13.5, TEAL, "middle", "h"))
    for i, s in enumerate(["表示→步骤→执行→边界", "三块积木看懂一切程序", "三块领土：快、慢、不可算", "分层的塔与抽象的盒", "可靠性的三板斧"]):
        b.append(T(74, 136 + i * 26, "· " + s, 11.5, INK2, "start"))
    b.append(rect(370, 80, 280, 170, CARD, RED, 3, 1.4))
    b.append(T(510, 106, "别向它要", 13.5, RED, "middle", "h"))
    for i, s in enumerate(["「机器懂我」的错觉", "万能的银弹", "没有代价的可靠性", "没有边界的万能", "对机器的道德想象"]):
        b.append(T(384, 136 + i * 26, "· " + s, 11.5, INK2, "start"))
    b.append(T(60, 286, "一台机器什么都能算——因为它什么都不知道。", 12.5, INK, "start"))
    b.append(T(60, 310, "把「什么都能算」与「什么都懂」分开，是这本书最重要的一课。", 12.5, GOLD, "start", "h"))
    out("f2435_give", 680, 332, b)


@reg
def f2436_chrono():
    b = [title(56, 48, "三百年，十六个坐标", 17),
         sub(56, 66, "从齿轮到芯片——每一格都在把「人肉」搬进「机器」。")]
    ax, step = axish(80, 150, 620, ["1673", "1837", "1890", "1941", "1945", "1948", "1958", "1969"])
    ups = [("莱布尼茨计算器", True), ("分析机", False), ("打孔制表", True),
           ("Z3", False), ("ENIAC", True), ("曼彻斯特宝宝", False), ("集成电路", True), ("Unix", False)]
    for i, (s, up) in enumerate(ups):
        x = 80 + i * step
        b.append(dot(x, 150, 4, PAPER, RED if up else TEAL, 1.6))
        b.append(T(x, 128 if up else 176, s, 9, RED if up else TEAL, "middle", "h"))
    for i, s in enumerate(["1936 图灵机", "1952 编译器", "1968 结构化", "1972 C"]):
        b.append(T(120 + i * 140, 216, s, 9.5, GOLD, "middle", "h"))
    b.append(T(80, 240, "金色的是软件线：硬件造身体，软件造习惯。", 11, INK2, "start"))
    b.append(T(80, 260, "轴上间隔不等比：越近，事件越密。", 10.5, INK3, "start"))
    out("f2436_chrono", 680, 284, b)


if __name__ == "__main__":
    for f in FNS:
        f()
    print("共 %d 张" % len(FNS))
