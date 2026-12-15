# -*- coding: utf-8 -*-
"""figs_music1.py — 音乐上卷《为什么这几个音一起响就好听？》全部插图（f3201—f3236）"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import svgkit as _sk
from svgkit import (svg, T, line, arrow, curve, box, chip, dot, title, sub,
                    axis, axisv)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "music1-kids", "assets")
os.makedirs(A, exist_ok=True)

PAPER = "#f5f1e6"
INK = "#201c18"; INK2 = "#4a443c"; INK3 = "#8b8272"
RED = "#8a3a24"; TEAL = "#2c4f5a"; GOLD = "#a67f28"
LINE = "#d9d0bd"; CARD = "#fdfbf3"; SOFT = "#eee7d6"

_sk.PAPER, _sk.INK, _sk.INK2, _sk.INK3 = PAPER, INK, INK2, INK3
_sk.RED, _sk.TEAL, _sk.GOLD, _sk.LINE, _sk.CARD = RED, TEAL, GOLD, LINE, CARD
_sk.STYLE = ('<style>text{font-family:"PingFang SC","Noto Sans SC",system-ui,sans-serif;fill:%s}'
             '.h{font-weight:600}</style>' % INK)

FNS = []
def reg(fn):
    FNS.append(fn); return fn

def out(name, w, h, body):
    open(os.path.join(A, name + ".svg"), "w", encoding="utf-8").write(svg(w, h, body))

def rect(x, y, w, h, fill=None, stroke=None, rx=2, wd=1.1):
    return '<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s" stroke="%s" stroke-width="%s"/>' % (
        x, y, w, h, rx, fill or "none", stroke or LINE, wd)

def flow(items, x0, y, w, colors, boxh=44):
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
def f3201_body():
    b = [title(56, 46, "两种素材", 17), sub(56, 66, "节奏住在身体里，音高住在弦上——合起来才是音乐。")]
    b.append(box(70, 100, 250, 190, ["节奏", "心跳 · 步伐 · 号子", "时间里的长短轻重", "不学就会"], CARD, RED, RED, tsize=13))
    b.append(box(360, 100, 250, 190, ["音高", "弦 · 管 · 空气柱", "高度上的固定位置", "发现出来的"], CARD, TEAL, TEAL, tsize=13))
    b.append(T(56, 320, "节奏是先天的钟，音高是后天的发现——两种素材，一台戏。", 10, INK2, "start"))
    out("f3201_body", 680, 344, b)


@reg
def f3202_rivers():
    b = [title(56, 46, "音乐的两条大河", 17), sub(56, 66, "一条把音高做成学问，一条把节奏传在身体里。")]
    b.append(curve(80, 320, 220, 220, 360, 150, RED, 3))
    b.append(curve(80, 340, 260, 300, 440, 170, TEAL, 3))
    b.append(T(370, 142, "音高之河：音阶·和声·乐谱", 10.5, RED, "start"))
    b.append(T(450, 162, "节奏之河：鼓语·口传·即兴", 10.5, TEAL, "start"))
    b.append(T(90, 338, "源头：身体与声音", 10, INK2, "start"))
    b.append(T(56, 370, "两条河不分高低——只是把聪明用在了不同的地方。", 10, INK2, "start"))
    out("f3202_rivers", 680, 392, b)


@reg
def f3203_monochord():
    b = [title(56, 46, "一根弦上的旅行", 17), sub(56, 66, "有的位置听着稳，有的听着紧——音阶从「稳」里挑出来。")]
    b.append(rect(70, 130, 540, 8, "#c8bca4", INK2, 3))
    b.append(T(70, 120, "弦枕", 9, INK3, "start")); b.append(T(600, 120, "琴码", 9, INK3, "end"))
    marks = [(1/2, "1/2 八度", RED, 160), (2/3, "2/3 五度", TEAL, 160), (3/4, "3/4 四度", TEAL, 184), (4/5, "4/5 大三度", GOLD, 160), (5/6, "5/6 小三度", GOLD, 184)]
    for r, s, c, ly in marks:
        x = 70 + r * 540
        b.append(dot(x, 134, 5, PAPER, c, 1.4))
        b.append(line(x, 140, x, ly - 6, LINE, 0.8))
        b.append(T(x, ly, s, 9.5, c, "middle"))
    b.append(T(70, 200, "移码滑动：手指按在哪儿，音就在哪儿——比例简单的位置，听起来最稳。", 10, INK2, "start"))
    out("f3203_monochord", 680, 224, b)


@reg
def f3204_fifths():
    b = [title(56, 46, "五度生律", 17), sub(56, 66, "从一个音出发连跳十二次纯五度——绕一圈回来，差了一点点。")]
    cx, cy, r = 340, 190, 105
    for i in range(12):
        a = -math.pi / 2 + i * math.pi / 6
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        b.append(dot(x, y, 5, PAPER, RED if i % 2 == 0 else GOLD, 1.3))
        a2 = a + math.pi / 6
        x2, y2 = cx + r * math.cos(a2), cy + r * math.sin(a2)
        b.append(arrow(x + 7 * math.cos(a + 1.3), y + 7 * math.sin(a + 1.3),
                       x2 - 7 * math.cos(a2 - 1.3), y2 - 7 * math.sin(a2 - 1.3), INK3, 1.1))
    b.append(dot(cx, cy, 30, PAPER, TEAL, 1.4))
    b.append(T(cx, cy + 4, "起点 =\n终点 +\n一点点", 9, TEAL, "middle", "h"))
    b.append(T(56, 320, "连跳纯五度把音找齐——但绕回来时高约四分之一半音（毕达哥拉斯差）。", 10, INK2, "start"))
    out("f3204_fifths", 680, 344, b)


@reg
def f3205_temperament():
    b = [title(56, 46, "三种律制的账", 17), sub(56, 66, "五度律准但难转调，纯律甜但音不够，平均律平分——人人可用。")]
    rows = [("五度律", RED, "音程最纯", "转调难：部分调走音"), ("纯律", TEAL, "三度最甜", "音数不够：越用越缺"), ("平均律", GOLD, "全部微偏", "十二调全部可用 ✓")]
    y = 100
    for name, c, m1, m2 in rows:
        b.append(box(60, y, 84, 52, [name], CARD, c, c, tsize=12))
        b.append(box(154, y, 170, 52, [m1], CARD, None, None, tsize=11))
        b.append(box(334, y, 286, 52, [m2], SOFT, None, c, tsize=11))
        y += 66
    b.append(T(56, 306, "平均律牺牲「绝对纯正」，换来「所有调的自由」——耳朵慢慢接受了微小的偏差。", 10, INK2, "start"))
    out("f3205_temperament", 680, 330, b)


@reg
def f3206_scales():
    b = [title(56, 46, "世界的音阶对照", 17), sub(56, 66, "每套系统 = 一组音 + 一套用法。")]
    rows = [("五度律", "连跳五度", "旋律纯度高"), ("五声", "三分损益", "宫商角徵羽"), ("玛卡姆", "含四分之三音", "游走式旋律"), ("拉格", "固定音阶+时辰", "音阶带时间出场"), ("甘美兰", "本地成对调音", "爪哇合奏")]
    y = 98
    for name, c, m in rows:
        col = [RED, RED, TEAL, GOLD, TEAL][y // 66 - 1] if False else GOLD
        b.append(chip(70, y + 6, name, color=col))
        b.append(box(170, y, 180, 40, [c], CARD, None, None, tsize=10.5))
        b.append(box(360, y, 260, 40, [m], SOFT, None, col, tsize=10.5))
        y += 52
    b.append(T(56, 368, "音阶从来不只是「一组音」——是「一组音 + 它的社会用法」。", 10, INK2, "start"))
    out("f3206_scales", 680, 392, b)


@reg
def f3207_families():
    b = [title(56, 46, "乐器四大家族", 17), sub(56, 66, "同一张乐谱，四种长相——振动体决定音色。")]
    fams = [("弦", "小提琴 · 吉他 · 钢琴", RED), ("管", "笛 · 单簧管 · 小号", TEAL), ("膜", "鼓族", GOLD), ("簧", "口琴 · 手风琴 · 声带", INK2)]
    for i, (s, d, c) in enumerate(fams):
        x = 66 + i * 142
        b.append(box(x, 100, 128, 120, [s, d.split(" · ")[0], "…"], CARD, c, c, tsize=14))
    b.append(T(56, 250, "弦的歌唱、管的呼吸、膜的打击、簧的说白——振动方式不同，长相就不同。", 10, INK2, "start"))
    b.append(T(56, 276, "键盘不是第五族：它是「演奏系统」，接到哪族就是哪族。", 10, INK3, "start"))
    out("f3207_families", 680, 300, b)


@reg
def f3208_aircolumn():
    b = [title(56, 46, "空气柱的算术", 17), sub(56, 66, "管长定音高，孔位断柱长，嘴唇松紧选音。")]
    b.append(rect(80, 110, 420, 22, "#dfe8ea", TEAL, 10))
    for i, x in enumerate([160, 240, 320, 400]):
        b.append(dot(x, 121, 7, PAPER, RED, 1.3))
        b.append(T(x, 158, "孔 %d" % (i + 1), 9.5, RED, "middle"))
    b.append(T(80, 96, "吹口", 9.5, TEAL, "start"))
    b.append(arrow(520, 121, 590, 121, INK3, 1.6))
    b.append(T(596, 125, "气", 10, INK2, "start"))
    b.append(T(56, 200, "开孔 = 空气柱在此截断 = 音高上移——笛子的全部秘密，一根管子讲清。", 10, INK2, "start"))
    b.append(T(56, 226, "铜管不按孔：靠嘴唇松紧与管长（活塞/滑管）配合选音。", 10, INK3, "start"))
    out("f3208_aircolumn", 680, 250, b)


@reg
def f3209_resonance():
    b = [title(56, 46, "共鸣的接力", 17), sub(56, 66, "四站接力，声音才走到你的耳朵。")]
    b += flow(["弦的微振", "面板接收", "箱体放大", "空气传播", "你的耳朵"], 60, 110, 560, [RED, GOLD, GOLD, TEAL, INK2], 46)
    b.append(T(56, 200, "振动体本身的声音很小——共鸣箱是乐器的「第二副声带」。", 10, INK2, "start"))
    b.append(T(56, 226, "最后一棒常被忽略：房间也是共鸣体——同一把琴在不同空间「声音不一样」。", 10, INK3, "start"))
    out("f3209_resonance", 680, 250, b)


@reg
def f3210_instruments():
    b = [title(56, 46, "乐器家族树", 17), sub(56, 66, "四种振动体 × 共鸣箱 = 全部乐器；键盘是「一人管一族」的放大器。")]
    root = (340, 130)
    kids = [("弦族 → 钢琴", RED, 100), ("管族 → 管风琴", TEAL, 240), ("膜族 → 定音鼓", GOLD, 380), ("簧族 → 手风琴", INK2, 490)]
    for s, c, x in kids:
        b.append(arrow(root[0], root[1] + 10, x + 60, 220, INK3, 1.2))
        b.append(box(x, 220, 130, 44, [s], CARD, c, c, tsize=11))
    b.append(box(root[0] - 70, 90, 140, 44, ["振动体 + 共鸣箱"], SOFT, TEAL, TEAL, tsize=11))
    b.append(T(56, 300, "从一架钢琴回溯，能看见整条技术链——乐器史没有革命，只有增补。", 10, INK2, "start"))
    out("f3210_instruments", 680, 324, b)


@reg
def f3211_consonance():
    b = [title(56, 46, "协和与不协和", 17), sub(56, 66, "比例简单叠起来「稳」，比例复杂叠起来「悬」。")]
    rows = [("2:1 八度", "极稳", RED), ("3:2 纯五度", "稳", RED), ("4:3 纯四度", "较稳", GOLD), ("9:8 大二度", "动", TEAL), ("16:15 小二度", "强紧张", TEAL)]
    y = 98
    for name, feel, c in rows:
        b.append(box(80, y, 150, 42, [name], CARD, None, None, tsize=11))
        b.append(chip(250, y + 6, feel, color=c))
        b.append(T(340, y + 26, "▬" * (1 + rows.index((name, feel, c))) * 0 if False else "", 9, c))
        y += 54
    b.append(T(56, 372, "「稳」给家，「悬」给想走的劲——一稳一悬，音乐才有了剧情。", 10, INK2, "start"))
    out("f3211_consonance", 680, 396, b)


@reg
def f3212_triad():
    b = [title(56, 46, "三和弦与它的邻居", 17), sub(56, 66, "主（家）、属（出门方向）、下属（另一侧邻居）。")]
    b += flow(["下属", "主（家）", "属", "主（家）"], 80, 110, 520, [TEAL, RED, GOLD, RED], 46)
    b.append(box(110, 200, 460, 100, ["功能的分工", "主 = 起点 & 终点 · 属 = 最想回家的方向", "下属 = 从另一侧推一把"], CARD, RED, RED, tsize=12))
    b.append(T(56, 334, "「想回家」是设计出来的：张力造出来，再解决回去。", 10, INK2, "start"))
    out("f3212_triad", 680, 358, b)


@reg
def f3213_tonality():
    b = [title(56, 46, "调性的旅程", 17), sub(56, 66, "从家出发 → 在路上制造张力 → 解决回家。")]
    b.append(axis(90, 210, 590, ticks=[90, 340, 590], labels=["离家", "张力峰值", "解决回家"]))
    b.append(curve(90, 200, 200, 110, 340, 120, GOLD, 2.4))
    b.append(curve(340, 120, 480, 190, 590, 196, RED, 2.4))
    b.append(T(200, 96, "属和弦蓄力", 10, GOLD, "start"))
    b.append(T(480, 174, "导音领回家", 10, RED, "start"))
    b.append(T(56, 248, "听众的心跳跟着和声起伏——「想回家」是被算出来的。", 10, INK2, "start"))
    out("f3213_tonality", 680, 272, b)


@reg
def f3214_fugue():
    b = [title(56, 46, "赋格：主题的接力", 17), sub(56, 66, "一个主题，多个声部轮流登场——横向线条与纵向和弦同时算账。")]
    lanes = [("女高", 96), ("女低", 150), ("男高", 204), ("男低", 258)]
    for name, y in lanes:
        b.append(T(70, y + 4, name, 9.5, INK3, "start"))
        b.append(rect(110, y, 500, 34, SOFT))
    ent = [(96, 110, RED), (150, 200, TEAL), (204, 290, GOLD), (258, 380, RED)]
    for y, x, c in ent:
        b.append(box(x, y + 4, 90, 26, ["主题入场"], CARD, c, c, tsize=9.5))
    b.append(T(56, 320, "第一次听到主题时记住它的形状——之后每轮入场核对形状，就拿到了施工图。", 10, INK2, "start"))
    out("f3214_fugue", 680, 344, b)


@reg
def f3215_expectation():
    b = [title(56, 46, "曲式与期待", 17), sub(56, 66, "素材出现 → 重复巩固 → 变化惊喜——三条基本手法。")]
    b += flow(["出现", "重复", "变化", "再现/回收"], 90, 116, 500, [INK2, TEAL, GOLD, RED], 46)
    b.append(T(56, 206, "重复是记忆的锚：越规律越安心，太久就盼变化——火候就是曲式。", 10, INK2, "start"))
    b.append(T(56, 232, "第四种处理：不回应——期待被吊着，永远不给（悬疑配乐的核心手法）。", 10, INK3, "start"))
    out("f3215_expectation", 680, 256, b)


@reg
def f3216_variation():
    b = [title(56, 46, "变奏的四张牌", 17), sub(56, 66, "骨架不动，衣裳常新——认得出才算变奏。")]
    cards = [("换和声", "颜色变了", RED), ("换节奏", "步态变了", TEAL), ("换音区", "高度变了", GOLD), ("换音色", "说话人换了", INK2)]
    for i, (s, d, c) in enumerate(cards):
        x = 70 + i * 140
        b.append(box(x, 104, 124, 96, [s, d], CARD, c, c, tsize=12))
    b.append(T(56, 240, "规则：四张牌可以同时出，但必须留一张不动——「全部都变」等于「全都没变过」。", 10, INK2, "start"))
    b.append(T(56, 266, "中国的加花变奏：线条不变，装饰越加越密——动的是枝叶，不动的是树干。", 10, INK3, "start"))
    out("f3216_variation", 680, 290, b)


@reg
def f3217_sonata():
    b = [title(56, 46, "奏鸣曲式三步走", 17), sub(56, 66, "呈示（亮牌）→ 展开（拆牌重组）→ 再现（言和回家）。")]
    b += flow(["呈示部", "展开部", "再现部"], 120, 110, 440, [TEAL, GOLD, RED], 52)
    d = [("第一主题立门面\n第二主题唱反调", 0), ("主题拆开、重组、\n推到陌生的调里吵架", 1), ("两个主题回到\n统一的调里言和", 2)]
    for txt, i in d:
        bw = (440 - 26 * 2) / 3
        x = 120 + i * (bw + 26)
        lines = txt.split("\n")
        for j, s in enumerate(lines):
            b.append(T(x + bw / 2, 190 + j * 16, s, 9.5, INK2, "middle"))
    b.append(T(56, 246, "期待被准时喂养：贝多芬把展开部越写越长——「存款」越多，「利息」越足。", 10, INK2, "start"))
    out("f3217_sonata", 680, 270, b)


@reg
def f3218_suite():
    b = [title(56, 46, "套曲的房间序列", 17), sub(56, 66, "大时间也讲安排：组曲、协奏、交响、能剧各有套法。")]
    rows = [("组曲", "舞曲巡礼（阿勒芒德…吉格）", RED), ("协奏曲", "快—慢—快 三乐章", TEAL), ("交响曲", "快—慢—舞—快 四乐章", GOLD), ("能剧", "序—破—急", INK2)]
    y = 98
    for name, m, c in rows:
        b.append(chip(80, y + 5, name, color=c))
        b.append(box(180, y, 420, 40, [m], CARD, None, c, tsize=11))
        y += 52
    b.append(T(56, 312, "套曲的期待是跨乐章的：第三乐章的意犹未尽，正是末乐章开口前的深呼吸。", 10, INK2, "start"))
    out("f3218_suite", 680, 336, b)


@reg
def f3219_dynamics():
    b = [title(56, 46, "同一旋律的三种说法", 17), sub(56, 66, "独奏细语、室内乐交谈、全乐队宣言。")]
    levels = [("独奏", "p 像贴着耳朵说话", TEAL), ("室内乐", "mp 像围炉交谈", GOLD), ("全乐队", "f 像从山顶喊出去", RED)]
    y = 100
    for name, d, c in levels:
        b.append(chip(80, y + 5, name, color=c))
        b.append(box(180, y, 420, 40, [d], CARD, None, c, tsize=11))
        y += 56
    b.append(T(56, 286, "力度记号不是「音量旋钮」，是「语气词」——每种强法的感觉都不同。", 10, INK2, "start"))
    b.append(T(56, 312, "物理的一层：越用力泛音越强——声音不但变大，还变亮。", 10, INK3, "start"))
    out("f3219_dynamics", 680, 336, b)


@reg
def f3220_bolero():
    b = [title(56, 46, "渐强的炼金术", 17), sub(56, 66, "一条旋律重复十几分钟，只加乐器不加音。")]
    b.append(axis(90, 250, 590, ticks=[90, 340, 590], labels=["一支笛子", "乐器一件件加入", "全乐队齐鸣"]))
    for i in range(10):
        x = 110 + i * 50
        n = 1 + i
        for k in range(n):
            b.append(rect(x, 230 - k * 16, 18, 10, GOLD if k % 2 else RED, INK2, 2))
    b.append(T(56, 286, "不加一个音，只加「人数」——十七分钟的渐强，把「重复」写成了建筑。", 10, INK2, "start"))
    out("f3220_bolero", 680, 310, b)


@reg
def f3221_orchestration():
    b = [title(56, 46, "配器的调色盘", 17), sub(56, 66, "柏辽兹之后，乐队是一块色盘——每种乐器一个想法。")]
    pal = [("弦乐", "绒布 · 铺底", RED), ("木管", "水彩 · 叙述", TEAL), ("铜管", "旗帜 · 宣言", GOLD), ("打击", "标点 · 节奏", INK2)]
    for i, (s, d, c) in enumerate(pal):
        x = 70 + i * 140
        b.append(box(x, 100, 124, 80, [s, d], CARD, c, c, tsize=11.5))
    b.append(T(56, 214, "选的不是「双簧管」，是「双簧管的某一段」——音色是区间，不是名字。", 10, INK2, "start"))
    b.append(T(56, 240, "音色像词语：语义是历史攒下的——法国号是英雄，英国管是乡愁。", 10, INK3, "start"))
    out("f3221_orchestration", 680, 264, b)


@reg
def f3222_concerto():
    b = [title(56, 46, "协奏曲的对话", 17), sub(56, 66, "乐队齐奏（众人）与独奏华彩（个人）交替——众与独的戏剧。")]
    segs = [("乐队", RED), ("独奏", TEAL), ("乐队", RED), ("独奏", TEAL), ("合流", GOLD)]
    x = 80
    for s, c in segs:
        w = 100 if s == "独奏" else 96
        b.append(box(x, 110, w, 44, [s], CARD, c, c, tsize=11))
        x += w + 8
    b.append(T(56, 190, "利都奈罗：众与独的交替就是戏剧——古典时代独奏者升为「第二主角」。", 10, INK2, "start"))
    b.append(T(56, 216, "华彩乐段：乐队停止，一人表演——音乐会的「看头」有一半是体育。", 10, INK3, "start"))
    out("f3222_concerto", 680, 240, b)


@reg
def f3223_worksong():
    b = [title(56, 46, "号子：最初的节拍器", 17), sub(56, 66, "喊一声、应一声——几十个人的力气进了同一个格子。")]
    people = [RED, TEAL, GOLD, INK2, RED]
    for i, c in enumerate(people):
        x = 80 + i * 110
        b.append(dot(x, 130, 12, PAPER, c, 1.4))
        b.append(T(x, 108, "嘿", 12, c, "middle") if i % 2 == 0 else T(x, 108, "哟", 12, c, "middle"))
        b.append(T(x, 160, "抬", 9.5, INK3, "middle"))
    b.append(rect(60, 186, 560, 10, "#c8bca4", INK2, 3))
    b.append(T(56, 226, "节奏的第一功能是社会同步：把众人装进同一个时间格子——劳动、行军、舞步全通用。", 10, INK2, "start"))
    out("f3223_worksong", 680, 250, b)


@reg
def f3224_tempo():
    b = [title(56, 46, "两种时间", 17), sub(56, 66, "画格子的节拍与呼吸式的自由速度——格子在底，自由在上。")]
    b.append(box(70, 100, 270, 160, ["节拍：背景钟", "强—弱格子重复", "听众的脚会跟着打拍子", "二拍行进 · 三拍旋转"], CARD, TEAL, TEAL, tsize=11.5))
    b.append(box(360, 100, 260, 160, ["自由速度：呼吸", "散板 · 阿拉普 · 弹性速度", "左手守拍，右手自由", "不均匀但自有逻辑"], CARD, GOLD, GOLD, tsize=11.5))
    b.append(T(56, 296, "肖邦的课堂：「左手是严师，右手是诗人」——格子在底，自由在上。", 10, INK2, "start"))
    out("f3224_tempo", 680, 320, b)


@reg
def f3225_rhythmhero():
    b = [title(56, 46, "节奏当主角", 17), sub(56, 66, "重音错位、拍子变换、多层各自跑——时间的形状被重新设计。")]
    layers = [("旋律层", 100, RED), ("节奏层", 150, TEAL), ("低音层", 200, GOLD)]
    for name, y, c in layers:
        b.append(T(70, y + 4, name, 9.5, INK3, "start"))
        for i in range(14):
            x = 130 + i * 34
            accent = (i % 3 == 0 and y == 150)
            b.append(rect(x, y - 8, 22 if accent else 16, 16, c if accent else SOFT, c, 2))
    b.append(T(56, 246, "《春之祭》：重音落在不该落的地方——几十年后，「节奏当主角」成了基本选项。", 10, INK2, "start"))
    out("f3225_rhythmhero", 680, 270, b)


@reg
def f3226_sync():
    b = [title(56, 46, "同步与错位", 17), sub(56, 66, "节奏的两只手：把众人装进同一格子 / 让多个格子同时跑。")]
    b.append(box(70, 100, 270, 160, ["同步", "号子 · 进行曲 · 舞曲 · 合唱", "协作感来自身体的同步", "排练第一课：对齐起拍"], CARD, TEAL, TEAL, tsize=11.5))
    b.append(box(360, 100, 260, 160, ["错位", "复调 · 摇摆 · 跨节奏", "多个格子同时跑的张力", "许多传统的高级趣味"], CARD, GOLD, GOLD, tsize=11.5))
    b.append(T(56, 296, "同步让人齐，错位让音乐活——两只手都要。", 10, INK2, "start"))
    out("f3226_sync", 680, 320, b)


@reg
def f3227_ballet():
    b = [title(56, 46, "一九一三年的巴黎", 17), sub(56, 66, "骂声与掌声同时炸开——不是乐器出错，是期待被重新安装。")]
    b.append(box(90, 100, 500, 60, ["《春之祭》首演：大管在音域顶端开场 → 重音错位 → 拍子频繁更换"], SOFT, GOLD, GOLD, tsize=11.5))
    b.append(box(120, 180, 200, 90, ["反对席", "「这不是音乐」", "期待被当众改写"], CARD, RED, RED, tsize=11.5))
    b.append(box(360, 180, 200, 90, ["拥护席", "「这是未来」", "新耳朵正在诞生"], CARD, TEAL, TEAL, tsize=11.5))
    b.append(T(56, 300, "骚乱本身成了作品历史的一部分——丑闻是记忆的钩子。", 10, INK2, "start"))
    out("f3227_ballet", 680, 324, b)


@reg
def f3228_serial():
    b = [title(56, 46, "十二音账本", 17), sub(56, 66, "序列先行 → 倒行逆行转位 → 中心音取缔。")]
    b += flow(["排序列", "原形", "倒行", "逆行", "转位"], 70, 110, 540, [TEAL, RED, GOLD, TEAL, RED], 44)
    b.append(box(110, 196, 460, 96, ["规则只有一条", "十二个半音一律平等：每个音出现且只出现一次", "没有中心音 = 没有家 = 也就没有迷路"], CARD, TEAL, TEAL, tsize=12))
    b.append(T(56, 326, "有人听出民主，有人听出荒芜——规则不决定体验，期待决定。", 10, INK2, "start"))
    out("f3228_serial", 680, 350, b)


@reg
def f3229_newbooks():
    b = [title(56, 46, "二十世纪的新账本", 17), sub(56, 66, "可能性清单扩了十倍——多账本并存成为常态。")]
    books = [("十二音", RED), ("节奏自决", TEAL), ("音色自立", GOLD), ("电子音乐", RED), ("简约派", TEAL), ("新调性", GOLD)]
    for i, (s, c) in enumerate(books):
        x = 66 + (i % 3) * 200
        y = 100 + (i // 3) * 66
        b.append(box(x, y, 180, 52, [s], CARD, c, c, tsize=12))
    b.append(T(56, 250, "没有「一家独大」——每种账本都在自己的圈子里运转，像多语并立的世界。", 10, INK2, "start"))
    out("f3229_newbooks", 680, 274, b)


@reg
def f3230_hard():
    b = [title(56, 46, "「难听」的三层账", 17), sub(56, 66, "没听过 → 语法错配 → 定义扩展——三层对症，各解各的锁。")]
    steps = [("适应期", "多喂几遍——习惯是喂出来的", RED), ("语法错配", "先读规矩再听——换一套期待", TEAL), ("边缘探测", "接受它不以「好听」为目标", GOLD)]
    y = 104
    for s, d, c in steps:
        b.append(chip(80, y + 6, s, color=c))
        b.append(box(180, y, 440, 44, [d], CARD, None, c, tsize=11))
        y += 60
    b.append(T(56, 292, "遇到听不进去的新音乐，先问自己卡在哪一层——问题定位了，锁才打得开。", 10, INK2, "start"))
    out("f3230_hard", 680, 316, b)


@reg
def f3231_fourfactors():
    b = [title(56, 46, "好听的四方合作", 17), sub(56, 66, "物理打底、空间调制、身体接收、经验定味——缺一不可。")]
    quad = [("物理", "频率带宽 · 掩蔽 · 拍频", RED, 90, 100), ("空间", "混响长短 · 房间性格", TEAL, 370, 100),
            ("身体", "耳蜗地图 · 双耳定位 · 律动", GOLD, 90, 220), ("经验", "母语效应 · 口味账本", INK2, 370, 220)]
    for s, d, c, x, y in quad:
        b.append(box(x, y, 220, 100, [s, d], CARD, c, c, tsize=12.5))
    b.append(T(56, 348, "「喜欢」按下那一刻，四层账本同时工作——缺一层，「好听」就少一块。", 10, INK2, "start"))
    out("f3231_fourfactors", 680, 372, b)


@reg
def f3232_room():
    b = [title(56, 46, "房间是最后一件乐器", 17), sub(56, 66, "混响长短，直接改变清晰度与风格适配。")]
    rows = [("石砌教堂", "混响长", "托住复调的接力", RED), ("古典音乐厅", "混响中", "托住快速音粒", TEAL), ("录音棚/耳机", "混响可调", "空间变成参数", GOLD)]
    y = 98
    for name, m, d, c in rows:
        b.append(chip(80, y + 5, name, color=c))
        b.append(box(180, y, 130, 40, [m], SOFT, None, c, tsize=10.5))
        b.append(box(320, y, 280, 40, [d], CARD, None, None, tsize=10.5))
        y += 54
    b.append(T(56, 288, "音乐风格的变迁，背后有建筑的一半功劳；录音时代「在哪演」可以虚构。", 10, INK2, "start"))
    out("f3232_room", 680, 312, b)


@reg
def f3233_taste():
    b = [title(56, 46, "口味的三层账", 17), sub(56, 66, "物理划边界，文化定母语，个人攒口味。")]
    b += flow(["物理", "文化", "个人"], 130, 116, 420, [RED, TEAL, GOLD], 52)
    b.append(box(110, 206, 460, 96, ["「母语效应」", "婴儿偏向协和（物理底子是真的）", "「喜欢哪类」几乎全是环境喂出来的"], CARD, TEAL, TEAL, tsize=12))
    b.append(T(56, 336, "你的「自然」是经验的总和——第二母语是养得出来的。", 10, INK2, "start"))
    out("f3233_taste", 680, 360, b)


@reg
def f3234_cochlea():
    b = [title(56, 46, "耳蜗的频率地图", 17), sub(56, 66, "低频在内端、高频在外端、中频最敏感——贴着曲线施工。")]
    b.append(curve(80, 240, 340, 120, 600, 90, TEAL, 3))
    marks = [("低频", 100, "内端", RED), ("人声频段", 340, "最敏感区", GOLD), ("高频", 580, "外端", TEAL)]
    for s, x, d, c in marks:
        b.append(dot(x, 238 if x == 100 else (132 if x == 340 else 96), 5, PAPER, c, 1.4))
        b.append(T(x, 266 if x == 100 else (110 if x == 340 else 74), s, 10, c, "middle"))
        b.append(T(x, (284 if x == 100 else (128 if x == 340 else 92)), d, 9, INK3, "middle"))
    b.append(T(56, 300, "乐器设计与混音重心，都在贴着这条敏感曲线做；护听力就是护这张不可更换的地图。", 10, INK2, "start"))
    out("f3234_cochlea", 680, 324, b)


@reg
def f3235_organize():
    b = [title(56, 46, "带回家的组织地图", 17), sub(56, 66, "挑音 → 叠音 → 排时间 → 调说法 → 换账本。")]
    b += flow(["挑音", "叠音", "排时间", "调说法", "换账本"], 70, 116, 540, [RED, TEAL, GOLD, RED, TEAL], 46)
    d = ["音阶与律制", "和声与对位", "曲式与节奏", "力度与配器", "二十世纪"]
    for i, s in enumerate(d):
        bw = (540 - 26 * 4) / 5
        x = 70 + i * (bw + 26)
        b.append(T(x + bw / 2, 186, s, 9.5, INK3, "middle"))
    b.append(T(56, 226, "五种组织层层递进——看见「安排」，感受还是你的，判断也是你的。", 10, INK2, "start"))
    out("f3235_organize", 680, 250, b)


@reg
def f3236_chrono():
    b = [title(56, 46, "组织方式的三千年", 17), sub(56, 66, "红＝材料，蓝＝组织，金＝变革。轴上间隔不等比。")]
    axline, step = None, None
    o = [line(70, 150, 620, 150, INK2, 1.5, marker="ar")]
    labels = ["前6c", "前4c", "1025", "1558", "1584", "1722", "1808", "1844", "1913", "1923", "1964", "今天"]
    ticks = ["毕氏", "阿里斯", "圭多", "扎利诺", "朱载堉", "巴赫/拉莫", "贝多芬", "柏辽兹", "春之祭", "十二音", "梅西安", "本书"]
    step = (620 - 70 - 20) / (len(labels) - 1)
    for i, lb in enumerate(labels):
        xx = 70 + i * step
        o.append(line(xx, 146, xx, 154, INK2, 1.2))
        o.append(T(xx, 170, lb, 8.6, INK3))
        c = [RED, RED, TEAL, TEAL, RED, TEAL, GOLD, RED, GOLD, TEAL, GOLD, INK2][i]
        o.append(dot(xx, 150, 4, PAPER, c, 1.5))
        o.append(T(xx, 128, ticks[i], 8.8, c, "middle", "h"))
    b += o
    b.append(T(70, 210, "音的挑选、叠加、记账一路加厚——组织方式的历史，就是一部「谈判史」。", 10, INK2, "start"))
    out("f3236_chrono", 680, 234, b)


if __name__ == "__main__":
    for f in FNS:
        f()
    print("共 %d 张" % len(FNS))
