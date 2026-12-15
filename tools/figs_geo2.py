# -*- coding: utf-8 -*-
"""figs_geo2.py — 地理下卷《一条河是怎么养活一座城的？》全部插图（f3501—f3536）"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import svgkit as _sk
from svgkit import svg, T, line, arrow, curve, box, chip, dot, title, sub, axis

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "geo2-kids", "assets")
os.makedirs(A, exist_ok=True)

PAPER = "#f5f1e6"
INK = "#201c18"; INK2 = "#4a443c"; INK3 = "#8b8272"
RED = "#8a3a24"; TEAL = "#2c4f5a"; GOLD = "#a67f28"
LINE = "#d9d0bd"; CARD = "#fdfbf3"; SOFT = "#eee7d6"
CMAP = {"red": RED, "teal": TEAL, "gold": GOLD, "ink2": INK2, "ink": INK}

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
def f3501_map():
    b = [title(56, 40, "全书一条线", 17),
         sub(56, 62, "选址 → 田野 → 交通 → 资源 → 流动 → 灾害 → 边界 → 观念")]
    b.append(box(80, 92, 165, 42, ["选址"], CARD, CMAP["red"], CMAP["red"], tsize=12))
    b.append(box(260, 92, 165, 42, ["田野"], CARD, CMAP["teal"], CMAP["teal"], tsize=12))
    b.append(box(440, 92, 165, 42, ["交通"], CARD, CMAP["gold"], CMAP["gold"], tsize=12))
    b.append(box(80, 144, 165, 42, ["资源"], CARD, CMAP["red"], CMAP["red"], tsize=12))
    b.append(box(260, 144, 165, 42, ["流动"], CARD, CMAP["teal"], CMAP["teal"], tsize=12))
    b.append(box(440, 144, 165, 42, ["灾害"], CARD, CMAP["gold"], CMAP["gold"], tsize=12))
    b.append(box(80, 196, 165, 42, ["边界"], CARD, CMAP["red"], CMAP["red"], tsize=12))
    b.append(box(260, 196, 165, 42, ["观念"], CARD, CMAP["teal"], CMAP["teal"], tsize=12))
    out("f3501_map", 680, 256, b)


@reg
def f3502_bottom():
    b = [title(56, 40, "底稿与加戏", 17),
         sub(56, 62, "自然画出约束 · 人类做出选择——一幅合作画")]
    b.append(box(80, 100, 520, 44, ["自然约束"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["人的选择"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    out("f3502_bottom", 680, 224, b)


@reg
def f3503_site():
    b = [title(56, 40, "选址的三把尺", 17),
         sub(56, 62, "水是底线 · 路是接口 · 险是成本——高分处是城")]
    b.append(box(80, 100, 520, 44, ["水"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["路"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["险"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    out("f3503_site", 680, 276, b)


@reg
def f3504_overlay():
    b = [title(56, 40, "叠图选址法", 17),
         sub(56, 62, "四层透明图叠起来 · 高分处就是城址")]
    b.append(box(80, 100, 520, 44, ["水路图"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["资源图"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["风险图"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    out("f3504_overlay", 680, 276, b)


@reg
def f3505_thunen():
    b = [title(56, 40, "杜能圈", 17),
         sub(56, 62, "鲜奶蔬菜贴城 · 谷物更远 · 牧地最外")]
    b.append(box(80, 100, 520, 44, ["鲜奶蔬菜"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["薪柴"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["谷物"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 256, 520, 44, ["牧地"], CARD, CMAP["ink2"], CMAP["ink2"], tsize=12.5))
    out("f3505_thunen", 680, 328, b)


@reg
def f3506_bidrent():
    b = [title(56, 40, "地租竞价", 17),
         sub(56, 62, "价高者得 · 城市圈层是竞价的总和")]
    b.append(box(80, 100, 520, 44, ["商业"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["住宅"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["工业"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    out("f3506_bidrent", 680, 276, b)


@reg
def f3507_transport():
    b = [title(56, 40, "交通革命四棒", 17),
         sub(56, 62, "水运 → 铁路 → 公路航空 → 数据网络")]
    b.append(box(80, 100, 520, 44, ["水运"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["铁路"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["公路航空"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    b.append(box(80, 256, 520, 44, ["网络"], CARD, CMAP["ink2"], CMAP["ink2"], tsize=12.5))
    out("f3507_transport", 680, 328, b)


@reg
def f3508_diffusion():
    b = [title(56, 40, "扩散的波纹", 17),
         sub(56, 62, "从中心向外 · 沿关系线走")]
    b.append(box(80, 100, 520, 44, ["中心"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["波纹"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    out("f3508_diffusion", 680, 224, b)


@reg
def f3509_lifecycle():
    b = [title(56, 40, "资源城市四季", 17),
         sub(56, 62, "发现 · 繁荣 · 见顶 · 转型")]
    b.append(box(80, 100, 520, 44, ["春·发现"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["夏·繁荣"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["秋·见顶"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 256, 520, 44, ["冬·转型"], CARD, CMAP["ink2"], CMAP["ink2"], tsize=12.5))
    out("f3509_lifecycle", 680, 328, b)


@reg
def f3510_transition():
    b = [title(56, 40, "转型三条路", 17),
         sub(56, 62, "卖能力 · 卖体验 · 卖通道")]
    b.append(box(80, 100, 520, 44, ["能力"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["体验"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["通道"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    out("f3510_transition", 680, 276, b)


@reg
def f3511_migration():
    b = [title(56, 40, "迁移的推拉账", 17),
         sub(56, 62, "推力 + 拉力 − 摩擦 = 净迁移")]
    b.append(box(80, 100, 520, 44, ["推力"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["拉力"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["摩擦"], CARD, CMAP["ink2"], CMAP["ink2"], tsize=12.5))
    out("f3511_migration", 680, 276, b)


@reg
def f3512_curve():
    b = [title(56, 40, "城市化的 S 曲线", 17),
         sub(56, 62, "起步慢 · 中期陡 · 后期缓")]
    b.append(box(80, 100, 520, 44, ["起步"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["加速"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["成熟"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    out("f3512_curve", 680, 276, b)


@reg
def f3513_risk_benefit():
    b = [title(56, 40, "风险与收益", 17),
         sub(56, 62, "收益每天可取 · 灾害几十年一遇")]
    b.append(box(80, 100, 520, 44, ["收益"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["风险"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    out("f3513_risk_benefit", 680, 224, b)


@reg
def f3514_warning():
    b = [title(56, 40, "预警最后一公里", 17),
         sub(56, 62, "预测 → 送达 → 相信 → 行动")]
    b.append(box(80, 100, 520, 44, ["预测"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["送达"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["行动"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    out("f3514_warning", 680, 276, b)


@reg
def f3515_boundary():
    b = [title(56, 40, "看不见的线", 17),
         sub(56, 62, "四套边界叠在同一块地上")]
    b.append(box(80, 100, 520, 44, ["行政"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["经济"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["自然"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    b.append(box(80, 256, 520, 44, ["规划"], CARD, CMAP["ink2"], CMAP["ink2"], tsize=12.5))
    out("f3515_boundary", 680, 328, b)


@reg
def f3516_central():
    b = [title(56, 40, "中心地的层级", 17),
         sub(56, 62, "村 → 镇 → 县 → 市 · 六边形腹地")]
    b.append(box(80, 100, 520, 44, ["村"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["镇"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["市"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    out("f3516_central", 680, 276, b)


@reg
def f3517_metropole():
    b = [title(56, 40, "都市圈", 17),
         sub(56, 62, "通勤流让边界模糊 · 半径以小时计")]
    b.append(box(80, 100, 520, 44, ["中心城"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["卫星城"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["通勤流"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    out("f3517_metropole", 680, 276, b)


@reg
def f3518_projection():
    b = [title(56, 40, "投影的取舍", 17),
         sub(56, 62, "保形状 / 保面积 / 保方向 · 最多两样")]
    b.append(box(80, 100, 520, 44, ["等角"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["等积"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["折中"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    out("f3518_projection", 680, 276, b)


@reg
def f3519_literacy():
    b = [title(56, 40, "读图素养三问", 17),
         sub(56, 62, "投影 · 比例尺 · 数据源")]
    b.append(box(80, 100, 520, 44, ["投影"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["比例尺"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["数据源"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    out("f3519_literacy", 680, 276, b)


@reg
def f3520_sixbooks():
    b = [title(56, 40, "六本账合拢", 17),
         sub(56, 62, "选址 · 田野 · 交通 · 流动 · 灾害 · 区域")]
    b.append(box(80, 92, 165, 42, ["选址"], CARD, CMAP["red"], CMAP["red"], tsize=12))
    b.append(box(260, 92, 165, 42, ["田野"], CARD, CMAP["teal"], CMAP["teal"], tsize=12))
    b.append(box(440, 92, 165, 42, ["交通"], CARD, CMAP["gold"], CMAP["gold"], tsize=12))
    b.append(box(80, 144, 165, 42, ["流动"], CARD, CMAP["red"], CMAP["red"], tsize=12))
    b.append(box(260, 144, 165, 42, ["灾害"], CARD, CMAP["teal"], CMAP["teal"], tsize=12))
    b.append(box(440, 144, 165, 42, ["区域"], CARD, CMAP["gold"], CMAP["gold"], tsize=12))
    out("f3520_sixbooks", 680, 204, b)


@reg
def f3521_chrono():
    b = [title(56, 40, "两千年区位史", 17),
         sub(56, 62, "货殖列传 → 都市圈 · 思想成长史")]
    b.append(box(80, 100, 520, 44, ["古代"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["近代"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["当代"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    out("f3521_chrono", 680, 276, b)


@reg
def f3522():
    b = [title(56, 40, "城址的家谱", 17),
         sub(56, 62, "翻开历史 · 理由现形")]
    b.append(box(80, 100, 520, 44, ["水"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["路"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["资源"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    b.append(box(80, 256, 520, 44, ["险"], CARD, CMAP["ink2"], CMAP["ink2"], tsize=12.5))
    out("f3522", 680, 328, b)


@reg
def f3523():
    b = [title(56, 40, "技术放宽约束", 17),
         sub(56, 62, "打井 · 铁路 · 空调——选址自由多一分")]
    b.append(box(80, 100, 520, 44, ["古代"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["近代"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["现代"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    out("f3523", 680, 276, b)


@reg
def f3524():
    b = [title(56, 40, "从农圈到城圈", 17),
         sub(56, 62, "同样的竞价逻辑 · 不同的出价者")]
    b.append(box(80, 100, 520, 44, ["农圈"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["城圈"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    out("f3524", 680, 224, b)


@reg
def f3525():
    b = [title(56, 40, "胡焕庸线", 17),
         sub(56, 62, "东西两侧 · 密疏两个世界")]
    b.append(box(80, 100, 520, 44, ["东南 · 九成人口"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["西北 · 一成人口"], CARD, CMAP["ink2"], CMAP["ink2"], tsize=12.5))
    out("f3525", 680, 224, b)


@reg
def f3526():
    b = [title(56, 40, "枢纽升级链", 17),
         sub(56, 62, "物流 → 金融 → 总部 · 节点的升级梯")]
    b.append(box(80, 100, 520, 44, ["物流"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["金融"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["总部"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    out("f3526", 680, 276, b)


@reg
def f3527():
    b = [title(56, 40, "扩散的门槛", 17),
         sub(56, 62, "成本定速度 · 收益定范围")]
    b.append(box(80, 100, 520, 44, ["高成本低扩散"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["高收益快扩散"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    out("f3527", 680, 224, b)


@reg
def f3528():
    b = [title(56, 40, "价格过山车", 17),
         sub(56, 62, "国际商品价 · 资源城市的情绪周期")]
    b.append(box(80, 100, 520, 44, ["高价"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["低价"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    out("f3528", 680, 224, b)


@reg
def f3529():
    b = [title(56, 40, "收缩循环", 17),
         sub(56, 62, "就业 · 财政 · 人口互相加强")]
    b.append(box(80, 100, 520, 44, ["就业"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["财政"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["人口"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    out("f3529", 680, 276, b)


@reg
def f3530():
    b = [title(56, 40, "集聚的红利", 17),
         sub(56, 62, "分工 · 匹配 · 外溢——工资是扎堆的定价")]
    b.append(box(80, 100, 520, 44, ["分工"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["匹配"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["外溢"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    out("f3530", 680, 276, b)


@reg
def f3531():
    b = [title(56, 40, "流动的新地图", 17),
         sub(56, 62, "回流 · 候鸟 · 退休 · 数字游民")]
    b.append(box(80, 100, 520, 44, ["回流"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["候鸟"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["数字游民"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    out("f3531", 680, 276, b)


@reg
def f3532():
    b = [title(56, 40, "脆弱性的落差", 17),
         sub(56, 62, "同一场灾害 · 两种损失")]
    b.append(box(80, 100, 520, 44, ["规范建筑"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["违章建筑"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    out("f3532", 680, 224, b)


@reg
def f3533():
    b = [title(56, 40, "分区共处", 17),
         sub(56, 62, "清退 · 防护 · 限制——把「是否」变「在哪」")]
    b.append(box(80, 100, 520, 44, ["清退"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["防护"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["限制"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    out("f3533", 680, 276, b)


@reg
def f3534():
    b = [title(56, 40, "四问找差异", 17),
         sub(56, 62, "禀赋 · 区位 · 历史 · 制度——区域个性的来路")]
    b.append(box(80, 100, 520, 44, ["禀赋"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["区位"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["历史"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    b.append(box(80, 256, 520, 44, ["制度"], CARD, CMAP["ink2"], CMAP["ink2"], tsize=12.5))
    out("f3534", 680, 328, b)


@reg
def f3535():
    b = [title(56, 40, "裁框的叙事", 17),
         sub(56, 62, "框住哪里 · 决定看见什么")]
    b.append(box(80, 100, 520, 44, ["框 A"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["框 B"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    out("f3535", 680, 224, b)


@reg
def f3536():
    b = [title(56, 40, "从看图到用图", 17),
         sub(56, 62, "导航 · GIS · 众源——人人都是制图者")]
    b.append(box(80, 100, 520, 44, ["导航"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["GIS"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["众源"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    out("f3536", 680, 276, b)


if __name__ == "__main__":
    for f in FNS:
        f()
    print("共 %d 张" % len(FNS))
