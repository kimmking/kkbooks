# -*- coding: utf-8 -*-
"""figs_soc1.py — 社会上《一群人是怎么「社会」起来的?》全部插图（f3801—f3836）"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import svgkit as _sk
from svgkit import svg, T, line, arrow, curve, box, chip, dot, title, sub, axis, axisv, badge

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "soc1-kids", "assets")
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
def f3801():
    b = [title(56, 40, "全书一条线", 17),
         sub(56, 62, "社会化 → 角色 → 群体 → 分层 → 城市 → 组织 → 变迁 → 想象力")]
    row1 = ["社会化", "角色", "群体", "分层"]
    row2 = ["城市", "组织", "变迁", "想象力"]
    cols = [RED, TEAL, RED, TEAL]
    cols2 = [RED, TEAL, GOLD, GOLD]
    for i in range(4):
        b.append(box(56 + i * 152, 96, 130, 44, [row1[i]], CARD, cols[i], cols[i], tsize=13))
        b.append(box(56 + i * 152, 156, 130, 44, [row2[i]], CARD, cols2[i], cols2[i], tsize=13))
    for y in (118, 178):
        for i in range(3):
            b.append(arrow(56 + i * 152 + 132, y, 56 + i * 152 + 150, y, INK3, 1.5))
    b.append(arrow(577, 140, 577, 154, INK3, 1.5))
    b.append(T(340, 240, "八步一个问题：一群人是怎么「社会」起来的", 12, INK3))
    out("f3801", 680, 276, b)


@reg
def f3802():
    b = [title(56, 40, "三条线索", 17),
         sub(56, 62, "红·群 管人怎么聚成群 · 青·位 管位置怎么撑起结构 · 金·变 管结构怎么挪与怎么看")]
    b.append(box(56, 96, 176, 104, ["红 · 群", "社会化 · 群体 · 城市", "人怎么聚成群"],
                 CARD, RED, RED, tsize=13, bsize=11))
    b.append(box(252, 96, 176, 104, ["青 · 位", "角色 · 分层 · 组织", "位置怎么撑起结构"],
                 CARD, TEAL, TEAL, tsize=13, bsize=11))
    b.append(box(448, 96, 176, 104, ["金 · 变", "变迁 · 想象力", "结构怎么挪与怎么看"],
                 CARD, GOLD, GOLD, tsize=13, bsize=11))
    b.append(T(340, 236, "序与尾是引线，附录是地图", 11.5, INK3))
    out("f3802", 680, 268, b)


@reg
def f3803():
    b = [title(56, 40, "社会化是双向的", 17),
         sub(56, 62, " Society 灌进来，人走出去——不是单方面的雕刻")]
    b.append(box(72, 108, 180, 96, ["个人", "身体 · 需要 · 情感", "会哭、会饿、会认人"],
                 CARD, INK3, INK3, tsize=13, bsize=10.5))
    b.append(box(428, 108, 180, 96, ["社会", "语言 · 规则 · 角色", "先于人，久于人的存在"],
                 CARD, INK3, INK3, tsize=13, bsize=10.5))
    b.append(arrow(258, 132, 422, 132, RED, 1.8))
    b.append(T(340, 122, "内化——学进来", 11, RED))
    b.append(arrow(422, 178, 258, 178, TEAL, 1.8))
    b.append(T(340, 198, "外化——做出去、改一改", 11, TEAL))
    b.append(T(340, 240, "「我」是在这条回路里成形的", 12, INK3))
    out("f3803", 680, 276, b)

@reg
def f3804():
    b = [title(56, 40, "镜中我", 17),
         sub(56, 62, "库利：我从你的眼睛里看见我自己——三步成环")]
    b.append(dot(340, 156, 16, SOFT, INK2))
    b.append(T(340, 160, "我", 13, INK))
    b.append(box(72, 100, 190, 52, ["① 我想我在你眼中是什么样", ""], CARD, RED, RED, tsize=11.5))
    b.append(box(418, 100, 190, 52, ["③ 我生出自我感", "骄傲或羞耻"], CARD, GOLD, GOLD, tsize=11.5, bsize=10))
    b.append(box(418, 196, 190, 52, ["② 我设想你对那形象的判断", ""], CARD, TEAL, TEAL, tsize=11.5))
    b.append(arrow(264, 126, 320, 144, INK3, 1.5))
    b.append(arrow(360, 144, 416, 126, INK3, 1.5))
    b.append(arrow(416, 222, 360, 170, INK3, 1.5))
    b.append(arrow(320, 170, 264, 150, INK3, 1.5))
    b.append(T(340, 262, "三步循环——镜子可以是妈妈、老师，也可以是陌生人", 11.5, INK3))
    out("f3804", 680, 296, b)


@reg
def f3805():
    b = [title(56, 40, "概化他人的扩大圈", 17),
         sub(56, 62, "米德：「他人」从一个，涨到所有人")]
    stages = [(112, 1, "妈妈", "婴儿"), (272, 3, "爸妈·老师·玩伴", "童年"),
              (432, 8, "同伴群体", "少年"), (592, 12, "概化他人", "人人都在")]
    for x, n, lab, era in stages:
        b.append(T(x, 96, era, 10.5, INK3))
        for j in range(n):
            col = j % 2
            b.append(dot(x - 30 + (j % 4) * 20, 130 + (j // 4) * 24, 6,
                         RED if col == 0 else TEAL, op=".8"))
        b.append(T(x, 196, lab, 11.5, INK))
    for x in (192, 352, 512):
        b.append(arrow(x, 148, x + 24, 148, INK3, 1.5))
    b.append(T(340, 240, "长大的标志：能把「所有人的期待」一起装进心里", 12, INK3))
    out("f3805", 680, 276, b)


@reg
def f3806():
    b = [title(56, 40, "社会化的代理人", 17),
         sub(56, 62, "谁在教——四间教室轮着上课")]
    cells = [("家庭", "第一间教室", "语言 · 信任 · 亲疏"),
             ("学校", "第二间教室", "规则 · 排队 · 评价"),
             ("同伴群体", "第三间教室", "平等 · 协商 · 归属"),
             ("媒介与城市", "第四间教室", "样板 · 想象 · 消费")]
    cols = [RED, TEAL, RED, TEAL]
    for i, (nm, s1, s2) in enumerate(cells):
        x = 56 + (i % 2) * 296
        y = 96 + (i // 2) * 84
        b.append(box(x, y, 276, 68, [nm + " —— " + s1, s2], CARD, cols[i], cols[i], tsize=12.5, bsize=10.5))
    b.append(T(340, 280, "代理人轮流出场——社会化没有毕业那天", 11.5, INK3))
    out("f3806", 680, 312, b)

@reg
def f3807():
    b = [title(56, 40, "地位与角色", 17),
         sub(56, 62, "林顿：地位是结构里的座位，角色是座位上的坐法")]
    b.append(box(56, 96, 176, 104, ["地位", "结构中的位置", "医生 · 母亲 · 同学"],
                 CARD, TEAL, TEAL, tsize=13, bsize=10.5))
    b.append(box(252, 96, 176, 104, ["角色", "位置附着的权利义务", "开方 · 接送 · 听讲"],
                 CARD, TEAL, TEAL, tsize=13, bsize=10.5))
    b.append(box(448, 96, 176, 104, ["角色集", "对着你的全部角色伙伴", "病人 · 家属 · 同班"],
                 CARD, GOLD, GOLD, tsize=13, bsize=10.5))
    for x in (232, 428):
        b.append(arrow(x + 2, 148, x + 18, 148, INK3, 1.5))
    b.append(T(340, 236, "一人握多个地位——一个地位又牵出一串角色", 12, INK3))
    out("f3807", 680, 272, b)


@reg
def f3808():
    b = [title(56, 40, "前台与后台", 17),
         sub(56, 62, "戈夫曼：人在场合里演戏——问题只在于哪块幕布")]
    b.append(box(56, 96, 568, 60, ["前台", "观众在场 · 印象管理 · 按脚本走"], SOFT, RED, RED, tsize=13, bsize=10.5))
    b.append(box(56, 172, 276, 60, ["后台", "幕布之侧 · 松口气 · 对词", ""], CARD, INK3, INK3, tsize=12.5, bsize=10))
    b.append(box(348, 172, 276, 60, ["后台区域", "关了门 · 完全放松 · 换上便装"], CARD, INK3, INK3, tsize=12.5, bsize=10))
    b.append(T(340, 262, "餐厅服务员、白大褂、讲台——都是前台的道具", 11.5, INK3))
    out("f3808", 680, 296, b)


@reg
def f3809():
    b = [title(56, 40, "角色紧张与角色冲突", 17),
         sub(56, 62, "不是你演砸了——是角色在打架")]
    b.append(dot(340, 150, 15, SOFT, INK2))
    b.append(T(340, 154, "你", 12, INK))
    b.append(box(72, 100, 170, 44, ["教师地位 · 学校要成绩", "同一地位的多重角色"], CARD, RED, RED, tsize=11, bsize=9.5))
    b.append(box(72, 196, 170, 44, ["教师地位 · 学生要被听懂", ""], CARD, RED, RED, tsize=11))
    b.append(box(438, 148, 170, 44, ["家长地位 · 那个孩子是我家的", "两个地位的拉扯"], CARD, TEAL, TEAL, tsize=11, bsize=9.5))
    b.append(arrow(244, 122, 316, 142, INK3, 1.4))
    b.append(arrow(244, 218, 316, 162, INK3, 1.4))
    b.append(arrow(436, 170, 366, 152, INK3, 1.4))
    b.append(T(340, 262, "同一地位内打架叫紧张；不同地位之间打架叫冲突", 11.5, INK3))
    out("f3809", 680, 296, b)

@reg
def f3810():
    b = [title(56, 40, "阈限：门里门外", 17),
         sub(56, 62, "特纳：通过仪式有三站——门里那一站，谁也不属于")]
    b.append(box(56, 108, 168, 76, ["结构 · 门外", "旧地位还清楚", "我是谁，说得明白"],
                 CARD, TEAL, TEAL, tsize=12, bsize=10))
    b.append(box(256, 108, 168, 76, ["阈限 · 门里", "不上不下", "说不清自己是谁"], SOFT, GOLD, GOLD, tsize=12, bsize=10))
    b.append(box(456, 108, 168, 76, ["再整合 · 出门", "新地位到手", "重新开始算数"],
                 CARD, TEAL, TEAL, tsize=12, bsize=10))
    b.append(arrow(226, 146, 254, 146, INK3, 1.6))
    b.append(arrow(426, 146, 454, 146, INK3, 1.6))
    b.append(T(340, 216, "同处门里的人——成了「同路人」（communitas）", 11.5, INK3))
    b.append(T(340, 244, "新兵、开学、婚礼、入会——门无处不在", 11.5, INK3))
    out("f3810", 680, 276, b)


@reg
def f3811():
    b = [title(56, 40, "二人组与三人组", 17),
         sub(56, 62, "齐美尔：多一个人，关系就换一种活法")]
    b.append(dot(120, 140, 10, RED, op=".85"))
    b.append(dot(200, 140, 10, TEAL, op=".85"))
    b.append(line(130, 140, 190, 140, INK2, 1.8))
    b.append(T(160, 100, "二人组", 13, INK))
    b.append(T(160, 182, "谁都无可替代 · 一个走了就全散", 10.5, INK3))
    b.append(T(160, 200, "秘密只能烂在两个人之间", 10.5, INK3))
    b.append(line(324, 140, 460, 140, INK3, 1.2, dash="4 4"))
    b.append(dot(360, 116, 10, RED, op=".85"))
    b.append(dot(424, 116, 10, TEAL, op=".85"))
    b.append(dot(392, 176, 10, GOLD, op=".85"))
    b.append(line(366, 124, 418, 124, INK2, 1.5))
    b.append(line(366, 126, 388, 168, INK2, 1.5))
    b.append(line(418, 126, 396, 168, INK2, 1.5))
    b.append(T(412, 100, "三人组", 13, INK))
    b.append(T(412, 212, "调解人 · 分而治之 · 第三者得利", 10.5, INK3))
    b.append(T(412, 230, "多一个人，多出三种站位", 10.5, INK3))
    out("f3811", 680, 268, b)


@reg
def f3812():
    b = [title(56, 40, "从众：机制案例", 17),
         sub(56, 62, "线明明摆在那儿——群里的人改了口，你改不改?")]
    b.append(line(96, 112, 200, 112, INK, 2.2))
    b.append(T(70, 116, "标准线", 10.5, INK3, "end"))
    b.append(line(96, 146, 200, 146, INK3, 1.6))
    b.append(T(70, 150, "比较线", 10.5, INK3, "end"))
    b.append(T(148, 176, "线没变", 10.5, INK3))
    for i in range(4):
        b.append(dot(290 + i * 34, 129, 9, RED if i < 3 else INK3, op=".85"))
    b.append(T(341, 106, "前四位异口同声", 10.5, INK3))
    b.append(dot(470, 129, 11, GOLD, op=".9"))
    b.append(T(470, 160, "轮到你", 11, INK))
    b.append(box(536, 104, 100, 50, ["照说", "还是照想?"], CARD, TEAL, TEAL, tsize=11.5, bsize=10))
    b.append(T(340, 216, "公开从众≠私下相信——顺从与接纳是两件事", 11.5, INK3))
    b.append(T(340, 242, "变的是「谁在座」，不是线", 11.5, INK3))
    out("f3812", 680, 276, b)

@reg
def f3813():
    b = [title(56, 40, "群体的边界", 17),
         sub(56, 62, "霍曼斯：小群体=互动够密+进出有门槛——界线画在哪，群体就在哪")]
    b.append('<circle cx="180" cy="150" r="66" fill="%s" fill-opacity=".5" stroke="%s" stroke-width="2.2"/>' % (SOFT, RED))
    for j in range(7):
        b.append(dot(150 + (j % 4) * 20, 128 + (j // 4) * 26, 6, RED, op=".8"))
    b.append(T(180, 236, "我们 · 内群体", 11.5, RED))
    b.append('<circle cx="480" cy="150" r="66" fill="none" stroke="%s" stroke-width="1.4" stroke-dasharray="5 5"/>' % INK3)
    for j in range(4):
        b.append(dot(456 + (j % 2) * 48, 122 + (j // 2) * 48, 5, INK3, op=".55"))
    b.append(T(480, 236, "他们 · 外群体", 11.5, INK3))
    b.append(T(340, 92, "凝聚力因子", 10, INK3))
    for i, s in enumerate(["互动频率", "进出成本", "共同威胁", "仪式与黑话"]):
        b.append(chip(306, 102 + i * 32, s, w=68, size=10, stroke=LINE, fill=CARD))
    b.append(T(340, 262, "凝聚力不是感情浓度，是边界的维护成本", 11.5, INK3))
    out("f3813", 680, 296, b)


@reg
def f3814():
    b = [title(56, 40, "冲突的用处", 17),
         sub(56, 62, "科泽：外部的敌人，是内部胶水——但胶水也会遮丑")]
    b.append(box(56, 100, 256, 108, ["没有外敌", "摩擦都朝内", "抱怨、分裂、旧账翻出来"],
                 CARD, INK3, INK3, tsize=12.5, bsize=10.5))
    b.append(box(368, 100, 256, 108, ["有了外敌", "边界变厚", "一致对外、内部团结上升"],
                 SOFT, RED, RED, tsize=12.5, bsize=10.5))
    b.append(arrow(316, 154, 364, 154, INK3, 1.6))
    b.append(T(340, 142, "威胁", 10.5, INK3))
    b.append(T(180, 232, "内部摩擦", 10.5, INK3))
    b.append(T(496, 232, "边界加固", 10.5, INK3))
    b.append(T(340, 262, "冲突不总是病——有时是药；可药也能遮丑", 11.5, INK3))
    out("f3814", 680, 296, b)


@reg
def f3815():
    b = [title(56, 40, "垂直与水平流动", 17),
         sub(56, 62, "索罗金 1927：给「流动」下了第一份系统定义")]
    for i, (x, w, lab) in enumerate([(220, 240, "高层"), (250, 180, "中层"), (280, 120, "低层")]):
        y = 96 + i * 54
        b.append('<rect x="%d" y="%d" width="%d" height="48" fill="%s" fill-opacity=".8" stroke="%s" stroke-width="1.2"/>'
                 % (x, y, w, SOFT if i == 0 else CARD, LINE))
        b.append(T(x + w / 2, y + 28, lab, 11, INK2))
    b.append(arrow(478, 226, 478, 122, RED, 2))
    b.append(T(494, 174, "向上 · 爬", 11, RED, "start"))
    b.append(arrow(566, 122, 566, 226, TEAL, 2))
    b.append(T(580, 174, "向下 · 滑", 11, TEAL, "start"))
    b.append(arrow(140, 174, 208, 174, GOLD, 2))
    b.append(T(174, 162, "平移", 11, GOLD))
    b.append(T(340, 296, "换城市换行业不换层——也是流动，只是横着走", 11.5, INK3))
    out("f3815", 680, 328, b)

@reg
def f3816():
    b = [title(56, 40, "阶层金字塔与三种资本", 17),
         sub(56, 62, "华纳量出六级；布迪厄说：钱只是一种资本")]
    tiers = [("上上层", 120), ("上中层", 156), ("下上层", 192), ("中上层", 228), ("中下层", 264), ("下下层", 300)]
    for i, (lab, w) in enumerate(tiers):
        y = 92 + i * 26
        x = 56 + (300 - w) // 2 + 60
        b.append('<rect x="%d" y="%d" width="%d" height="24" fill="%s" fill-opacity=".85" stroke="%s" stroke-width="1.1"/>'
                 % (x, y, w, [RED, RED, TEAL, TEAL, GOLD, GOLD][i], LINE))
        b.append(T(x + w / 2, y + 16, lab, 10.5, INK))
    b.append(T(170, 268, "华纳 · 耶基城", 10.5, INK3))
    b.append(box(430, 92, 190, 52, ["经济资本", "钱 · 财产 · 收入"], CARD, GOLD, GOLD, tsize=12, bsize=10))
    b.append(box(430, 156, 190, 52, ["文化资本", "学历 · 谈吐 · 品味"], CARD, TEAL, TEAL, tsize=12, bsize=10))
    b.append(box(430, 220, 190, 52, ["社会资本", "关系网 · 推荐人"], CARD, RED, RED, tsize=12, bsize=10))
    b.append(T(340, 292, "阶层不只看钱包——还看肚子里的、朋友圈里的", 11.5, INK3))
    out("f3816", 680, 324, b)


@reg
def f3817():
    b = [title(56, 40, "流动表", 17),
         sub(56, 62, "父辈子辈各一层——对角线之外都是流动（数字为示意）")]
    labs = ["父 · 高", "父 · 中", "父 · 低"]
    for r in range(3):
        for c in range(3):
            x = 160 + c * 110
            y = 96 + r * 54
            hot = r == c
            b.append('<rect x="%d" y="%d" width="100" height="46" rx="3" fill="%s" fill-opacity=".9" stroke="%s" stroke-width="1.2"/>'
                     % (x, y, SOFT if hot else CARD, RED if hot else LINE))
            b.append(T(x + 50, y + 27, "多" if hot else "少", 11.5, RED if hot else INK3))
    for r in range(3):
        b.append(T(140, 96 + r * 54 + 27, labs[r], 11, INK2, "end"))
    for c in range(3):
        b.append(T(160 + c * 110 + 50, 250, ["子 · 高", "子 · 中", "子 · 低"][c], 11, INK2))
    b.append(arrow(498, 110, 498, 230, INK3, 1.4, dash="4 4"))
    b.append(T(516, 118, "对角线", 10.5, INK3, "start"))
    b.append(T(516, 136, "= 世袭区", 10.5, INK3, "start"))
    b.append(T(516, 168, "对角线外", 10.5, RED, "start"))
    b.append(T(516, 186, "= 流动区", 10.5, RED, "start"))
    b.append(T(340, 288, "父亲的地位，在多大程度上决定儿子的地位?", 11.5, INK3))
    out("f3817", 680, 320, b)


@reg
def f3818():
    b = [title(56, 40, "再生产的接力棒", 17),
         sub(56, 62, "布迪厄：阶层不靠遗嘱传——靠饭桌、夸奖和兴趣班")]
    steps = ["家庭资本", "学校评价", "学历", "职业", "回到孩子"]
    for i, s in enumerate(steps):
        x = 56 + i * 122
        b.append(box(x, 108, 106, 48, [s], CARD, [RED, TEAL, GOLD, TEAL, RED][i], [RED, TEAL, GOLD, TEAL, RED][i], tsize=11.5))
        if i < 4:
            b.append(arrow(x + 108, 132, x + 120, 132, INK3, 1.5))
    b.append(curve(558, 160, 400, 226, 160, 164, INK3, 1.6, dash="5 4"))
    b.append(T(356, 210, "品味与习惯悄悄传回去", 10.5, INK3))
    b.append(T(340, 258, "每一棒都显得「凭本事」——这正是它牢固的原因", 11.5, INK3))
    out("f3818", 680, 292, b)

@reg
def f3819():
    b = [title(56, 40, "城市是一种生活方式", 17),
         sub(56, 62, "沃斯 1938：三个条件，长出一种新性情")]
    b.append(chip(72, 100, "人口多", w=88, size=11.5, stroke=RED, fill=CARD))
    b.append(chip(176, 100, "密度高", w=88, size=11.5, stroke=RED, fill=CARD))
    b.append(chip(280, 100, "异质性强", w=104, size=11.5, stroke=RED, fill=CARD))
    b.append(arrow(332, 148, 332, 176, INK3, 1.6))
    b.append(box(184, 180, 296, 64, ["沃斯的诊断", "专门化 · 匿名 · 冷淡的保留", "人多了，只能「认脸不认人」"],
                 CARD, TEAL, TEAL, tsize=12.5, bsize=10.5))
    b.append(T(340, 274, "沃斯说这是生活方式——怀特和甘斯说：去街上看", 11.5, INK3))
    out("f3819", 680, 306, b)


@reg
def f3820():
    b = [title(56, 40, "同一个社区，三种活法", 17),
         sub(56, 62, "甘斯在莱维敦：搬进去的人不都是同一种「邻居」")]
    b.append(box(56, 100, 176, 100, ["村人", "老街坊", "靠亲戚与旧邻里", "把城搬到郊区来"],
                 CARD, RED, RED, tsize=12.5, bsize=10))
    b.append(box(252, 100, 176, 100, ["莱维敦人", "新郊区家庭", "围绕孩子与通勤", "把郊区建成家园"],
                 CARD, TEAL, TEAL, tsize=12.5, bsize=10))
    b.append(box(448, 100, 176, 100, ["世界公民", "兴趣导向", "住在郊区，活在城里", "展览、音乐会、朋友遍布全城"],
                 CARD, GOLD, GOLD, tsize=12.5, bsize=10))
    b.append(T(340, 236, "「社区没了」不是全体共识——是其中一种活法的感受", 11.5, INK3))
    out("f3820", 680, 272, b)


@reg
def f3821():
    b = [title(56, 40, "第三地方", 17),
         sub(56, 62, "奥登堡：家与工作场所之外，人还需要一个据点")]
    b.append(box(56, 96, 150, 44, ["第一地方", "家"], CARD, INK3, INK3, tsize=12))
    b.append(box(56, 152, 150, 44, ["第二地方", "工作场所"], CARD, INK3, INK3, tsize=12))
    b.append(box(242, 96, 200, 100, ["第三地方", "咖啡馆 · 酒吧 · 理发店", "图书馆 · 公园 · 街角"],
                 SOFT, GOLD, GOLD, tsize=12.5, bsize=10.5))
    b.append(arrow(210, 146, 238, 146, INK3, 1.5))
    b.append(T(340, 224, "中性地带 · 来去自由 · 老板认得你 · 聊天不为办事", 11, INK3))
    b.append(T(340, 252, "前两个地方规定你做什么——第三个规定你和谁在一起", 11.5, INK3))
    out("f3821", 680, 284, b)

@reg
def f3822():
    b = [title(56, 40, "同心圆：城市怎么长圈", 17),
         sub(56, 62, "帕克与伯吉斯 1925：芝加哥摊大饼，一圈一类人")]
    cx, cy = 250, 160
    rings = [(130, "通勤带", INK3), (104, "住宅区", GOLD), (78, "工人住区", TEAL), (52, "独立工区", RED), (28, "中心商务区", INK2)]
    for r, lab, col in rings:
        b.append('<circle cx="%d" cy="%d" r="%d" fill="%s" fill-opacity=".16" stroke="%s" stroke-width="1.4"/>' % (cx, cy, r, col, col))
    ly = 108
    for r, lab, col in rings:
        b.append(dot(468, ly, 5, col, op=".8"))
        b.append(T(482, ly + 4, lab, 10.5, INK2, "start"))
        ly += 26
    b.append(T(340, 306, "谁住哪一环、为什么住那——圈是经济长出来的，不是画出来的", 11, INK3))
    out("f3822", 680, 340, b)


@reg
def f3823():
    b = [title(56, 40, "科层制的塔", 17),
         sub(56, 62, "为什么全世界都在用同一座塔——不是因为它好，是因为它可算")]
    tiers = [("决定", 96, 120), ("经理", 138, 176), ("监工", 180, 232), ("一线", 222, 288)]
    for lab, y, w in tiers:
        x = 340 - w // 2
        b.append(box(x, y, w, 36, [lab], CARD, TEAL if lab != "一线" else GOLD, TEAL if lab != "一线" else GOLD, tsize=12))
    b.append(arrow(510, 250, 510, 104, INK3, 1.4, dash="4 4"))
    b.append(T(524, 170, "指挥链", 10.5, INK3, "start", rot=90))
    b.append(chip(72, 280, "规则成文", size=10.5, stroke=LINE, fill=CARD))
    b.append(chip(160, 280, "层级岗位", size=10.5, stroke=LINE, fill=CARD))
    b.append(chip(248, 280, "对事不对人", size=10.5, stroke=LINE, fill=CARD))
    b.append(chip(336, 280, "专业分工", size=10.5, stroke=LINE, fill=CARD))
    out("f3823", 680, 336, b)


@reg
def f3824():
    b = [title(56, 40, "正式组织与非正式组织", 17),
         sub(56, 62, "塞尔兹尼克在 TVA 看见：组织不只是执行机器，还会长出自己的价值")]
    b.append(box(72, 108, 220, 88, ["正式组织", "章程 · 规则 · 目标", "写在纸上的骨架"],
                 CARD, TEAL, TEAL, tsize=12.5, bsize=10.5))
    b.append(box(388, 108, 220, 88, ["非正式组织", "交情 · 忠诚 · 本地关系", "跑在纸底下的血管"],
                 CARD, RED, RED, tsize=12.5, bsize=10.5))
    b.append('<circle cx="340" cy="152" r="42" fill="%s" stroke="%s" stroke-width="1.4" fill-opacity=".9"/>' % (SOFT, GOLD))
    b.append(T(340, 156, "制度化", 12.5, INK))
    b.append(T(340, 232, "目标会换，关系留下——组织有了「自己」", 11.5, INK3))
    out("f3824", 680, 268, b)

@reg
def f3825():
    b = [title(56, 40, "同厂两样人", 17),
         sub(56, 62, "古德纳在石膏矿：监工手里其实握着两种工人")]
    b.append(box(56, 108, 200, 92, ["世界主义工人", "眼睛朝外", "忠于专业与同行", "读期刊、攀技术"],
                 CARD, TEAL, TEAL, tsize=12, bsize=10))
    b.append(box(424, 108, 200, 92, ["本地工人", "眼睛朝内", "忠于车间与老师傅", "讲资历、护自己人"],
                 CARD, RED, RED, tsize=12, bsize=10))
    b.append(box(276, 108, 128, 92, ["监工", "两边安抚", "两边利用"], SOFT, GOLD, GOLD, tsize=12, bsize=10))
    b.append(arrow(260, 140, 272, 140, INK3, 1.4))
    b.append(arrow(420, 140, 408, 140, INK3, 1.4))
    b.append(T(340, 236, "监工比谁都清楚两边的账——分裂本身也是管理术", 11.5, INK3))
    out("f3825", 680, 272, b)


@reg
def f3826():
    b = [title(56, 40, "组织可以量身高", 17),
         sub(56, 62, "布劳：五个维度，量出任何组织的骨架")]
    rows = [("监督层级", "从顶到底隔几层"), ("主管与下属之比", "一个管几个"),
            ("直线与辅助之比", "干活的与帮衬的配比"), ("标准化程度", "规则定得多死"),
            ("集中化程度", "决定收得多紧")]
    for i, (nm, s) in enumerate(rows):
        y = 96 + i * 38
        b.append(box(96, y, 220, 32, [nm], CARD, TEAL, TEAL, tsize=11.5))
        b.append(T(336, y + 21, s, 10.5, INK2, "start"))
        if i < 4:
            b.append(line(96, y + 35, 560, y + 35, LINE, 1, dash="2 4"))
    b.append(T(340, 300, "同一把尺子——诊所、政党、军队都能量", 11.5, INK3))
    out("f3826", 680, 332, b)


@reg
def f3827():
    b = [title(56, 40, "三个台阶", 17),
         sub(56, 62, "孔德：每个问题，人可以问出三代答案")]
    steps = [("神学", "万物背后有意志", "打雷是因为神", INK3),
             ("形而上学", "背后有抽象力量", "打雷是因为「自然」", GOLD),
             ("实证", "背后有规律可算", "打雷是因为气压与电荷", RED)]
    for i, (lab, s1, s2, col) in enumerate(steps):
        y = 96 + i * 76
        b.append(box(120, y, 320, 64, [lab + " —— " + s1, s2], CARD, col, col, tsize=12, bsize=10))
    b.append(arrow(470, 316, 470, 108, INK3, 1.6))
    b.append(T(484, 200, "提问升级", 10.5, INK3, "start", rot=90))
    b.append(T(340, 348, "越问越高——但「台阶说」自己后来也被问了", 11.5, INK3))
    out("f3827", 680, 384, b)

@reg
def f3828():
    b = [title(56, 40, "文化滞后", 17),
         sub(56, 62, "奥格本 1922：技术跑在前，规矩追在后——缺口就是麻烦的产地")]
    b.append(axis(80, 236, 600))
    b.append(T(64, 240, "时间", 10.5, INK3, "end"))
    b.append(T(56, 110, "快慢", 10.5, INK3, "start", rot=90))
    b.append(curve(110, 210, 320, 190, 560, 110, RED, 2.4))
    b.append(T(560, 96, "物质文化 · 技术", 10.5, RED, "end"))
    b.append(curve(110, 222, 330, 214, 560, 176, TEAL, 2.2))
    b.append(T(556, 168, "适应性文化 · 规矩", 10.5, TEAL, "end"))
    b.append('<path d="M330,150 C380,140 430,132 480,126 L480,150 C430,158 380,168 330,178 Z" fill="%s" fill-opacity=".55"/>' % GOLD)
    b.append(T(420, 200, "滞后", 11, GOLD))
    b.append(T(340, 272, "新东西先来，配套的规矩后到——这段缺口叫文化滞后", 11.5, INK3))
    out("f3828", 680, 304, b)


@reg
def f3829():
    b = [title(56, 40, "共同体与社会", 17),
         sub(56, 62, "腾尼斯 1887：两种「在一起」的编法——没有好坏")]
    b.append(box(72, 100, 240, 128, ["共同体 Gemeinschaft", "血缘 · 土地 · 记忆", "「我们」先于「我」", "熟人照面，彼此就是全部"],
                 CARD, RED, RED, tsize=12, bsize=10.5))
    b.append(box(368, 100, 240, 128, ["社会 Gesellschaft", "契约 · 市场 · 匿名", "「我」先于「我们」", "签了合同再相处"],
                 CARD, TEAL, TEAL, tsize=12, bsize=10.5))
    b.append(arrow(316, 164, 364, 164, INK3, 1.6, dash="4 4"))
    b.append(T(340, 152, "变迁", 10, INK3))
    b.append(T(340, 260, "村口到城厢——人没变少，只是编法换了", 11.5, INK3))
    out("f3829", 680, 296, b)


@reg
def f3830():
    b = [title(56, 40, "新东西怎么铺开", 17),
         sub(56, 62, "扩散像流行病——头 10% 最难，之后越来越快")]
    b.append(axis(96, 232, 580))
    b.append(T(80, 236, "时间", 10.5, INK3, "end"))
    b.append(T(70, 140, "采用率", 10.5, INK3, "start", rot=90))
    b.append(curve(120, 214, 300, 214, 340, 128, TEAL, 2.4))
    b.append(curve(340, 128, 380, 108, 556, 108, TEAL, 2.4))
    marks = [("尝鲜的", 150, 212), ("跟进的", 250, 196), ("多数派", 360, 122), ("迟疑的", 460, 110), ("最后的", 550, 109)]
    for lab, x, y in marks:
        b.append(dot(x, y, 4, GOLD, op=".85"))
        b.append(T(x, 254, lab, 9.5, INK3))
    b.append(T(340, 288, "曲线是 S 形：慢起步——陡拉升——饱和收尾", 11.5, INK3))
    out("f3830", 680, 320, b)

@reg
def f3831():
    b = [title(56, 40, "社会学的想象力", 17),
         sub(56, 62, "米尔斯：个人传记与历史，摆在一起才读得懂")]
    b.append('<circle cx="340" cy="160" r="46" fill="%s" stroke="%s" stroke-width="1.6"/>' % (SOFT, GOLD))
    b.append(T(340, 164, "想象力", 12.5, INK))
    b.append(box(120, 92, 150, 44, ["传记", "我经历了什么"], CARD, RED, RED, tsize=12, bsize=10))
    b.append(box(410, 92, 150, 44, ["历史", "时代在发生什么"], CARD, TEAL, TEAL, tsize=12, bsize=10))
    b.append(box(265, 236, 150, 44, ["结构", "安排长什么样"], CARD, GOLD, GOLD, tsize=12, bsize=10))
    b.append(arrow(250, 130, 300, 148, INK3, 1.4))
    b.append(arrow(430, 130, 382, 148, INK3, 1.4))
    b.append(arrow(340, 234, 340, 208, INK3, 1.4))
    b.append(T(340, 312, "失业只是一个人的愁？放进结构里，它成了千万人的事", 11.5, INK3))
    out("f3831", 680, 348, b)


@reg
def f3832():
    b = [title(56, 40, "私人困扰与公共议题", 17),
         sub(56, 62, "米尔斯：同一件事，换个尺度就换种问法")]
    b.append(box(72, 120, 200, 88, ["困扰", "一个人的故事", "我丢了工作", "我怎么办"],
                 CARD, RED, RED, tsize=12.5, bsize=10.5))
    b.append(box(408, 104, 200, 120, ["议题", "千万人的故事", "失业率、行业、政策", "结构出了什么问题"],
                 CARD, TEAL, TEAL, tsize=12.5, bsize=10.5))
    b.append(arrow(278, 164, 402, 164, INK3, 1.8))
    b.append(T(340, 152, "换尺度", 10.5, INK3))
    b.append(T(340, 252, "从「我的命」问到「我们的安排」——这一步就是想象力", 11.5, INK3))
    out("f3832", 680, 288, b)


@reg
def f3833():
    b = [title(56, 40, "同一个动作，三种问法", 17),
         sub(56, 62, "舒茨：「你为什么这样做?」可以从三个方向答")]
    b.append(box(56, 100, 176, 96, ["因为", "向后看", "过去发生过什么", "导致你这样做"],
                 CARD, INK3, INK3, tsize=12.5, bsize=10.5))
    b.append(box(252, 100, 176, 96, ["为了", "向前看", "你要达到什么", "目的驱动行动"],
                 CARD, TEAL, TEAL, tsize=12.5, bsize=10.5))
    b.append(box(448, 100, 176, 96, ["出于", "向里看", "动力从哪里来", "气质与动机"],
                 CARD, RED, RED, tsize=12.5, bsize=10.5))
    b.append(T(340, 232, "行为不变——从过去看、从前方看、从里面看，答案不同", 11.5, INK3))
    b.append(T(340, 258, "社会学问的「为什么」，得先问清是哪个方向", 11.5, INK3))
    out("f3833", 680, 292, b)

@reg
def f3834():
    b = [title(56, 40, "破坏一次规则", 17),
         sub(56, 62, "加芬克尔：把默认的规矩敲碎，看不见的就显形了")]
    b.append(box(56, 100, 264, 116, ["平常的晚餐", "叉子一把把地换", "没人想过为什么", "背景假设人人都有——没人说"],
                 CARD, TEAL, TEAL, tsize=12.5, bsize=10.5))
    b.append(box(360, 100, 264, 116, ["客人多问一句", "「这把叉子为什么用在这道?」", "全场尴尬", "解释冒出来了：规则现形"],
                 CARD, RED, RED, tsize=12.5, bsize=10.5))
    b.append(arrow(324, 158, 356, 158, INK3, 1.6))
    b.append(T(340, 248, "破绽是探照灯——照出「大家都懂、没人说破」的那一层", 11.5, INK3))
    out("f3834", 680, 284, b)


@reg
def f3835():
    b = [title(56, 40, "尾章：给机制，不给应该", 17),
         sub(56, 62, "同一句「人从众」，可以答成两种样子")]
    b.append(box(190, 92, 300, 44, ["问：人为什么要从众?"], SOFT, INK3, INK3, tsize=13))
    b.append(box(72, 164, 250, 96, ["评判式回答", "从众是不好的", "要有主见、别合流", "给的是「应该」与标签"],
                 CARD, INK3, INK3, tsize=12, bsize=10.5))
    b.append(box(358, 164, 250, 96, ["机制式回答", "什么条件下群体改变判断", "公开附和与私下怀疑分开量", "给的是条件与回路"],
                 CARD, GOLD, GOLD, tsize=12, bsize=10.5))
    b.append(arrow(300, 140, 220, 160, INK3, 1.3))
    b.append(arrow(380, 140, 460, 160, INK3, 1.3))
    b.append(T(340, 292, "「应该」留给你——本书只负责把回路画清楚", 11.5, INK3))
    out("f3835", 680, 328, b)


@reg
def f3836():
    b = [title(56, 40, "附录是工具箱", 17),
         sub(56, 62, "六格——随取随用")]
    cells = [("年表", "两百年大事"), ("25 问", "合书自测"), ("25 术语", "随查随用"),
             ("群体机制对照", "哪个章解释哪个现象"), ("变迁案例对照", "老案例 · 新例子"), ("延伸", "往哪读去")]
    for i, (nm, s) in enumerate(cells):
        x = 56 + (i % 3) * 196
        y = 96 + (i // 3) * 84
        b.append(box(x, y, 176, 68, [nm, s], CARD, GOLD, GOLD, tsize=13, bsize=10.5))
    b.append(T(340, 264, "合上书，打开箱子", 11.5, INK3))
    out("f3836", 680, 292, b)


if __name__ == "__main__":
    for f in FNS:
        f()
    print("共 %d 张" % len(FNS))