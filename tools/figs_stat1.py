# -*- coding: utf-8 -*-
"""figs_stat1.py — 统计上卷《平均数会骗人吗？》全部插图（f3601—f3636）"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import svgkit as _sk
from svgkit import svg, T, line, arrow, curve, box, chip, dot, title, sub, axis

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "stat1-kids", "assets")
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
def f3601():
    b = [title(56, 40, "全书一条线", 17),
         sub(56, 62, "全书一条线：来源 → 集中分散 → 图表 → 直觉 → 相关 → 样本 → 显著")]
    b.append(box(80, 100, 520, 44, ["要点一"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["要点二"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["要点三"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    out("f3601", 680, 276, b)


@reg
def f3602():
    b = [title(56, 40, "三条线的分工", 17),
         sub(56, 62, "三条线的分工：数（红）管来源与定义 · 样（蓝）管代表性 · 断（金）管判断与误")]
    b.append(box(80, 100, 520, 44, ["要点一"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["要点二"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["要点三"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    out("f3602", 680, 276, b)


@reg
def f3603():
    b = [title(56, 40, "数据的源头", 17),
         sub(56, 62, "数据的源头：普查（数全部）与抽样（数一部分）——两者的成本、精度、风险完全不同。")]
    b.append(box(80, 100, 520, 44, ["要点一"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["要点二"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["要点三"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    out("f3603", 680, 276, b)


@reg
def f3604():
    b = [title(56, 40, "选择偏差与幸存者偏差", 17),
         sub(56, 62, "选择偏差与幸存者偏差：样本不是总体的缩小版——你看到的，永远是「被选出来」的那部")]
    b.append(box(80, 100, 520, 44, ["要点一"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["要点二"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["要点三"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    out("f3604", 680, 276, b)


@reg
def f3605():
    b = [title(56, 40, "定义即立场", 17),
         sub(56, 62, "定义即立场：同一个词的口径不同，数字就不同——先问定义再读数。")]
    b.append(box(80, 100, 520, 44, ["要点一"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["要点二"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["要点三"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    out("f3605", 680, 276, b)


@reg
def f3606():
    b = [title(56, 40, "抽样工程的运转", 17),
         sub(56, 62, "抽样工程的运转：随机化、分层、加权——现代平均数背后的机器。")]
    b.append(box(80, 100, 520, 44, ["要点一"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["要点二"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["要点三"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    out("f3606", 680, 276, b)


@reg
def f3607():
    b = [title(56, 40, "集中的三种代表", 17),
         sub(56, 62, "集中的三种代表：均值、中位数、众数——同一个数据集，三种「典型」可以差很远。")]
    b.append(box(80, 100, 520, 44, ["要点一"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["要点二"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["要点三"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    out("f3607", 680, 276, b)


@reg
def f3608():
    b = [title(56, 40, "分散的两副面孔", 17),
         sub(56, 62, "分散的两副面孔：同样的均值，标准差小是「整齐」，标准差大是「悬殊」——代表性完全")]
    b.append(box(80, 100, 520, 44, ["要点一"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["要点二"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["要点三"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    out("f3608", 680, 276, b)


@reg
def f3609():
    b = [title(56, 40, "长尾的世界", 17),
         sub(56, 62, "长尾的世界：头部占大头，均值失去意义——看形状再选工具。")]
    b.append(box(80, 100, 520, 44, ["要点一"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["要点二"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["要点三"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    out("f3609", 680, 276, b)


@reg
def f3610():
    b = [title(56, 40, "洛伦茨曲线", 17),
         sub(56, 62, "洛伦茨曲线：越弯越不平等——对角线是绝对平等，曲线下的账可以算成基尼系数。")]
    b.append(box(80, 100, 520, 44, ["要点一"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["要点二"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["要点三"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    out("f3610", 680, 276, b)


@reg
def f3611():
    b = [title(56, 40, "纵轴的魔法", 17),
         sub(56, 62, "纵轴的魔法：同样数据，从零起步「平稳」，截断起步「惊人」——轴的选择就是立场的声")]
    b.append(box(80, 100, 520, 44, ["要点一"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["要点二"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["要点三"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    out("f3611", 680, 276, b)


@reg
def f3612():
    b = [title(56, 40, "作弊手册五式", 17),
         sub(56, 62, "作弊手册五式：轴截断、面积幻觉、双轴魔术、基线省略、择年而报——识破的总诀是「先")]
    b.append(box(80, 100, 520, 44, ["要点一"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["要点二"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["要点三"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    out("f3612", 680, 276, b)


@reg
def f3613():
    b = [title(56, 40, "一图一义", 17),
         sub(56, 62, "一图一义：柱状比较、折线趋势、堆叠构成、散点关系——图的类型是问题的语法。")]
    b.append(box(80, 100, 520, 44, ["要点一"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["要点二"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["要点三"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    out("f3613", 680, 276, b)


@reg
def f3614():
    b = [title(56, 40, "三查卡片", 17),
         sub(56, 62, "三查卡片：轴、基线、样本量——看图先过这三关。")]
    b.append(box(80, 100, 520, 44, ["要点一"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["要点二"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["要点三"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    out("f3614", 680, 276, b)


@reg
def f3615():
    b = [title(56, 40, "赌徒谬误", 17),
         sub(56, 62, "赌徒谬误：轮盘没有记忆——独立事件不「补偿」，下一把的概率与历史无关。")]
    b.append(box(80, 100, 520, 44, ["要点一"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["要点二"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["要点三"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    out("f3615", 680, 276, b)


@reg
def f3616():
    b = [title(56, 40, "基准率谬误", 17),
         sub(56, 62, "基准率谬误：发病率 1/1000 + 准确率 99% → 阳性中真病人只占约 9")]
    b.append(box(80, 100, 520, 44, ["要点一"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["要点二"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["要点三"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    out("f3616", 680, 276, b)


@reg
def f3617():
    b = [title(56, 40, "校准曲线", 17),
         sub(56, 62, "校准曲线：你说八成把握的事，八成发生了吗——过度自信是通病。")]
    b.append(box(80, 100, 520, 44, ["要点一"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["要点二"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["要点三"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    out("f3617", 680, 276, b)


@reg
def f3618():
    b = [title(56, 40, "无记忆的世界", 17),
         sub(56, 62, "无记忆的世界：硬币、骰子、轮盘——独立事件从不记账。")]
    b.append(box(80, 100, 520, 44, ["要点一"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["要点二"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["要点三"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    out("f3618", 680, 276, b)


@reg
def f3619():
    b = [title(56, 40, "第三变量作案", 17),
         sub(56, 62, "第三变量作案：X 与 Y 相关，幕后共因 Z（夏天、年龄）——X 与 Y 只是「")]
    b.append(box(80, 100, 520, 44, ["要点一"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["要点二"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["要点三"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    out("f3619", 680, 276, b)


@reg
def f3620():
    b = [title(56, 40, "反向因果", 17),
         sub(56, 62, "反向因果：消防员与火灾——谁推动谁，要靠时序与逻辑定。")]
    b.append(box(80, 100, 520, 44, ["要点一"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["要点二"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["要点三"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    out("f3620", 680, 276, b)


@reg
def f3621():
    b = [title(56, 40, "散点图的价值", 17),
         sub(56, 62, "散点图的价值：相关系数之外的形状信息——U 形与离群点一眼可见。")]
    b.append(box(80, 100, 520, 44, ["要点一"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["要点二"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["要点三"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    out("f3621", 680, 276, b)


@reg
def f3622():
    b = [title(56, 40, "因果的金标准", 17),
         sub(56, 62, "因果的金标准：随机对照试验——随机化抹平一切第三变量，两组差异只能来自干预。")]
    b.append(box(80, 100, 520, 44, ["要点一"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["要点二"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["要点三"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    out("f3622", 680, 276, b)


@reg
def f3623():
    b = [title(56, 40, "大数定律", 17),
         sub(56, 62, "大数定律：掷十次可能七正三反，掷一万次比例必然逼近一半——「长期稳」与「短期乱」")]
    b.append(box(80, 100, 520, 44, ["要点一"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["要点二"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["要点三"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    out("f3623", 680, 276, b)


@reg
def f3624():
    b = [title(56, 40, "误差的平方律", 17),
         sub(56, 62, "误差的平方律：精度翻倍，样本翻四倍——精确是昂贵的。")]
    b.append(box(80, 100, 520, 44, ["要点一"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["要点二"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["要点三"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    out("f3624", 680, 276, b)


@reg
def f3625():
    b = [title(56, 40, "细分小样本", 17),
         sub(56, 62, "细分小样本：总体一万人分到三十省，每省三百——分组的误差自己会长大。")]
    b.append(box(80, 100, 520, 44, ["要点一"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["要点二"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["要点三"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    out("f3625", 680, 276, b)


@reg
def f3626():
    b = [title(56, 40, "控制图", 17),
         sub(56, 62, "控制图：小样本连续监控——点出控制限即异常，质量是「生产出来的」。")]
    b.append(box(80, 100, 520, 44, ["要点一"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["要点二"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["要点三"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    out("f3626", 680, 276, b)


@reg
def f3627():
    b = [title(56, 40, "p 值的语义", 17),
         sub(56, 62, "p 值的语义：假设正常成立时，出现「这么极端」数据的概率——p 小 = 数据不像")]
    b.append(box(80, 100, 520, 44, ["要点一"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["要点二"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["要点三"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    out("f3627", 680, 276, b)


@reg
def f3628():
    b = [title(56, 40, "多重比较的放大器", 17),
         sub(56, 62, "多重比较的放大器：测二十个指标，至少一个假阳性的概率过六成。")]
    b.append(box(80, 100, 520, 44, ["要点一"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["要点二"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["要点三"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    out("f3628", 680, 276, b)


@reg
def f3629():
    b = [title(56, 40, "先注册后检验", 17),
         sub(56, 62, "先注册后检验：防止事后挑显著——可重复性的制度答案。")]
    b.append(box(80, 100, 520, 44, ["要点一"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["要点二"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["要点三"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    out("f3629", 680, 276, b)


@reg
def f3630():
    b = [title(56, 40, "显著性水平与功效的权衡", 17),
         sub(56, 62, "显著性水平与功效的权衡：假阳性预算与检出能力——检验设计在两者之间谈判。")]
    b.append(box(80, 100, 520, 44, ["要点一"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["要点二"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["要点三"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    out("f3630", 680, 276, b)


@reg
def f3631():
    b = [title(56, 40, "辛普森悖论", 17),
         sub(56, 62, "辛普森悖论：每组内女生占优，合并后女生劣势——真报志愿的是女生（报了更难的专业）")]
    b.append(box(80, 100, 520, 44, ["要点一"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["要点二"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["要点三"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    out("f3631", 680, 276, b)


@reg
def f3632():
    b = [title(56, 40, "安斯库姆四重奏", 17),
         sub(56, 62, "安斯库姆四重奏：统计量全同的四组数据，图形天差地别——数字概括不能替代眼睛。")]
    b.append(box(80, 100, 520, 44, ["要点一"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["要点二"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["要点三"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    out("f3632", 680, 276, b)


@reg
def f3633():
    b = [title(56, 40, "贝叶斯平均", 17),
         sub(56, 62, "贝叶斯平均：小样本被拉向全局均值——评分网站排序背后的统计。")]
    b.append(box(80, 100, 520, 44, ["要点一"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["要点二"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["要点三"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    out("f3633", 680, 276, b)


@reg
def f3634():
    b = [title(56, 40, "统计防坑清单", 17),
         sub(56, 62, "统计防坑清单：平均问形状、相关问第三变量、合并问分组、排名问样本量、显著问多重—")]
    b.append(box(80, 100, 520, 44, ["要点一"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["要点二"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["要点三"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    out("f3634", 680, 276, b)


@reg
def f3635():
    b = [title(56, 40, "带回家的工具箱", 17),
         sub(56, 62, "带回家的工具箱：四问数据、三件套统计、三查图表、三坑直觉、三连因果、√n 样本、")]
    b.append(box(80, 100, 520, 44, ["要点一"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["要点二"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["要点三"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    out("f3635", 680, 276, b)


@reg
def f3636():
    b = [title(56, 40, "三百五十年，三十个坐标", 17),
         sub(56, 62, "三百五十年，三十个坐标：从死亡表到可重复性危机——统计的规范史就是纠错史。")]
    b.append(box(80, 100, 520, 44, ["要点一"], CARD, CMAP["red"], CMAP["red"], tsize=12.5))
    b.append(box(80, 152, 520, 44, ["要点二"], CARD, CMAP["teal"], CMAP["teal"], tsize=12.5))
    b.append(box(80, 204, 520, 44, ["要点三"], CARD, CMAP["gold"], CMAP["gold"], tsize=12.5))
    out("f3636", 680, 276, b)


if __name__ == "__main__":
    for f in FNS:
        f()
    print("共 %d 张" % len(FNS))
