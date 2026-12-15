# -*- coding: utf-8 -*-
"""figs_art2.py — 艺术下卷《一幅画凭什么挂进博物馆？》全部插图（f3101—f3136）"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import svgkit as _sk
from svgkit import (svg, T, line, arrow, curve, box, chip, dot, title, sub, wrap,
                    axis, axisv, grid, bracket, badge)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "art2-kids", "assets")
os.makedirs(A, exist_ok=True)

PAPER = "#f5f1e6"
INK = "#201c18"; INK2 = "#4a443c"; INK3 = "#8b8272"
RED = "#8a3a24"; TEAL = "#2c4f5a"; GOLD = "#a67f28"
LINE = "#d9d0bd"; CARD = "#fdfbf3"; SOFT = "#eee7d6"

_sk.PAPER, _sk.INK, _sk.INK2, _sk.INK3 = PAPER, INK, INK2, INK3
_sk.RED, _sk.TEAL, _sk.GOLD, _sk.LINE, _sk.CARD = RED, TEAL, GOLD, LINE, CARD
_sk.STYLE = ('<style>text{font-family:"PingFang SC","Noto Sans SC",system-ui,sans-serif;fill:%s}'
             '.serif{font-family:"Songti SC","Noto Serif SC",serif}'
             '.h{font-weight:600;fill:%s}.m{fill:%s}</style>' % (INK, INK, INK2))

FNS = []
def reg(fn):
    FNS.append(fn); return fn

def out(name, w, h, body):
    s = svg(w, h, body)
    open(os.path.join(A, name + ".svg"), "w", encoding="utf-8").write(s)

def axish(x0, y, x1, ticks=(), labels=(), size=10.5):
    o = [line(x0, y, x1, y, INK2, 1.5, marker="ar")]
    step = (x1 - x0 - 20) / max(len(ticks) - 1, 1)
    for i, t in enumerate(ticks):
        xx = x0 + i * step
        o.append(line(xx, y - 4, xx, y + 4, INK2, 1.2))
        if i < len(labels) and labels[i]:
            o.append(T(xx, y + 18, labels[i], size, INK3))
    return "\n".join(o), step

def flow(items, x0, y, w, colors, boxh=44):
    """横向流程链：items=[文字]，colors=[色]"""
    n = len(items); gap = 26
    bw = (w - gap * (n - 1)) / n
    b = []
    for i, (s, c) in enumerate(zip(items, colors)):
        x = x0 + i * (bw + gap)
        b.append(box(x, y, bw, boxh, [s], CARD, c, c, tsize=11))
        if i < n - 1:
            b.append(arrow(x + bw + 3, y + boxh / 2, x + bw + gap - 3, y + boxh / 2, INK3, 1.4))
    return b


@reg
def f3101_map():
    b = [title(56, 46, "认定权一路流转", 17),
         sub(56, 66, "从画架到博物馆的九站。每一站，都有新的人接住这幅画。")]
    b += flow(["画架", "赞助", "学院", "独立展", "复制", "摄影", "认定", "修复", "博物馆"],
              50, 130, 590, [INK2, RED, GOLD, GOLD, TEAL, TEAL, GOLD, RED, TEAL], 46)
    notes = ["谁画的", "谁出钱", "谁立规矩", "谁搭台", "谁传播", "谁抢走像", "谁说了算", "谁让它活", "谁保存"]
    for i, s in enumerate(notes):
        x = 50 + i * (590 - 26 * 8) / 9 + (590 - 26 * 8) / 9 / 2
        b.append(T(x, 196, s, 9.5, INK3, "middle"))
    b.append(T(56, 236, "认定权像接力棒：从教堂宫廷，传到学院、公众、市场，再到博物馆——传一次，画的身份就厚一层。", 10, INK2, "start"))
    out("f3101_map", 680, 260, b)


@reg
def f3102_road():
    b = [title(56, 46, "画完成之后", 17),
         sub(56, 66, "收藏、展示、评论、复制、修复、入藏——六站小环，转一圈，画厚一层。")]
    cx, cy, r = 340, 210, 110
    import math
    steps = ["收藏", "展示", "评论", "复制", "修复", "入藏"]
    cols = [RED, GOLD, GOLD, TEAL, RED, TEAL]
    for i, (s, c) in enumerate(zip(steps, cols)):
        a = -math.pi / 2 + i * 2 * math.pi / 6
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        b.append(box(x - 44, y - 20, 88, 40, [s], CARD, c, c, tsize=12))
        a2 = a + 2 * math.pi / 6
        x2, y2 = cx + r * math.cos(a2), cy + r * math.sin(a2)
        b.append(arrow(x + 44 * math.cos(a + 1.2), y + 20 * math.sin(a + 1.2),
                       x2 - 44 * math.cos(a2 - 1.2), y2 - 20 * math.sin(a2 - 1.2), INK3, 1.3))
    b.append(dot(cx, cy, 26, PAPER, GOLD, 1.4))
    b.append(T(cx, cy + 4, "画的\n一生", 10.5, GOLD, "middle", "h"))
    out("f3102_road", 680, 380, b)


@reg
def f3103_patron():
    b = [title(56, 46, "三种赞助模式", 17),
         sub(56, 66, "出钱的人不同，画的用途、内容、尺度都不同。")]
    rows = [
        ("教堂", RED, "信仰出钱 · 服务仪式 · 尺度大 · 题材遵教义", "谁进门谁看"),
        ("宫廷", GOLD, "权力出钱 · 服务体面 · 尺度中 · 题材颂扬", "一小圈人看"),
        ("市场", TEAL, "买家出钱 · 服务口味 · 尺度小 · 题材自由", "愿意掏钱的看"),
    ]
    y = 100
    for name, c, mid, right in rows:
        b.append(box(56, y, 90, 56, [name], CARD, c, c, tsize=13))
        b.append(box(156, y, 330, 56, [mid], CARD, None, None, tsize=10.5))
        b.append(box(496, y, 134, 56, [right], SOFT, None, c, tsize=10.5))
        y += 70
    b.append(T(56, 340, "观众越大，画越要照顾共识；观众越小，画越能容纳个性。", 10, INK2, "start"))
    out("f3103_patron", 680, 360, b)


@reg
def f3104_church():
    b = [title(56, 46, "教堂赞助", 17),
         sub(56, 66, "钱来自信仰，画服务于仪式，内容服从教义。")]
    b.append(box(60, 96, 200, 130, ["委托链", "教会出钱", "画家接活", "信众观看"], CARD, RED, RED, tsize=12))
    b.append(box(300, 96, 200, 130, ["画的职责", "讲清故事", "镇住空间", "service 仪式"], CARD, RED, RED, tsize=12))
    b.append(box(540, 96, 92, 130, ["寿命", "跟建筑\n同在"], CARD, RED, RED, tsize=11))
    b.append(T(56, 262, "画是信仰的道具，不是艺术家的私物——画完，画就归教堂、归信仰。", 10, INK2, "start"))
    b.append(T(56, 288, "好处：规模大、题材稳、需求稳定。代价：个人表达要听命于教义。", 10, INK3, "start"))
    out("f3104_church", 680, 310, b)


@reg
def f3105_market():
    b = [title(56, 46, "市场模式", 17),
         sub(56, 66, "画家画、画商卖、买家看——画的命运，从「听命」变成「随行情」。")]
    b += flow(["画家", "画商", "买家", "行情"], 90, 110, 500, [INK2, RED, TEAL, GOLD], 46)
    b.append(box(120, 200, 440, 92, ["画商的新角色", "找画家 · 找买家 · 定价格 · 造声势",
                                     "画第一次有了「行情」：去年和今年，不是一个价"], CARD, RED, RED, tsize=12))
    b.append(T(56, 330, "行情是市场给画的体温计——量出来的不是好坏，是此刻多少人想要它。", 10, INK2, "start"))
    out("f3105_market", 680, 356, b)


@reg
def f3106_court():
    b = [title(56, 46, "宫廷赞助", 17),
         sub(56, 66, "俸禄换走自由，换来稳定——画家的性格，常藏在他选的雇主里。")]
    b.append(box(70, 100, 250, 150, ["御用画师", "领俸禄 · 有头衔", "画归宫廷所有", "题材对上主人形象"], CARD, GOLD, GOLD, tsize=12))
    b.append(box(370, 100, 250, 150, ["接受交易的两种人", "留下：一生安稳、体面", "出走：自由、但自己找饭吃"], CARD, GOLD, GOLD, tsize=12))
    b.append(arrow(320, 175, 370, 175, INK3, 1.4))
    b.append(T(56, 288, "宫廷画雍容、题材偏颂扬——权力要的是「把我的时代画得体面」。", 10, INK2, "start"))
    out("f3106_court", 680, 312, b)


@reg
def f3107_academy():
    b = [title(56, 46, "认定权的集中", 17),
         sub(56, 66, "从教堂宫廷，搬进一个有章程的机构——画行有了统一的尺子。")]
    b += flow(["教堂 / 宫廷", "学院", "沙龙"], 110, 120, 460, [RED, GOLD, GOLD], 48)
    b.append(box(130, 210, 420, 108, ["学院的四件工具", "题材分等级 · 画法有标准", "训练成体系 · 展览做裁决"], CARD, GOLD, GOLD, tsize=12))
    b.append(T(56, 352, "正统给学画的人省了试错成本，也让「不合大纲」的好东西难以入场。", 10, INK2, "start"))
    out("f3107_academy", 680, 376, b)


@reg
def f3108_salon():
    b = [title(56, 46, "沙龙：一年一度的公开裁决", 17),
         sub(56, 66, "入围与落选，挂的位置都在说话——评审团握着认定权。")]
    b.append(box(70, 96, 540, 44, ["入选区：视线高度 = 荣誉地带", "顶天立地 = 边缘待遇"], SOFT, GOLD, GOLD, tsize=11))
    for i, (y, s) in enumerate([(150, "入选"), (170, "入选"), (190, "入选")]):
        b.append(box(110 + i * 170, y, 120, 40, [s], CARD, TEAL, TEAL, tsize=11))
    b.append(box(70, 250, 540, 44, ["落选区：退回画室——后来他们自己搭台（下一章）"], CARD, RED, RED, tsize=11))
    b.append(T(56, 330, "画家彼此打探「挂哪儿了」——一个词，就报出当年的地位。", 10, INK2, "start"))
    out("f3108_salon", 680, 354, b)


@reg
def f3109_canon():
    b = [title(56, 46, "规矩的两面", 17),
         sub(56, 66, "保护传统的纯度，也挡住新路的出路。")]
    b.append(box(70, 100, 260, 170, ["规矩的正面", "教学可批量", "评审可公开", "共识可积累", "「落选」可定义"], CARD, TEAL, TEAL, tsize=12))
    b.append(box(370, 100, 260, 170, ["规矩的背面", "标准与权力绑定", "更新变慢", "不满积累", "反抗在酝酿"], CARD, GOLD, GOLD, tsize=12))
    b.append(arrow(330, 185, 370, 185, INK3, 1.4))
    b.append(T(56, 306, "没有规矩，教不出人；只有规矩，养不出新——问题从来是「标准会不会换血」。", 10, INK2, "start"))
    out("f3109_canon", 680, 330, b)


@reg
def f3110_training():
    b = [title(56, 46, "学院训练的阶梯", 17),
         sub(56, 66, "从素描起步，按题材分等，一步步升格——规矩可教、可评、可查。")]
    b += flow(["素描", "临本", "人物", "历史画"], 110, 110, 460, [TEAL, TEAL, GOLD, GOLD], 46)
    ladder = [("第一级", "对着石膏与版画练手"), ("第二级", "人体写生，解刨入门"), ("第三级", " compete 竞争奖项，等承认")]
    b.append(box(120, 196, 440, 110, ["训练体系还生产「共同的眼睛」", "全国学生照同一套教具与临本训练", "审美口径统一：评审有共识，买画也有共识"], CARD, TEAL, TEAL, tsize=12))
    b.append(T(56, 340, "教育是认定权的长期工程：它不评判任何一幅画，却决定了十年后什么「看起来对」。", 10, INK2, "start"))
    out("f3110_training", 680, 364, b)


@reg
def f3111_independent():
    b = [title(56, 46, "独立展览：认定权被抢回一部分", 17),
         sub(56, 66, "官方拒了 → 自己搭台 → 自定标准 → 请公众看。")]
    b += flow(["官方拒绝", "自己搭台", "自定标准", "公众裁决"], 90, 116, 500, [RED, GOLD, GOLD, TEAL], 46)
    b.append(box(110, 206, 460, 100, ["真正破的局", "「公众」第一次成了评委", "认定权裂出一条自下而上的通道——打开就关不上"], CARD, GOLD, GOLD, tsize=12))
    b.append(T(56, 342, "展览一天就散，画的旅程才刚开始：口碑、市场、时间，三条绳一起拉。", 10, INK2, "start"))
    out("f3111_independent", 680, 366, b)


@reg
def f3112_rebel():
    b = [title(56, 46, "反抗的出口", 17),
         sub(56, 66, "独立展给不被认可的人一个台，也给新画法一个窝。")]
    b.append(box(70, 100, 300, 130, ["小团体的分工", "租场地 · 印目录", "拉赞助 · 应付记者", "像一家临时公司"], CARD, GOLD, GOLD, tsize=12))
    b.append(box(400, 100, 220, 130, ["新画法的窝", "没人买的画", "有人接手;\n有人传名"], CARD, GOLD, GOLD, tsize=12))
    b.append(arrow(370, 165, 400, 165, INK3, 1.4))
    b.append(T(56, 268, "艺术史的许多转折点，其实是组织史：能持续输出展览与声明的小团体，才让新东西活下来。", 10, INK2, "start"))
    out("f3112_rebel", 680, 292, b)


@reg
def f3113_self():
    b = [title(56, 46, "自定标准", 17),
         sub(56, 66, "不被认可的人，自己定尺子、自己请观众——但也要自己回答「凭什么是这些画」。")]
    b.append(box(70, 100, 280, 150, ["官方标准", "背后是权力", "写进章程与教纲", "违反 = 出局"], CARD, RED, RED, tsize=12))
    b.append(box(380, 100, 240, 150, ["独立标准", "背后是主张", "写进宣言与前言", "违反 = 退出团体"], CARD, GOLD, GOLD, tsize=12))
    b.append(arrow(350, 175, 380, 175, INK3, 1.4))
    b.append(T(56, 284, "主张要靠作品和文字一遍遍证明——这就是为什么独立运动总伴随宣言。", 10, INK2, "start"))
    out("f3113_self", 680, 308, b)


@reg
def f3114_circulation():
    b = [title(56, 46, "独立展之后的流通", 17),
         sub(56, 66, "绕开官方后，画要靠口碑、市场与时间，慢慢被广泛认可。")]
    for i, (s, c, dy) in enumerate([("展览当天", GOLD, 0), ("画商接手", RED, 46), ("藏家私聊", TEAL, 92), ("批评跟进", GOLD, 138)]):
        b.append(box(70 + i * 8, 104 + dy, 260, 40, [s], CARD, c, c, tsize=11))
        if i < 3:
            b.append(arrow(200, 146 + dy, 200, 182 + dy, INK3, 1.3))
    b.append(box(370, 104, 250, 176, ["三条绳一起拉", "口碑 · 市场 · 时间", "许多今天被供起来的名字，", "当年在这三条绳上熬过十几年"], CARD, TEAL, TEAL, tsize=11.5))
    out("f3114_circulation", 680, 300, b)


@reg
def f3115_repro():
    b = [title(56, 46, "复制的三种方式", 17),
         sub(56, 66, "版画、照片、印刷——成本递减，受众渐宽，「原作」反而越站越稳。")]
    rows = [("版画", RED, "手工刻板", "一版限量 · 数百张"), ("照片", TEAL, "机器拍摄", "一卷多张 · 数千张"), ("印刷", GOLD, "制版批量", "一次万册 · 无上限")]
    y = 104
    for name, c, m1, m2 in rows:
        b.append(box(60, y, 80, 50, [name], CARD, c, c, tsize=12.5))
        b.append(box(150, y, 170, 50, [m1], CARD, None, None, tsize=11))
        b.append(box(330, y, 240, 50, [m2], SOFT, None, c, tsize=11))
        y += 62
    b.append(T(56, 310, "复制越便宜，画的受众越宽——物以稀为贵的逻辑，在复制时代被反向放大。", 10, INK2, "start"))
    out("f3105_repro" if False else "f3115_repro", 680, 334, b)


@reg
def f3116_print():
    b = [title(56, 46, "版画：画第一次离开画架", 17),
         sub(56, 66, "刻板是原作，印纸是复制品——一张刻板，印出成百上千张。")]
    b += flow(["画稿", "刻板", "刷墨", "印纸 ×N"], 100, 112, 480, [INK2, RED, RED, TEAL], 46)
    b.append(box(120, 200, 440, 96, ["「翻译」的学问", "明暗怎么简化、细节怎么取舍，刻工要做主", "好的翻刻版画本身就是创作——黑白语法的设计者"], CARD, RED, RED, tsize=12))
    b.append(T(56, 330, "版画让画走进普通人家——受众从少数人，变成多数人。", 10, INK2, "start"))
    out("f3116_print", 680, 354, b)


@reg
def f3117_print2():
    b = [title(56, 46, "照片复制与画册时代", 17),
         sub(56, 66, "拍一下就能复制——画册成了随身小美术馆。")]
    b.append(box(80, 100, 250, 140, ["照片复制", "拍一下即得", "色差、裁切、缩放", "信息 ≠ 在场"], CARD, TEAL, TEAL, tsize=12))
    b.append(box(370, 100, 240, 140, ["画册的账", "几十张图 = 小美术馆", "视野空前地宽", "手指却离原作更远"], CARD, TEAL, TEAL, tsize=12))
    b.append(T(56, 280, "广度与在场，从照片复制那天起就是一对需要权衡的变量——今天看屏幕，权衡的同一条。", 10, INK2, "start"))
    out("f3117_print2", 680, 304, b)


@reg
def f3118_authenticity():
    b = [title(56, 46, "唯一性的账", 17),
         sub(56, 66, "原作唯一、复制品无数——价值一半在画本身，一半在唯一。")]
    b.append(box(70, 100, 280, 150, ["原作", "是所有复制的源头", "复制越多，指向越多", "「源头地位」无法被复制"], CARD, RED, RED, tsize=12))
    b.append(box(370, 100, 240, 150, ["复制品", "负责传播与信息", "是原作最好的广告", "博物馆的长队，一半刚看过大图"], CARD, TEAL, TEAL, tsize=12))
    b.append(arrow(350, 175, 370, 175, INK3, 1.4))
    b.append(T(56, 284, "复制越多，原作越贵——看似矛盾，其实是同一件事的两面。", 10, INK2, "start"))
    out("f3118_authenticity", 680, 308, b)


@reg
def f3119_photo():
    b = [title(56, 46, "照片抢走了「像」", 17),
         sub(56, 66, "拍一下，又快又像——画人像的手艺，有了更便宜的替代。")]
    b.append(box(80, 100, 250, 140, ["照片的优势", "更快：几秒 vs 数日", "更准：镜头的几何", "门槛降到极低"], CARD, TEAL, TEAL, tsize=12))
    b.append(box(370, 100, 240, 140, ["画家的出路", "改行做摄影师", "手艺还在，工具换了", "构图用光抓神态全通用"], CARD, TEAL, TEAL, tsize=12))
    b.append(T(56, 280, "一门手艺的出口被堵住时，手艺常常绕道流进新技术里——画家的眼睛成了最早摄影师的眼睛。", 10, INK2, "start"))
    out("f3119_photo", 680, 304, b)


@reg
def f3120_like():
    b = [title(56, 46, "「像」的分家", 17),
         sub(56, 66, "照片管像，绘画管表达——两个维度，各走各的路。")]
    b.append(box(70, 100, 270, 160, ["照片拼「捕捉」", "时机 · 瞬间", "真实感", "现场的证词"], CARD, TEAL, TEAL, tsize=12))
    b.append(box(360, 100, 260, 160, ["绘画拼「组织」", "形状 · 颜色 · 秩序", "取舍与意图", "画家的判断"], CARD, GOLD, GOLD, tsize=12))
    b.append(T(56, 296, "竞争最激烈的时候，恰恰是分工最清楚的时候——这条生意经，艺术史一样成立。", 10, INK2, "start"))
    out("f3120_like", 680, 320, b)


@reg
def f3121_shift():
    b = [title(56, 46, "绘画的转向", 17),
         sub(56, 66, "从「记录像」到「表达心」——画的活法在照片逼迫下换了。")]
    b += flow(["记录像", "→", "表达心", "→", "研究自己"], 90, 116, 500, [TEAL, INK3, GOLD, INK3, GOLD], 46)
    b.append(box(110, 206, 460, 100, ["被迫自问的时刻，是最有创造力的时刻", "印象派的光 · 立体派的多视点 · 抽象派的纯形式", "都是「画到底是什么」这道自问题的答案"], CARD, GOLD, GOLD, tsize=12))
    out("f3121_shift", 680, 340, b)


@reg
def f3122_newrole():
    b = [title(56, 46, "照片给不了的维度", 17),
         sub(56, 66, "画不必拼像——拼感受、表达、观念，与一次性的相遇。")]
    dims = [("尺度", "三米的画 ≠ 三寸的图", RED), ("质感", "笔触厚薄要走近才看到", TEAL),
            ("沉淀", "颜料老化出的包浆", GOLD), ("相遇", "你在那里，它在那里", INK2)]
    y = 100
    for s, d, c in dims:
        b.append(chip(90, y, s, color=c))
        b.append(box(160, y - 8, 380, 40, [d], CARD, None, c, tsize=11))
        y += 54
    b.append(T(56, 330, "屏幕时代的绘画反而更值钱——因为它垄断了这些「复制不走」的东西。", 10, INK2, "start"))
    out("f3122_newrole", 680, 354, b)


@reg
def f3123_triad():
    b = [title(56, 46, "认定的三方", 17),
         sub(56, 66, "批评定调、美术馆入藏、市场定价——三方合力，画才有了分量。")]
    b.append(box(70, 100, 180, 150, ["批评", "解释权", "写文章定调", "靠说服"], CARD, GOLD, GOLD, tsize=12))
    b.append(box(280, 100, 180, 150, ["美术馆", "在场权", "收藏与展出", "正式户口"], CARD, TEAL, TEAL, tsize=12))
    b.append(box(490, 100, 130, 150, ["市场", "定价权", "价格认定", "最敏感"], CARD, RED, RED, tsize=12))
    b.append(T(56, 288, "三站都经过的画才算进入正典；只走一两站的，就成了各自的悬案。", 10, INK2, "start"))
    out("f3123_triad", 680, 312, b)


@reg
def f3124_critic():
    b = [title(56, 46, "三方的拉扯与成全", 17),
         sub(56, 66, "节奏不同、谁也不服谁——恰好互相纠偏。")]
    b.append(box(80, 100, 240, 140, ["批评嫌市场庸俗", "等热劲过去", "只写看得懂的"], CARD, GOLD, GOLD, tsize=11.5))
    b.append(box(340, 100, 130, 140, ["美术馆", "两头都看", "等冷下来再收"], CARD, TEAL, TEAL, tsize=11.5))
    b.append(box(490, 100, 130, 140, ["市场", "在美术馆收后追涨"], CARD, RED, RED, tsize=11.5))
    b.append(T(56, 276, "认定系统的稳健，来自权力的互相看不顺眼——这是它比「一锤定音」更好的地方。", 10, INK2, "start"))
    out("f3124_critic", 680, 300, b)


@reg
def f3125_museum():
    b = [title(56, 46, "美术馆入藏", 17),
         sub(56, 66, "收藏、展出，给画一个正式户口——认的不只是「现在好」，更是「值得留下来」。")]
    b += flow(["送审", "入藏", "编目", "展线", "库房"], 80, 116, 520, [TEAL, TEAL, TEAL, GOLD, TEAL], 44)
    b.append(box(120, 204, 440, 96, ["展签小窍门", "看入藏年份——读出这座馆自己的口味变迁", "藏品清单是一部慢慢写成的正典史"], CARD, TEAL, TEAL, tsize=12))
    out("f3125_museum", 680, 334, b)


@reg
def f3126_market():
    b = [title(56, 46, "市场定价", 17),
         sub(56, 66, "价格是认定的期货——押的不是「现在是什么」，是「未来会被认成什么」。")]
    b.append(axis(150, 230, 590, ticks=[150, 590], labels=["创作时", "几十年后"]))
    b.append(curve(150, 220, 270, 140, 420, 190, RED, 2))
    b.append(curve(420, 190, 500, 100, 590, 70, GOLD, 2))
    b.append(T(190, 130, "生前几乎无人问津", 10.5, INK2, "start"))
    b.append(T(420, 94, "身后被重新发现", 10.5, GOLD, "start"))
    b.append(T(56, 262, "批评和美术馆都慢，市场却要当场拍板——抢跑对了是神话，错了是泡沫。", 10, INK2, "start"))
    out("f3126_market", 680, 286, b)


@reg
def f3127_restore():
    b = [title(56, 46, "修复：在两个忠之间走钢丝", 17),
         sub(56, 66, "对画家本意的忠，对历史经历的忠——每一次干预都要记录在案。")]
    b.append(box(80, 100, 250, 150, ["修旧如旧派", "只处理危险部分", "痕迹也是履历", "修得太新 = 抹掉履历"], CARD, RED, RED, tsize=11.5))
    b.append(box(360, 100, 240, 150, ["修旧如初派", "画家本意至上", "当年的颜色更亮", "修回落笔那一刻"], CARD, GOLD, GOLD, tsize=11.5))
    b.append(box(120, 270, 440, 44, ["现代主流：按对象取平衡——但永远忠于「可追溯」"], SOFT, TEAL, TEAL, tsize=11.5))
    out("f3127_restore", 680, 338, b)


@reg
def f3128_authentic():
    b = [title(56, 46, "真伪：证据链两股拧成", 17),
         sub(56, 66, "科学管材料，眼睛管笔触——缺一股都会断。")]
    b.append(box(70, 100, 290, 160, ["科学这条线", "颜料成分分析", "查「这个蓝当时还不存在」", "显微镜看层次顺序"], CARD, TEAL, TEAL, tsize=11.5))
    b.append(box(390, 100, 220, 160, ["眼光这条线", "「这一笔像不像他」", "风格与习惯的比对", "经验不可替代"], CARD, GOLD, GOLD, tsize=11.5))
    b.append(T(56, 296, "仪器读的是材料，认定靠两条线拧成一股——证据链必须可检验、可推翻。", 10, INK2, "start"))
    out("f3128_authentic", 680, 320, b)


@reg
def f3129_attribution():
    b = [title(56, 46, "署名与归属", 17),
         sub(56, 66, "名字是画的另一种颜料——归属一变，身价与地位同时变。")]
    b += flow(["佚名", "归入作坊", "归入年代", "归入画家"], 90, 116, 500, [INK3, GOLD, TEAL, RED], 46)
    b.append(box(120, 206, 440, 96, ["无名的多数", "留名的是少数，大量画作只有「某作坊」", "把无名的画归回时代与作坊，是归属研究的大头"], CARD, GOLD, GOLD, tsize=12))
    out("f3129_attribution", 680, 336, b)


@reg
def f3130_protect():
    b = [title(56, 46, "保护的日常", 17),
         sub(56, 66, "最贵的是「稳定」——最好的保护，常常是「不给它刺激」。")]
    items = [("恒温恒湿", TEAL), ("限量照明", GOLD), ("展后休眠", RED), ("档案随身", TEAL)]
    for i, (s, c) in enumerate(items):
        b.append(box(70 + i * 140, 104, 124, 56, [s], CARD, c, c, tsize=11.5))
    b.append(box(90, 190, 500, 90, ["展示与保存，永远在互相商量", "你看到的每一次特展，背后都是一场关于寿命的谈判", "库房里十年没展出的画，不是被遗忘，是被「省着用」"], CARD, TEAL, TEAL, tsize=12))
    out("f3130_protect", 680, 306, b)


@reg
def f3131_screens():
    b = [title(56, 46, "媒介的四层叠加", 17),
         sub(56, 66, "画架、照片、屏幕、生成——层层叠上，注意力与认定权跟着搬家。")]
    b += flow(["画架", "照片", "屏幕", "生成"], 100, 116, 480, [RED, TEAL, TEAL, GOLD], 46)
    subs_ = ["注意力在画前", "注意力在画册", "注意力在信息流", "问「图是谁做的」"]
    for i, s in enumerate(subs_):
        bw = (480 - 26 * 3) / 4
        x = 100 + i * (bw + 26)
        b.append(T(x + bw / 2, 186, s, 9.5, INK3, "middle"))
    b.append(T(56, 226, "注意力往哪走，认定权就跟到哪——给生成作品查数据来源，是最新的一次搬家。", 10, INK2, "start"))
    out("f3131_screens", 680, 250, b)


@reg
def f3132_flow():
    b = [title(56, 46, "图像的潮水", 17),
         sub(56, 66, "「看」正在从凝视变成扫描——慢看成了稀缺品。")]
    b.append(axis(90, 240, 340, ticks=[90, 215, 340], labels=["图少", "图多", "洪流"]))
    b.append(curve(90, 232, 240, 200, 340, 110, TEAL, 2.2))
    b.append(T(348, 106, "看的耐心 ↓", 10.5, RED, "start"))
    b.append(box(380, 200, 220, 90, ["博物馆的应对", "限流 · 预约 · 静音展厅", "把「慢看」做成奢侈品服务"], CARD, TEAL, TEAL, tsize=11.5))
    out("f3132_flow", 680, 300, b)


@reg
def f3133_infinite():
    b = [title(56, 46, "图像无穷之后", 17),
         sub(56, 66, "「画什么」不再稀缺，「为什么画」成了稀缺。")]
    b.append(box(70, 100, 270, 160, ["机器能给的", "任何形象可搜可生成", "高效出图", "无限产能"], CARD, TEAL, TEAL, tsize=12))
    b.append(box(360, 100, 250, 160, ["人要给的理由", "体验的 · 观念的", "关系的理由", "亲手做的不可再生"], CARD, GOLD, GOLD, tsize=12))
    b.append(T(56, 296, "这个时代对绘画要求更高了，但方向更清楚：要机器给不出的东西。", 10, INK2, "start"))
    out("f3133_infinite", 680, 320, b)


@reg
def f3134_museumfuture():
    b = [title(56, 46, "博物馆的新课题", 17),
         sub(56, 66, "修复的对象本身会消失——保护从「抗老化」变成「抗过时」。")]
    qs = [("生成作品算不算原作", RED), ("代码坏了怎么修", TEAL), ("屏幕老化谁负责", GOLD), ("格式过时怎么迁移", RED)]
    y = 104
    for s, c in qs:
        b.append(box(80, y, 360, 44, [s], CARD, c, c, tsize=11.5))
        y += 56
    b.append(box(470, 104, 150, 200, ["文件格式过时的速度", "远快于", "颜料开裂的速度"], CARD, GOLD, GOLD, tsize=11.5))
    b.append(T(56, 336, "上一章的修复难题，在这一章变成了「对象本身会消失」。", 10, INK2, "start"))
    out("f3134_museumfuture", 680, 360, b)


@reg
def f3135_view():
    b = [title(56, 46, "带回家的三个判断", 17),
         sub(56, 66, "认定权在流动 · 复制改变身份 · 保护是另一种认定。")]
    rows = [("判断一", RED, "认定权在流动", "先问它被谁认定、什么时候被认定"),
            ("判断二", TEAL, "复制改变身份", "分清看的是原作还是复制品"),
            ("判断三", GOLD, "保护是另一种认定", "博物馆的选择，也在定义「什么值得留」")]
    y = 104
    for tag, c, main, d in rows:
        b.append(box(70, y, 76, 60, [tag], CARD, c, c, tsize=12))
        b.append(box(156, y, 220, 60, [main], CARD, None, c, tsize=11.5))
        b.append(box(386, y, 234, 60, [d], SOFT, None, c, tsize=10.5))
        y += 74
    b.append(T(56, 336, "多问一句「它是怎么到我面前的」——画的表面给你美，画的来路给你理解。", 10, INK2, "start"))
    out("f3135_view", 680, 360, b)


@reg
def f3136_chrono():
    b = [title(56, 46, "认定权的六百年", 17),
         sub(56, 66, "红＝钱与保护，蓝＝复制与媒介，金＝认定。轴上间隔不等比。")]
    ax, step = axish(70, 150, 620, ticks=range(12),
                    labels=["1450", "1550", "1648", "1769", "1839", "1855", "1874", "1900", "1917", "1964", "1990s", "今天"])
    ups = [("版画", RED, True), ("学院", GOLD, False), ("沙龙", GOLD, True), ("独展", GOLD, False),
           ("照片", TEAL, True), ("落选展", GOLD, False), ("印象派", GOLD, True), ("正典化", TEAL, False),
           ("现成品", RED, True), ("修复学", RED, False), ("屏幕", TEAL, True), ("生成", GOLD, False)]
    for i, (s, c, up) in enumerate(ups):
        x = 70 + i * step
        b.append(dot(x, 150, 4, PAPER, c, 1.5))
        b.append(T(x, 126 if up else 178, s, 8.8, c, "middle", "h"))
    b.append(T(70, 214, "认定权像接力棒，一路换手——每次换手，都多一批人有机会进场。", 10, INK2, "start"))
    out("f3136_chrono", 680, 238, b)


if __name__ == "__main__":
    for f in FNS:
        f()
    print("共 %d 张" % len(FNS))
