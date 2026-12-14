# -*- coding: utf-8 -*-
"""figs_polit.py — 政治卷《为什么总要有人说了算？》全部插图（f1401—f1436）"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import svgkit as _sk
from svgkit import (svg, T, line, arrow, curve, box, chip, dot, title, sub, wrap,
                    axis, axisv, grid, bracket, badge)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "polit-kids", "assets")
os.makedirs(A, exist_ok=True)

PAPER = "#f3f4f2"
INK = "#1b1f25"; INK2 = "#454b54"; INK3 = "#858c95"
RED = "#2b4a6f"; TEAL = "#7a3b3b"; GOLD = "#96762a"
LINE = "#d5d9d6"; CARD = "#fbfbf9"; SOFT = "#e8eae7"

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
            o.append(rect(x, yy, sum(cw), rh, "#f7f8f6", "none", 0))
        o.append(line(x, yy + rh, x + sum(cw), yy + rh, LINE, 0.8))
        cx = x
        for i, c in enumerate(r):
            o.append(T(cx + cw[i] / 2, yy + rh / 2 + 4.5, c, size - 0.5, INK2))
            cx += cw[i]
    o.append(rect(x, y, sum(cw), hh + len(rows) * rh, "none", LINE))
    return "\n".join(o)


def bars(x, y, items, cw=52, gap=14, maxv=100, h=110, size=10.5):
    o = []
    for i, (nm, v, c) in enumerate(items):
        xx = x + i * (cw + gap)
        hh = h * v / maxv
        o.append(rect(xx, y + h - hh, cw, hh, c, "none", 0, 0))
        o.append(T(xx + cw / 2, y + h + 16, nm, size, INK2))
    return "\n".join(o)


# ---------------- 序 ----------------
def f1401_three():
    b = [title(56, 50, "一个人凭什么让别人听他的", 19),
         sub(56, 72, "人类试过的路，说到底只有三条：让你怕、让你习惯、让你同意。")]
    xs = [(60, "让你怕", "武力、惩罚、封锁", RED),
          (270, "让你习惯", "祖制、传统、身份", GOLD),
          (480, "让你同意", "选举、协商、契约", TEAL)]
    for x, h1, h2, c in xs:
        b.append(rect(x, 106, 140, 96, CARD, c, 3, 1.6))
        b.append(T(x + 70, 138, h1, 15, c, "middle", "h"))
        b.append(T(x + 70, 164, h2, 10.5, INK3))
    b.append(T(60, 236, "三种都管用，代价不同：怕要一直花钱，习惯会过时，同意最慢。", 12, INK2, "start"))
    b.append(T(60, 258, "真实的政治，几乎总是三种混着用。", 12, RED, "start", "h"))
    out("f1401_three", 680, 282, b)


def f1402_map():
    b = [title(56, 46, "八章：从「凭什么」到「会不会烂」", 18),
         sub(56, 66, "蓝＝权力　红＝正当　金＝代价")]
    rows = [("一", "凭什么听他的", "蓝"), ("二", "一人/少数/多数", "红"), ("三", "怎么让他下台", "红"),
            ("四", "一群人怎么开会", "蓝"), ("五", "凭什么收你的钱", "金"), ("六", "上面没有裁判", "金"),
            ("七", "什么算好制度", "金"), ("八", "好制度会不会烂", "蓝")]
    for i, (n, t, c) in enumerate(rows):
        x = 60 + (i % 4) * 152
        y = 98 + (i // 4) * 84
        col = {"蓝": RED, "红": TEAL, "金": GOLD}[c]
        b.append(rect(x, y, 136, 62, CARD, col, 3, 1.6))
        b.append(badge(x + 22, y + 22, n, col, 11, 11))
        b.append(T(x + 40, y + 27, t, 11.5, INK, "start", "h"))
    out("f1402_map", 680, 274, b)


# ---------------- 一 正当性 ----------------
def f1403_three_legit():
    b = [title(56, 48, "让人服从的三种理由", 19),
         sub(56, 68, "韦伯：任何稳定的统治，都要回答「凭什么」。")]
    items = [("① 传统型", "历来如此，所以如此", "长老、世袭、祖制", GOLD),
             ("② 卡里斯玛型", "这个人非凡，跟着他", "先知、英雄、领袖", TEAL),
             ("③ 法理型", "规则这么定，所以照做", "宪法、法律、职位", RED)]
    for i, (h1, h2, h3, c) in enumerate(items):
        y = 96 + i * 72
        b.append(rect(60, y, 560, 60, CARD, c, 3, 1.3))
        b.append(T(80, y + 26, h1, 13, c, "start", "h"))
        b.append(T(80, y + 46, h2, 11, INK2, "start"))
        b.append(T(400, y + 36, h3, 10.5, INK3, "start"))
    b.append(T(60, 330, "前两种靠「人」，第三种靠「位置」——所以只有第三种能换人而不乱。", 12, INK2, "start"))
    out("f1403_three_legit", 680, 352, b)


def f1404_weber_tbl():
    b = [title(56, 48, "三种正当性，三种脆弱点", 19),
         sub(56, 68, "每种都有它撑不住的时候。")]
    b.append(tbl(56, 92, ["类型", "靠什么维持", "什么时候崩"], [
        ["传统", "习惯、血缘、先例", "遇到没先例的新问题"],
        ["卡里斯玛", "个人魅力、成功", "领袖离开或连续失败"],
        ["法理", "规则、程序、职位", "规则被绕过而无人追究"],
    ], [110, 230, 230], rh=34, size=11.5))
    b.append(T(56, 240, "最稳的是法理型，但它有一个前提：连制定规则的人也得守规则。", 11.5, RED, "start", "h"))
    out("f1404_weber_tbl", 680, 262, b)


def f1405_cost():
    b = [title(56, 48, "两种服从，两种成本", 19),
         sub(56, 68, "强制要一直付费，同意只在建立时贵一次。")]
    b.append(axis(90, 236, 600, [90, 210, 330, 450, 570], ["现在", "5 年", "10 年", "20 年", "40 年"]))
    b.append('<polyline points="90,120 210,150 330,178 450,204 570,224" fill="none" stroke="%s" stroke-width="2"/>' % RED)
    b.append('<polyline points="90,214 210,196 330,182 450,172 570,166" fill="none" stroke="%s" stroke-width="2"/>' % TEAL)
    b.append(T(576, 118, "强制", 11.5, RED, "start", "h"))
    b.append(T(576, 162, "同意", 11.5, TEAL, "start", "h"))
    b.append(T(90, 268, "强制成本随人数和时间上升；同意的建立成本高，但维持便宜。", 11.5, INK2, "start"))
    b.append(T(90, 288, "这就是为什么长期看，靠同意的制度更省——前提是它建得起来。", 11, INK3, "start"))
    out("f1405_cost", 680, 308, b)


def f1406_signal():
    b = [title(56, 48, "正当性在流失的四个信号", 19),
         sub(56, 68, "不是看它说什么，是看人们还愿不愿意照做。")]
    items = [("① 例外变多", "规则对某些人开始不适用"),
             ("② 解释变长", "每次都要花很大力气证明自己有理"),
             ("③ 沉默变多", "不再公开反对，也不再公开支持"),
             ("④ 私下替代", "人们绕开正式渠道自己解决问题")]
    for i, (h1, h2) in enumerate(items):
        y = 96 + i * 56
        b.append(rect(60, y, 560, 44, CARD, LINE, 3, 1))
        b.append(T(78, y + 27, h1, 12, RED, "start", "h"))
        b.append(T(210, y + 27, h2, 11.5, INK2, "start"))
    b.append(T(60, 332, "四条里出现两条，就该问：这套规则还撑得住吗？", 11.5, TEAL, "start", "h"))
    out("f1406_signal", 680, 354, b)


# ---------------- 二 政体 ----------------
def f1407_two_axis():
    b = [title(56, 46, "两个问题，六个格子", 18),
         sub(56, 66, "亚里士多德：谁统治 × 为谁统治。")]
    b.append(axis(120, 250, 600, [120, 380, 600], ["一人", "少数", "多数"], above=True))
    b.append(line(120, 250, 120, 90, INK2, 1.4, marker="ar"))
    b.append(T(126, 96, "为谁", 10.5, INK3, "start"))
    cells = [("君主", "僭主"), ("贵族", "寡头"), ("共和", "暴民")]
    for j in range(2):
        for i in range(3):
            x = 130 + i * 155
            y = 100 + j * 74
            good = j == 0
            c = TEAL if good else RED
            b.append(rect(x, y, 140, 62, CARD, c, 3, 1.3))
            b.append(T(x + 70, y + 26, cells[i][0 if good else 1], 13, c, "middle", "h"))
            b.append(T(x + 70, y + 47, "为公" if good else "为私", 10.5, INK3))
    b.append(T(56, 292, "同一个「一人统治」，为公是君主，为私是僭主——问法比标签重要。", 11.5, INK2, "start"))
    out("f1407_two_axis", 680, 314, b)


def f1408_aristo():
    b = [title(56, 48, "六种政体，各自的病", 19),
         sub(56, 68, "亚里士多德认为最稳的不是最好的，是中间那种。")]
    b.append(tbl(56, 92, ["政体", "人数", "为谁", "常见病"], [
        ["君主", "一人", "全体", "变僭主"],
        ["贵族", "少数", "全体", "变寡头"],
        ["共和", "多数", "全体", "变暴民"],
        ["僭主", "一人", "自己", "被刺杀"],
        ["寡头", "少数", "富人", "内乱"],
        ["暴民", "多数", "穷人", "被煽动"],
    ], [110, 90, 100, 200], rh=27, size=11))
    b.append(T(56, 300, "他的药方：让中产占多数——不极富也不极穷的人，最不愿意推翻秩序。", 11.5, TEAL, "start", "h"))
    out("f1408_aristo", 680, 322, b)


def f1409_decision_cost():
    b = [title(56, 48, "人越多，决定越慢", 19),
         sub(56, 68, "决策成本随人数上升，执行成本反着来。")]
    b.append(axis(90, 226, 600, [90, 200, 310, 420, 530], ["1 人", "5 人", "20 人", "100 人", "万人"]))
    b.append('<polyline points="90,214 200,190 310,158 420,126 530,104" fill="none" stroke="%s" stroke-width="2"/>' % RED)
    b.append('<polyline points="90,104 200,124 310,150 420,174 530,196" fill="none" stroke="%s" stroke-width="2"/>' % TEAL)
    b.append(T(534, 100, "决策成本", 11, RED, "start", "h"))
    b.append(T(534, 194, "执行成本", 11, TEAL, "start", "h"))
    b.append(T(90, 258, "两条线的交点在二十人上下——这解释了为什么很多团体都在这个规模附近卡住。", 11, INK2, "start"))
    out("f1409_decision_cost", 680, 280, b)


def f1410_spectrum():
    b = [title(56, 48, "别问「是不是」，问「到哪一档」", 19),
         sub(56, 68, "达尔：把制度当成一条连续的尺子，看它满足几条。")]
    b.append(axis(80, 150, 610, [80, 190, 300, 410, 520, 610],
                  ["A 型", "B 型", "C 型", ""], above=True))
    for x, lab, c in [(110, "单一中心", RED), (280, "竞争性选拔", GOLD), (460, "多头参与", TEAL)]:
        b.append(rect(x, 168, 140, 54, CARD, c, 3, 1.3))
        b.append(T(x + 70, 199, lab, 11.5, c, "middle", "h"))
    b.append(T(80, 250, "五条标准：选举产生、自由竞争、广泛参与、表达自由、信息多元。", 11.5, INK2, "start"))
    b.append(T(80, 272, "满足几条，就走到哪一档——没有非黑即白。", 11.5, INK3, "start"))
    out("f1410_spectrum", 680, 294, b)


# ---------------- 三 下台 ----------------
def f1411_exit():
    b = [title(56, 48, "让说错话的人下台，四种机制", 19),
         sub(56, 68, "关键不在「能不能换」，在「换的时候要不要流血」。")]
    b.append(tbl(56, 92, ["机制", "怎么运作", "代价"], [
        ["任期", "到点就走，不得连任", "低：可预期"],
        ["选举", "定期由选民决定去留", "低—中：有竞争"],
        ["弹劾", "议会按程序追责", "中：需证据"],
        ["分权", "另两个机构互相制约", "中：常僵持"],
    ], [100, 280, 190], rh=32, size=11.5))
    b.append(T(56, 262, "四种叠加，才叫「制度化更替」；只剩一种，迟早退回流血。", 11.5, RED, "start", "h"))
    out("f1411_exit", 680, 284, b)


def f1412_term():
    b = [title(56, 48, "任期长短，是一道取舍题", 19),
         sub(56, 68, "短任期更负责，但难做长事；长任期能做长事，但难纠错。")]
    b.append(tbl(56, 90, ["任期", "好处", "风险"], [
        ["1—2 年", "反应快，贴近民意", "没人做长期规划"],
        ["4—5 年", "够做完一件事", "中期容易松懈"],
        ["8 年以上", "可推长周期改革", "纠错成本变高"],
        ["无限制", "政策连续", "更替只能靠非常手段"],
    ], [110, 230, 230], rh=31, size=11.5))
    b.append(T(56, 260, "没有一个数是对的——只有「这个社会能承受多大的纠错延迟」。", 11.5, INK2, "start"))
    out("f1412_term", 680, 282, b)


def f1413_check():
    b = [title(56, 48, "分权不是分家，是互相卡住", 19),
         sub(56, 68, "每一支都能拦住另一支，但谁也吃不掉谁。")]
    pts = [(340, 96, "立"), (200, 240, "执"), (480, 240, "司")]
    for x, y, nm in pts:
        b.append(rect(x - 55, y, 110, 52, CARD, RED, 3, 1.5))
        b.append(T(x, y + 31, nm, 14, RED, "middle", "h"))
    b.append(arrow(300, 210, 232, 158, INK3, 1.3))
    b.append(arrow(380, 210, 448, 158, INK3, 1.3))
    b.append(arrow(268, 226, 412, 226, INK3, 1.3))
    b.append(T(340, 216, "互相制约", 10, INK3, "middle"))
    b.append(T(56, 336, "结果是：谁都不能快，但谁都不能赖着不走。", 11.5, INK2, "start"))
    b.append(T(56, 358, "代价写清楚：效率换安全，僵局也是成本。", 11.5, TEAL, "start", "h"))
    out("f1413_check", 680, 380, b)


def f1414_process():
    b = [title(56, 48, "一次弹劾要走几步", 19),
         sub(56, 68, "流程越长，越难被情绪推动——这是设计意图，不是官僚病。")]
    steps = ["有人提出", "立案审查", "听证举证", "表决", "移交审理"]
    for i, s in enumerate(steps):
        x = 60 + i * 118
        b.append(rect(x, 106, 100, 56, CARD, [RED, RED, GOLD, TEAL, TEAL][i], 3, 1.3))
        b.append(T(x + 50, 130, s, 11, INK, "middle", "h"))
        b.append(T(x + 50, 149, "第 %d 步" % (i + 1), 9.5, INK3))
        if i < 4:
            b.append(arrow(x + 100, 134, x + 114, 134, INK3, 1.2))
    b.append(T(60, 200, "任何一步可以停：证据不足就终止，这本身就是一种保护。", 11.5, INK2, "start"))
    b.append(T(60, 222, "流程的价值不在结果，在「不能跳步」。", 11.5, RED, "start", "h"))
    out("f1414_process", 680, 244, b)


# ---------------- 四 投票 ----------------
def f1415_condorcet():
    b = [title(56, 46, "三个人投票，可以转圈", 18),
         sub(56, 66, "孔多塞悖论：多数偏好可以互相矛盾。")]
    b.append(tbl(56, 88, ["", "甲", "乙", "丙"], [
        ["第一选", "A", "B", "C"],
        ["第二选", "B", "C", "A"],
        ["第三选", "C", "A", "B"],
    ], [120, 120, 120, 120], rh=30, size=11.5))
    b.append(T(540, 116, "两两比：", 11, INK3, "start"))
    b.append(T(540, 136, "A 胜 B", 11, TEAL, "start"))
    b.append(T(540, 154, "B 胜 C", 11, TEAL, "start"))
    b.append(T(540, 172, "C 胜 A", 11, RED, "start", "h"))
    b.append(T(56, 236, "没有一个人能同时赢过其他两个——「多数意见」在这里失效了。", 11.5, INK2, "start"))
    b.append(T(56, 258, "这不是数学游戏，是真实议会里反复出现的情况。", 11, INK3, "start"))
    out("f1415_condorcet", 680, 280, b)


def f1416_arrow():
    b = [title(56, 48, "阿罗的五条，凑不齐", 19),
         sub(56, 68, "每一条单看都合理，合起来数学上不可能同时满足。")]
    b.append(tbl(56, 92, ["条件", "说的是"], [
        ["无限制", "任何偏好组合都能投"],
        ["一致", "人人都选 A，就该出 A"],
        ["独立", "A 与 B 的排序不受 C 影响"],
        ["不独裁", "没有一个人能一票定结果"],
        ["传递", "偏好不能转圈"],
    ], [110, 380], rh=30, size=11.5))
    b.append(T(56, 286, "结论：不存在完美的投票规则——只能选「牺牲哪一条」。", 11.5, RED, "start", "h"))
    out("f1416_arrow", 680, 308, b)


def f1417_six():
    b = [title(56, 46, "同一批偏好，六种算法六个赢家", 18),
         sub(56, 66, "规则不是中立的，它决定谁赢。")]
    b.append(tbl(56, 86, ["方法", "赢家", "为什么会这样"], [
        ["简单多数", "A", "只看第一选，不管强度"],
        ["两轮制", "B", "第二轮合并票源"],
        ["排序复选", "C", "淘汰末位后转移票"],
        ["波达计分", "B", "第二名也得分"],
        ["赞成投票", "A", "只投赞成，不排序"],
        ["随机抽签", "不定", "极端地公平，也极端地随意"],
    ], [110, 80, 300], rh=29, size=11))
    b.append(T(56, 314, "所以要问的不是「哪个公平」，是「我们要哪种不公平」。", 11.5, TEAL, "start", "h"))
    out("f1417_six", 680, 336, b)


def f1418_agenda():
    b = [title(56, 48, "改变顺序，就改变结果", 19),
         sub(56, 68, "议程设置权，往往比投票权更值钱。")]
    b.append(rect(60, 96, 250, 120, CARD, RED, 3, 1.3))
    b.append(T(185, 120, "顺序一", 12, RED, "middle", "h"))
    b.append(T(78, 148, "先比 A/B → A 胜", 11, INK2, "start"))
    b.append(T(78, 172, "再比 A/C → C 胜", 11, INK2, "start"))
    b.append(T(78, 196, "结果：C", 12, TEAL, "start", "h"))
    b.append(rect(370, 96, 250, 120, CARD, GOLD, 3, 1.3))
    b.append(T(495, 120, "顺序二", 12, GOLD, "middle", "h"))
    b.append(T(388, 148, "先比 B/C → B 胜", 11, INK2, "start"))
    b.append(T(388, 172, "再比 B/A → A 胜", 11, INK2, "start"))
    b.append(T(388, 196, "结果：A", 12, TEAL, "start", "h"))
    b.append(T(60, 250, "同一批人、同一批偏好，只因为「先投哪一项」，赢家就换了。", 11.5, INK2, "start"))
    b.append(T(60, 272, "所以谁定议程，谁就有一半的决定权。", 11.5, RED, "start", "h"))
    out("f1418_agenda", 680, 294, b)


# ---------------- 五 公共品 ----------------
def f1419_quad():
    b = [title(56, 46, "四种东西，四种管法", 18),
         sub(56, 66, "能不能排他 × 会不会用光。")]
    b.append(axis(120, 250, 590, [120, 350, 590], ["可排他", "不可排他"], above=True))
    b.append(line(120, 250, 120, 92, INK2, 1.4, marker="ar"))
    b.append(T(126, 98, "竞争性", 10.5, INK3, "start"))
    cells = [("私人物品", "面包、衣服"), ("公共资源", "渔场、地下水"),
             ("俱乐部物品", "影院、收费路"), ("公共物品", "路灯、国防")]
    for j in range(2):
        for i in range(2):
            x = 130 + i * 230
            y = 100 + j * 76
            b.append(rect(x, y, 215, 64, CARD, [TEAL, GOLD, RED, RED][j * 2 + i], 3, 1.2))
            b.append(T(x + 107, y + 26, cells[j * 2 + i][0], 12, INK, "middle", "h"))
            b.append(T(x + 107, y + 46, cells[j * 2 + i][1], 10.5, INK3))
    out("f1419_quad", 680, 274, b)


def f1420_freeride():
    b = [title(56, 48, "为什么总有人不出力", 19),
         sub(56, 68, "两个人一起修桥：出了力大家都能走，不出力也能走。")]
    b.append(tbl(56, 96, ["", "对方出力", "对方不出"], [
        ["你出力", "都受益（各 3）", "你亏（你 1，他 4）"],
        ["你不出", "你赚（你 4，他 1）", "都不受益（各 0）"],
    ], [110, 210, 230], rh=36, size=11.5))
    b.append(T(56, 226, "不管对方怎么做，「不出」都比「出」划算——这就是搭便车。", 11.5, RED, "start", "h"))
    b.append(T(56, 248, "破法只有两种：让人看得出谁没出（监督），或者给出力的人单独的好处（选择性激励）。", 11, INK2, "start"))
    out("f1420_freeride", 680, 270, b)


def f1421_tax():
    b = [title(56, 48, "凭什么收你的钱", 19),
         sub(56, 68, "三条依据，各自能撑到什么程度。")]
    items = [("受益", "你用了，所以你付", "路灯、垃圾清运", TEAL),
             ("能力", "付得起的人多付", "累进所得税", GOLD),
             ("矫正", "你造成的外部成本", "污染税、拥堵费", RED)]
    for i, (h1, h2, h3, c) in enumerate(items):
        y = 96 + i * 68
        b.append(rect(60, y, 560, 56, CARD, c, 3, 1.2))
        b.append(T(80, y + 24, h1, 12.5, c, "start", "h"))
        b.append(T(140, y + 24, h2, 11, INK2, "start"))
        b.append(T(420, y + 24, h3, 10.5, INK3, "start"))
    b.append(T(60, 312, "三条都能说服人，但没有一条能单独说服所有人——所以真实税制都是三条混用。", 11, INK2, "start"))
    out("f1421_tax", 680, 334, b)


def f1422_ostrom():
    b = [title(56, 46, "八条原则：当地人自己管好公地", 18),
         sub(56, 66, "奥斯特罗姆研究了大量真实案例，找出反复出现的规则。")]
    b.append(tbl(56, 86, ["原则", "一句话"], [
        ["边界清楚", "谁有权用，用到哪儿，写明"],
        ["规则贴合当地", "不照搬外地经验"],
        ["共同决定", "用的人参与定规则"],
        ["监督", "有人查，且查的人负责"],
        ["分级处罚", "先轻后重，不一刀切"],
        ["冲突解决", "便宜、快速、能找得到"],
        ["自主权被承认", "上级不随意推翻"],
        ["嵌套治理", "小单元套在大单元里"],
    ], [120, 420], rh=26, size=10.5))
    b.append(T(56, 350, "反例是「公地悲剧」：只证明「没有规则」会崩，不证明「管不好」。", 11, TEAL, "start", "h"))
    out("f1422_ostrom", 680, 372, b)


# ---------------- 六 国际 ----------------
def f1423_anarchy():
    b = [title(56, 48, "上面没有裁判，怎么办", 19),
         sub(56, 68, "国际政治的基本处境：没有世界政府。")]
    items = [("自助", "自己攒实力，靠威慑", RED),
             ("结盟", "拉别人一起，靠数量", GOLD),
             ("建制", "定规则、建组织，靠预期", TEAL)]
    for i, (h1, h2, c) in enumerate(items):
        x = 60 + i * 196
        b.append(rect(x, 100, 180, 96, CARD, c, 3, 1.4))
        b.append(T(x + 90, 132, h1, 14, c, "middle", "h"))
        b.append(T(x + 90, 160, h2, 10.5, INK2))
    b.append(T(60, 232, "三种都用，比例不同。全用第一种最贵，全用第三种最脆。", 11.5, INK2, "start"))
    out("f1423_anarchy", 680, 254, b)


def f1424_sovereign():
    b = [title(56, 48, "主权与干涉：一条移动的线", 19),
         sub(56, 68, "「不干涉」是默认，「可以干涉」要给出理由。")]
    b.append(axis(80, 160, 610, [80, 210, 340, 470, 600],
                  ["纯内政", "人道危机", "跨境伤害", "侵略"]))
    for x, lab, c in [(110, "默认不介入", TEAL), (330, "争议区", GOLD), (500, "多国会行动", RED)]:
        b.append(T(x, 196, lab, 10.5, c, "start", "h"))
    b.append(T(80, 240, "这条线没有公认位置——所以每一次干涉都要争论「理由够不够」。", 11.5, INK2, "start"))
    b.append(T(80, 262, "争论本身有价值：它逼人把理由说清楚。", 11, INK3, "start"))
    out("f1424_sovereign", 680, 284, b)


def f1425_org():
    b = [title(56, 48, "国际组织，三种硬度", 19),
         sub(56, 68, "从「说说而已」到「必须执行」，中间差着授权。")]
    b.append(tbl(56, 92, ["类型", "例子（抽象）", "约束力"], [
        ["论坛", "定期开会、发表声明", "弱：靠舆论"],
        ["协定", "签条约、定期审议", "中：靠互惠"],
        ["机构", "有秘书处、有裁决", "强：可授权行动"],
    ], [100, 300, 160], rh=34, size=11.5))
    b.append(T(56, 240, "约束力越强，成员国让渡的权力越多——这是所有国际组织的基本矛盾。", 11, RED, "start", "h"))
    out("f1425_org", 680, 262, b)


def f1426_war_cost():
    b = [title(56, 48, "战争变贵了，但没消失", 19),
         sub(56, 68, "成本上升改变的是形式，不是动机。")]
    b.append(axis(90, 230, 600, [90, 200, 310, 420, 530], ["1800", "1900", "1950", "2000", "今天"]))
    b.append('<polyline points="90,206 200,176 310,132 420,110 530,96" fill="none" stroke="%s" stroke-width="2"/>' % RED)
    b.append(T(536, 92, "总成本", 10.5, RED, "start", "h"))
    b.append(T(90, 264, "全面战争的成本已经高到没人敢轻易开打，于是冲突转向代理人、制裁、网络。", 11, INK2, "start"))
    b.append(T(90, 286, "成本改变形式，不改变「有争端就会想办法施压」这条。", 11, INK3, "start"))
    out("f1426_war_cost", 680, 308, b)


# ---------------- 七 好制度 ----------------
def f1427_triangle():
    b = [title(56, 46, "效率、自由、平等：三角只能选两条边", 18),
         sub(56, 66, "不是绝对不可能，是「越靠近一角，越远离另两角」。")]
    pts = [(340, 116, "效率"), (200, 284, "自由"), (480, 284, "平等")]
    for x, y, nm in pts:
        b.append(dot(x, y, 10, CARD, {"效率": RED, "自由": TEAL, "平等": GOLD}[nm], 2.2))
        b.append(T(x, y - 20 if y < 200 else y + 30, nm, 13, {"效率": RED, "自由": TEAL, "平等": GOLD}[nm], "middle", "h"))
    b.append(line(340, 126, 210, 274, INK3, 1.2))
    b.append(line(340, 126, 470, 274, INK3, 1.2))
    b.append(line(212, 278, 468, 278, INK3, 1.2))
    b.append(T(340, 196, "选两条", 10, INK3, "middle"))
    b.append(T(56, 340, "任何制度设计，本质上都是在回答：这一轮，我们愿意牺牲哪一条？", 11, INK2, "start"))
    out("f1427_triangle", 680, 362, b)


def f1428_tradeoff():
    b = [title(56, 48, "三个方案，三张价签", 19),
         sub(56, 68, "没有「都对」的选项，只有「代价谁担」的选择。")]
    b.append(tbl(56, 92, ["方案", "得到", "付出"], [
        ["偏效率", "增长快、决策快", "差距拉大、纠错慢"],
        ["偏自由", "空间大、创新多", "协调难、公共品不足"],
        ["偏平等", "底线稳、认同强", "激励弱、负担重"],
    ], [110, 230, 230], rh=34, size=11.5))
    b.append(T(56, 240, "问「哪个更好」问不出答案；问「这个代价我愿不愿意付」，才问得下去。", 11, RED, "start", "h"))
    out("f1428_tradeoff", 680, 262, b)


def f1429_veil():
    b = [title(56, 48, "无知之幕：不知道自己是谁时怎么选", 19),
         sub(56, 68, "罗尔斯的思想实验：把身份遮住，只留下理性。")]
    for i, (lab, c) in enumerate([("上层", RED), ("中层", GOLD), ("底层", TEAL)]):
        y = 96 + i * 56
        b.append(rect(60, y, 300, 44, CARD, c, 3, 1.2))
        b.append(T(210, y + 27, lab, 12, c, "middle", "h"))
    b.append(rect(60, 270, 300, 30, SOFT, INK3, 2, 1.2, "4 3"))
    b.append(T(210, 290, "幕后的你不知道自己在哪一层", 10.5, INK3, "middle"))
    b.append(T(400, 116, "推论：", 11, INK3, "start", "h"))
    b.append(T(400, 140, "你会选「最差的位置也不至于太差」", 11, INK2, "start"))
    b.append(T(400, 162, "的那套规则。", 11, INK2, "start"))
    b.append(T(400, 196, "这条推论支持：给底层设底线。", 11, TEAL, "start"))
    out("f1429_veil", 680, 316, b)


def f1430_index():
    b = [title(56, 48, "指标涨了，感受没变", 19),
         sub(56, 68, "平均数会骗人：它把分布压成了一个数。")]
    b.append(tbl(56, 92, ["指标", "能看到", "看不到"], [
        ["人均收入", "总量水平", "谁被平均掉了"],
        ["增长率", "变化速度", "分配与质量"],
        ["满意度", "主观感受", "参照系是什么"],
        ["参与率", "形式上的参与", "实际影响力"],
    ], [120, 200, 230], rh=32, size=11.5))
    b.append(T(56, 268, "任何指标都是「用可测量的东西替代想测量的东西」——替代就有误差。", 11, INK2, "start"))
    out("f1430_index", 680, 290, b)


# ---------------- 八 衰败 ----------------
def f1431_life():
    b = [title(56, 48, "制度的寿命：三个阶段", 19),
         sub(56, 68, "很少有制度是被一次打垮的，多半是自己僵住的。")]
    b.append(axis(90, 226, 600, [90, 600], ["建立", "崩解"], above=False))
    b.append('<path d="M90,214 Q200,120 330,116 Q460,112 540,150 Q580,180 600,212" fill="none" stroke="%s" stroke-width="2"/>' % RED)
    b.append(T(200, 148, "① 有效", 11, TEAL, "middle", "h"))
    b.append(T(370, 106, "② 僵化", 11, GOLD, "middle", "h"))
    b.append(T(540, 190, "③ 失能", 11, RED, "middle", "h"))
    b.append(T(90, 258, "僵化的标志：还能运转，但只对内部人有效；对外界变化反应越来越慢。", 11, INK2, "start"))
    out("f1431_life", 680, 280, b)


def f1432_corrupt():
    b = [title(56, 48, "腐化的三条路径", 19),
         sub(56, 68, "不是「有人变坏」，是「激励结构让人只能这么干」。")]
    items = [("俘获", "监管者与被监管者成了同一批人", RED),
             ("分赃", "职位变成分配资源的筹码", GOLD),
             ("世袭", "圈层封闭，外面的人进不来", TEAL)]
    for i, (h1, h2, c) in enumerate(items):
        y = 96 + i * 70
        b.append(rect(60, y, 560, 56, CARD, c, 3, 1.3))
        b.append(T(80, y + 24, h1, 12.5, c, "start", "h"))
        b.append(T(160, y + 24, h2, 11, INK2, "start"))
    b.append(T(60, 330, "三条都有同一个解药：让「谁能进来、谁被追责」这两件事保持开放。", 11, TEAL, "start", "h"))
    out("f1432_corrupt", 680, 352, b)


def f1433_polar():
    b = [title(56, 48, "极化：从一座山变成两座山", 19),
         sub(56, 68, "分布从单峰变双峰，中间的人消失了。")]
    b.append(axis(80, 240, 600, [80, 210, 340, 470, 600], ["左", "", "中", "", "右"]))
    b.append('<path d="M80,240 Q210,238 340,150 Q470,238 600,240" fill="none" stroke="%s" stroke-width="1.6" stroke-dasharray="4 3"/>' % INK3)
    b.append('<path d="M80,240 Q150,236 200,150 Q250,236 320,240 Q380,236 430,150 Q480,236 600,240" fill="none" stroke="%s" stroke-width="2"/>' % RED)
    b.append(T(120, 142, "过去：一条曲线", 10.5, INK3, "start"))
    b.append(T(430, 120, "现在：两座峰", 10.5, RED, "start", "h"))
    b.append(T(80, 272, "中间消失之后，妥协就变成「背叛」——这是极化最难解的地方。", 11, INK2, "start"))
    out("f1433_polar", 680, 294, b)


def f1434_lag():
    b = [title(56, 48, "技术跑得快，制度跑得慢", 19),
         sub(56, 68, "两条线的斜率不同，中间那段就是治理的空白。")]
    b.append(axis(90, 230, 600, [90, 200, 310, 420, 530], ["1950", "1970", "1990", "2010", "今天"]))
    b.append('<polyline points="90,214 200,168 310,116 420,84 530,64" fill="none" stroke="%s" stroke-width="2"/>' % RED)
    b.append('<polyline points="90,216 200,200 310,178 420,146 530,116" fill="none" stroke="%s" stroke-width="2"/>' % TEAL)
    b.append(T(536, 60, "技术", 10.5, RED, "start", "h"))
    b.append(T(536, 112, "制度", 10.5, TEAL, "start", "h"))
    b.append(T(90, 264, "空白区里，旧规则管不了新事情——不是没人管，是管的还是上一轮的规则。", 11, INK2, "start"))
    out("f1434_lag", 680, 286, b)


# ---------------- 尾 / 附 ----------------
def f1435_bill():
    b = [title(56, 48, "每种设计，都有一张价签", 19),
         sub(56, 68, "政治学能做的，是把价签翻过来给你看。")]
    b.append(tbl(56, 92, ["设计", "买到", "付掉"], [
        ["集中决策", "速度、执行", "纠错慢、风险集中"],
        ["分散决策", "纠错快、试错多", "协调难、标准不一"],
        ["强监督", "少滥用", "决策慢、成本高"],
        ["弱监督", "效率高", "滥用风险大"],
    ], [120, 220, 220], rh=32, size=11.5))
    b.append(T(56, 276, "没有哪张价签是免费送的。选之前，先看清谁付账。", 11.5, TEAL, "start", "h"))
    out("f1435_bill", 680, 298, b)


def f1436_chrono():
    b = [title(56, 48, "两千四百年，三十个坐标", 18),
         sub(56, 66, "只标思想与制度的关键节点。")]
    axis(80, 130, 610, [80, 200, 320, 440, 530, 610],
         ["前 375", "1513", "1748", "1951", "1971", "2011"], above=False)
    for i, (x, lab, up) in enumerate([(90, "前 330 政治学", True), (250, "1651 利维坦", False),
                                      (400, "1848 宣言", True), (520, "1971 正义论", False),
                                      (590, "1990 公共事物", True)]):
        b.append(dot(x, 130, 4, PAPER, RED, 1.6))
        b.append(T(x, 112 if up else 154, lab, 9.5, RED if up else TEAL, "middle", "h"))
    b.append(T(80, 196, "轴上的间隔不等比：越近，文本越多，争论也越细。", 11, INK2, "start"))
    out("f1436_chrono", 680, 218, b)


ALL = [f1401_three, f1402_map, f1403_three_legit, f1404_weber_tbl, f1405_cost, f1406_signal,
       f1407_two_axis, f1408_aristo, f1409_decision_cost, f1410_spectrum, f1411_exit, f1412_term,
       f1413_check, f1414_process, f1415_condorcet, f1416_arrow, f1417_six, f1418_agenda,
       f1419_quad, f1420_freeride, f1421_tax, f1422_ostrom, f1423_anarchy, f1424_sovereign,
       f1425_org, f1426_war_cost, f1427_triangle, f1428_tradeoff, f1429_veil, f1430_index,
       f1431_life, f1432_corrupt, f1433_polar, f1434_lag, f1435_bill, f1436_chrono]

if __name__ == "__main__":
    for f in ALL:
        f()
    print("共", len(ALL), "张")
