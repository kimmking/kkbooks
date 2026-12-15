# -*- coding: utf-8 -*-
"""figs_stat2.py — 统计下卷《样本凭什么代表总体？》全部插图（f3701—f3736）"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import svgkit as _sk
from svgkit import svg, T, line, arrow, curve, box, chip, dot, title, sub, axis, badge

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "stat2-kids", "assets")
os.makedirs(A, exist_ok=True)

PAPER = "#f5f1e6"
INK = "#201c18"; INK2 = "#4a443c"; INK3 = "#8b8272"
RED = "#8a3a24"; TEAL = "#2c4f5a"; GOLD = "#a67f28"
LINE = "#d9d0bd"; CARD = "#fdfbf3"; SOFT = "#eee7d6"
CMAP = {"red": RED, "teal": TEAL, "gold": GOLD, "ink2": INK2, "ink": INK, "ink3": INK3}

_sk.PAPER, _sk.INK, _sk.INK2, _sk.INK3 = PAPER, INK, INK2, INK3
_sk.RED, _sk.TEAL, _sk.GOLD, _sk.LINE, _sk.CARD = RED, TEAL, GOLD, LINE, CARD
_sk.STYLE = ('<style>text{font-family:"PingFang SC","Noto Sans SC",system-ui,sans-serif;fill:%s}'
             '.serif{font-family:"Songti SC","Noto Serif SC",serif}'
             '</style>' % INK)

FNS = []
def reg(fn):
    FNS.append(fn); return fn

def out(name, w, h, body):
    open(os.path.join(A, name + ".svg"), "w", encoding="utf-8").write(svg(w, h, body))


@reg
def f3701():
    b = [title(56, 40, "全书一条线", 17),
         sub(56, 62, "抽样 → 对照 → 观察 → 预测 → 更新 → 画图 → 伦理 → 沿革")]
    row1 = ["抽样", "对照", "观察", "预测"]
    row2 = ["更新", "画图", "伦理", "沿革"]
    cols = [CMAP["red"], CMAP["teal"], CMAP["red"], CMAP["teal"]]
    cols2 = [CMAP["gold"], CMAP["gold"], CMAP["teal"], CMAP["gold"]]
    for i in range(4):
        x = 56 + i * 152
        b.append(box(x, 96, 130, 44, [row1[i]], CARD, cols[i], cols[i], tsize=13))
        b.append(box(x, 156, 130, 44, [row2[i]], CARD, cols2[i], cols2[i], tsize=13))
    for y in (118, 178):
        for i in range(3):
            x = 56 + i * 152 + 130
            b.append(arrow(x + 2, y, x + 20, y, INK3, 1.5))
    b.append(arrow(577, 140, 577, 154, INK3, 1.5))
    b.append(T(340, 240, "八种收集证据的套路，每种自带软肋", 12, INK3))
    out("f3701", 680, 276, b)


@reg
def f3702():
    b = [title(56, 40, "三条线的分工", 17),
         sub(56, 62, "红·证 管证据从哪来 · 蓝·试 管证据怎么验 · 金·偏 管证据怎么动与怎么画")]
    b.append(box(56, 96, 176, 104, ["红 · 证", "抽样 · 观察", "证据从哪来"],
                 CARD, CMAP["red"], CMAP["red"], tsize=13, bsize=11))
    b.append(box(252, 96, 176, 104, ["蓝 · 试", "对照 · 预测 · 伦理", "证据怎么验"],
                 CARD, CMAP["teal"], CMAP["teal"], tsize=13, bsize=11))
    b.append(box(448, 96, 176, 104, ["金 · 偏", "贝叶斯 · 画图 · 沿革", "证据怎么动与怎么画"],
                 CARD, CMAP["gold"], CMAP["gold"], tsize=13, bsize=11))
    out("f3702", 680, 256, b)


@reg
def f3703():
    b = [title(56, 40, "抽水的三种抽法", 17),
         sub(56, 62, "简单随机 · 分层 · 整群——再加权，把抽偏的拉回来")]
    b.append(box(56, 96, 256, 56, ["简单随机", "抽签——每人机会均等"], CARD, CMAP["red"], CMAP["red"], tsize=13, bsize=11))
    b.append(box(368, 96, 256, 56, ["分层", "先分群，再在群内抽"], CARD, CMAP["teal"], CMAP["teal"], tsize=13, bsize=11))
    b.append(box(56, 168, 256, 56, ["整群", "抽群——整个村、整个班"], CARD, CMAP["red"], CMAP["red"], tsize=13, bsize=11))
    b.append(box(368, 168, 256, 56, ["加权", "抽得少的，权重调高"], CARD, CMAP["teal"], CMAP["teal"], tsize=13, bsize=11))
    out("f3703", 680, 276, b)


@reg
def f3704():
    b = [title(56, 40, "随机化干了什么", 17),
         sub(56, 62, "它不挑人——它挑比例")]
    b.append(T(64, 92, "总体 · 一半红一半蓝", 12, INK2, "start"))
    for j in range(4):
        for i in range(5):
            c = RED if j < 2 else TEAL
            b.append(dot(64 + i * 26, 108 + j * 26, 7, c))
    b.append(arrow(212, 143, 398, 143, INK3, 1.6))
    b.append(T(305, 131, "随机抽 6 人", 11, INK3))
    b.append(T(436, 92, "样本 · 6 人", 12, INK2, "start"))
    for j in range(2):
        for i in range(3):
            c = RED if j == 0 else TEAL
            b.append(dot(440 + i * 30, 120 + j * 30, 8, c))
    b.append(T(340, 236, "随机化不挑人——挑的是比例", 12, INK3))
    out("f3704", 680, 276, b)


@reg
def f3705():
    b = [title(56, 40, "分层与加权", 17),
         sub(56, 62, "样本过度代表了一群——加权把它拉回总体比例")]
    b.append(T(90, 88, "A 群", 11, RED, "start"))
    b.append(T(134, 88, "B 群", 11, TEAL, "start"))
    panels = [(90, 66, 44, "总体 · 60/40"), (300, 55, 55, "样本 · 50/50"), (510, 66, 44, "加权后 · 60/40")]
    for x, ha, hb, lab in panels:
        b.append('<rect x="%d" y="100" width="110" height="%d" rx="2" fill="%s" fill-opacity=".78" stroke="%s" stroke-width="1.1"/>' % (x, ha, RED, LINE))
        b.append('<rect x="%d" y="%d" width="110" height="%d" rx="2" fill="%s" fill-opacity=".78" stroke="%s" stroke-width="1.1"/>' % (x, 100 + ha, hb, TEAL, LINE))
        b.append(T(x + 55, 232, lab, 11, INK3))
    b.append(arrow(205, 155, 295, 155, INK3, 1.5))
    b.append(T(250, 143, "过度代表", 10.5, INK3))
    b.append(arrow(415, 155, 505, 155, INK3, 1.5))
    b.append(T(460, 143, "重新加权", 10.5, INK3))
    out("f3705", 680, 276, b)


@reg
def f3706():
    b = [title(56, 40, "样本量的平方根律", 17),
         sub(56, 62, "精度翻倍，样本翻四倍——精确是昂贵的")]
    b.append(axis(80, 200, 600, ticks=[140, 280, 420, 560], labels=["100", "400", "1600", "6400"]))
    b.append(curve(140, 110, 350, 150, 560, 178, TEAL, 2.4))
    pts = [(140, 110, "±10%"), (280, 138, "±5%"), (420, 158, "±2.5%"), (560, 172, "±1.25%")]
    for x, y, lab in pts:
        b.append(dot(x, y, 4, TEAL))
        b.append(T(x, y - 12, lab, 11, INK2))
    b.append(T(340, 244, "误差 ∝ 1/√n——样本翻四倍，误差才砍半", 11.5, INK3))
    out("f3706", 680, 256, b)


@reg
def f3707():
    b = [title(56, 40, "随机对照试验的流程", 17),
         sub(56, 62, "随机化抹平第三变量——组间差异只能来自干预")]
    b.append(box(56, 104, 130, 48, ["受试者", "两千人"], CARD, CMAP["ink2"], CMAP["ink2"], tsize=13, bsize=10.5))
    b.append(box(226, 104, 120, 48, ["随机化", "抛硬币"], CARD, CMAP["gold"], CMAP["gold"], tsize=13, bsize=10.5))
    b.append(box(400, 72, 190, 44, ["处理组", "千人 · 给药"], CARD, CMAP["teal"], CMAP["teal"], tsize=13, bsize=10.5))
    b.append(box(400, 136, 190, 44, ["对照组", "千人 · 安慰剂"], CARD, CMAP["ink2"], CMAP["ink2"], tsize=13, bsize=10.5))
    b.append(arrow(188, 128, 224, 128, INK3, 1.6))
    b.append(arrow(348, 118, 398, 96, INK3, 1.6))
    b.append(arrow(348, 138, 398, 158, INK3, 1.6))
    b.append(box(56, 206, 534, 48, ["比较结果之差", "随机化抹平第三变量——差异只能来自干预"], CARD, CMAP["red"], CMAP["red"], tsize=13, bsize=10.5))
    out("f3707", 680, 276, b)


@reg
def f3708():
    b = [title(56, 40, "眼罩与安慰剂", 17),
         sub(56, 62, "知道自己在被治疗，也会改变结果——眼罩保护的是比较")]
    b.append(box(56, 96, 200, 76, ["单盲", "受试者不知道自己分在哪组"], CARD, CMAP["teal"], CMAP["teal"], tsize=13, bsize=10.5))
    b.append(box(268, 96, 200, 76, ["双盲", "受试者与评估者都不知道"], CARD, CMAP["teal"], CMAP["teal"], tsize=13, bsize=10.5))
    b.append(box(480, 96, 200, 76, ["安慰剂对照", "糖片——眼罩的锚点"], CARD, CMAP["gold"], CMAP["gold"], tsize=13, bsize=10.5))
    b.append(T(340, 202, "眼罩保护的不是人，是「比较」本身", 11.5, INK3))
    out("f3708", 680, 224, b)


@reg
def f3709():
    b = [title(56, 40, "林德的 1747", 17),
         sub(56, 62, "十二个水手，六种饮食——只有柑橘赢了")]
    cells = [("柑橘 · 柠檬", "六天痊愈", GOLD), ("苹果酒", "部分见效", TEAL), ("硫酸", "无变化", INK2),
             ("醋", "无变化", INK2), ("海水", "无变化", INK2), ("萝卜籽膏", "略见效", INK2)]
    for i, (name, res, col) in enumerate(cells):
        x = 56 + (i % 3) * 194
        y = 96 + (i // 3) * 72
        b.append(box(x, y, 180, 56, [name, res], CARD, col, col, tsize=12.5, bsize=10.5))
    b.append(T(340, 252, "同一种病，同一条船——只有饮食不同", 11.5, INK3))
    out("f3709", 680, 276, b)


@reg
def f3710():
    b = [title(56, 40, "观察研究为什么需要对照", 17),
         sub(56, 62, "病人走进不同的医院 · 选择治疗的人本来就不一样")]
    b.append(box(56, 96, 270, 76, ["选择偏差", "病人走进不同的医院——样本不是随机的"], CARD, CMAP["red"], CMAP["red"], tsize=13, bsize=10.5))
    b.append(box(354, 96, 270, 76, ["混杂", "选治疗的人，本来就和别人不一样"], CARD, CMAP["teal"], CMAP["teal"], tsize=13, bsize=10.5))
    b.append(chip(267, 196, "随机化——最大的平衡器", h=30, stroke=GOLD, color=GOLD))
    out("f3710", 680, 256, b)


@reg
def f3711():
    b = [title(56, 40, "斯诺的 1854", 17),
         sub(56, 62, "一根泵柄——地图替它作了证")]
    b.append(T(96, 86, "红 = 死者 · 灰 = 其他人家", 10.5, INK3, "start"))
    for i in range(9):
        for j in range(6):
            if i == 4 and j == 3:
                continue
            c = RED if (i - 4) ** 2 + (j - 3) ** 2 <= 4 else INK3
            b.append(dot(96 + i * 26 + 13, 96 + j * 26 + 13, 6, c))
    b.append(badge(213, 187, "泵", GOLD, r=15, size=11))
    b.append(box(376, 100, 248, 64, ["泵柄", "移除之后，疫情停了"], CARD, CMAP["gold"], CMAP["gold"], tsize=13, bsize=10.5))
    b.append(box(376, 180, 248, 64, ["地图替它作证", "死者围着水泵聚成一团"], CARD, CMAP["red"], CMAP["red"], tsize=13, bsize=10.5))
    out("f3711", 680, 276, b)


@reg
def f3712():
    b = [title(56, 40, "谁走进了样本", 17),
         sub(56, 62, "样本不是总体的缩小版——是「走进来」的人")]
    b.append(box(100, 88, 480, 34, ["总体 · 100%"], CARD, CMAP["ink3"], CMAP["ink3"], tsize=12))
    b.append(box(140, 128, 400, 34, ["接得到 · 电话簿 · 门牌册"], CARD, CMAP["teal"], CMAP["teal"], tsize=12))
    b.append(box(180, 168, 320, 34, ["愿意回答 · 自愿者"], CARD, CMAP["gold"], CMAP["gold"], tsize=12))
    b.append(box(230, 208, 220, 34, ["样本 · 走进来的人"], CARD, CMAP["red"], CMAP["red"], tsize=12))
    b.append(T(340, 264, "每过一道门，都漏掉一批人", 11.5, INK3))
    out("f3712", 680, 276, b)


@reg
def f3713():
    b = [title(56, 40, "伯克森悖论", 17),
         sub(56, 62, "入院即入选——两个无关的病，在交集里手拉手")]
    b.append('<circle cx="270" cy="140" r="72" fill="none" stroke="%s" stroke-width="2"/>' % RED)
    b.append('<circle cx="390" cy="140" r="72" fill="none" stroke="%s" stroke-width="2"/>' % TEAL)
    for x, y, c in [(225, 115, RED), (230, 152, RED), (252, 135, RED),
                    (455, 115, TEAL), (452, 152, TEAL), (430, 135, TEAL),
                    (326, 128, GOLD), (332, 150, GOLD), (338, 138, GOLD)]:
        b.append(dot(x, y, 5, c))
    b.append(T(218, 96, "疾病 A", 12, RED, "middle"))
    b.append(T(442, 96, "疾病 B", 12, TEAL, "middle"))
    b.append(T(330, 236, "住院 = 入选——交集里的两个病，看起来形影不离", 11, INK3))
    out("f3713", 680, 256, b)


@reg
def f3714():
    b = [title(56, 40, "信之前，先问三句", 17),
         sub(56, 62, "谁进了样本 · 谁选了处理 · 第三变量是谁")]
    b.append(box(56, 96, 180, 84, ["谁进了样本", "选择偏差", "没走进来的，不算数"], CARD, CMAP["red"], CMAP["red"], tsize=13, bsize=10.5))
    b.append(box(250, 96, 180, 84, ["谁选了处理", "混杂", "选择治疗的人本来不同"], CARD, CMAP["teal"], CMAP["teal"], tsize=13, bsize=10.5))
    b.append(box(444, 96, 180, 84, ["第三变量是谁", "共因", "它同时推动 X 与 Y"], CARD, CMAP["gold"], CMAP["gold"], tsize=13, bsize=10.5))
    out("f3714", 680, 256, b)


@reg
def f3715():
    b = [title(56, 40, "误差条", 17),
         sub(56, 62, "条越短，话说得越满")]
    rows = [(110, 180, 300, 240, RED, "A · 窄"), (160, 200, 440, 320, TEAL, "B · 中"), (210, 150, 530, 340, GOLD, "C · 宽")]
    for y, x1, x2, cx, col, lab in rows:
        b.append(line(x1, y, x2, y, col, 2.2))
        b.append(line(x1, y - 6, x1, y + 6, col, 1.6))
        b.append(line(x2, y - 6, x2, y + 6, col, 1.6))
        b.append(dot(cx, y, 4.5, col))
        b.append(T(x1 - 12, y + 4, lab, 11.5, INK2, "end"))
    b.append(T(340, 248, "条越短，话说得越满——但别短到盖不住真值", 11.5, INK3))
    out("f3715", 680, 276, b)


@reg
def f3716():
    b = [title(56, 40, "置信区间是什么意思", 17),
         sub(56, 62, "重复一百次，九十五次盖住真值")]
    b.append(line(340, 88, 340, 268, INK2, 1.4, dash="5 4"))
    b.append(T(340, 78, "真值", 11, INK2))
    offs = [-26, -19, -14, -9, -4, 2, 6, 11, 15, 20, 26, 58]
    for i, off in enumerate(offs):
        y = 96 + i * 15
        cx = 340 + off
        col = GOLD if off == 58 else TEAL
        b.append(line(cx - 38, y, cx + 38, y, col, 1.8))
        b.append(line(cx - 38, y - 4, cx - 38, y + 4, col, 1.2))
        b.append(line(cx + 38, y - 4, cx + 38, y + 4, col, 1.2))
        b.append(dot(cx, y, 3.2, col))
    b.append(T(60, 120, "95% 区间的含义：", 11.5, INK2, "start"))
    b.append(T(60, 140, "重复一百次，", 11.5, INK2, "start"))
    b.append(T(60, 160, "九十五次盖住真值，", 11.5, INK2, "start"))
    b.append(T(60, 180, "五次漏掉。", 11.5, INK2, "start"))
    b.append(T(586, 130, "漏掉的那条，", 11, INK3, "start"))
    b.append(T(586, 148, "金色。", 11, INK3, "start"))
    out("f3716", 680, 276, b)


@reg
def f3717():
    b = [title(56, 40, "区间宽度的三个因子", 17),
         sub(56, 62, "样本量 · 变异 · 置信度")]
    b.append(box(56, 96, 180, 80, ["样本量", "越大 → 越窄", "√n 在分母上"], CARD, CMAP["red"], CMAP["red"], tsize=13, bsize=10.5))
    b.append(box(250, 96, 180, 80, ["变异", "越散 → 越宽", "数据越不齐，话越松"], CARD, CMAP["teal"], CMAP["teal"], tsize=13, bsize=10.5))
    b.append(box(444, 96, 180, 80, ["置信度", "越高 → 越宽", "95% 比 90% 宽"], CARD, CMAP["gold"], CMAP["gold"], tsize=13, bsize=10.5))
    out("f3717", 680, 224, b)


@reg
def f3718():
    b = [title(56, 40, "估均值与猜单个", 17),
         sub(56, 62, "均值稳，个体野——预测区间天然更宽")]
    b.append(line(250, 110, 430, 110, TEAL, 2.2))
    b.append(line(250, 104, 250, 116, TEAL, 1.6))
    b.append(line(430, 104, 430, 116, TEAL, 1.6))
    b.append(dot(340, 110, 4.5, TEAL))
    b.append(T(238, 114, "估均值", 11.5, INK2, "end"))
    b.append(T(442, 114, "±5", 11, INK3, "start"))
    b.append(line(150, 170, 530, 170, GOLD, 2.2))
    b.append(line(150, 164, 150, 176, GOLD, 1.6))
    b.append(line(530, 164, 530, 176, GOLD, 1.6))
    b.append(dot(340, 170, 4.5, GOLD))
    b.append(T(138, 174, "猜单个", 11.5, INK2, "end"))
    b.append(T(542, 174, "±30", 11, INK3, "start"))
    b.append(T(340, 208, "同一条数据——问法不同，区间差六倍", 11.5, INK3))
    out("f3718", 680, 224, b)


@reg
def f3719():
    b = [title(56, 40, "一张台球桌", 17),
         sub(56, 62, "贝叶斯的原设：球的位置未知，只能看见每一次投掷")]
    b.append('<rect x="90" y="96" width="500" height="112" rx="6" fill="%s" fill-opacity=".16" stroke="%s" stroke-width="1.6"/>' % (TEAL, TEAL))
    for px in (96, 340, 584):
        b.append(dot(px, 102, 4, INK2)); b.append(dot(px, 202, 4, INK2))
    b.append(line(340, 96, 340, 208, INK3, 1.3, dash="5 4"))
    b.append(T(340, 86, "球的位置 · 未知", 11, INK3))
    for i, (tx, ty) in enumerate([(250, 130), (410, 150), (300, 170)]):
        b.append(dot(tx, ty, 5, GOLD))
        b.append(T(tx, ty + 20, "第%d次" % (i + 1), 9.5, INK3))
    b.append(T(340, 240, "从看见的效果，反推未知的原因——这就是推断", 11.5, INK3))
    out("f3719", 680, 276, b)


@reg
def f3720():
    b = [title(56, 40, "更新三步", 17),
         sub(56, 62, "先验 × 数据 → 后验：少哪一步都不行")]
    b.append(box(56, 104, 170, 72, ["先验", "没看数据之前", "你怎么想"], CARD, CMAP["red"], CMAP["red"], tsize=13, bsize=10.5))
    b.append(box(255, 104, 170, 72, ["数据", "这一次看见了什么", "证据进来"], CARD, CMAP["ink2"], CMAP["ink2"], tsize=13, bsize=10.5))
    b.append(box(454, 104, 170, 72, ["后验", "更新之后", "你怎么想"], CARD, CMAP["teal"], CMAP["teal"], tsize=13, bsize=10.5))
    b.append(arrow(228, 140, 253, 140, INK3, 1.6))
    b.append(arrow(427, 140, 452, 140, INK3, 1.6))
    b.append(T(340, 216, "先验给起点，数据给方向，后验给下一步", 11.5, INK3))
    out("f3720", 680, 256, b)


@reg
def f3721():
    b = [title(56, 40, "更新是链条", 17),
         sub(56, 62, "今天的后验，就是明天的先验")]
    labs = [("第一件证据", "信念动一点"), ("第二件证据", "再动一点"), ("第三件证据", "又动一点")]
    for i in range(3):
        x = 56 + i * 196
        b.append(box(x, 100 + i * 6, 160, 64, [labs[i][0], labs[i][1]], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5, bsize=10.5))
        if i < 2:
            b.append(arrow(x + 162, 132 + i * 6, x + 194, 138 + i * 6, INK3, 1.6))
    b.append(T(340, 224, "证据一件一件来，信念一步一步挪", 11.5, INK3))
    out("f3721", 680, 256, b)


@reg
def f3722():
    b = [title(56, 40, "基率登场", 17),
         sub(56, 62, "稀有的病 × 阳性的报告——多数仍是健康人")]
    b.append(T(64, 96, "一千人里", 11.5, INK2, "start"))
    b.append('<rect x="64" y="106" width="26" height="30" rx="2" fill="%s" fill-opacity=".8"/>' % RED)
    b.append('<rect x="94" y="106" width="222" height="30" rx="2" fill="%s" fill-opacity=".55"/>' % TEAL)
    b.append(T(77, 156, "病 10", 10.5, RED))
    b.append(T(205, 156, "健康 990", 10.5, INK2))
    b.append(arrow(330, 128, 386, 128, INK3, 1.6))
    b.append(T(358, 116, "测出阳性", 10.5, INK3))
    b.append(T(398, 96, "阳性堆里", 11.5, INK2, "start"))
    b.append('<rect x="398" y="106" width="24" height="30" rx="2" fill="%s" fill-opacity=".8"/>' % RED)
    b.append('<rect x="426" y="106" width="120" height="30" rx="2" fill="%s" fill-opacity=".6"/>' % GOLD)
    b.append(T(410, 156, "真病 10", 10.5, RED))
    b.append(T(486, 156, "假阳 50", 10.5, GOLD))
    b.append(T(340, 208, "六十分之十——先问基率，再看检验", 11.5, INK3))
    out("f3722", 680, 248, b)


@reg
def f3723():
    b = [title(56, 40, "米纳德的 1861", 17),
         sub(56, 62, "一条带子讲完一场战役：宽度是兵力，温度是杀手")]
    b.append('<polygon points="90,104 430,122 430,140 90,152" fill="%s" fill-opacity=".8"/>' % GOLD)
    b.append('<polygon points="430,122 150,129 150,133 430,140" fill="%s" fill-opacity=".85"/>' % INK2)
    b.append(T(100, 94, "前进 · 四十余万人", 11, GOLD, "start"))
    b.append(T(160, 158, "撤退 · 越走越细", 10.5, INK2, "start"))
    for i, (tx, lab) in enumerate([(400, "-0°"), (330, "-5°"), (260, "-10°"), (200, "-20°"), (155, "-30°")]):
        b.append(line(tx, 170, tx, 178, INK3, 1.1))
        b.append(T(tx, 192, lab, 10.5, INK3))
    b.append(T(340, 226, "宽度是人数，温度是时刻——一张图，一场战役", 11.5, INK3))
    out("f3723", 680, 260, b)


@reg
def f3724():
    b = [title(56, 40, "文氏图", 17),
         sub(56, 62, "维恩的圆圈：集合的关系，一眼看清")]
    for cx, cy, c in [(300, 128, RED), (380, 128, TEAL), (340, 192, GOLD)]:
        b.append('<circle cx="%d" cy="%d" r="54" fill="%s" fill-opacity=".14" stroke="%s" stroke-width="1.6"/>' % (cx, cy, c, c))
    b.append(T(272, 96, "A", 13, RED))
    b.append(T(408, 96, "B", 13, TEAL))
    b.append(T(340, 236, "C", 13, GOLD))
    b.append(T(560, 130, "面积是数量，", 11, INK2, "start"))
    b.append(T(560, 148, "重叠是关系。", 11, INK2, "start"))
    out("f3724", 680, 256, b)


@reg
def f3725():
    b = [title(56, 40, "ISOTYPE", 17),
         sub(56, 62, "纽拉特的图形统计：一个图标，一个单位")]
    for i in range(10):
        x = 92 + i * 52
        filled = i < 6
        f = GOLD if filled else "none"
        b.append(dot(x, 128, 5.5, f, None if filled else INK3))
        b.append('<rect x="%d" y="138" width="11" height="18" rx="3" fill="%s"%s/>'
                 % (x - 5.5, f, "" if filled else ' stroke="%s" stroke-width="1.3"' % INK3))
    b.append(chip(238, 186, "一个图标 = 一百万人", h=28, stroke=GOLD, color=GOLD))
    b.append(T(340, 240, "图标是单位——眼睛会数数", 11.5, INK3))
    out("f3725", 680, 272, b)


@reg
def f3726():
    b = [title(56, 40, "轴会说话", 17),
         sub(56, 62, "同一组数——截断坐标轴，差距翻四倍")]
    b.append(T(190, 92, "截断轴 · 95 起", 11, RED))
    b.append(line(96, 196, 300, 196, INK2, 1.3))
    for i, (x, h) in enumerate([(120, 78), (170, 88), (220, 98)]):
        b.append('<rect x="%d" y="%d" width="34" height="%d" fill="%s" fill-opacity=".75"/>' % (x, 196 - h, h, RED))
    b.append(T(190, 218, "看着差很多", 10.5, INK3))
    b.append(T(510, 92, "完整轴 · 从零起", 11, TEAL))
    b.append(line(416, 196, 620, 196, INK2, 1.3))
    for x in (440, 490, 540):
        b.append('<rect x="%d" y="180" width="34" height="16" fill="%s" fill-opacity=".75"/>' % (x, TEAL))
    b.append(T(510, 218, "其实差不多", 10.5, INK3))
    b.append(T(340, 244, "先看轴，再看条", 11.5, INK3))
    out("f3726", 680, 272, b)


@reg
def f3727():
    b = [title(56, 40, "哈夫的五问", 17),
         sub(56, 62, "信一个数之前，先问五句")]
    qs = [("谁说的", "他的利益在哪"), ("怎么知道", "数据从哪来"), ("漏了什么", "没进样本的"),
          ("偷换概念", "词义变没变"), ("合乎情理", "放回常识里")]
    for i, (q, s) in enumerate(qs):
        x = 56 + i * 116
        b.append(box(x, 100, 104, 80, [q, s], CARD, CMAP["teal"], CMAP["teal"], tsize=13, bsize=10))
        if i < 4:
            b.append(arrow(x + 106, 140, x + 114, 140, INK3, 1.4))
    b.append(T(340, 220, "五问在手，数字不再牵着人走", 11.5, INK3))
    out("f3727", 680, 256, b)


@reg
def f3728():
    b = [title(56, 40, "达文波特的分岔", 17),
         sub(56, 62, "同一套生物统计方法，两条路——一条量变异，一条量人")]
    b.append(box(240, 88, 200, 52, ["生物统计方法", "从高尔顿那里来"], CARD, CMAP["ink2"], CMAP["ink2"], tsize=13, bsize=10.5))
    b.append(box(80, 190, 220, 56, ["量变异", "育鸡、量蛋、测遗传"], CARD, CMAP["teal"], CMAP["teal"], tsize=13, bsize=10.5))
    b.append(box(380, 190, 220, 56, ["量人", "档案、评级、绝育法"], CARD, CMAP["red"], CMAP["red"], tsize=13, bsize=10.5))
    b.append(arrow(300, 142, 210, 188, INK3, 1.6))
    b.append(arrow(380, 142, 470, 188, INK3, 1.6))
    b.append(T(340, 268, "方法不带着伦理——用方法的人带着", 11, INK3))
    out("f3728", 680, 292, b)


@reg
def f3729():
    b = [title(56, 40, "坎贝尔的两问", 17),
         sub(56, 62, "真的有效吗？换到别处还行吗？")]
    b.append(box(80, 96, 230, 76, ["内部效度", "这个变化", "真是干预带来的吗"], CARD, CMAP["teal"], CMAP["teal"], tsize=13, bsize=10.5))
    b.append(box(370, 96, 230, 76, ["外部效度", "这个结论", "换个人群还成立吗"], CARD, CMAP["gold"], CMAP["gold"], tsize=13, bsize=10.5))
    b.append(chip(248, 200, "准实验：随机化难时，靠设计补", h=30, stroke=GOLD, color=GOLD))
    out("f3729", 680, 256, b)


@reg
def f3730():
    b = [title(56, 40, "责任的链条", 17),
         sub(56, 62, "数字到你眼前，经过五道手——每道都可能漏")]
    steps = [("收集", "抽样"), ("清洗", "缺失"), ("分析", "模型"), ("发表", "版面"), ("阅读", "解读")]
    for i, (s, soft) in enumerate(steps):
        x = 56 + i * 116
        b.append(box(x, 100, 100, 56, [s, "软肋：" + soft], CARD, CMAP["red"], CMAP["red"], tsize=12.5, bsize=10))
        if i < 4:
            b.append(arrow(x + 102, 128, x + 114, 128, INK3, 1.4))
    b.append(T(340, 200, "链条断在哪一环，结论就歪在哪一环", 11.5, INK3))
    out("f3730", 680, 240, b)


@reg
def f3731():
    b = [title(56, 40, "两百年，一条线", 17),
         sub(56, 62, "从一张台球桌，到一次模型选择")]
    b.append(axis(70, 160, 620, ticks=[100, 196, 292, 388, 484, 580], labels=[]))
    nodes = [(100, "1763", "贝叶斯—普赖斯", True), (196, "1805", "勒让德最小二乘", False),
             (292, "1854", "斯诺的泵", True), (388, "1936", "盖洛普对文摘", False),
             (484, "1954", "哈夫出版", True), (580, "1974", "赤池的 AIC", False)]
    for x, yr, lab, up in nodes:
        b.append(dot(x, 160, 4.5, TEAL))
        b.append(T(x, 140 if up else 186, yr, 11, INK2))
        b.append(T(x, 124 if up else 204, lab, 10.5, INK3))
    b.append(T(340, 246, "每个节点，都是一次「怎么收证据」的换法", 11.5, INK3))
    out("f3731", 680, 276, b)


@reg
def f3732():
    b = [title(56, 40, "三波浪潮", 17),
         sub(56, 62, "每一波，都在回答国家的另一种问题")]
    b.append(box(56, 96, 176, 96, ["国家统计", "十八—十九世纪", "人口普查 · 死亡表 · 税收"], CARD, CMAP["red"], CMAP["red"], tsize=13, bsize=10.5))
    b.append(box(252, 96, 176, 96, ["生物统计", "十九末—二十世纪中", "高尔顿 · 皮尔逊 · 费希尔"], CARD, CMAP["teal"], CMAP["teal"], tsize=13, bsize=10.5))
    b.append(box(448, 96, 176, 96, ["计算时代", "二十世纪中以后", "计算机 · 大数据 · 因果"], CARD, CMAP["gold"], CMAP["gold"], tsize=13, bsize=10.5))
    b.append(T(340, 224, "问题换了，方法跟着换", 11.5, INK3))
    out("f3732", 680, 256, b)


@reg
def f3733():
    b = [title(56, 40, "戴明的环", 17),
         sub(56, 62, "计划—做—检查—处理：统计走进工厂")]
    cx, cy, r = 340, 156, 78
    b.append('<circle cx="%d" cy="%d" r="%d" fill="none" stroke="%s" stroke-width="1.2" stroke-dasharray="4 4"/>' % (cx, cy, r, LINE))
    pos = [(cx, cy - r, "计划"), (cx + r, cy, "做"), (cx, cy + r, "检查"), (cx - r, cy, "处理")]
    for x, y, s in pos:
        b.append(box(x - 34, y - 17, 68, 34, [s], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    for a in range(4):
        t0 = math.radians(a * 90 - 62); t1 = math.radians(a * 90 - 28)
        b.append(arrow(cx + r * math.cos(t0), cy + r * math.sin(t0),
                       cx + r * math.cos(t1), cy + r * math.sin(t1), INK3, 1.4))
    b.append(T(340, 262, "四步转起来，统计成了日常", 11.5, INK3))
    out("f3733", 680, 288, b)


@reg
def f3734():
    b = [title(56, 40, "拟合不是全部", 17),
         sub(56, 62, "参数越多越贴合——赤池说：要付代价")]
    b.append(axis(80, 210, 600, ticks=[], labels=[]))
    pts = [(140, 168), (220, 150), (300, 142), (380, 130), (460, 124), (540, 112)]
    for x, y in pts:
        b.append(dot(x, y, 4, INK2))
    b.append(curve(120, 182, 340, 118, 566, 108, TEAL, 2.2, marker=None))
    b.append(curve(120, 180, 200, 120, 300, 152, GOLD, 2.2, marker=None))
    b.append(curve(300, 152, 400, 190, 566, 100, GOLD, 2.2, marker=None))
    b.append(T(560, 140, "贴合", 10.5, TEAL, "start"))
    b.append(T(360, 182, "过拟合", 10.5, GOLD, "start"))
    b.append(T(340, 244, "AIC：贴合一步，罚一步", 11.5, INK3))
    out("f3734", 680, 272, b)


@reg
def f3735():
    b = [title(56, 40, "证据的阶梯", 17),
         sub(56, 62, "从「我看见了」到「反复验过了」")]
    tiers = [("个例", "我看见了", 150), ("观察", "一群人这样", 230), ("对照", "有比较才有答案", 310),
             ("随机", "抛硬币分派", 390), ("重复", "别人也做出来了", 470)]
    for i, (name, s, w) in enumerate(tiers):
        y = 196 - i * 34
        x = 340 - w // 2
        col = [INK3, TEAL, TEAL, RED, GOLD][i]
        b.append(box(x, y, w, 28, [name + " · " + s], CARD, col, col, tsize=11.5))
    b.append(arrow(596, 208, 596, 62, INK3, 1.6))
    b.append(T(608, 140, "强度", 11, INK3, "start", rot=90))
    out("f3735", 680, 240, b)


@reg
def f3736():
    b = [title(56, 40, "附录是工具箱", 17),
         sub(56, 62, "六格——随取随用")]
    cells = [("年表", "两百年大事"), ("25 问", "合书自测"), ("25 术语", "随查随用"),
             ("证据等级", "给结论排级"), ("抽样对照", "方法速查"), ("延伸", "往哪读去")]
    for i, (nm, s) in enumerate(cells):
        x = 56 + (i % 3) * 196
        y = 96 + (i // 3) * 84
        b.append(box(x, y, 176, 68, [nm, s], CARD, CMAP["gold"], CMAP["gold"], tsize=13, bsize=10.5))
    b.append(T(340, 264, "合上书，打开箱子", 11.5, INK3))
    out("f3736", 680, 292, b)


if __name__ == "__main__":
    for f in FNS:
        f()
    print("共 %d 张" % len(FNS))