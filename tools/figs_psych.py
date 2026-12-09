# -*- coding: utf-8 -*-
"""figs_psych.py — 心理学卷全部插图（手写 SVG，按 bookkit 的图号约定）"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import *

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "psychology-kids", "assets")
os.makedirs(A, exist_ok=True)


def out(name, w, h, body):
    open(os.path.join(A, name + ".svg"), "w", encoding="utf-8").write(svg(w, h, body))
    print(" ", name, w, "x", h)


# ---------------- 序 ----------------
def f101():
    b = [title(70, 52, "三层剖面：这本书从里往外走一圈", 19),
         sub(70, 74, "每一层都有一个自己的问题，也都有自己的麻烦")]
    rows = [(96, "关系 · 你和别人", "别人在场时，你还剩多少自己的判断", "5 · 6 · 8", GOLD, "外层"),
            (206, "行为 · 你为什么那样做", "反应是被训练的、被驱动的，还是你选的", "1 · 7", RED, "中层"),
            (316, "脑 · 怎么工作", "输入之后、你意识到之前，发生了什么", "2 · 3 · 4", TEAL, "内层")]
    for y, t, s, ch, col, tag in rows:
        b.append(box(170, y, 760, 96, [t, s], accent=col, align="start", pad=24, tsize=17, bsize=13))
        b.append(T(930, y + 36, "第 %s 章" % ch, 12.5, col, "end", "h"))
        b.append(T(140, y + 54, tag, 12, INK3, "end"))
    b.append(T(550, 448, "越往里，越难被自己看见；越往外，越容易被别人影响。", 13, INK3))
    out("f101_layers", 1060, 470, b)


def f102():
    b = [title(70, 52, "说的和做的，中间有一道裂缝", 19),
         sub(70, 74, "同一个行为，问自己和查记录，会得到两个数")]
    # 两根柱子：4 小时 vs 7 小时
    base, unit = 300, 30
    b += [line(150, base, 900, base, LINE, 1.4)]
    b.append(box(190, base - 4 * unit, 190, 4 * unit, ["4 小时"], fill="#f0e6da", accent=RED, tsize=22))
    b.append(box(600, base - 7 * unit, 190, 7 * unit, ["7 小时"], fill="#dde5e6", accent=TEAL, tsize=22))
    b.append(T(285, base + 34, "他自己说的", 14, INK2, "middle", "h"))
    b.append(T(695, base + 34, "手机记的", 14, INK2, "middle", "h"))
    b.append(T(285, base + 56, "「我大概一天两三个小时吧」", 12, INK3))
    b.append(T(695, base + 56, "屏幕使用时间，周平均", 12, INK3))
    b.append(line(190, base - 4 * unit, 790, base - 4 * unit, RED, 1.4, "5 4"))
    b.append(chip(790, base - 4 * unit - 13, "差的 3 小时", 112, 26, fill="#f6ece6", stroke=RED, color=RED))
    b.append(T(550, 380, "不是撒谎。人对自己的行为，本来就没有记录仪那么准。", 13, INK3))
    out("f102_gap", 1060, 410, b)


# ---------------- 第一章 ----------------
def f103():
    b = [title(70, 50, "巴甫洛夫的装置：把两条线接成一条", 19),
         sub(70, 72, "天生的一条线，加上学来的一条线")]
    # 第一行：无条件
    b.append(T(70, 128, "不学就会", 13, RED, "start", "h"))
    b += [box(170, 100, 150, 56, ["食物"]), arrow(320, 128, 420, 128),
          box(420, 100, 160, 56, ["流口水"]), T(600, 133, "无条件反射", 12, INK3, "start")]
    # 第二行：配对
    b.append(T(70, 232, "反复配对", 13, INK2, "start", "h"))
    b += [box(170, 196, 150, 50, ["铃声"]), box(170, 268, 150, 50, ["食物"]),
          arrow(320, 221, 430, 240), arrow(320, 293, 430, 262),
          box(430, 200, 220, 96, ["脑：这两件事总一起出现", "「铃响，就有肉」"], tsize=13, bsize=12),
          arrow(650, 248, 720, 248), box(720, 220, 170, 56, ["流口水"])]
    # 第三行：条件
    b.append(T(70, 400, "接上之后", 13, TEAL, "start", "h"))
    b += [box(170, 372, 150, 50, ["只有铃声"]), arrow(320, 397, 430, 397),
          box(430, 366, 220, 62, ["脑：等肉来了"], tsize=13),
          arrow(650, 397, 720, 397), box(720, 372, 170, 50, ["照样流口水"])]
    b.append(T(170, 460, "中间那步不需要狗「想通」，只需要重复。", 12.5, INK3, "start"))
    out("f103_pavlov", 1060, 486, b)


def f104():
    b = [title(70, 52, "斯金纳箱：结果回头改了行为", 19),
         sub(70, 74, "不是「受到刺激」，是「做了之后有后果」")]
    b.append('<rect x="60" y="100" width="400" height="270" rx="4" fill="#f1ece0" stroke="%s" stroke-width="1.4"/>' % LINE)
    b.append(chip(300, 244, "食丸通道", 84, 24, color=INK2))
    b.append('<path d="M110,160 h44" stroke="%s" stroke-width="5" stroke-linecap="round"/>' % INK3)
    b.append('<circle cx="110" cy="160" r="7" fill="%s"/>' % RED)
    b.append(T(150, 165, "拉杆", 12, INK2, "start"))
    b.append('<circle cx="252" cy="140" r="11" fill="#f7e8c0" stroke="%s" stroke-width="1.4"/>' % GOLD)
    b.append(T(272, 145, "灯", 12, INK2, "start"))
    b.append('<rect x="352" y="230" width="80" height="46" rx="3" fill="#fdfaf1" stroke="%s"/>' % LINE)
    b.append('<circle cx="392" cy="252" r="6" fill="%s"/>' % GOLD)
    b.append('<ellipse cx="212" cy="316" rx="52" ry="30" fill="#e7ddc9" stroke="%s" stroke-width="1.2"/>' % INK3)
    b.append('<circle cx="258" cy="306" r="5" fill="%s"/>' % INK3)
    b.append(T(212, 360, "它不会说话，只会做", 11.5, INK3))
    # 右侧回路
    b += [box(540, 96, 430, 66, ["动作：拉一下拉杆"], accent=RED, tsize=14),
          box(540, 200, 430, 66, ["结果：掉一颗食丸"], accent=GOLD, tsize=14),
          box(540, 304, 430, 66, ["下次更可能拉杆"], accent=TEAL, tsize=14),
          arrow(755, 162, 755, 194), arrow(755, 266, 755, 298)]
    b.append(T(755, 392, "强化：结果让「下次」更可能发生", 12.5, TEAL))
    out("f104_skinner", 1060, 400, b)


def f105():
    b = [title(70, 50, "四种强化程式：奖励什么时候来，决定行为长什么样", 19),
         sub(70, 72, "同样多的食丸，换个发法，鸽子就换成另一种做法")]
    rows = [("固定比率", "做满 10 次给 1 次", [10, 10, 10], "计件工资"),
            ("变动比率", "平均 10 次给 1 次", [7, 13, 4, 16], "老虎机、抽卡"),
            ("固定间隔", "每 5 分钟给 1 次", [8, 8, 8], "月底发工资"),
            ("变动间隔", "平均 5 分钟给 1 次", [4, 11, 5, 12], "查邮件、刷朋友圈")]
    y0, x0, w = 118, 300, 640
    for i, (nm, desc, pats, eg) in enumerate(rows):
        y = y0 + i * 78
        b.append(T(70, y + 8, nm, 14, INK, "start", "h"))
        b.append(T(70, y + 30, desc, 11.5, INK3, "start"))
        b.append(line(x0, y, x0 + w, y, LINE, 1.2))
        xx = x0
        seg = w / len(pats)
        for pi, n in enumerate(pats):
            for k in range(n - 1):
                tx = xx + seg * (k + 0.5) / n
                b.append(line(tx, y - 5, tx, y + 5, INK3, 1.2))
            b.append(dot(xx + seg * (n - 0.5) / n, y, 6, GOLD))
            xx += seg
        b.append(T(x0 + w + 16, y + 4, eg, 11.5, INK3, "start"))
    b.append(T(x0, 470, "横轴是次数或时间；圆点是奖励出现的位置。", 12, INK3, "start"))
    b.append(T(x0, 492, "下面两行最麻烦：你不知道下一次什么时候来，所以不会停。", 12.5, RED, "start"))
    out("f105_schedules", 1060, 516, b)


def f106():
    b = [title(70, 52, "小艾伯特：把「怕」接到一只白鼠身上", 19),
         sub(70, 74, "1920 年，约翰·霍普金斯大学，一名不到一岁的被试")]
    b += [box(70, 110, 250, 90, ["第一步", "给白鼠，他伸手去摸"], accent=TEAL, tsize=13, bsize=12),
          box(70, 250, 250, 90, ["同时", "背后敲响钢条，吓哭"], accent=RED, tsize=13, bsize=12)]
    b.append('<path d="M330,150 q40,0 40,50 q0,40 -40,50" fill="none" stroke="%s" stroke-width="1.6" marker-end="url(#ar)"/>' % INK3)
    b += [box(390, 170, 230, 110, ["配对 7 次", "只给白鼠，不敲钢条"], accent=GOLD, tsize=13, bsize=12),
          arrow(620, 225, 690, 225),
          box(690, 190, 170, 70, ["哭，爬走"], accent=RED, tsize=14)]
    b.append(T(690, 310, "泛化：", 13, INK2, "start", "h"))
    for i, (t, x) in enumerate([("白兔", 760), ("棉花", 830), ("面具", 900)]):
        b.append(chip(x, 292, t, 62, 26))
        b.append(T(x + 31, 338, "也怕", 11.5, RED))
    b.append(T(70, 400, "这个实验今天做不了了。它留下的问题，比结论更长。", 12.5, INK3, "start"))
    out("f106_albert", 1060, 426, b)


def f107():
    b = [title(70, 50, "习惯回路：为什么「下决心」通常没用", 19),
         sub(70, 72, "习惯不在决心那一层，在提示和奖赏那一层")]
    b += [box(120, 104, 290, 84, ["提示", "什么东西一出现，行为就开始了"], accent=TEAL, tsize=15),
          box(650, 104, 290, 84, ["惯常行为", "你实际做的那个动作"], accent=RED, tsize=15),
          box(650, 300, 290, 84, ["奖赏", "大脑记住的那个好处"], accent=GOLD, tsize=15),
          box(120, 300, 290, 84, ["渴求", "你想要的不是动作，是奖赏"], accent=GOLD, tsize=15)]
    b.append(arrow(410, 146, 640, 146))
    b.append(curve(790, 188, 880, 246, 790, 294, INK3))
    b.append(arrow(650, 342, 420, 342))
    b.append(curve(265, 300, 175, 246, 265, 196, INK3))
    b.append(T(525, 236, "越来越自动", 13, INK3, "middle", "h"))
    b.append(T(525, 258, "重复到不需要决定", 11.5, INK3))
    b.append(T(70, 440, "改习惯最有效的一刀，不在中间那格，在「提示」那一格。", 13, INK3, "start"))
    out("f107_loop", 1060, 466, b)


# ---------------- 第二章 ----------------
def f108():
    b = [title(70, 50, "艾宾浩斯的遗忘曲线", 19),
         sub(70, 72, "1885 年，被试是他自己；一百四十年后，你背单词的形状还是这条")]
    x0, y0, W, H = 130, 350, 760, 250
    xs = [x0 + i * (W / 5) for i in range(6)]
    keep = [100, 58, 44, 33, 25, 21]
    rev = [100, 85, 80, 76, 72, 68]
    def pts(vals):
        return " ".join("%.1f,%.1f" % (xs[i], y0 - vals[i] * H / 100) for i in range(6))
    b.append(line(x0, y0, x0 + W + 40, y0, INK3, 1.5))
    b.append(line(x0, y0, x0, y0 - H - 20, INK3, 1.5))
    for v in (25, 50, 75, 100):
        b.append(line(x0 - 5, y0 - v * H / 100, x0, y0 - v * H / 100, INK3, 1.2))
        b.append(T(x0 - 12, y0 - v * H / 100 + 4, str(v), 11, INK3, "end"))
    b.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="2.4"/>' % (pts(keep), RED))
    b.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="2" stroke-dasharray="6 5"/>' % (pts(rev), TEAL))
    for i, lab in enumerate(["刚学完", "20 分钟", "1 小时", "1 天", "6 天", "31 天"]):
        b.append(T(xs[i], y0 + 26, lab, 11.5, INK3))
    for i, v in enumerate(keep):
        b.append(dot(xs[i], y0 - v * H / 100, 5, RED))
        b.append(T(xs[i], y0 - v * H / 100 - 12, "%d%%" % v, 11, RED))
    b.append(T(x0 + 300, 92, "定期复习", 12, TEAL, "start", "h"))
    b.append(T(x0 + 300, 112, "自然遗忘", 12, RED, "start", "h"))
    b.append(T(70, 430, "纵轴：还能记住多少；横轴：距学完过了多久。", 12, INK3, "start"))
    out("f108_forgetting", 1060, 456, b)


def f109():
    b = [title(70, 50, "记忆的三个动作，三个都能被污染", 19),
         sub(70, 72, "「回想」不是读文件，是当场重做一份")]
    b += [box(70, 120, 270, 90, ["编码", "事情发生的当下，你注意到了什么"], accent=TEAL, tsize=17),
          box(400, 120, 270, 90, ["存储", "这之后，它被后来的信息改写、合并"], accent=RED, tsize=17),
          box(730, 120, 270, 90, ["提取", "回想的那一刻，你重新拼一遍"], accent=GOLD, tsize=17),
          arrow(342, 165, 396, 165), arrow(672, 165, 726, 165)]
    notes = [(70, "没注意到 = 没进去", RED), (400, "被后来的信息改写", RED),
             (730, "按现在的线索补全", RED)]
    for x, t, c in notes:
        b.append(T(x + 135, 244, t, 11.5, c))
    b.append(T(70, 300, "所以要核对记忆，别问「你再想想」，去找物证、找时间戳。", 13, INK2, "start"))
    b.append(T(70, 326, "反复回想只会加固一个可能已经变形的版本。", 13, INK2, "start"))
    out("f109_three", 1060, 356, b)


def f110():
    b = [title(70, 50, "图式在干活：一个故事被复述成了另一个故事", 19),
         sub(70, 72, "巴特利特 1932，《鬼的战争》，英国被试反复复述")]
    b.append(box(70, 104, 300, 130, ["原版", "独木舟、海豹、鬼", "年轻人去打仗，发现对面是鬼"], accent=TEAL,
                 tsize=14, bsize=12))
    b += [box(400, 104, 280, 130, ["第一轮", "独木舟 → 船", "海豹 → 钓鱼"], accent=RED, tsize=14, bsize=12),
          box(710, 104, 280, 130, ["第三轮", "超自然部分被抹掉", "前后矛盾被抹平"], accent=GOLD, tsize=14, bsize=12),
          arrow(372, 169, 396, 169), arrow(682, 169, 706, 169)]
    b.append(T(70, 280, "变化的方向不是随机的：越变越像「一个正常的英国故事」。", 13.5, INK2, "start"))
    b.append(T(70, 306, "没人故意改。他们只是在用自己的框架理解，再按框架讲出来。", 13.5, INK2, "start"))
    b.append(chip(70, 336, "存的是结构，细节是后来填的", 300, 30, fill="#f6ece6", stroke=RED, color=RED))
    out("f110_schema", 1060, 400, b)


def f111():
    b = [title(70, 50, "一条目击者证据，要过五道手", 19),
         sub(70, 72, "每一道都有人为加工，最后在法庭上被当成「事实」")]
    steps = [("事件", "发生了什么"), ("编码", "他注意到了什么"), ("存储", "被讨论、新闻、期待改写"),
             ("辨认", "照片、列队、引导"), ("法庭", "语气、确信、陪审团")]
    for i, (t, s) in enumerate(steps):
        x = 60 + i * 200
        b.append(box(x, 120, 170, 96, [t, s], accent=[TEAL, TEAL, RED, RED, GOLD][i], tsize=15, bsize=11.5))
        if i:
            b.append(arrow(x - 28, 168, x - 4, 168))
        b.append(T(x + 85, 246, "▼", 12, RED))
        b.append(T(x + 85, 268, "风险在这里进入", 10.5, RED))
    b.append(T(70, 320, "美国「无辜计划」统计：靠 DNA 洗清的错案里，约七成涉及目击者指认错误。", 13, INK2, "start"))
    b.append(T(70, 344, "不是证人坏，是这条链条太长，而每一道都靠人来接。", 13, INK2, "start"))
    out("f111_chain", 1060, 380, b)


def f112():
    b = [title(70, 50, "越自信，不一定越准", 19),
         sub(70, 72, "9·11 与挑战者号爆炸的「闪光灯记忆」研究，形状几乎一样")]
    x0, y0, W, H = 130, 330, 720, 230
    xs = [x0 + i * W / 4 for i in range(5)]
    conf = [95, 94, 93, 92, 90]
    acc = [90, 80, 68, 58, 50]
    def pts(v):
        return " ".join("%.1f,%.1f" % (xs[i], y0 - v[i] * H / 100) for i in range(5))
    b.append(line(x0, y0, x0 + W + 30, y0, INK3, 1.4))
    b.append(line(x0, y0, x0, y0 - H - 15, INK3, 1.4))
    b.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="2.2" stroke-dasharray="6 5"/>' % (pts(conf), GOLD))
    b.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="2.4"/>' % (pts(acc), TEAL))
    for i, lab in enumerate(["当天", "1 周", "1 个月", "1 年", "2 年半"]):
        b.append(T(xs[i], y0 + 24, lab, 11.5, INK3))
    b.append(T(x0 + W - 6, y0 - conf[-1] * H / 100 - 14, "自信程度", 12, GOLD, "end", "h"))
    b.append(T(x0 + W - 6, y0 - acc[-1] * H / 100 + 20, "实际准确率", 12, TEAL, "end", "h"))
    b.append(T(70, 396, "差别在于：自信是感觉，准确是测量。感觉不会因为测量而下降。", 13, INK3, "start"))
    out("f112_confidence", 1060, 430, b)


# ---------------- 第三章 ----------------
def f113():
    b = [title(70, 50, "注意是一道门，不是一盏灯", 19),
         sub(70, 72, "大部分信息根本没被处理，不是被处理错了")]
    import random
    random.seed(7)
    for i in range(24):
        x = 60 + (i % 6) * 52
        y = 120 + (i // 6) * 58
        b.append('<rect x="%d" y="%d" width="38" height="38" rx="2" fill="#fdfaf1" stroke="%s"/>'
                 % (x, y, LINE))
        b.append(T(x + 19, y + 25, random.choice("人声字图味脸"), 12, INK3))
    b.append(T(60, 390, "同时涌进来的信息", 11.5, INK3, "start"))
    # 门：两块板，中间一道缝
    b.append('<rect x="400" y="104" width="16" height="236" rx="3" fill="#e6dfcd" stroke="%s"/>' % INK3)
    b.append('<rect x="452" y="104" width="16" height="236" rx="3" fill="#e6dfcd" stroke="%s"/>' % INK3)
    b.append(T(434, 92, "门", 13, INK2, "middle", "h"))
    b.append(T(434, 366, "缝很窄", 11.5, INK3))
    for y in (150, 220, 290):
        b.append(arrow(370, y, 396, y, INK3))
    # 放行的三条
    for i, t in enumerate(["自己的名字", "当前目标", "危险信号"]):
        b.append(box(500, 128 + i * 76, 180, 54, [t], accent=TEAL, tsize=13.5))
        b.append(arrow(472, 155 + i * 76, 496, 155 + i * 76, TEAL, 1.6, marker="at"))
    # 被挡住的
    b.append(box(730, 120, 260, 240, ["被挡在门外", "走过的大猩猩", "鞋的颜色", "空调的声音", "隔壁桌的对话"],
                 accent=RED, tsize=14, bsize=12))
    b.append(T(530, 400, "放行的很少，但够用", 12, INK3, "start"))
    b.append(T(70, 448, "门窄不是缺陷——不窄的话你连路都走不了。问题在于：谁在决定开给谁。", 13, INK3, "start"))
    out("f113_spotlight", 1060, 474, b)


def f114():
    b = [title(70, 50, "变化盲视：一扇门过去，人换了", 19),
         sub(70, 72, " Simons & Levin 1998：约一半的路人没有发现")]
    def walker(x, col, hat):
        o = ['<circle cx="%d" cy="150" r="18" fill="%s"/>' % (x, "#e8cfa8"),
             '<rect x="%d" y="168" width="34" height="86" rx="10" fill="%s"/>' % (x - 17, col),
             '<rect x="%d" y="252" width="12" height="40" fill="%s"/>' % (x - 14, INK3),
             '<rect x="%d" y="252" width="12" height="40" fill="%s"/>' % (x + 2, INK3)]
        if hat:
            o.append('<path d="M%d,138 q18,-14 36,0 z" fill="%s"/>' % (x - 18, RED))
        return "".join(o)
    b += [walker(190, "#3f4d5c", False), walker(790, "#4a4058", True)]
    b.append(box(400, 96, 240, 220, ["门", "", "两个人抬着一扇门", "从中间穿过"], accent=GOLD, tsize=16, bsize=11.5))
    b.append(arrow(250, 210, 392, 210))
    b.append(arrow(648, 210, 740, 210))
    b.append(T(190, 316, "刚才问路的人", 12, INK3))
    b.append(T(790, 316, "门过去之后的人", 12, INK3))
    b.append(T(70, 366, "你不是看见了两个人，你看见的是「同一个人」——大脑替你补的。", 13, INK2, "start"))
    out("f114_change", 1060, 396, b)


def f115():
    b = [title(70, 50, "两套系统：一直在跑的，和常常迟到的", 19),
         sub(70, 72, "大部分时候，是快的那套替你做决定，而你以为是「我想过了」")]
    b.append(box(60, 110, 180, 74, ["刺激"], accent=INK3, tsize=15))
    b.append(box(60, 240, 180, 74, ["同一个刺激"], accent=INK3, tsize=15))
    b.append(box(300, 96, 320, 102, ["系统 1 · 快", "自动、不费力、一直开着"], accent=RED, tsize=16, bsize=12))
    b.append(box(300, 226, 320, 102, ["系统 2 · 慢", "要集中、费力、容量小"], accent=TEAL, tsize=16, bsize=12))
    b.append(arrow(244, 147, 296, 147))
    b.append(arrow(244, 277, 296, 277))
    b.append(box(700, 96, 290, 102, ["直接出答案", "「2+2」「他生气了」"], accent=RED, tsize=15, bsize=12))
    b.append(box(700, 226, 290, 102, ["复核、纠正、计算", "17×24、比较套餐"], accent=TEAL, tsize=15, bsize=12))
    b.append(arrow(624, 147, 696, 147))
    b.append(arrow(624, 277, 696, 277))
    b.append(arrow(845, 200, 845, 222))
    b.append(T(852, 214, "不对劲才上线", 10.5, INK3, "start"))
    b.append(T(70, 380, "系统 2 很懒：除非系统 1 报出「不对劲」，它不会主动上线。", 13, INK2, "start"))
    b.append(T(70, 406, "这就是为什么「想清楚再决定」很难——你得先把系统 2 叫醒。", 13, INK2, "start"))
    out("f115_system", 1060, 436, b)


def f116():
    b = [title(70, 50, "开车时打电话，代价有多大", 19),
         sub(70, 72, "模拟驾驶实验里的相对碰撞风险（示意，不同研究数值不一）")]
    rows = [("正常驾驶", 1.0, TEAL), ("手持电话", 4.3, RED), ("免提电话", 3.6, RED), ("酒驾（0.08）", 4.0, GOLD)]
    base, unit = 150, 62
    b.append(line(260, base, 940, base, LINE, 1.4))
    for i, (nm, v, col) in enumerate(rows):
        y = 110 + i * 72
        b.append(T(240, y + 22, nm, 13, INK2, "end", "h"))
        w = v * unit
        b.append('<rect x="270" y="%d" width="%.0f" height="30" rx="2" fill="%s" opacity=".85"/>' % (y, w, col))
        b.append(T(278 + w, y + 22, "×%.1f" % v, 12.5, col, "start", "h"))
    b.append(T(70, 424, "免提并不等于安全：占用的不是手，是那套慢系统。", 13, INK2, "start"))
    out("f116_driving", 1060, 452, b)


# ---------------- 第四章 ----------------
def f117():
    b = [title(70, 50, "三种说法，差别只在「解释」插在哪一步", 19),
         sub(70, 72, "同一件事：看见熊。三个版本排出三条不同的链")]
    rows = [("常识", ["看见熊", "感到害怕", "心跳、逃跑"], INK3),
            ("詹姆斯-兰格", ["看见熊", "心跳、逃跑", "感到害怕"], RED),
            ("两因素", ["看见熊", "身体唤醒", "找一个解释", "情绪"], TEAL)]
    for i, (nm, chain, col) in enumerate(rows):
        y = 116 + i * 96
        b.append(T(70, y + 22, nm, 13.5, col, "start", "h"))
        for j, t in enumerate(chain):
            x = 250 + j * 195
            b.append(box(x, y, 160, 50, [t], accent=col, tsize=12.5))
            if j:
                b.append(arrow(x - 30, y + 25, x - 4, y + 25, col, 1.6,
                               marker={"red": "ar", "teal": "at"}.get(
                                   "teal" if col == TEAL else "red", "ar")))
    b.append(T(70, 424, "箭头方向就是争点：身体在情绪前面，还是在后面。", 13, INK3, "start"))
    out("f117_theories", 1060, 452, b)


def f118():
    b = [title(70, 50, "两座桥，一套话术，一个电话号码", 19),
         sub(70, 72, "卡皮拉诺吊桥 1974：身体状态被解释成了「心动」")]
    # 左：吊桥
    b.append('<path d="M80,210 q160,60 320,0" fill="none" stroke="%s" stroke-width="4"/>' % INK3)
    for i in range(9):
        x = 84 + i * 39
        y = 210 + 60 * (1 - ((x - 240) / 160) ** 2)
        b.append(line(x, y, x, 130, LINE, 1))
    b.append(line(80, 130, 400, 130, INK3, 1.6))
    b.append(line(80, 130, 80, 300, LINE, 1))
    b.append(line(400, 130, 400, 300, LINE, 1))
    b.append(T(240, 322, "吊桥：晃，70 米高", 12, INK3))
    b.append(T(240, 104, "卡皮拉诺吊桥", 14, INK, "middle", "h"))
    # 右：稳固桥
    b.append('<rect x="580" y="200" width="330" height="16" fill="%s" stroke="%s"/>' % ("#e6dfcd", INK3))
    b.append(line(580, 216, 580, 300, LINE, 1.4))
    b.append(line(910, 216, 910, 300, LINE, 1.4))
    b.append(T(745, 322, "稳固桥：不晃，几米高", 12, INK3))
    b.append(T(745, 104, "同一座公园里的另一座", 14, INK, "middle", "h"))
    # 中间人物
    b.append('<circle cx="240" cy="176" r="7" fill="%s"/>' % RED)
    b.append('<circle cx="745" cy="190" r="7" fill="%s"/>' % RED)
    # 结果柱
    b.append(T(70, 366, "后来打回电话的比例", 12.5, INK2, "start", "h"))
    b.append('<rect x="250" y="352" width="150" height="16" rx="2" fill="%s"/>' % RED)
    b.append(T(410, 365, "吊桥组：高", 11.5, RED, "start"))
    b.append('<rect x="600" y="352" width="62" height="16" rx="2" fill="%s"/>' % TEAL)
    b.append(T(672, 365, "稳固桥组：低", 11.5, TEAL, "start"))
    b.append(T(70, 404, "比例在不同重复里不一样，方向一致：先让心跳快起来，再给一个可以说得通的人。", 12.5, INK3, "start"))
    out("f118_bridge", 1060, 428, b)


def f119():
    b = [title(70, 50, "换成两个维度看情绪", 19),
         sub(70, 72, "横轴：愉快 ↔ 不愉快；纵轴：平静 ↔ 激动")]
    x0, y0, W, H = 150, 350, 620, 240
    b.append('<rect x="%d" y="%d" width="%d" height="%d" fill="#fdfaf1" stroke="%s"/>' % (x0, y0 - H, W, H, LINE))
    b.append(line(x0, y0, x0 + W, y0, INK3, 1.4))
    b.append(line(x0, y0, x0, y0 - H, INK3, 1.4))
    b.append(line(x0 + W / 2, y0 - H, x0 + W / 2, y0, LINE, 1, "4 4"))
    b.append(line(x0, y0 - H / 2, x0 + W, y0 - H / 2, LINE, 1, "4 4"))
    pts = [("兴奋", 0.74, 0.82, RED), ("恐惧", 0.22, 0.76, RED), ("愤怒", 0.28, 0.90, RED),
           ("惊讶", 0.52, 0.80, GOLD), ("悲伤", 0.26, 0.26, TEAL), ("平静", 0.72, 0.16, TEAL),
           ("厌恶", 0.34, 0.56, RED), ("满足", 0.80, 0.42, TEAL)]
    for t, px, py, col in pts:
        x, y = x0 + px * W, y0 - py * H
        b.append(dot(x, y, 7, col))
        b.append(T(x, y - 14, t, 12.5, col, "middle", "h"))
    b.append(T(x0, y0 + 24, "不愉快", 11.5, INK3, "start"))
    b.append(T(x0 + W, y0 + 24, "愉快", 11.5, INK3, "end"))
    b.append(T(x0 - 12, y0 - H, "激动", 11.5, INK3, "end"))
    b.append(T(x0 - 12, y0, "平静", 11.5, INK3, "end"))
    b.append(box(790, 90, 200, 240, ["离散 vs 维度", "教科书画六个圆点", "这张图说：更像一片地形"], accent=GOLD,
                 tsize=13.5, bsize=12))
    b.append(T(70, 400, "两种看法还在争。但「六种基本情绪是大脑里的六个开关」这个说法，已经站不住了。", 12.5, INK3, "start"))
    out("f119_map", 1060, 426, b)


def f120():
    b = [title(70, 50, "恐惧有两条路：一条先开枪，一条后核实", 19),
         sub(70, 72, "勒杜：低路快而粗，高路慢而准")]
    b.append(box(60, 170, 120, 60, ["耳朵"], accent=INK3, tsize=14))
    b.append(box(250, 170, 130, 60, ["丘脑"], accent=INK3, tsize=14))
    b.append(box(470, 70, 150, 60, ["皮层"], accent=TEAL, tsize=14))
    b.append(box(470, 250, 150, 60, ["杏仁核"], accent=RED, tsize=14))
    b.append(arrow(180, 200, 246, 200))
    b.append(arrow(380, 185, 466, 110, TEAL, 1.8, marker="at"))
    b.append(arrow(380, 215, 466, 275, RED, 1.8))
    b.append(arrow(545, 132, 545, 244, TEAL, 1.6, None, "at"))
    b.append(T(560, 52, "低路：快、粗、不精确", 12.5, RED, "middle", "h"))
    b.append(T(700, 336, "高路：慢、细、能做判断", 12.5, TEAL, "start", "h"))
    b.append(T(70, 366, "低路先拉警报，高路事后核实。看到绳子也会先跳一下，原因在这儿。", 12.5, INK3, "start"))
    b.append(box(760, 150, 240, 120, ["反应", "跳开、心跳、出汗"], accent=RED, tsize=14, bsize=12))
    b.append(arrow(700, 250, 756, 226, RED, 1.7))
    out("f120_twopaths", 1060, 380, b)


def f121():
    b = [title(70, 50, "没有情绪，选择会瘫掉", 19),
         sub(70, 72, "达马西奥的病人埃利奥特：智力完好，人生却崩了")]
    steps = [("四个选项", "中午吃什么"), ("身体信号", "「这个行 / 这个不行」"), ("前额叶整合", "排优先级、算后果"),
             ("做出决定", "去吃饭")]
    for i, (t, s) in enumerate(steps):
        x = 60 + i * 245
        b.append(box(x, 110, 210, 84, [t, s], accent=[TEAL, GOLD, TEAL, RED][i], tsize=14, bsize=11.5))
        if i:
            b.append(arrow(x - 32, 152, x - 4, 152))
    b.append(T(70, 250, "埃利奥特这一格空了：", 13, RED, "start", "h"))
    b.append(box(280, 226, 300, 52, ["没有信号 → 一直算"], accent=RED, tsize=12.5))
    b.append(box(620, 226, 380, 52, ["不是不知道好坏，是「好坏」不再有分量"], accent=RED, tsize=12, bsize=11.5))
    b.append(T(70, 316, "结论：情绪不是理性的敌人，它替你把「算不完的选项」压缩成一个信号。", 13, INK2, "start"))
    out("f121_somatic", 1060, 346, b)


# ---------------- 第五章 ----------------
def f122():
    b = [title(70, 50, "阿希的线段：答案一眼看得出", 19),
         sub(70, 72, "难的不是题，是六个人都说另一个答案")]
    b.append(box(70, 110, 200, 200, ["标准线"], accent=INK3, tsize=13))
    b.append(line(170, 170, 170, 280, INK, 5))
    b.append(T(170, 300, "卡片 A", 11.5, INK3))
    b.append(box(300, 110, 260, 200, ["三条候选"], accent=INK3, tsize=13))
    for i, (y, L) in enumerate([(180, 90), (222, 110), (264, 70)]):
        b.append(line(350, y, 350 + L, y, INK, 5))
        b.append(T(340, y + 5, "ABC"[i], 12, INK3, "end", "h"))
    b.append(T(430, 300, "卡片 B（B 与标准线等长）", 11.5, INK3))
    b.append(T(70, 360, "六名演员依次大声说「C」；轮到第 7 个人（真被试）。", 13, INK2, "start"))
    for i in range(6):
        x = 620 + (i % 3) * 90
        y = 120 + (i // 3) * 80
        b.append('<circle cx="%d" cy="%d" r="16" fill="%s"/>' % (x, y, "#dcd5c4"))
        b.append(T(x, y + 28, "C", 12, RED, "middle", "h"))
    b.append('<circle cx="800" cy="280" r="16" fill="%s"/>' % GOLD)
    b.append(T(800, 308, "你：？", 12, INK2, "middle", "h"))
    b.append(chip(620, 330, "37% 的回答从众", 200, 28, fill="#f6ece6", stroke=RED, color=RED))
    b.append(T(70, 420, "75% 的人至少从众过一次；25% 一次都没有。", 12.5, INK3, "start"))
    out("f122_asch", 1060, 448, b)


def f123():
    b = [title(70, 50, "耶鲁地下室：三个人，一台机器", 19),
         sub(70, 72, "关键不是电击，是「谁负责」")]
    b.append('<rect x="60" y="110" width="330" height="230" fill="#f8f3e6" stroke="%s"/>' % LINE)
    b.append('<rect x="390" y="110" width="250" height="230" fill="#f2ece0" stroke="%s"/>' % LINE)
    b.append('<rect x="640" y="110" width="160" height="230" fill="#f8f3e6" stroke="%s"/>' % LINE)
    b.append(T(225, 140, "老师（被试）", 13, INK, "middle", "h"))
    b.append(T(515, 140, "学生（演员）", 13, INK, "middle", "h"))
    b.append(T(720, 140, "实验者", 13, INK, "middle", "h"))
    b.append('<rect x="150" y="230" width="150" height="70" rx="4" fill="#fdfaf1" stroke="%s"/>' % INK3)
    for i in range(6):
        b.append('<circle cx="%d" cy="250" r="4" fill="%s"/>' % (170 + i * 24, RED if i > 3 else GOLD))
    b.append(T(225, 290, "30 个开关，15 → 450 伏", 10.5, INK3))
    b.append('<circle cx="515" cy="230" r="18" fill="#dcd5c4"/>')
    b.append(T(515, 268, "被绑在椅子上", 10.5, INK3))
    b.append('<circle cx="720" cy="220" r="14" fill="#cfc7b6"/>')
    b.append(T(720, 252, "穿灰实验服", 10.5, INK3))
    b.append(line(392, 230, 306, 230, LINE, 1.2, "4 4"))
    b.append(T(720, 320, "台词：「请继续」", 11.5, INK2))
    b.append(box(840, 150, 160, 120, ["40 人里", "26 人按到 450 伏", "65%"], accent=RED, tsize=13, bsize=12))
    b.append(T(70, 384, "精神科医生事先估计：不到 1% 会按到底。", 12.5, INK3, "start"))
    out("f123_milgram", 1060, 410, b)


def f124():
    b = [title(70, 50, "换个条件，服从率就掉下来", 19),
         sub(70, 72, "米尔格拉姆的变体实验（数值为大致比例，不同版本略有出入）")]
    rows = [("基线：实验者在旁边", 65, RED), ("学生同屋，能看见", 30, TEAL),
            ("老师按着学生的手", 25, TEAL), ("权威只通过电话指挥", 20, TEAL),
            ("旁边两人拒绝继续", 10, TEAL), ("权威离开房间", 5, TEAL)]
    unit = 8.4
    for i, (nm, v, col) in enumerate(rows):
        y = 116 + i * 52
        b.append(T(310, y + 20, nm, 12.5, INK2, "end", "h"))
        b.append('<rect x="330" y="%d" width="%.0f" height="26" rx="2" fill="%s" opacity=".9"/>' % (y, v * unit, col))
        b.append(T(340 + v * unit, y + 19, "%d%%" % v, 12, col, "start", "h"))
    b.append(T(70, 452, "三个开关：距离、权威在场、有没有同伴。", 13, INK2, "start"))
    out("f124_variants", 1060, 476, b)


def f125():
    b = [title(70, 50, "行为 = 人 × 情境", 19),
         sub(70, 72, "勒温的写法：B = f(P, E)。大多数实验动的都是 E")]
    b.append(box(80, 120, 190, 110, ["人 P", "人格、经历、当时的状态"], accent=TEAL, tsize=15))
    b.append(T(300, 180, "×", 26, INK3, "middle"))
    b.append(box(340, 120, 250, 110, ["情境 E", "在场的人、角色、规则、有没有人看着"], accent=RED, tsize=15))
    b.append(arrow(596, 175, 660, 175))
    b.append(box(664, 120, 180, 110, ["行为 B"], accent=GOLD, tsize=16))
    b.append(T(70, 290, "这一章动过的 E：", 12.5, INK2, "start", "h"))
    for i, t in enumerate(["制服", "匿名", "被赋予的权力", "没人监督", "责任被抽走"]):
        b.append(chip(70 + i * 150, 306, t, 132, 30, fill="#f6ece6", stroke=RED, color=INK2))
    b.append(T(70, 376, "同样的 P，换一个 E，行为就会变。这不是免责，是提醒你去看那个 E。", 13, INK2, "start"))
    out("f125_situation", 1060, 406, b)


# ---------------- 第六章 ----------------
def f126():
    b = [title(70, 50, "旁观者漏斗：五道门，一层层漏人", 19),
         sub(70, 72, "比例是示意，形状是实测——人越多，漏得越多")]
    layers = [("注意到了", 100, 860), ("解释成「需要帮忙」", 78, 700), ("觉得「该我管」", 55, 540),
              ("知道怎么帮", 40, 380), ("决定动手", 26, 220)]
    for i, (t, v, w) in enumerate(layers):
        y = 104 + i * 66
        x = 550 - w / 2
        b.append('<path d="M%.0f,%.0f h%.0f l-%.0f,50 h-%.0f z" fill="%s" opacity="%.2f" stroke="%s"/>'
                 % (x, y, w, (w - (w - 70)) / 2, (w - 70) / 2 + 0, "#e8e2d2", 0.35 + i * 0.12, LINE))
        b.append(T(550, y + 30, t, 13, INK, "middle", "h"))
        b.append(T(x - 14, y + 32, "%d" % v, 12.5, RED, "end", "h"))
    b.append(T(70, 460, "同一个数字，可以掉在任何一层。所以「帮忙」不是善良，是每一道门都要过。", 13, INK3, "start"))
    out("f126_funnel", 1060, 486, b)


def f127():
    b = [title(70, 50, "五步模型：卡在哪一步，就在哪一步修", 19),
         sub(70, 72, "每一步都有一个「卡住的样子」，也都有一个对应的破解")]
    cols = [("注意到", "戴耳机、赶时间、在看手机", "把耳机摘一只"),
            ("解释成需要帮忙", "别人都没动，大概没事", "直接问一句「你还好吗」"),
            ("觉得该我管", "这么多人，总有人管", "指定一个人：「穿蓝衣服的，请打 120」"),
            ("知道怎么帮", "不知道打哪个电话", "平时就记下：120、110、119")]
    xs = [70, 300, 530, 760]
    for i, (t, s, fix) in enumerate(cols):
        x = xs[i]
        b.append(box(x, 112, 210, 150, [t, s], accent=RED, tsize=14, bsize=11.5))
        b.append(T(x + 105, 286, "破解", 10.5, TEAL, "middle", "h"))
        b.append(box(x, 296, 210, 74, [fix], accent=TEAL, tsize=11.5))
        if i < 3:
            b.append(arrow(x + 218, 187, x + 252, 187))
    b.append(T(70, 404, "第五步「决定动手」没有单独画：它取决于前面四步有没有过，以及代价高不高。", 12.5, INK3, "start"))
    out("f127_five", 1060, 428, b)


def f128():
    b = [title(70, 50, "认知失调：难受之后，人会改哪一个", 19),
         sub(70, 72, "行为已经发生，改不动了；信念还改得动")]
    b.append(box(70, 110, 230, 84, ["做了一件事", "和我相信的不一样"], accent=RED, tsize=14))
    b.append(box(70, 250, 230, 84, ["我相信的东西"], accent=TEAL, tsize=14))
    b.append(T(300, 200, "不一致", 13, INK3, "middle", "h"))
    b.append(line(300, 152, 300, 292, LINE, 1.2, "4 4"))
    b.append(arrow(304, 220, 380, 220))
    b.append(box(384, 178, 200, 84, ["不舒服"], accent=GOLD, tsize=15))
    b.append(arrow(586, 200, 650, 140))
    b.append(arrow(586, 240, 650, 300))
    b.append(box(654, 96, 340, 88, ["出口一：改行为", "承认错了，改掉，代价高"], accent=TEAL, tsize=14))
    b.append(box(654, 256, 340, 88, ["出口二：改信念", "「其实没那么糟」「大家都这样」"], accent=RED, tsize=14))
    b.append(T(70, 386, "1 美元组走的是出口二：钱太少，解释不了撒谎，只能改信念——「这任务其实挺有意思」。", 12.5, INK3, "start"))
    out("f128_dissonance", 1060, 412, b)


def f129():
    b = [title(70, 50, "赶时间的人，不会停下来", 19),
         sub(70, 72, "普林斯顿神学院，1973：去讲《好撒玛利亚人》的路上")]
    base = 300
    b.append(line(260, base, 940, base, LINE, 1.4))
    for i, (nm, v, col) in enumerate([("「你迟到了，快走」", 10, RED), ("「还有时间」", 63, TEAL)]):
        x = 330 + i * 330
        h = v * 2.6
        b.append('<rect x="%d" y="%.0f" width="150" height="%.0f" rx="2" fill="%s" opacity=".9"/>'
                 % (x, base - h, h, col))
        b.append(T(x + 75, base - h - 12, "%d%% 停下来帮忙" % v, 13, col, "middle", "h"))
        b.append(T(x + 75, base + 28, nm, 12, INK2))
    b.append(T(70, 370, "两组人都要去讲同一个寓言。真正决定行为的，是「有没有时间」。", 13, INK2, "start"))
    out("f129_samaritan", 1060, 396, b)


# ---------------- 第七章 ----------------
def f130():
    b = [title(70, 50, "依恋四象限：妈妈回来时，孩子怎么做", 19),
         sub(70, 72, "横轴：回来时的反应；纵轴：分开时看不看得出不安")]
    x0, y0, W, H = 170, 350, 600, 250
    b.append('<rect x="%d" y="%d" width="%d" height="%d" fill="#fdfaf1" stroke="%s"/>' % (x0, y0 - H, W, H, LINE))
    b.append(line(x0 + W / 2, y0 - H, x0 + W / 2, y0, LINE, 1, "4 4"))
    b.append(line(x0, y0 - H / 2, x0 + W, y0 - H / 2, LINE, 1, "4 4"))
    cells = [("安全型  约六成", "分开会难过，回来能安定，接着玩", 0.25, 0.25, TEAL),
             ("回避型  约两成", "看不出在乎，不哭不找，生理指标却紧张", 0.75, 0.25, GOLD),
             ("矛盾型  约一成多", "回来也不安，一边要抱一边推", 0.25, 0.75, RED),
             ("混乱型  少数", "没有固定形状：僵住、发呆、绕圈", 0.75, 0.75, INK3)]
    for t, s, px, py, col in cells:
        x, y = x0 + px * W, y0 - py * H
        b.append(T(x, y - 8, t, 13.5, col, "middle", "h"))
        for j, lineT in enumerate(wrap(s, 15)):
            b.append(T(x, y + 14 + j * 17, lineT, 10.5, INK3))
    b.append(T(x0, y0 + 24, "回来时：靠近", 11.5, INK3, "start"))
    b.append(T(x0 + W, y0 + 24, "回来时：回避", 11.5, INK3, "end"))
    b.append(T(x0 - 12, y0 - H, "分开时：明显不安", 11.5, INK3, "end"))
    b.append(T(x0 - 12, y0, "分开时：看不出", 11.5, INK3, "end"))
    b.append(T(800, 190, "比例来自", 11.5, INK3, "start"))
    b.append(T(800, 212, "欧美中产样本", 11.5, INK3, "start"))
    b.append(T(800, 234, "跨文化会变", 11.5, INK3, "start"))
    b.append(T(70, 410, "类型是描述，不是判决：它会被后来的关系改。", 12.5, INK3, "start"))
    out("f130_attachment", 1060, 436, b)


def f131():
    b = [title(70, 50, "皮亚杰的四阶段：每一段有自己的逻辑", 19),
         sub(70, 72, "不是「不熟练」，是「另一套规则」")]
    stages = [("感知运动", "0—2 岁", "靠动作认识世界；藏起来的玩具，八个月前等于不存在"),
              ("前运算", "2—7 岁", "会假装、会用符号；同样多的水倒进细杯子，就说变多了"),
              ("具体运算", "7—11 岁", "守恒过了，能分类排序；但离不开具体例子"),
              ("形式运算", "11 岁以后", "能处理「如果……会怎样」这种纯假设")]
    for i, (nm, age, txt) in enumerate(stages):
        y = 104 + i * 82
        b.append(box(70, y, 200, 62, [nm, age], accent=[TEAL, GOLD, RED, INK3][i], tsize=14, bsize=11.5))
        b.append(T(290, y + 36, txt, 12.5, INK2, "start"))
        if i < 3:
            b.append(arrow(170, y + 64, 170, y + 80, INK3, 1.4))
    b.append(T(70, 452, "争议在于年龄边界：后来的实验发现，婴儿比皮亚杰以为的懂得多。", 12.5, INK3, "start"))
    out("f131_piaget", 1060, 476, b)


def f132():
    b = [title(70, 50, "最近发展区：教学该发生在中间那一圈", 19),
         sub(70, 72, "维果茨基：先和别人一起做，再一个人做")]
    cx, cy = 420, 250
    b.append('<circle cx="%d" cy="%d" r="170" fill="#f6f0e0" stroke="%s"/>' % (cx, cy, LINE))
    b.append('<circle cx="%d" cy="%d" r="110" fill="#e9e4d2" stroke="%s"/>' % (cx, cy, LINE))
    b.append('<circle cx="%d" cy="%d" r="54" fill="#dfe6e4" stroke="%s"/>' % (cx, cy, TEAL))
    b.append(T(cx, cy + 5, "自己会", 13, TEAL, "middle", "h"))
    b.append(T(cx, cy - 72, "在帮助下会", 13, RED, "middle", "h"))
    b.append(T(cx, cy - 134, "怎么帮也不会", 12.5, INK3, "middle", "h"))
    b.append(T(420, 452, "中间那一圈，就是老师、家长、同伴真正能起作用的地方。", 12.5, INK3))
    b.append(box(650, 150, 340, 96, ["脚手架", "拆小步、示范、提醒、把关键话说出来"], accent=GOLD, tsize=14))
    b.append(box(650, 270, 340, 96, ["撤掉", "能力上来就撤，撤不掉就成了依赖"], accent=TEAL, tsize=14))
    out("f132_zpd", 1060, 478, b)


def f133():
    b = [title(70, 50, "埃里克森：一生八道关", 19),
         sub(70, 72, "每一关有一对矛盾，解决得好不好，会影响下一关")]
    rows = [("0—1", "信任 / 怀疑", "这个世界可信吗"),
            ("1—3", "自主 / 羞耻", "我能不能自己来"),
            ("3—6", "主动 / 内疚", "我能不能去试"),
            ("6—12", "勤奋 / 自卑", "我能不能做成事"),
            ("12—18", "认同 / 角色混乱", "我是谁"),
            ("18—40", "亲密 / 孤立", "能不能和一个人靠近"),
            ("40—65", "生成 / 停滞", "我能不能给别人留下点什么"),
            ("65 以后", "完整 / 绝望", "我这一生算不算数")]
    for i, (age, pair, q) in enumerate(rows):
        y = 100 + i * 47
        hi = (i == 4)
        b.append('<rect x="70" y="%d" width="920" height="40" rx="2" fill="%s" stroke="%s"/>'
                 % (y, "#f6ece6" if hi else "#fdfaf1", LINE))
        b.append(T(92, y + 25, age, 11.5, INK3, "start", "h"))
        b.append(T(200, y + 25, pair, 12.5, RED if hi else INK2, "start", "h"))
        b.append(T(560, y + 25, q, 12, INK3, "start"))
    b.append(T(70, 500, "青春期这一格，正是你现在站的这一关。它没有标准答案。", 12.5, INK3, "start"))
    out("f133_erikson", 1060, 524, b)


def f134():
    b = [title(70, 50, "棉花糖：一条越缩越短的线", 19),
         sub(70, 72, "同样的问题，样本越大、控制得越严，效应越小")]
    base, unit = 300, 900
    bars = [("原版（1972，几十人）", 0.35, RED), ("大样本重做（2018，约 900 人）", 0.16, GOLD),
            ("再控制家庭收入与教育", 0.03, TEAL)]
    for i, (nm, r, col) in enumerate(bars):
        y = 110 + i * 66
        b.append(T(300, y + 20, nm, 12.5, INK2, "end", "h"))
        b.append('<rect x="320" y="%d" width="%.0f" height="26" rx="2" fill="%s" opacity=".9"/>' % (y, r * unit / 0.35, col))
        b.append(T(330 + r * unit / 0.35, y + 19, "r ≈ %.2f" % r, 12, col, "start", "h"))
    b.append(T(70, 400, "「能等」可能不是原因，而是「家里有条件让你等」的结果。", 13, INK2, "start"))
    out("f134_marshmallow", 1060, 426, b)


# ---------------- 第八章 ----------------
def f135():
    b = [title(70, 50, "100 个实验进去，36 个出来", 19),
         sub(70, 72, "2015 年，开放科学协作组重做了 2008 年三本期刊的 100 项研究")]
    b.append(T(70, 120, "原始论文：97 个报告「显著」", 13, INK2, "start", "h"))
    for i in range(10):
        for j in range(10):
            b.append('<rect x="%d" y="%d" width="16" height="16" rx="2" fill="%s"/>'
                     % (72 + j * 20, 136 + i * 20, TEAL if (i * 10 + j) < 97 else LINE))
    b.append(T(70, 372, "重做之后：36 个还能得到显著结果", 13, RED, "start", "h"))
    for i in range(10):
        for j in range(10):
            b.append('<rect x="%d" y="%d" width="16" height="16" rx="2" fill="%s"/>'
                     % (72 + j * 20, 388 + i * 20, RED if (i * 10 + j) < 36 else LINE))
    b.append(arrow(300, 200, 380, 200))
    b.append(box(400, 150, 300, 110, ["效应量", "重做后平均只剩原来的一半左右"], accent=GOLD, tsize=14))
    b.append(T(730, 180, "留下来的是什么", 13, INK2, "start", "h"))
    b.append(T(730, 208, "方向大致对的结论还在，", 12, INK3, "start"))
    b.append(T(730, 230, "「有多大」基本都被高估。", 12, INK3, "start"))
    b.append(T(70, 616, "36% 不是「64 个骗子」，是一整套让好看结果更容易出现的机制。", 12.5, INK3, "start"))
    out("f135_replication", 1060, 644, b)


def f136():
    b = [title(70, 50, "四个漏洞，叠在一起就出事", 19),
         sub(70, 72, "每一个单独看都不算作弊，合起来就制造了「显著」")]
    cells = [("样本太小", "20 个人里碰巧出现差异的概率不低；下次自然不显著", TEAL),
             ("分析的自由度", "剔谁、分组、控制什么、用哪个指标，总有一个能让结果好看", RED),
             ("只报好看的", "测了六个指标，只写那个有差异的", GOLD),
             ("只发显著的", "「没差异」的研究发不出去，锁在抽屉里", INK3)]
    for i, (t, s, col) in enumerate(cells):
        x = 70 + (i % 2) * 480
        y = 110 + (i // 2) * 170
        b.append(box(x, y, 440, 140, [t] + wrap(s, 24), accent=col, tsize=15, bsize=11.5, align="start", pad=20))
    b.append(T(70, 476, "四个漏洞的共同点：它们都不需要人故意造假。", 13, INK2, "start"))
    out("f136_holes", 1060, 502, b)


def f137():
    b = [title(70, 50, "96% 的样本，来自 12% 的人", 19),
         sub(70, 72, "WEIRD：西方、受教育、工业化、富裕、民主")]
    b.append(T(70, 120, "顶级心理学期刊的样本来源", 12.5, INK2, "start", "h"))
    for i in range(10):
        for j in range(10):
            n = i * 10 + j
            b.append('<rect x="%d" y="%d" width="18" height="18" rx="2" fill="%s"/>'
                     % (72 + j * 22, 140 + i * 22, RED if n < 96 else "#e8e2d2"))
    b.append(T(72, 388, "96% WEIRD　4% 其他", 12, RED, "start", "h"))
    b.append(box(400, 140, 250, 200, ["世界人口", "WEIRD 社会约占 12%"], accent=GOLD, tsize=14))
    b.append(box(700, 140, 280, 200, ["结论却写成", "「人类倾向于……」"], accent=RED, tsize=14))
    b.append(T(70, 452, "有些视错觉、公平观念、自我描述，在不同社会里差别很大。", 12.5, INK3, "start"))
    b.append(T(70, 476, "不是「西方人错了」，是「只有一类人被研究过」。", 12.5, INK3, "start"))
    out("f137_weird", 1060, 500, b)


def f138():
    b = [title(70, 50, "标签的双刃：一个词，改两条路", 19),
         sub(70, 72, "同一个行为，贴上名字之后，期待变了，解释也变了")]
    b.append(box(70, 120, 220, 100, ["一个行为", "上课坐不住、作业拖"], accent=INK3, tsize=14))
    b.append(arrow(292, 170, 360, 170))
    b.append(box(364, 120, 260, 100, ["一个标签", "「多动」「懒」「不是读书的料」"], accent=RED, tsize=14))
    b.append(arrow(626, 152, 700, 110))
    b.append(arrow(626, 190, 700, 250))
    b.append(box(704, 76, 300, 90, ["别人的期待变了", "盯着你犯错、少给你机会"], accent=RED, tsize=13.5))
    b.append(box(704, 210, 300, 90, ["你自己的解释变了", "「我就是这样」，不再试"], accent=GOLD, tsize=13.5))
    b.append(arrow(854, 168, 854, 206, RED, 1.6))
    b.append(T(70, 350, "标签有用：能沟通、能报销、能积累研究。代价是它容易盖住一个人其余的部分。", 12.5, INK3, "start"))
    b.append(T(70, 374, "所以这本书不写诊断标准——那是专业评估的事，不是一本童书该做的。", 12.5, INK3, "start"))
    out("f138_labels", 1060, 400, b)


for f in (f101, f102, f103, f104, f105, f106, f107, f108, f109, f110, f111, f112,
          f113, f114, f115, f116, f117, f118, f119, f120, f121, f122, f123, f124, f125,
          f126, f127, f128, f129, f130, f131, f132, f133, f134, f135, f136, f137, f138):
    f()
