# -*- coding: utf-8 -*-
"""
build_posters.py — kkbooks 十六比九系列海报（七张）

  1) 第一辑 · 五卷「从人走向世界」
  2) 第二辑 · 八册「三块基石」
  3) 第三辑 · 八册「人怎么一起活」
  4) 第四辑 · 七册「机制怎么造出来」
  5) 第五辑 · 六册「意义怎么长出来」
  6) 第六辑 · 八册「秩序怎么长出来」
  7) 全书 · 四十二册「给 12—15 岁的好奇心」

固定 1600×900 画布，单文件 HTML（内联 CSS / 内联 SVG / 零外链 / 零 JS）。
用本机 Chrome 出 2× 位图（3200×1800，适合投影与打印）。

用法：
  python3 design/build_posters.py          # 生成七张系列 html + 逐册画廊 + 速查表
  python3 design/build_posters.py --png    # 再出 2× PNG
  python3 design/build_posters.py --pdf    # 速查表另出带书签 PDF
"""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))

# ── 第一辑：五卷 ─────────────────────────────────────────────
FIRST = [
    dict(no="Ⅰ", name="哲学",   book="为什么世界是这样的？", q="世界有没有统一的原料？",
         lines=[("本体", "red"), ("认识", "teal"), ("伦理", "gold")],
         w="39,441", fig="39", card="45", page="170"),
    dict(no="Ⅱ", name="心理学", book="你的脑子里住着谁？", q="我为什么是这样一个人？",
         lines=[("脑", "teal"), ("行为", "red"), ("关系", "gold")],
         w="33,555", fig="38", card="48", page="147"),
    dict(no="Ⅲ", name="经济学", book="为什么东西不白给？", q="一块披萨，该怎么分？",
         lines=[("激励", "red"), ("均衡", "teal"), ("时间", "gold")],
         w="31,611", fig="36", card="31", page="138"),
    dict(no="Ⅳ", name="生物学", book="一克牙垢里有多少种生命？", q="你身上，谁的细胞更多？",
         lines=[("机制", "teal"), ("演化", "red"), ("生态", "gold")],
         w="29,242", fig="38", card="35", page="134"),
    dict(no="Ⅴ", name="天文学", book="我们在宇宙的哪个角落？", q="为什么我们不在中心，也没关系？",
         lines=[("尺度", "red"), ("机制", "teal"), ("未知", "gold")],
         w="34,605", fig="36", card="31", page="153"),
]

# ── 第二辑：八册（三块基石）──────────────────────────────────
SECOND = [
    ("数学", "red", "会证 · 会看 · 会数会猜", [
        dict(no="六", name="数学上", book="1+1 为什么等于 2？", line="确定 · 构造 · 无穷",
             data="29,788 字 · 36 图 · 32 卡 · 142 页"),
        dict(no="七", name="数学中", book="为什么肥皂泡总是圆的？", line="空间 · 结构 · 不可能",
             data="29,119 字 · 36 图 · 30 卡 · 140 页"),
        dict(no="八", name="数学下", book="抓几张牌，才能保证有一对？", line="数清 · 猜准 · 四把刀",
             data="27,899 字 · 36 图 · 32 卡 · 145 页"),
    ]),
    ("物理", "teal", "守恒 · 对称 · 边界", [
        dict(no="九", name="物理上", book="重的先落地，还是轻的？", line="守恒 · 对称 · 边界",
             data="28,085 字 · 36 图 · 32 卡 · 139 页"),
        dict(no="十", name="物理中", book="时间为什么只朝一个方向走？", line="方向 · 统计 · 涌现",
             data="31,133 字 · 36 图 · 30 卡 · 141 页"),
        dict(no="十一", name="物理下", book="看一眼，它就变了？", line="一份一份 · 概率 · 测量",
             data="30,022 字 · 36 图 · 31 卡 · 140 页"),
    ]),
    ("化学", "gold", "电子 · 形状 · 尺度", [
        dict(no="十二", name="化学上", book="钻石为什么能划玻璃？", line="电子 · 形状 · 尺度",
             data="29,254 字 · 36 图 · 32 卡 · 135 页"),
        dict(no="十三", name="化学下", book="铁锈是从哪儿长出来的？", line="能量 · 速率 · 平衡",
             data="28,700 字 · 36 图 · 30 卡 · 141 页"),
    ]),
]

# ── 第三辑：八册（人怎么一起活，三学科各拆上中下）────────────────
THIRD = [
    dict(no="十四", name="历史", book="你怎么知道唐朝发生过什么？", q="书上写着，就一定发生过吗？",
         lines=[("证据", "red"), ("叙事", "teal"), ("边界", "gold")],
         w="28,542", fig="36", card="30", page="136"),
    dict(no="十七", name="历史中", book="历史学家怎么解释一件大事？", q="凭什么这样解释？",
         lines=[("因果", "red"), ("叙事", "teal"), ("比较", "gold")],
         w="19,196", fig="36", card="30", page="105"),
    dict(no="十八", name="历史下", book="过去是怎么被今天用起来的？", q="凭什么这样用过去？",
         lines=[("记忆", "red"), ("机构", "teal"), ("争论", "gold")],
         w="23,967", fig="36", card="30", page="123"),
    dict(no="十五", name="政治", book="为什么总要有人说了算？", q="凭什么由他决定？",
         lines=[("权力", "teal"), ("正当", "red"), ("代价", "gold")],
         w="28,265", fig="36", card="30", page="130"),
    dict(no="十九", name="政治中", book="一群人怎么决定一件大事？", q="凭什么这样决定？",
         lines=[("选票", "red"), ("程序", "teal"), ("公款", "gold")],
         w="22,874", fig="36", card="30", page="125"),
    dict(no="二十", name="政治下", book="国家之间凭什么讲道理？", q="凭什么约束国家？",
         lines=[("主权", "red"), ("条约", "teal"), ("秩序", "gold")],
         w="21,792", fig="36", card="30", page="123"),
    dict(no="十六", name="法律", book="凭什么这样判？", q="「我觉得不公平」算理由吗？",
         lines=[("规则", "red"), ("理由", "teal"), ("程序", "gold")],
         w="32,999", fig="36", card="30", page="134"),
    dict(no="二十一", name="法律下", book="我的权利是从哪儿来的？", q="凭什么保障你？",
         lines=[("宪法", "red"), ("边界", "teal"), ("守护", "gold")],
         w="22,770", fig="36", card="30", page="128"),
]

# ── 第四辑：七册（机制怎么造出来）────────────────────────────
FOURTH = [
    dict(no="二十二", name="金融上", book="钱为什么不能多印一点？", q="这张纸凭什么能换一碗面？",
         lines=[("信用", "red"), ("时间", "teal"), ("风险", "gold")],
         w="27,534", fig="36", card="30", page="120"),
    dict(no="二十三", name="金融中", book="明天的价格今天怎么定？", q="一个还没发生的东西，怎么今天就有一个价？",
         lines=[("定价", "red"), ("时间", "teal"), ("分散", "gold")],
         w="27,425", fig="36", card="30", page="120"),
    dict(no="二十四", name="金融下", book="泡沫为什么总会破？", q="为什么每次崩盘之前，闻起来都像好日子？",
         lines=[("狂热", "red"), ("传染", "teal"), ("修补", "gold")],
         w="29,107", fig="36", card="30", page="134"),
    dict(no="二十五", name="计算机上", book="一台机器怎么什么都能算？", q="算盘和笔记本，凭什么算同类？",
         lines=[("表示", "red"), ("步骤", "teal"), ("边界", "gold")],
         w="24,410", fig="36", card="30", page="131"),
    dict(no="二十六", name="计算机下", book="一条消息是怎么送到的？", q="按下发送之后，这一秒里发生了什么？",
         lines=[("结构", "red"), ("秩序", "teal"), ("信任", "gold")],
         w="25,766", fig="36", card="30", page="126"),
    dict(no="二十七", name="人工智能上", book="它是在学，还是在背？", q="它凭什么在这次做对了？",
         lines=[("规则", "red"), ("规律", "teal"), ("概率", "gold")],
         w="24,108", fig="36", card="30", page="125"),
    dict(no="二十八", name="人工智能下", book="它做的决定算谁的？", q="一个决定，三个嫌疑人，谁负责？",
         lines=[("责任", "red"), ("偏差", "teal"), ("共识", "gold")],
         w="25,178", fig="36", card="30", page="122"),
]

FIFTH = [
    dict(no="二十九", name="语言上", book="一句话怎么变成另一种话？", q="嘴里的话，怎么长出这么多分支？",
         lines=[("声音", "red"), ("语法", "teal"), ("变化", "gold")],
         w="21,939", fig="36", card="30", page="122"),
    dict(no="三十", name="语言下", book="一个字是怎么定下来的？", q="谁在什么时候，把什么写成了规矩？",
         lines=[("形体", "red"), ("规范", "teal"), ("媒介", "gold")],
         w="28,974", fig="36", card="30", page="113"),
    dict(no="三十一", name="艺术上", book="画家是怎么骗过眼睛的？", q="平面的颜料，凭什么立体？",
         lines=[("材料", "red"), ("技法", "teal"), ("观看", "gold")],
         w="28,672", fig="36", card="30", page="123"),
    dict(no="三十二", name="艺术下", book="一幅画凭什么挂进博物馆？", q="一幅画凭什么挂进博物馆？",
         lines=[("钱", "red"), ("复制", "teal"), ("认定", "gold")],
         w="28,181", fig="36", card="30", page="122"),
    dict(no="三十三", name="音乐上", book="为什么这几个音一起响就好听？", q="几个音一起响，为什么好听？",
         lines=[("音高", "red"), ("组织", "teal"), ("张力", "gold")],
         w="27,499", fig="36", card="30", page="116"),
    dict(no="三十四", name="音乐下", book="音乐是怎么走到你耳朵里的？", q="一首曲子怎么活过五百年？",
         lines=[("记谱", "red"), ("听场", "teal"), ("流传", "gold")],
         w="27,101", fig="36", card="30", page="115"),
]

SIXTH = [
    dict(no="三十五", name="地理上", book="为什么这里下雨那里旱？", q="为什么同纬度可以一边是沙漠一边是雨林？",
         lines=[("水", "red"), ("热", "teal"), ("风", "gold")],
         w="27,428", fig="36", card="30", page="112"),
    dict(no="三十六", name="地理下", book="一条河是怎么养活一座城的？", q="城市为什么偏偏长在这里？",
         lines=[("址", "red"), ("流", "teal"), ("界", "gold")],
         w="27,039", fig="36", card="30", page="100"),
    dict(no="三十七", name="统计上", book="平均数会骗人吗？", q="平均一样，两个班真的一样吗？",
         lines=[("数", "red"), ("样", "teal"), ("断", "gold")],
         w="26,624", fig="36", card="30", page="113"),
    dict(no="三十八", name="统计下", book="样本凭什么代表总体？", q="一个样本，凭什么代表所有人？",
         lines=[("证", "red"), ("试", "teal"), ("偏", "gold")],
         w="29,306", fig="36", card="30", page="117"),
    dict(no="三十九", name="社会上", book="一群人是怎么「社会」起来的？", q="没有人下令，队伍怎么自己排起来？",
         lines=[("群", "red"), ("层", "teal"), ("变", "gold")],
         w="26,606", fig="36", card="30", page="112"),
    dict(no="四十", name="社会下", book="偏见是怎么长出来的？", q="一句「他们都那样」，省掉了什么？",
         lines=[("见", "red"), ("制", "teal"), ("迁", "gold")],
         w="26,672", fig="36", card="30", page="113"),
    dict(no="四十一", name="管理上", book="一群人怎么把一件事做成？", q="五个人，为什么干不完一个人的活？",
         lines=[("工", "red"), ("序", "teal"), ("人", "gold")],
         w="26,647", fig="36", card="30", page="102"),
    dict(no="四十二", name="管理下", book="一家公司是怎么长大的？", q="从手艺到生意，差的是什么？",
         lines=[("值", "red"), ("择", "teal"), ("长", "gold")],
         w="26,605", fig="36", card="30", page="99"),
]

TOTAL = [("1,165,680", "正文字数"), ("1,519", "手写 SVG"), ("1,309", "人物卡"), ("5,326", "PDF 页"), ("462", "章")]

CSS = r"""
:root{
  --paper:#f6f2e8; --ink:#1b1a17; --ink2:#4a463f; --ink3:#8a8478; --line:#d8d0bd;
  --red:#a84b2f; --teal:#1f4b57; --gold:#b8912f;
  --serif:"Songti SC","Noto Serif SC","Source Han Serif SC",Georgia,serif;
  --sans:"PingFang SC","Noto Sans SC","Hiragino Sans GB",system-ui,sans-serif;
}
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#ded8c8}
.poster{position:relative;width:1600px;height:900px;background:var(--paper);color:var(--ink);
        font-family:var(--sans);overflow:hidden}
.poster::after{content:"";position:absolute;inset:0;pointer-events:none;
  background:radial-gradient(120% 90% at 82% 0%, rgba(0,0,0,.028), transparent 55%),
             radial-gradient(120% 90% at 0% 100%, rgba(0,0,0,.02), transparent 60%)}
.band{position:absolute;left:0;top:0;height:8px;width:100%;display:flex}
.band i{flex:1}
.band .r{background:var(--red)} .band .t{background:var(--teal)} .band .g{background:var(--gold)}
.canvas{position:absolute;inset:64px 64px 84px 64px}
.eyebrow{font-size:14px;letter-spacing:.3em;font-weight:700;color:var(--red)}
.serif{font-family:var(--serif)}
.ghost{color:var(--line);font-family:var(--serif);font-weight:600}
.rule{height:1px;background:var(--ink);opacity:.9}
.chip{display:inline-flex;align-items:center;gap:7px;font-size:13px;color:var(--ink2)}
.dot{width:10px;height:10px;display:inline-block}
.c-red{background:var(--red)} .c-teal{background:var(--teal)} .c-gold{background:var(--gold)}
.c-red-t{color:var(--red)} .c-teal-t{color:var(--teal)} .c-gold-t{color:var(--gold)}
.foot{position:absolute;left:64px;right:64px;bottom:30px;display:flex;justify-content:space-between;
      font-size:12.5px;color:var(--ink3);letter-spacing:.02em}
.foot b{color:var(--ink);font-family:var(--serif);font-weight:600;letter-spacing:.04em}
.big{font-family:var(--serif);font-weight:600;line-height:.98;letter-spacing:.01em}

/* 整辑思想脉络：一段话，带一条竖线 */
.intro{margin-top:30px;max-width:520px;border-left:2px solid var(--red);padding-left:20px}
.intro .ilabel{font-size:11px;letter-spacing:.26em;color:var(--red);font-weight:700;margin-bottom:10px}
.intro p{font-size:14.5px;line-height:1.95;color:var(--ink2);text-align:justify}
.intro b{color:var(--ink);font-weight:600}
.pull{margin-top:26px;font-family:var(--serif);font-size:23px;font-weight:600;line-height:1.45;
      letter-spacing:.01em;color:var(--ink)}
.pull em{font-style:normal;color:var(--red)}

.stats{display:flex;align-items:flex-end;gap:32px}
.stat{display:flex;flex-direction:column;gap:4px}
.stat b{font-family:var(--serif);font-weight:600;font-size:38px;line-height:1;letter-spacing:.01em}
.stat span{font-size:12px;color:var(--ink3);letter-spacing:.12em}
.sq-sep{width:1px;height:46px;background:var(--line);margin-bottom:5px}
"""

# ─────────────────────────── 海报 1：第一辑 ───────────────────────────
def poster_first():
    rows = []
    for v in FIRST:
        dots = "".join(
            f'<span class="chip"><i class="dot c-{c}"></i>{lbl}</span>' for lbl, c in v["lines"])
        rows.append(f"""
        <div class="vrow">
          <div class="vno ghost">{v['no']}</div>
          <div class="vbar c-{v['lines'][0][1]}"></div>
          <div class="vmain">
            <div class="vhead"><span class="vname serif">{v['name']}</span>
              <span class="vbook serif">《{v['book']}》</span></div>
            <div class="vq">{v['q']}</div>
            <div class="vthreads">{dots}</div>
          </div>
          <div class="vdata">
            <div class="w serif">{v['w']}<em>字</em></div>
            <div class="wsub">{v['fig']} 图 · {v['card']} 卡 · {v['page']} 页</div>
          </div>
        </div>""")
    body = f"""
    <div class="band"><i class="r"></i><i class="t"></i><i class="g"></i></div>
    <div class="canvas p1">
      <div class="left">
        <div class="eyebrow">KKBOOKS　·　第一辑 · 五卷</div>
        <h1 class="big">从人<br>走向世界</h1>
        <div class="sub">哲学 · 心理学 · 经济学 · 生物学 · 天文学</div>
        <div class="rule" style="margin:20px 0 0"></div>
        <div class="intro">
          <div class="ilabel">这 一 辑 的 思 路</div>
          <p>五卷都从<b>「我」</b>出发，再把镜头一路拉远：先看清自己怎么想、怎么选（心理学、经济学），
          再追问这些问题凭什么成立（哲学），然后换一把尺子，量到<b>一克牙垢里的生命</b>，最后推到
          <b>138 亿年的宇宙</b>。贯穿五卷的只有一件事——<b>换一个距离看世界</b>：不急着给答案，
          先教你在不同的尺度上重新提问。</p>
        </div>
        <div class="pull">先学会<em>看</em>，再学会<em>问</em>。</div>
        <div class="stats" style="margin-top:auto">
          <div class="stat"><b>168,454</b><span>字数</span></div><div class="sq-sep"></div>
          <div class="stat"><b>187</b><span>图版</span></div>
          <div class="stat"><b>190</b><span>人物卡</span></div>
          <div class="stat"><b>742</b><span>页</span></div>
        </div>
      </div>
      <div class="right">{''.join(rows)}</div>
    </div>
    <div class="foot"><span><b>kkbooks</b>　第一辑 · 五卷全本完成</span>
      <span>哲学 · 心理学 · 经济学 · 生物学 · 天文学</span></div>
    """
    css = """
    .p1{display:grid;grid-template-columns:600px 1fr;gap:60px}
    .p1 .left{display:flex;flex-direction:column}
    .p1 .big{font-size:96px;margin-top:20px}
    .p1 .sub{font-size:19px;color:var(--ink2);margin-top:24px;letter-spacing:.03em}
    .p1 .intro{margin-top:26px}
    .p1 .right{display:flex;flex-direction:column}
    .vrow{flex:1;display:grid;grid-template-columns:96px 6px 1fr auto;gap:18px;
          align-items:center;border-top:1px solid var(--line)}
    .vrow:last-child{border-bottom:1px solid var(--line)}
    .vno{font-size:66px;width:96px;text-align:center;line-height:1}
    .vbar{width:6px;align-self:stretch;margin:16px 0}
    .vname{font-size:27px;font-weight:600}
    .vbook{font-size:18px;color:var(--ink2);margin-left:12px}
    .vq{font-size:14px;color:var(--ink3);margin:7px 0 9px}
    .vthreads{display:flex;gap:18px}
    .vdata{text-align:right;padding-left:14px}
    .vdata .w{font-size:26px;font-weight:600}
    .vdata .w em{font-style:normal;font-size:13px;color:var(--ink3);margin-left:3px}
    .vdata .wsub{font-size:12px;color:var(--ink3);margin-top:6px;letter-spacing:.02em}
    """
    return shell("kkbooks · 第一辑 五卷 · 海报", css, body)


# ─────────────────────────── 海报 2：第二辑 ───────────────────────────
def poster_second():
    cols = []
    for subj, col, tagline, books in SECOND:
        cards = []
        for b in books:
            cards.append(f"""
            <div class="bcard">
              <div class="bno c-{col}-t">{b['no']}</div>
              <div class="bname serif">{b['name']}</div>
              <div class="bbook serif">《{b['book']}》</div>
              <div class="bline">{b['line']}</div>
              <div class="bdata">{b['data']}</div>
            </div>""")
        if subj == "化学":
            cards.append("""
            <div class="bcard bfill">
              <div class="bno c-gold-t">主 张</div>
              <div class="bname serif">不背周期表</div>
              <div class="bbook">118 个元素只讲 12 个，方程式不超过 8 个，不写操作步骤与剂量。</div>
            </div>""")
        cols.append(f"""
        <div class="column">
          <div class="cbar c-{col}"></div>
          <div class="chead">
            <div class="cname serif c-{col}-t">{subj}</div>
            <div class="ccount">{len(books)} 册</div>
          </div>
          <div class="ctag">{tagline}</div>
          <div class="cards">{''.join(cards)}</div>
        </div>""")
    body = f"""
    <div class="band"><i class="r"></i><i class="t"></i><i class="g"></i></div>
    <div class="canvas p2">
      <div class="left">
        <div class="eyebrow">KKBOOKS　·　第二辑 · 八册</div>
        <h1 class="big">三块<br>基石</h1>
        <div class="sub">数学　·　物理　·　化学</div>
        <div class="rule" style="margin:20px 0 0"></div>
        <div class="intro">
          <div class="ilabel">这 一 辑 的 思 路</div>
          <p>三科的第一本书，各有各的坑：数学容易沦为<b>公式手册</b>，物理容易滑进<b>玄学</b>，
          化学容易变成<b>背诵</b>。八册的对策就三句话——数学只做三次完整证明、把技巧做成
          <b>四把刀</b>；物理每个反直觉都落在<b>可测的数</b>上；化学 118 个元素只讲 12 个。
          不是把知识灌满，而是给每门学科留一条<b>能自己走通的路</b>。</p>
        </div>
        <div class="pull p2pull">与其<em>灌满</em>，不如<em>留白</em>。</div>
        <div class="stats" style="margin-top:auto">
          <div class="stat"><b>234,000</b><span>字数</span></div><div class="sq-sep"></div>
          <div class="stat"><b>288</b><span>图版</span></div>
          <div class="stat"><b>249</b><span>人物卡</span></div>
          <div class="stat"><b>1,123</b><span>页</span></div>
        </div>
      </div>
      <div class="right">{''.join(cols)}</div>
    </div>
    <div class="foot"><span><b>kkbooks</b>　第二辑 · 八册全本完成</span>
      <span>数学 · 物理 · 化学　三块基石</span></div>
    """
    css = """
    .p2{display:grid;grid-template-columns:520px 1fr;gap:54px}
    .p2 .left{display:flex;flex-direction:column}
    .p2 .big{font-size:104px;margin-top:20px}
    .p2 .sub{font-size:22px;color:var(--ink2);margin-top:24px;letter-spacing:.14em}
    .p2 .intro{margin-top:26px;border-left-color:var(--teal)}
    .p2 .intro .ilabel{color:var(--teal)}
    .p2 .right{display:flex;gap:24px;height:100%}
    .column{flex:1;display:flex;flex-direction:column;min-width:0}
    .cbar{height:7px;width:100%;margin-bottom:16px}
    .chead{display:flex;align-items:baseline;justify-content:space-between}
    .cname{font-size:34px;font-weight:600}
    .ccount{font-size:13px;color:var(--ink3);letter-spacing:.1em}
    .ctag{font-size:12.5px;color:var(--ink3);margin:8px 0 14px;letter-spacing:.03em;
          border-bottom:1px solid var(--line);padding-bottom:14px}
    .cards{display:flex;flex-direction:column;gap:12px;flex:1}
    .bcard{flex:1;display:flex;flex-direction:column;border:1px solid var(--line);
           border-left-width:3px;padding:16px 16px 14px}
    .bno{font-size:13px;font-weight:700;letter-spacing:.1em}
    .bname{font-size:20px;font-weight:600;margin:5px 0 3px}
    .bbook{font-size:14px;color:var(--ink2);line-height:1.45}
    .bline{font-size:11.5px;color:var(--ink3);margin-top:10px;letter-spacing:.02em}
    .bdata{margin-top:auto;padding-top:12px;font-size:11px;color:var(--ink3);letter-spacing:.02em;
           border-top:1px dashed var(--line)}
    .bfill{background:rgba(184,145,47,.06);border-style:dashed;border-left-width:3px}
    .p2pull{font-size:21px;margin-top:24px}
    .p2pull em{color:var(--teal)}
    """
    return shell("kkbooks · 第二辑 八册 · 海报", css, body)


# ─────────────────────────── 海报 3：第三辑 ───────────────────────────
def poster_third():
    rows = []
    for v in THIRD:
        dots = "".join(
            f'<span class="chip"><i class="dot c-{c}"></i>{lbl}</span>' for lbl, c in v["lines"])
        rows.append(f"""
        <div class="trow">
          <div class="tno ghost">{v['no']}</div>
          <div class="tbar c-{v['lines'][0][1]}"></div>
          <div class="tmain">
            <div class="thead"><span class="tname serif">{v['name']}</span>
              <span class="tbook serif">《{v['book']}》</span></div>
            <div class="tq">{v['q']}</div>
            <div class="tthreads">{dots}</div>
          </div>
          <div class="tdata">
            <div class="w serif">{v['w']}<em>字</em></div>
            <div class="wsub">{v['fig']} 图 · {v['card']} 卡 · {v['page']} 页</div>
          </div>
        </div>""")
    body = f"""
    <div class="band"><i class="r"></i><i class="t"></i><i class="g"></i></div>
    <div class="canvas p4">
      <div class="left">
        <div class="eyebrow">KKBOOKS　·　第三辑 · 八册</div>
        <h1 class="big">人怎么<br>一起活</h1>
        <div class="sub">历史上中下　·　政治上中下　·　法律上下</div>
        <div class="rule" style="margin:20px 0 0"></div>
        <div class="intro">
          <div class="ilabel">这 一 辑 的 思 路</div>
          <p>八个问法，一个方法：<b>把结论拆成理由，把理由摊开给别人看</b>。
          历史三册问<b>凭什么记得对 / 这样解释 / 这样用过去</b>；政治三册问<b>凭什么你说了算 / 一群人怎么定 / 国家之间凭什么讲道理</b>；
          法律两册问<b>凭什么这样判 / 凭什么保障你</b>。证据标可靠度，解释摆竞争解释，权力标价签，判决能复核，权利拆成三问。</p>
        </div>
        <div class="p4pull">先说清<em>理由</em>，再谈<em>结论</em>。</div>
        <div class="stats" style="margin-top:auto">
          <div class="stat"><b>200,405</b><span>字数</span></div>
          <div class="stat"><b>288</b><span>图版</span></div>
          <div class="stat"><b>240</b><span>人物卡</span></div>
          <div class="stat"><b>1,004</b><span>页</span></div>
        </div>
      </div>
      <div class="right">{''.join(rows)}</div>
    </div>
    <div class="foot"><span><b>kkbooks</b>　第三辑 · 八册全本完成</span>
      <span>历史三册 · 政治三册 · 法律两册　人怎么一起活</span></div>
    """
    css = """
    .p4{display:grid;grid-template-columns:610px 1fr;gap:48px}
    .p4 .left{display:flex;flex-direction:column}
    .p4 .big{font-size:86px;margin-top:18px}
    .p4 .sub{font-size:18px;color:var(--ink2);margin-top:22px;letter-spacing:.12em}
    .p4 .intro{margin-top:22px}
    .p4pull{font-size:22px;font-weight:600;margin-top:22px;font-family:var(--serif)}
    .p4pull em{font-style:normal;color:var(--red)}
    .p4 .right{display:flex;flex-direction:column}
    .trow{flex:1;display:grid;grid-template-columns:100px 6px 1fr auto;gap:16px;
          align-items:center;border-top:1px solid var(--line)}
    .trow:last-child{border-bottom:1px solid var(--line)}
    .tno{font-size:30px;width:100px;text-align:center;line-height:1}
    .tbar{width:6px;align-self:stretch;margin:8px 0}
    .tname{font-size:22px;font-weight:600}
    .tbook{font-size:13.5px;color:var(--ink2);margin-left:12px}
    .tq{font-size:12px;color:var(--ink3);margin:3px 0 5px}
    .tthreads{display:flex;gap:22px}
    .tdata{text-align:right;padding-left:14px}
    .tdata .w{font-size:20px;font-weight:600}
    .tdata .w em{font-style:normal;font-size:12px;color:var(--ink3);margin-left:3px}
    .tdata .wsub{font-size:11px;color:var(--ink3);margin-top:4px;letter-spacing:.02em}
    """
    return shell("kkbooks · 第三辑 八册 · 海报", css, body)


# ─────────────────────────── 海报 5：第四辑 ───────────────────────────
def poster_fourth():
    rows = []
    for v in FOURTH:
        dots = "".join(
            f'<span class="chip"><i class="dot c-{c}"></i>{lbl}</span>' for lbl, c in v["lines"])
        rows.append(f"""
        <div class="trow">
          <div class="tno ghost">{v['no']}</div>
          <div class="tbar c-{v['lines'][0][1]}"></div>
          <div class="tmain">
            <div class="thead"><span class="tname serif">{v['name']}</span>
              <span class="tbook serif">《{v['book']}》</span></div>
            <div class="tq">{v['q']}</div>
            <div class="tthreads">{dots}</div>
          </div>
          <div class="tdata">
            <div class="w serif">{v['w']}<em>字</em></div>
            <div class="wsub">{v['fig']} 图 · {v['card']} 卡 · {v['page']} 页</div>
          </div>
        </div>""")
    body = f"""
    <div class="band"><i class="r"></i><i class="t"></i><i class="g"></i></div>
    <div class="canvas p4 p5">
      <div class="left">
        <div class="eyebrow">KKBOOKS　·　第四辑 · 七册</div>
        <h1 class="big">机制怎么<br>造出来</h1>
        <div class="sub">金融　·　计算机　·　人工智能</div>
        <div class="rule" style="margin:20px 0 0"></div>
        <div class="intro">
          <div class="ilabel">这 一 辑 的 思 路</div>
          <p>七册都在拆人造的机器：金融把<b>「钱」</b>变成一套账，计算机把<b>「算」</b>变成确定的步骤，
          人工智能把<b>「学」</b>变成从例子里估出的规律。共同的方法只有一条——<b>先把机制看清，再决定信多少</b>：
          钱要看谁认账，机器要看它按什么步骤走，模型要看它凭什么做对了。</p>
        </div>
        <div class="p4pull">机器不神奇，它是<em>被造出来的</em>。</div>
        <div class="stats" style="margin-top:auto">
          <div class="stat"><b>183,528</b><span>字数</span></div>
          <div class="stat"><b>252</b><span>图版</span></div>
          <div class="stat"><b>210</b><span>人物卡</span></div>
          <div class="stat"><b>878</b><span>页</span></div>
        </div>
      </div>
      <div class="right">{''.join(rows)}</div>
    </div>
    <div class="foot"><span><b>kkbooks</b>　第四辑 · 七册全本完成</span>
      <span>金融 · 计算机 · 人工智能　机制怎么造出来</span></div>
    """
    css = """
    .p4{display:grid;grid-template-columns:560px 1fr;gap:48px}
    .p4 .left{display:flex;flex-direction:column}
    .p4 .big{font-size:86px;margin-top:18px}
    .p4 .sub{font-size:18px;color:var(--ink2);margin-top:20px;letter-spacing:.1em}
    .p4 .intro{margin-top:22px}
    .p4pull{font-size:22px;font-weight:600;margin-top:22px;font-family:var(--serif)}
    .p4pull em{font-style:normal;color:var(--red)}
    .p4 .right{display:flex;flex-direction:column}
    .trow{flex:1;display:grid;grid-template-columns:110px 6px 1fr auto;gap:16px;
          align-items:center;border-top:1px solid var(--line)}
    .trow:last-child{border-bottom:1px solid var(--line)}
    .tno{font-size:34px;width:110px;text-align:center;line-height:1}
    .tbar{width:6px;align-self:stretch;margin:18px 0}
    .tname{font-size:23px;font-weight:600}
    .tbook{font-size:14.5px;color:var(--ink2);margin-left:10px}
    .tq{font-size:12.5px;color:var(--ink3);margin:5px 0 5px}
    .tthreads{display:flex;gap:18px}
    .tdata{text-align:right;padding-left:10px}
    .tdata .w{font-size:21px;font-weight:600}
    .tdata .w em{font-style:normal;font-size:11px;color:var(--ink3);margin-left:3px}
    .tdata .wsub{font-size:10.5px;color:var(--ink3);margin-top:4px;letter-spacing:.02em}
    .tbar{margin:12px 0}
    """
    return shell("kkbooks · 第四辑 七册 · 海报", css, body)



# ─────────────────────────── 海报 5：第五辑 ───────────────────────────
def poster_fifth():
    rows = []
    for v in FIFTH:
        dots = "".join(
            f'<span class="chip"><i class="dot c-{c}"></i>{lbl}</span>' for lbl, c in v["lines"])
        rows.append(f"""
        <div class="trow">
          <div class="tno ghost">{v['no']}</div>
          <div class="tbar c-{v['lines'][0][1]}"></div>
          <div class="tmain">
            <div class="thead"><span class="tname serif">{v['name']}</span>
              <span class="tbook serif">《{v['book']}》</span></div>
            <div class="tq">{v['q']}</div>
            <div class="tthreads">{dots}</div>
          </div>
          <div class="tdata">
            <div class="w serif">{v['w']}<em>字</em></div>
            <div class="wsub">{v['fig']} 图 · {v['card']} 卡 · {v['page']} 页</div>
          </div>
        </div>""")
    body = f"""
    <div class="band"><i class="r"></i><i class="t"></i><i class="g"></i></div>
    <div class="canvas p4 p5">
      <div class="left">
        <div class="eyebrow">KKBOOKS　·　第五辑 · 六册</div>
        <h1 class="big">意义怎么<br>长出来</h1>
        <div class="sub">语言　·　艺术　·　音乐</div>
        <div class="rule" style="margin:20px 0 0"></div>
        <div class="intro">
          <div class="ilabel">这 一 辑 的 思 路</div>
          <p>六册都在追「意义怎么长出来」：语言上讲<b>嘴里的语言</b>怎么变化，语言下讲<b>写下来的语言</b>怎么立规矩，
          艺术上下拆<b>怎么看</b>与<b>谁认定</b>，音乐上下拆<b>怎么组织</b>与<b>怎么流传</b>。共同的方法只有一条——
          <b>按历史沿革讲，不写鉴赏指南</b>：不排名、不评价在世创作者，只问「它为什么在这个时间被做出来、被谁看见、被谁认定」。</p>
        </div>
        <div class="p4pull">意义不是被给定的，它是<em>长出来的</em>。</div>
        <div class="stats" style="margin-top:auto">
          <div class="stat"><b>162,366</b><span>字数</span></div>
          <div class="stat"><b>216</b><span>图版</span></div>
          <div class="stat"><b>180</b><span>人物卡</span></div>
          <div class="stat"><b>711</b><span>页</span></div>
        </div>
      </div>
      <div class="right">{''.join(rows)}</div>
    </div>
    <div class="foot"><span><b>kkbooks</b>　第五辑 · 六册全本完成　·　三十四册规划落地</span>
      <span>语言 · 艺术 · 音乐　意义怎么长出来</span></div>
    """
    css = """
    .p5{display:grid;grid-template-columns:560px 1fr;gap:48px}
    .p5 .left{display:flex;flex-direction:column}
    .p5 .big{font-size:86px;margin-top:18px}
    .p5 .sub{font-size:18px;color:var(--ink2);margin-top:20px;letter-spacing:.1em}
    .p5 .intro{margin-top:22px}
    .p5pull{font-size:22px;font-weight:600;margin-top:22px;font-family:var(--serif)}
    .p5pull em{font-style:normal;color:var(--gold)}
    .p5 .right{display:flex;flex-direction:column}
    .p5 .trow{flex:1;display:grid;grid-template-columns:110px 6px 1fr auto;gap:16px;
          align-items:center;border-top:1px solid var(--line)}
    .p5 .trow:last-child{border-bottom:1px solid var(--line)}
    .p5 .tno{font-size:34px;width:110px;text-align:center;line-height:1}
    .p5 .tbar{width:6px;align-self:stretch;margin:18px 0}
    .p5 .tname{font-size:23px;font-weight:600}
    .p5 .tbook{font-size:14.5px;color:var(--ink2);margin-left:10px}
    .p5 .tq{font-size:12.5px;color:var(--ink3);margin:5px 0 5px}
    .p5 .tthreads{display:flex;gap:18px}
    .p5 .tdata{text-align:right;padding-left:10px}
    .p5 .tdata .w{font-size:21px;font-weight:600}
    .p5 .tdata .w em{font-style:normal;font-size:11px;color:var(--ink3);margin-left:3px}
    .p5 .tdata .wsub{font-size:10.5px;color:var(--ink3);margin-top:4px;letter-spacing:.02em}
    """
    return shell("kkbooks · 第五辑 六册 · 海报", css, body)


# ─────────────────────────── 海报 6：第六辑 ───────────────────────────
def poster_sixth():
    rows = []
    for v in SIXTH:
        dots = "".join(
            f'<span class="chip"><i class="dot c-{c}"></i>{lbl}</span>' for lbl, c in v["lines"])
        rows.append(f"""
        <div class="trow">
          <div class="tno ghost">{v['no']}</div>
          <div class="tbar c-{v['lines'][0][1]}"></div>
          <div class="tmain">
            <div class="thead"><span class="tname serif">{v['name']}</span>
              <span class="tbook serif">《{v['book']}》</span></div>
            <div class="tq">{v['q']}</div>
            <div class="tthreads">{dots}</div>
          </div>
          <div class="tdata">
            <div class="w serif">{v['w']}<em>字</em></div>
            <div class="wsub">{v['fig']} 图 · {v['card']} 卡 · {v['page']} 页</div>
          </div>
        </div>""")
    body = f"""
    <div class="band"><i class="r"></i><i class="t"></i><i class="g"></i></div>
    <div class="canvas p4 p5 p6">
      <div class="left">
        <div class="eyebrow">KKBOOKS　·　第六辑 · 八册全交付</div>
        <h1 class="big">秩序怎么<br>长出来</h1>
        <div class="sub">地理 · 统计 · 社会 · 管理（各上下）</div>
        <div class="rule" style="margin:20px 0 0"></div>
        <div class="intro">
          <div class="ilabel">这 一 辑 的 思 路</div>
          <p>第六辑八册——地理、统计、社会、管理各上下，回答同一个问题：<b>没有中央指挥的东西，凭什么不散架</b>？
          自然的分布（地理）、数据的推断（统计）、人群的合作（社会）、组织的协作（管理）。
          共同的方法只有一条——<b>先看清分布与误差，再下结论</b>。</p>
        </div>
        <div class="p4pull">没有中央指挥，秩序也<em>自己长出来</em>。</div>
        <div class="stats" style="margin-top:auto">
          <div class="stat"><b>216,927</b><span>字数</span></div>
          <div class="stat"><b>288</b><span>图版</span></div>
          <div class="stat"><b>240</b><span>人物卡</span></div>
          <div class="stat"><b>868</b><span>页</span></div>
        </div>
      </div>
      <div class="right">{''.join(rows)}</div>
    </div>
    <div class="foot"><span><b>kkbooks</b>　第六辑 · 八册全交付</span>
      <span>地理 · 统计 · 社会 · 管理　秩序怎么长出来</span></div>
    """
    css = """
    .p6{display:grid;grid-template-columns:560px 1fr;gap:48px}
    .p6 .left{display:flex;flex-direction:column}
    .p6 .big{font-size:86px;margin-top:18px}
    .p6 .sub{font-size:18px;color:var(--ink2);margin-top:20px;letter-spacing:.1em}
    .p6 .intro{margin-top:18px}
    .p6 .p4pull{font-size:20px;font-weight:600;margin-top:16px;font-family:var(--serif)}
    .p6 .p4pull em{font-style:normal;color:var(--red)}
    .p6 .right{display:flex;flex-direction:column}
    .p6 .trow{flex:1;display:grid;grid-template-columns:82px 5px 1fr auto;gap:10px;
          align-items:center;border-top:1px solid var(--line)}
    .p6 .trow:last-child{border-bottom:1px solid var(--line)}
    .p6 .tno{font-size:23px;width:82px;text-align:center;line-height:1}
    .p6 .tbar{width:5px;align-self:stretch;margin:9px 0}
    .p6 .tname{font-size:19px;font-weight:600}
    .p6 .tbook{font-size:12px;color:var(--ink2);margin-left:7px}
    .p6 .tq{font-size:10.5px;color:var(--ink3);margin:2px 0 3px}
    .p6 .tthreads{display:flex;gap:10px}
    .p6 .tdata{text-align:right;padding-left:8px}
    .p6 .tdata .w{font-size:18px;font-weight:600}
    .p6 .tdata .w em{font-style:normal;font-size:10px;color:var(--ink3);margin-left:2px}
    .p6 .tdata .wsub{font-size:9px;color:var(--ink3);margin-top:3px;letter-spacing:.02em}
    """
    return shell("kkbooks · 第六辑 八册 · 海报", css, body)


# ─────────────────────────── 海报 7：全书 ───────────────────────────
def poster_all():
    g1 = [("一", "哲学"), ("二", "心理学"), ("三", "经济学"), ("四", "生物学"), ("五", "天文学")]
    g2 = [("六", "数学上"), ("七", "数学中"), ("八", "数学下"), ("九", "物理上"),
          ("十", "物理中"), ("十一", "物理下"), ("十二", "化学上"), ("十三", "化学下")]
    g3 = [("十四", "历史"), ("十七", "历史中"), ("十八", "历史下"),
          ("十五", "政治"), ("十九", "政治中"), ("二十", "政治下"),
          ("十六", "法律"), ("二十一", "法律下")]
    g4 = [("二十二", "金融上"), ("二十三", "金融中"), ("二十四", "金融下"),
          ("二十五", "计算机上"), ("二十六", "计算机下"), ("二十七", "人工智能上"),
          ("二十八", "人工智能下")]
    g5 = [("二十九", "语言上"), ("三十", "语言下"), ("三十一", "艺术上"),
          ("三十二", "艺术下"), ("三十三", "音乐上"), ("三十四", "音乐下")]
    g6 = [("三十五", "地理上"), ("三十六", "地理下"), ("三十七", "统计上"), ("三十八", "统计下"),
          ("三十九", "社会上"), ("四十", "社会下"), ("四十一", "管理上"), ("四十二", "管理下")]

    def row(label, items, color):
        t = "".join(f'<span class="ti"><b>{n}</b>{s}</span>' for n, s in items)
        return f'<div class="irow"><span class="ilabel c-{color}-t">{label}</span><span class="titles">{t}</span></div>'

    body = f"""
    <div class="band"><i class="r"></i><i class="t"></i><i class="g"></i></div>
    <div class="canvas p3">
      <div class="top">
        <div class="tleft">
          <div class="eyebrow">KKBOOKS　·　通识书稿</div>
          <h1 class="big">给 12—15 岁的<br>好奇心</h1>
          <div class="sub">四十二册 · 分六辑 · 每一册都能单独打开阅读</div>
        </div>
        <div class="tright">
          <div class="gnum ghost">42</div>
          <div class="gcap">册</div>
        </div>
      </div>

      <div class="editions">
        <div class="ed">
          <div class="edbar c-red"></div>
          <div class="edhead"><span class="edname serif">第一辑 · 五卷</span>
            <span class="edtheme">从人走向世界</span></div>
          <p class="eddesc">从「我」出发，把镜头一路拉远：先看自己，再问为什么这样想，算清交换的代价，
          缩到一克牙垢里的生命，最后推到 138 亿年的宇宙。</p>
          <div class="ednums"><b>168,454</b> 字　/　187 图　/　190 卡　/　742 页</div>
        </div>
        <div class="ed">
          <div class="edbar c-teal"></div>
          <div class="edhead"><span class="edname serif">第二辑 · 八册</span>
            <span class="edtheme">三块基石</span></div>
          <p class="eddesc">数学教你证，物理教你测，化学教你分。八册不灌满知识，
          而是给每门学科留一条能自己走通的路。</p>
          <div class="ednums"><b>234,000</b> 字　/　288 图　/　249 卡　/　1,123 页</div>
        </div>
        <div class="ed">
          <div class="edbar c-gold"></div>
          <div class="edhead"><span class="edname serif">第三辑 · 八册</span>
            <span class="edtheme">人怎么一起活</span></div>
          <p class="eddesc">八个问法一个方法：记得对不对、怎么解释、怎么用过去、说了算不算、
          怎么一起定、国家凭什么讲道理、怎么判、权利从哪来——把结论拆成理由摊开给人看。</p>
          <div class="ednums"><b>200,405</b> 字　/　288 图　/　240 卡　/　1,004 页</div>
        </div>
        <div class="ed">
          <div class="edbar c-red"></div>
          <div class="edhead"><span class="edname serif">第四辑 · 七册</span>
            <span class="edtheme">机制怎么造出来</span></div>
          <p class="eddesc">金融拆钱的制度，计算机拆机器的步骤，人工智能拆学习与责任。
          七册只做一件事——先看清机制，再决定信它多少。</p>
          <div class="ednums"><b>183,528</b> 字　/　252 图　/　210 卡　/　878 页</div>
        </div>
        <div class="ed">
          <div class="edbar c-gold"></div>
          <div class="edhead"><span class="edname serif">第五辑 · 六册</span>
            <span class="edtheme">意义怎么长出来</span></div>
          <p class="eddesc">语言上下拆嘴里的与写下的，艺术上下拆怎么看与谁认定，
          音乐上下拆怎么组织与怎么流传。六册只做一件事——按沿革讲，不排名。</p>
          <div class="ednums"><b>162,366</b> 字　/　216 图　/　180 卡　/　711 页</div>
        </div>
        <div class="ed">
          <div class="edbar c-teal"></div>
          <div class="edhead"><span class="edname serif">第六辑 · 八册</span>
            <span class="edtheme">秩序怎么长出来</span></div>
          <p class="eddesc">地理追自然的空间秩序，统计追数据的推断秩序，社会追人群的合作秩序，管理追组织的协作秩序。
          八册只做一件事——先看清分布与误差，再下结论。</p>
          <div class="ednums"><b>216,927</b> 字　/　288 图　/　240 卡　/　868 页</div>
        </div>
      </div>

      <div class="creed serif">四十二册，一条线：<em>先学会看，再学会问，最后学会说理由</em>。</div>

      <div class="totalbar">
        {''.join(f'<div class="stat"><b>{v}</b><span>{l}</span></div>' + ('<div class="sq-sep"></div>' if i < len(TOTAL)-1 else '') for i, (v, l) in enumerate(TOTAL))}
      </div>

      <div class="index">{row("第一辑", g1, "red")}{row("第二辑", g2, "teal")}{row("第三辑", g3, "gold")}{row("第四辑", g4, "red")}{row("第五辑", g5, "teal")}{row("第六辑", g6, "gold")}</div>
    </div>
    <div class="foot"><span><b>kkbooks</b>　四十二册已交付　·　单文件 HTML · 内联 SVG · 零外链</span>
      <span>kimmking.cn/kkbooks</span></div>
    """
    css = """
    .p3{display:flex;flex-direction:column;justify-content:space-between}
    .top{display:flex;justify-content:space-between;align-items:flex-start}
    .p3 .big{font-size:70px;margin-top:12px;line-height:1.05}
    .p3 .sub{font-size:18px;color:var(--ink2);margin-top:13px;letter-spacing:.03em}
    .tright{text-align:right;display:flex;align-items:flex-start;gap:10px;padding-top:16px}
    .gnum{font-size:196px;line-height:.8;letter-spacing:-.02em}
    .gcap{font-size:26px;color:var(--ink3);margin-top:16px;font-family:var(--serif)}
    .editions{display:grid;grid-template-columns:repeat(3,1fr);gap:14px 22px}
    .ed{border-top:1px solid var(--line);padding-top:12px}
    .edbar{height:6px;width:52px;margin-bottom:11px}
    .edhead{display:flex;align-items:baseline;gap:10px;flex-wrap:wrap}
    .edname{font-size:22px;font-weight:600}
    .edtheme{font-size:12.5px;color:var(--ink3);letter-spacing:.05em}
    .eddesc{font-size:11.5px;color:var(--ink2);line-height:1.6;margin:6px 0 7px}
    .ednums{font-size:10.5px;color:var(--ink2)}
    .ednums b{font-family:var(--serif);font-size:18px;color:var(--ink);font-weight:600}
    .creed{font-family:var(--serif);font-size:20px;font-weight:600;letter-spacing:.01em;color:var(--ink)}
    .creed em{font-style:normal;color:var(--red)}
    .totalbar{padding:13px 0 12px;border-top:1.5px solid var(--ink);border-bottom:1px solid var(--line);
              display:flex;align-items:flex-end;gap:0}
    .totalbar .stat{flex:1;align-items:flex-start}
    .totalbar .stat b{font-size:34px}
    .totalbar .sq-sep{margin:0 20px 6px 0}
    .index{display:flex;flex-direction:column;gap:7px}
    .irow{display:flex;gap:22px;align-items:baseline}
    .ilabel{font-size:12px;letter-spacing:.18em;white-space:nowrap;font-weight:700;width:52px}
    .titles{display:flex;flex-wrap:wrap;gap:4px 22px}
    .ti{font-size:14px;color:var(--ink2);white-space:nowrap}
    .ti b{font-family:var(--serif);color:var(--ink);font-weight:600;margin-right:3px}
    """
    return shell("kkbooks · 三十八册 · 海报", css, body)


def shell(title, extra_css, body):
    return f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8"><title>{title}</title>
<style>{CSS}
{extra_css}
</style></head>
<body><div class="poster">
{body}
</div></body></html>
"""


# ═════════════════════ 单册海报（十三张）═════════════════════

def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


BOOKS = [
    dict(slug="philosophy", vol="一", subject="哲学", title="为什么世界是这样的？",
         hook="一群不肯闭嘴的人", line="本体 · 认识 · 伦理",
         intro="两千六百年，一群人围着同一批问题不肯闭嘴：万物由什么构成、我能不能确定任何事、人该怎么活。"
               "这一册不背人名和年代，而是把问题排成一条链——每个答案都逼出下一个问题。读完你会发现，"
               "哲学不是一套结论，而是一种一路追问、连自己也不放过的姿势。",
         quote="哲学是健身房，不是药房", w="39,441", fig="39", card="45", page="170",
         chapters=[("万物从哪来", "如果把世界上所有东西一层层剥开，最后剩下什么？"),
                   ("雅典街头", "有没有「真的对」，还是只有「对你来说对」？"),
                   ("上帝与理性", "如果有一个全能的神，人还能用自己的脑子想事吗？"),
                   ("我怀疑，所以我存在", "有什么东西是我绝对确定、连魔鬼都骗不了的？"),
                   ("康德的两层世界", "为什么你看到的世界，不是世界本身？"),
                   ("谁在决定你的生活", "你以为你在选，真的是你在选吗？"),
                   ("语言出了什么问题", "那些吵不完的难题，会不会只是话没说清？"),
                   ("今天还在吵的 5 个问题", "那些两千年的老问题，跟 AI、跟气候有什么关系？")]),
    dict(slug="psychology", vol="二", subject="心理学", title="你的脑子里住着谁？",
         hook="你最不认识的一个人", line="脑 · 行为 · 关系",
         intro="你以为最熟的人是自己，其实最难看清的也是自己。从巴甫洛夫的狗到旁观者效应，这一册把「我」"
               "一层层拆开：记忆会改写、注意会漏看、情绪常常慢半拍、人群会改变你。八章不给标准答案，"
               "只教你对「我为什么是这样」多问一层，然后自己对号入座。",
         quote="心理学不是读心术", w="33,555", fig="38", card="48", page="147",
         chapters=[("一只狗和一只箱子", "你的反应是你选的，还是被训练出来的？"),
                   ("记忆不是录像", "你记得的，是发生过的事吗？"),
                   ("你没看见的那只猩猩", "你看到的，是你注意到的吗？"),
                   ("心跳先于害怕", "是先害怕才发抖，还是先发抖才害怕？"),
                   ("一屋子人都在看你", "别人在场，你还是你吗？"),
                   ("你会帮人，也会伤人", "好人为什么会做坏事？"),
                   ("从第一声哭到最后一句话", "你是怎么变成「你」的？"),
                   ("一半的实验重复不出来", "如果结论不可靠，这门学科还剩下什么？")]),
    dict(slug="economics", vol="三", subject="经济学", title="为什么东西不白给？",
         hook="天下没有免费午餐", line="激励 · 均衡 · 时间",
         intro="一切都从「稀缺」开始：东西不够分，才需要选择，才有价格，才有代价。这一册不教你炒股赚钱，"
               "而是把代价、激励、均衡、外部性一层层摊开。你会慢慢看懂：很多「好心办坏事」，"
               "根子都在没人算清——到底是谁，付出了什么。",
         quote="经济学不是算命", w="31,611", fig="36", card="31", page="138",
         chapters=[("一只看不见的手", "没人指挥，为什么面包店每天早上都有面包？"),
                   ("价格是吵出来的", "买的和卖的，怎么自己走到一块儿？"),
                   ("成本不在账本上", "你花的钱，就是你的代价吗？"),
                   ("好事怎么办成了坏事", "好心为什么也会失灵？"),
                   ("你其实不会算", "人真会做「最有利的选择」吗？"),
                   ("钱多了就更好吗", "增长、通胀、差距，三个数怎么一起看？"),
                   ("国家该不该伸手", "看不见的手什么时候需要另一只手？"),
                   ("经济学家算错过什么", "这门学科最该谦虚的地方在哪儿？")]),
    dict(slug="biology", vol="四", subject="生物学", title="一克牙垢里有多少种生命？",
         hook="你身上一半不是「你」", line="机制 · 演化 · 生态",
         intro="一克牙垢里的细菌，比你身上的细胞还多——你其实一半都不是「你」。这一册用「换尺度」当方法："
               "从一条细胞界线，放大到基因、身体、种群，最后是一整张生态网。它老老实实解释生命怎么来、"
               "怎么变，却诚实地不回答「为什么活」。",
         quote="生物学不给意义", w="29,242", fig="38", card="35", page="134",
         chapters=[("一条界线", "什么东西算活着？"),
                   ("说明书与执行者", "同一份 DNA，为什么长成了不同的东西？"),
                   ("你会长成什么样", "是基因决定，还是环境决定？"),
                   ("不倒的房子", "你的身体怎么在变化中保持不变？"),
                   ("演化不是进步", "为什么「更高级」是个假概念？"),
                   ("合作与自私", "利他行为怎么在「自私」的世界里活下来？"),
                   ("一张网", "少一种虫子，一座森林会怎样？"),
                   ("我们能改到什么程度", "边界在哪儿，谁说了算？")]),
    dict(slug="astronomy", vol="五", subject="天文学", title="我们在宇宙的哪个角落？",
         hook="抬头看到的不是「上面」", line="尺度 · 机制 · 未知",
         intro="你抬头看到的不是「上面」，是「四周」。这一册把尺度一级级推开：地球不是中心，太阳只是普通一颗，"
               "银河也只是普通一个，而宇宙还在膨胀。走到 138 亿年的尽头，人类只是最后一毫米——"
               "知道这一点，不让人渺小，反而让人清醒。",
         quote="天文学不负责安慰", w="34,605", fig="36", card="31", page="153",
         chapters=[("地球不是中心", "我们凭什么说自己不在中心？"),
                   ("太阳只是普通一颗", "太阳凭什么发光，能烧多久？"),
                   ("银河只是普通一个", "那些雾状的光斑，是什么？"),
                   ("宇宙在膨胀", "所有星系都在离我们远去，为什么我们不是中心？"),
                   ("看不见的比看得见的多", "星系转得那么快，为什么没散开？"),
                   ("我们从星尘里来", "你手上的钙，是在哪儿烧出来的？"),
                   ("时间也是尺度", "138 亿年，是怎么量出来的？"),
                   ("我们在找什么", "别的地方，有没有人也在抬头？")]),
    dict(slug="math1", vol="六", subject="数学 · 上", title="1+1 为什么等于 2？",
         hook="一加一，真的要证明吗", line="确定 · 构造 · 无穷",
         intro="有人为「1+1=2」写了三百多页。这一册带你走完数学最硬的四件事：数是怎么来的、素数为什么拆不动、"
               "证明凭什么算数、无穷为什么能在「住满人的旅馆」里再塞一个人。全书只做三次完整证明，"
               "只为让你亲手摸到，「一定对」到底是什么感觉。",
         quote="数学不给答案，给判断标准", w="29,788", fig="36", card="32", page="142",
         chapters=[("数出来的，还是数出来的", "「四」是一个东西，还是一种关系？"),
                   ("有些数分不开", "6 = 2 × 3，那 7 呢？为什么有的数拆不动"),
                   ("除完之后，剩下什么", "在钟面上 5+9 等于 2，这件事有什么用？"),
                   ("证明是什么", "「看起来对」和「一定对」差多远？"),
                   ("一句话推翻一座大厦", "一个反例为什么比一万个例子有力？"),
                   ("先信点什么，才能开始", "数学的真，是不是「假设之下的真」？"),
                   ("一间住满人的旅馆", "无穷大还能再加一个吗？"),
                   ("一张表，和一个不在表里的数", "为什么有些真话，永远证不出来？")]),
    dict(slug="math2", vol="七", subject="数学 · 中", title="为什么肥皂泡总是圆的？",
         hook="一根铁丝，一层膜", line="空间 · 结构 · 不可能",
         intro="肥皂泡为什么总是圆的？因为圆是「最省」的形状。这一册换一双眼睛看空间：三角形为什么推不动、"
               "七座桥为什么一次走不完、地图为什么四种颜色就够、咖啡杯和甜甜圈凭什么算同一个东西。"
               "它讲的不是计算，而是「换个角度，难题自己就松了」。",
         quote="数学不承诺「简单」", w="29,119", fig="36", card="30", page="140",
         chapters=[("最短的路不止一条", "两点之间，真是直线最短吗？"),
                   ("三角形推不动", "为什么脚手架、吊桥、自行车架全是三角形？"),
                   ("同一个周长，谁面积最大", "蜂巢为什么是六边形，不是圆？"),
                   ("七座桥，一次走完", "什么形状的问题，跟距离无关？"),
                   ("地图只要四种颜色", "为什么五种随便涂，四种要证 124 年？"),
                   ("咖啡杯和甜甜圈", "凭什么说它们是同一个东西？"),
                   ("画一条线，题就解了", "那条线为什么你偏偏没想到？"),
                   ("只有直尺和圆规，能造出什么", "三等分一个角，为什么做不到？")]),
    dict(slug="math3", vol="八", subject="数学 · 下", title="抓几张牌，才能保证有一对？",
         hook="抽屉里放几个苹果", line="数清 · 猜准 · 四把刀",
         intro="「保证」和「可能」，差多远？这一册专教四把刀：抽屉原理、不变量、极端原理、构造与反证。"
               "每把刀都配一道它砍不动的题——工具也有边界，这一点比会用工具更重要。"
               "学会在没提示的题面前，先从哪儿下手。",
         quote="数学不承诺「一眼看出」", w="27,899", fig="36", card="32", page="145",
         chapters=[("抓几张牌，才能保证有一对", "「保证」和「可能」差多远？"),
                   ("一共有多少种", "数东西的时候，为什么先问「分几步」？"),
                   ("至少有几个", "「至少」这两个字，为什么最难算？"),
                   ("不会变的那个东西", "有些局面为什么永远到不了？"),
                   ("极端的那一个", "为什么「最大的那个」常常是解题的钥匙？"),
                   ("抛硬币与赔率", "赌场凭什么每一局都只占一点点便宜，却永远赢？"),
                   ("洗牌要洗几次才算洗开", "洗到什么程度，才算「真的乱了」？"),
                   ("构造出来，或者证明它不存在", "竞赛里最难的两类题，为什么是同一件事的两面")]),
    dict(slug="phys1", vol="九", subject="物理 · 上", title="重的先落地，还是轻的？",
         hook="一根羽毛和一把锤子", line="守恒 · 对称 · 边界",
         intro="一根羽毛和一把锤子，谁先落地？亚里士多德错了两千年，错在没人真的去量。这一册从斜面、惯性、"
               "作用与反作用，一路走到能量守恒和对称——物理的本事，是把一句「为什么」，"
               "变成一个能算、能对得上的数。",
         quote="物理不解释「为什么有规律」", w="28,085", fig="36", card="32", page="139",
         chapters=[("让球从斜面上滚下来", "不知道怎么量时间，怎么研究运动？"),
                   ("一个不给力的力", "为什么推一下，物体会一直走？"),
                   ("你推墙，墙也推你", "力为什么必须成对出现？"),
                   ("撞一下，什么被记住了", "为什么撞车时「动量」比「力」好用？"),
                   ("一本必须平的账", "能量守恒是怎么被发现的？"),
                   ("不变的东西从哪儿来", "「对称」为什么能推出「守恒」？"),
                   ("力不用接触也能作用", "场是什么，为什么非要它不可？"),
                   ("牛顿的账，最后差了一点点", "一套用两百年的理论，是怎么被发现不够的？")]),
    dict(slug="phys2", vol="十", subject="物理 · 中", title="时间为什么只朝一个方向走？",
         hook="一杯茶，十分钟", line="方向 · 统计 · 涌现",
         intro="单个分子的方程能倒着解，一屋子分子却不行。这一册讲「方向」从哪儿来：热、熵、第二定律，"
               "还有那只著名的麦克斯韦妖。熵听着吓人，其实只说一件事——"
               "同一件事，有多少种排法。",
         quote="物理不承诺「能预测」", w="31,133", fig="36", card="30", page="141",
         chapters=[("热到底是什么", "「热质」为什么被扔掉了？"),
                   ("功和热是一回事吗", "能量能全部变成功吗？"),
                   ("熵不是「乱」，是「不知道」", "熵增到底在说什么？"),
                   ("同一条定律，三种说法", "克劳修斯、开尔文、玻尔兹曼说的是同一件事吗？"),
                   ("麦克斯韦的小妖", "信息能不能当燃料用？"),
                   ("看不见的原子怎么被数出来", "谁证明了分子真的存在？"),
                   ("为什么水结冰反而变大", "相变里藏着什么？"),
                   ("三个天体的账，永远算不平", "为什么天气预报只能报十天？")]),
    dict(slug="phys3", vol="十一", subject="物理 · 下", title="看一眼，它就变了？",
         hook="一炉烧红的铁", line="一份一份 · 概率 · 测量",
         intro="一炉烧红的铁，逼出了量子。这一册走进「一份一份」的世界：光为什么不能随便调强弱、"
               "电子为什么自己和自己干涉、测不准到底在说什么。它提醒你：量子力学不告诉你世界本来是什么，"
               "只保证算出来的数，和测量对得上。",
         quote="物理不负责告诉你「世界本来是什么」", w="30,022", fig="36", card="31", page="140",
         chapters=[("光是一份一份的", "波的强度可以随便调，为什么光的「一份」不能？"),
                   ("电子也是波", "一个「粒子」怎么会自己和自己干涉？"),
                   ("你不能同时知道它在哪儿、多快", "是「测不准」，还是「本来就没有」？"),
                   ("既死又活的那只猫，是个误读", "叠加态到底在说什么？"),
                   ("穿不过去的墙，它穿过去了", "太阳为什么还没烧完？"),
                   ("两个粒子，一件事", "爱因斯坦说的「鬼魅」到底是什么？"),
                   ("你手机里的量子力学", "从晶体管到量子计算机，用的是哪一条？"),
                   ("还没接上的那一截", "量子力学和引力为什么合不起来？")]),
    dict(slug="chem1", vol="十二", subject="化学 · 上", title="钻石为什么能划玻璃？",
         hook="一块钻石，一支铅笔芯", line="电子 · 形状 · 尺度",
         intro="钻石和铅笔芯都是碳，一个最硬、一个最软，差别只在原子怎么搭。这一册从电子住几层楼，"
               "讲到分子怎么互相辨认：形状决定性质，方向决定手感。118 个元素，它只挑 12 个讲透——"
               "化学不是背出来的。",
         quote="化学不负责「干净」", w="29,254", fig="36", card="32", page="135",
         chapters=[("一百多种积木", "原子为什么是「不能再分」的？"),
                   ("电子住在几层楼", "周期表为什么长成那个形状？"),
                   ("抢、让，还是共用", "原子为什么会连在一起？"),
                   ("键有方向，所以形状有定数", "为什么水分子是弯的？"),
                   ("左手和右手", "一模一样的分子，为什么一个治病一个致畸？"),
                   ("分子认分子", "酶为什么只认一种反应？"),
                   ("同一种碳，几种活法", "石墨、钻石、石墨烯，凭什么性质差这么远？"),
                   ("从分子到材料", "为什么有的塑料软，有的塑料硬？")]),
    dict(slug="chem2", vol="十三", subject="化学 · 下", title="铁锈是从哪儿长出来的？",
         hook="一根铁钉，一个月", line="能量 · 速率 · 平衡",
         intro="铁锈不是「长」出来的，是铁和空气慢慢换了位置。这一册讲反应为什么自己会发生、怎么慢下来、"
               "走到哪儿才停：能量、速率、平衡，三本账。它算得出会不会变，"
               "却诚实地不替你决定，该不该变。",
         quote="化学不给「该不该」", w="28,700", fig="36", card="30", page="141",
         chapters=[("火烧掉的东西去哪儿了", "燃素说错在哪儿？"),
                   ("反应为什么自己会发生", "为什么有的东西一碰就炸，有的一放十年？"),
                   ("让反应慢下来", "催化剂凭什么自己不消耗？"),
                   ("反应走到哪儿才停", "平衡为什么不是「反应完了」？"),
                   ("酸和碱：抢质子的比赛", "pH 到底是什么？"),
                   ("电子搬家", "电池里的电是从哪儿来的？"),
                   ("碳为什么能搭出几千万种", "有机化学凭什么自成一门？"),
                   ("从烧杯到反应塔", "为什么「做出来」和「做得起」是两件事？")]),
    dict(slug="hist", vol="十四", subject="历史", title="你怎么知道唐朝发生过什么？",
         hook="书上写着，就一定发生过吗？", line="证据 · 叙事 · 边界",
         intro="这一册不替你背年代，只教一个动作：给每一个「书上写着」标一个可靠度——确信、倾向、不知道。"
               "从谁在写、写在什么上，到三本书说法打架、数字是后来算的、名册上少掉的人，"
               "最后问时间是谁排出来的、谁的历史算历史。读完你不会记住更多结论，但会更清楚自己凭什么相信一个结论。",
         quote="不知道，就说不知道", w="28,542", fig="36", card="30", page="136",
         chapters=[("谁在写，写给谁看", "记下这件事的人，站在什么位置？"),
                   ("一片竹简能说多少话", "载体决定了什么能留下、什么会漏掉。"),
                   ("三本书说法不一样", "三种说法打架时，先问谁看见了什么。"),
                   ("那个数字是后来算的", "一个精确的数字，是怎么被算出来的？"),
                   ("名册上少掉的人", "没有被记下的人，存在过吗？"),
                   ("时间是怎么排出来的", "先后次序是谁定的，为什么不能照单全收？"),
                   ("历史会不会重演", "相似为什么会误导人？"),
                   ("谁的历史算历史", "谁在决定什么值得被记住？")]),
    dict(slug="polit", vol="十五", subject="政治", title="为什么总要有人说了算？",
         hook="一群人，谁说了算", line="权力 · 正当 · 代价",
         intro="四十个人的班要不要排值日表？只要人在一起做需要配合的事，「谁说了算」就避不开。"
               "这一册不站队，只把每种安排的价签翻过来：正当性从哪来、权力怎么换人、投票为什么会投出怪结果、"
               "公共品为什么最难办、没有上级裁判时规则怎么起作用。看完你未必有立场，但能看懂每一个立场的成本。",
         quote="不给「应该」，只给「代价」", w="28,265", fig="36", card="30", page="130",
         chapters=[("你凭什么听他的", "传统、个人、规则：三种理由，三种脆弱点。"),
                   ("一个人、少数人、很多人", "两千四百年的政体分类，今天还用得上吗？"),
                   ("说错了话的人怎么下台", "任期、选举、弹劾、分权：四种换人机制。"),
                   ("一群人怎么开会", "投票为什么投出怪结果？"),
                   ("不用你同意也能收你的钱", "公共品、搭便车与强制的边界。"),
                   ("上面没有更高的裁判", "没有世界政府，国际法凭什么起作用？"),
                   ("什么样的制度算好", "效率、自由、平等：三角里只能选两条边。"),
                   ("好制度会不会烂掉", "腐化、极化、技术滞后：制度的寿命问题。")]),
    dict(slug="law", vol="十六", subject="法律", title="凭什么这样判？",
         hook="「我觉得不公平」不是理由", line="规则 · 理由 · 程序",
         intro="一次判决要过三道关：事实是什么、该用哪条规则、规则怎么落到这件事上。"
               "这一册从四千年前刻在石头上的判决讲到今天的跨境仲裁，拆开举证责任、证明标准、正当程序、"
               "罪刑法定与比例原则，最后问法律会不会判错、错了能不能改。"
               "它不替任何人出主意，只让你看懂「因为」两个字是怎么写出来的。",
         quote="不给「好人」，给「可预期」", w="32,999", fig="36", card="30", page="134",
         chapters=[("规矩是从哪儿长出来的", "习惯、道德、法律：三层重叠，怎么分开？"),
                   ("它凭什么管你", "属地、属人、保护：规则的生效范围。"),
                   ("一条规则怎么落到一个人身上", "三段论、涵摄与四种解释方法。"),
                   ("事实是怎么认定的", "「很明显是他」，为什么还可能判无罪？"),
                   ("程序为什么这么啰嗦", "告知、听证、中立、证据、救济。"),
                   ("罚多少才算公平", "没写就不能罚，罚了还要相称。"),
                   ("两个人吵架，用谁的法", "跨境合同为什么约定新加坡仲裁？"),
                   ("法律会不会判错", "错了能改吗？恶法算不算法？")]),
    dict(slug="hist2", vol="十七", subject="历史 · 中", title="历史学家怎么解释一件大事？",
         hook="凭什么这样解释", line="因果 · 叙事 · 比较",
         intro="一件大事过去了，为什么会有好几种讲法？这一册不追问「到底怎么回事」，"
               "只问「一个解释凭什么站得住」：把原因分层、用反事实测关键项、给分期找标准、"
               "在每个解释旁边摆上竞争解释。它和上册划得很清——上册问材料可不可信，中册只问怎么解释。",
         quote="把「因为」摆成可比较的解释", w="19,196", fig="36", card="30", page="105",
         chapters=[("一个原因，还是一堆原因", "直接原因、条件、结构、观念：四层摆开。"),
                   ("导火索与干柴", "为什么人们总偏爱那个点火的人？"),
                   ("如果拿破仑赢了", "反事实怎么测出哪一项是关键。"),
                   ("分期是谁切出来的", "古代、近代、现代：分界线是发现还是决定？"),
                   ("个人还是结构", "英雄造时势，还是时势造英雄？"),
                   ("数字进历史", "量化能回答什么、回答不了什么？"),
                   ("比较为什么危险", "「为什么这里没有……」这类问题怎么问才不坑？"),
                   ("两种解释打擂台", "竞争解释并存时，怎么选、怎么留？")]),
    dict(slug="hist3", vol="十八", subject="历史 · 下", title="过去是怎么被今天用起来的？",
         hook="凭什么这样用过去", line="记忆 · 机构 · 争论",
         intro="一件你记得的事，怎么就变成了「我们都记得」的事？这一册不追过去到底什么样，"
               "只追过去被谁用起来：谁在养着记忆、博物馆怎么组织过去、教科书选哪段、"
               "纪念碑立在哪儿、文物回不回家、遗忘由谁决定。"
               "它和上、中册划得很清——上册问材料可不可信，中册问怎么解释，下册只问过去被今天怎么用。",
         quote="历史不给身份，给诚实", w="23,967", fig="36", card="30", page="123",
         chapters=[("记住是谁的事", "一件你记得的事，怎么就变成了「我们都记得」的事？"),
                   ("一件文物挂在哪面墙", "博物馆是怎么「组织」过去的？"),
                   ("教科书里的过去", "谁决定孩子学哪段历史？"),
                   ("纪念日与纪念碑", "为什么有些日子要放假，有些石头要立着？"),
                   ("遗址与重建", "修旧如旧——这个「旧」，是谁的旧？"),
                   ("文物回家", "归还争论的双方，各握着什么理由？"),
                   ("演出来的过去", "历史剧、小说、游戏，算不算历史？"),
                   ("遗忘的权利", "什么会被忘掉，谁在决定忘掉？")]),
    dict(slug="polit2", vol="十九", subject="政治 · 中", title="一群人怎么决定一件大事？",
         hook="凭什么这样决定", line="选票 · 程序 · 公款",
         intro="四十个人要定一件事，怎么定？这一册不站队、不给满分流程，"
               "只拆集体决定的机器：投票为什么投不出奇迹、代表替谁举手、"
               "同一批票换一种规则就换一个结果、公款怎么花、路灯的钱从哪来、央地怎么分。"
               "它和上、下册划得很清——上册问权力从哪来，中册只问一件事怎么定下来。",
         quote="不给满分流程，给代价清单", w="22,874", fig="36", card="30", page="125",
         chapters=[("投票投不出奇迹", "完美的投票规则，真的存在吗？"),
                   ("谁在替你举手", "代表是什么，代表什么，怎么对代表负责？"),
                   ("规则怎么改变结果", "同一群人同一批票，换一种规则就换一个结果？"),
                   ("一张预算表", "公款怎么花、花给谁、谁来批？"),
                   ("公共品与搭便车", "路灯的钱，到底该从哪来？"),
                   ("协商、听证与抽签", "不投票的决定方式有哪些，各管什么用？"),
                   ("央地与分级", "什么事当地定，什么事共同定？"),
                   ("决定的代价", "每种决定方式的成本，各是什么？")]),
    dict(slug="polit3", vol="二十", subject="政治 · 下", title="国家之间凭什么讲道理？",
         hook="凭什么约束国家", line="主权 · 条约 · 秩序",
         intro="一群国家住在一个地球上，上面没有更高的裁判。这一册不预测战争，"
               "只拆秩序怎么不散架：主权从哪来、一纸条约凭什么管人、战争怎么起落停、"
               "联盟怎么算出来、海洋与天空的规矩怎么立、没有军队的国际组织凭什么存在、经济牌怎么打。"
               "它和上、中册划得很清——上册问一个人凭什么说了算，中册问一群人怎么定，下册问一群国家凭什么讲道理。",
         quote="不给世界政府，给底线", w="21,792", fig="36", card="30", page="123",
         chapters=[("主权是什么", "「我的地盘我做主」是从什么时候开始的？"),
                   ("一纸条约凭什么管人", "国家为什么守约，什么时候毁约？"),
                   ("战争的起落", "开战、停战、讲和，各自的机制是什么？"),
                   ("制衡与联盟", "谁和谁站在一起，是怎么算出来的？"),
                   ("海洋与天空的规矩", "没有主权的公共空间怎么立规矩？"),
                   ("国际组织能做什么", "它没有军队没有税收，凭什么存在？"),
                   ("不打仗的博弈", "贸易、制裁、货币，经济牌怎么打？"),
                   ("秩序会更好吗", "从均势到全球治理，脉络与未解。")]),
    dict(slug="law2", vol="二十一", subject="法律 · 下", title="我的权利是从哪儿来的？",
         hook="凭什么保障你", line="宪法 · 边界 · 守护",
         intro="「我有权利」这句话，从哪儿来？这一册不背条文，只拆权利本身："
               "从特权到人权这条脉络怎么走、宪法怎么管住管人者、表达与隐私的边界怎么画、"
               "平等怎么说出口、权利撞上权利怎么办、谁来守护。"
               "它和上册划得很清——上册问一条规则怎么落到一个人身上，下册只问权利从哪来、到哪止。",
         quote="不给万能清单，给边界感", w="22,770", fig="36", card="30", page="128",
         chapters=[("权利不是天上掉下来的", "从特权到人权，这条脉络怎么走过来的？"),
                   ("宪法是什么", "一部管「管人者」的规则，怎么运作？"),
                   ("说出想法的边界", "表达自由与它的限度，怎么画？"),
                   ("私人的领域", "隐私：为什么需要一块不许看的领地？"),
                   ("平等怎么说出口", "同样情况同样对待，谈何容易？"),
                   ("权利撞上权利", "两个都对时，怎么办？"),
                   ("谁来守护权利", "法院、程序、新闻、公民组织，各守哪一段？"),
                   ("权利的清单会变长", "新技术会带来新权利吗？脉络与未解。")]),
    dict(slug="fin1", vol="二十二", subject="金融 · 上", title="钱为什么不能多印一点？",
         hook="钱不是印出来的，是认出来的", line="信用 · 时间 · 风险",
         intro="一张纸凭什么能换一碗面？这一册从贝壳、交子讲到银行、利率与恶性通胀，"
               "把钱的制度拆成三个问题：谁认账、垫什么、失效了谁倒霉。它不教你理财，"
               "只让你看懂每一笔钱背后那张看不见的欠条。",
         quote="金融给不了暴富，它给的是一本账", w="27,534", fig="36", card="30", page="120",
         chapters=[("从贝壳到一张纸", "货币形态为什么一直在换？"),
                   ("凭什么信一张纸", "谁在背后认这个账？"),
                   ("借今天的钱，还明天的", "利息为什么存在？"),
                   ("银行凭什么敢放贷", "存款、贷款、准备金：钱是怎么被造出来的？"),
                   ("硬币缺角，纸币变毛", "钱怎么坏掉？"),
                   ("印钞机能解决什么", "通胀、通缩：央行面对的两难"),
                   ("钱的价钱", "利率怎么定、怎么传？"),
                   ("恶性通胀时，人们怎么办", "钱彻底失灵的三个历史现场")]),
    dict(slug="fin2", vol="二十三", subject="金融 · 中", title="明天的价格今天怎么定？",
         hook="同一个东西，三个价", line="定价 · 时间 · 分散",
         intro="一个还没发生的东西，怎么今天就有一个价？从拍卖、风险切分、分散投资，到汇率、预期、"
               "周期与有效市场，这一册把「定价」拆成一连串规则与算账：谁在出价、费用在哪里、"
               "哪些只是概率。它不预测明天，只给一台看清价格的显微镜。",
         quote="定价给的不是水晶球，是一台显微镜", w="27,425", fig="36", card="30", page="120",
         chapters=[("价格是怎么被发现的", "买卖双方怎么走到同一个数？"),
                   ("风险能不能拆开卖", "把不确定性切开，会发生什么？"),
                   ("分散是不是免费的午餐", "不把鸡蛋放一个篮子，篮子怎么挑？"),
                   ("钱怎么越过国境", "一个没有世界央行的体系怎么运转？"),
                   ("预期怎么自己实现", "涨价预期怎么变成真涨价？"),
                   ("周期是怎么回事", "波动为什么有节奏，谁在数拍子？"),
                   ("价格能预测吗", "有效市场的直觉与它的漏洞"),
                   ("谁在市场里干活", "经纪、做市、指数：分工与费用")]),
    dict(slug="fin3", vol="二十四", subject="金融 · 下", title="泡沫为什么总会破？",
         hook="泡沫的气味", line="狂热 · 传染 · 修补",
         intro="郁金香、南海、1929、2008——四个现场，一套骨架。这一册不止讲「又崩了一次」，"
               "而是数清泡沫的器官：狂热怎么烧起来、恐慌怎么传得比人快、每一次危机留下什么规矩，"
               "以及为什么「事后都看得清，事前看不见」。",
         quote="泡沫是结构的产物：数器官，不猜日子", w="29,107", fig="36", card="30", page="129",
         chapters=[("郁金香", "一朵花怎么变成一场风潮？"),
                   ("南海与密西西比", "纸币试验与两家泡沫公司"),
                   ("1929", "大崩盘与金本位的绞索"),
                   ("2008", "一条房贷怎么变成一场全球危机？"),
                   ("泡沫的共同机制", "稳定为什么孕育不稳定？"),
                   ("传染与挤兑", "恐慌怎么跑得比人快？"),
                   ("监管是怎么长出来的", "每次危机留下什么规矩？"),
                   ("泡沫能提前看见吗", "事后都看得清，事前呢？")]),
    dict(slug="comp1", vol="二十五", subject="计算机 · 上", title="一台机器怎么什么都能算？",
         hook="算盘也是一种计算机", line="表示 · 步骤 · 边界",
         intro="算盘和笔记本，凭什么算同类？这一册从「把东西写成数」讲起，拆开通用机器、算法、"
               "停机问题、芯片、内存、软件与可靠性。它教你看清一台机器所有的能力来自确定的步骤，"
               "所有的边界也来自它——逻辑的墙翻不过去，物理的墙可以绕。",
         quote="机器的全部能力来自确定的步骤", w="24,410", fig="36", card="30", page="131",
         chapters=[("先把东西写成数", "计数、进位、零、二进制：表示为什么是第一步？"),
                   ("让机器自己算", "帕斯卡、莱布尼茨、巴贝奇：从齿轮到程序"),
                   ("一个步骤列表能做什么", "算法、流程图、指令集：把「怎么做」写出来"),
                   ("什么算不出来", "停机问题、可计算性：机器的第一条边界"),
                   ("从继电器到芯片", "开关、布尔电路、集成电路：小怎么变成快"),
                   ("机器怎么记住东西", "内存、编码、纠错：记忆是有代价的"),
                   ("软件是怎么长大的", "操作系统、分层、复用：谁在替你管硬件"),
                   ("算得快，就一定对吗", "错误、冗余、验证：可靠性的代价")]),
    dict(slug="comp2", vol="二十六", subject="计算机 · 下", title="一条消息是怎么送到的？",
         hook="一条消息的旅行", line="结构 · 秩序 · 信任",
         intro="你按下发送不到一秒，这句话就被切成包、穿过十几台机器、可能绕了远路，最后完好无损地抵达。"
               "从地址、拆包、路由、协议，到冗余、加密、互联与拥塞，这一册拆开互联网的八件日常设施——"
               "它们运转得太好，以至于你从未注意。",
         quote="网上发出去的东西，收不回来", w="25,785", fig="36", card="30", page="114",
         chapters=[("机器怎么找到机器", "地址与名字：先定位，再说话"),
                   ("把消息拆开打包", "分组交换：为什么拆开反而更快"),
                   ("不认识路怎么办", "路由：一跳一跳地问过去"),
                   ("先说什么，后说什么", "协议：规矩本身就是发明"),
                   ("一条链路断了会怎样", "冗余与重试：网为什么坏不掉"),
                   ("谁能看懂这条消息", "加密与密钥：公开的锁怎么只有一把钥匙"),
                   ("互联网不是一张网", "分层、自治、互通：谁都在管谁都不管"),
                   ("十亿人同时在线会怎样", "拥塞、缓存、分布：规模的代价")]),
    dict(slug="ai1", vol="二十七", subject="人工智能 · 上", title="它是在学，还是在背？",
         hook="一条规则，还是一堆例子", line="规则 · 规律 · 概率",
         intro="教机器做一件事，只有两条路：把规则写清楚，或者给它一堆例子让它自己找规律。"
               "七十年里两条路此消彼长，最后走到同一张桌子上。这一册只问一个问题——它凭什么在这次做对了？"
               "答案三选一：规则、规律、概率。",
         quote="它凭什么做对了？规则、规律、概率", w="24,108", fig="36", card="30", page="117",
         chapters=[("把聪明写成规则", "符号主义、专家系统：这条路为什么走到头"),
                   ("从例子里找规律", "感知机、反向传播：数值怎么「学会」分类"),
                   ("两层、三层、很多层", "神经网络与深度学习：层数多了发生了什么"),
                   ("它在看什么", "图像、语音、文字：表示决定了它能学什么"),
                   ("生成一段话", "语言模型、概率与上下文：为什么它说得像人"),
                   ("学，还是背", "泛化、过拟合、测试集：怎么判断它真会"),
                   ("它会错在哪里", "错得也有规律：幻觉与偏见从哪来"),
                   ("能力边界清单", "能做、不能做、看起来能做")]),
    dict(slug="ai2", vol="二十八", subject="人工智能 · 下", title="它做的决定算谁的？",
         hook="一个决定，三个嫌疑人", line="责任 · 偏差 · 共识",
         intro="机器做的决定出了错，责任算谁的？这一册沿着「谁的数据 → 谁的模型 → 谁的决定 → 谁的后果」"
               "把决定链拆开，一格一格问：这一格站着谁、有没有签字、能不能说不。责任、偏见、可解释、对齐、"
               "治理、分工、意识——八章收束第四辑。",
         quote="它做的决定算谁的？先填满决定链的五格", w="25,178", fig="36", card="30", page="122",
         chapters=[("决定越来越多地交给机器", "从筛选到调度：这条路走了两百年"),
                   ("责任怎么分", "谁的错算谁的：四把尺子与三种转移"),
                   ("偏见从数据里来", "谁的数据，谁的世界"),
                   ("看不懂的决定能信吗", "可解释的三档：看得懂、能检验、只能信"),
                   ("怎么让它「想要」我们想要的", "对齐：目标写歪了会怎样"),
                   ("谁在给它立规矩", "治理：从行规到法条的脉络与分歧"),
                   ("人和机器怎么分工", "哪些决定该留给人"),
                   ("它有没有「懂」", "图灵测试、中文房间、意识争论：只摆图")]),
    dict(slug="lang1", vol="二十九", subject="语言 · 上", title="一句话怎么变成另一种话？",
         hook="嘴里的几十万年", line="声音 · 语法 · 变化",
         intro="这一册讲「嘴里的语言」：音怎么变成词、词怎么排成句、口和耳怎么一代代变、一种话怎么分成很多种、"
               "话碰在一起会怎样、翻译家怎么搬话、一种话怎么消失、古音怎么推回来。八章各追一个变化——"
               "读完你会发现，语言不是文物，是一条一直在流的大河，而我们每个人都在下游。",
         quote="语言像树，也像网：树讲分家，网讲来往", w="21,939", fig="36", card="30", page="122",
         chapters=[("声音怎么变成词", "音位是语言切出的格子；格子不同，不是耳朵不同，是约定不同"),
                   ("词怎么排成句子", "语序、词形、虚词是三种标记法；句子是一棵树"),
                   ("口和耳怎么变", "传下来的是「发音的习惯」；习惯成批变，规律就成批现"),
                   ("一种话怎么分成很多种", "树讲分家，网讲来往；界线一半是语言学，一半是政治学"),
                   ("话碰在一起会怎样", "第一产物不是「混合」，是「够用的工具」"),
                   ("翻译家怎么搬话", "翻译搬的是功能；搬不过去的部分不是失败，是边界"),
                   ("一种话怎么消失", "语言消失不是因为「不好」，是因为「没用」"),
                   ("语言的年龄", "古音是推出来的；星号是诚实的标记")]),
    dict(slug="lang2", vol="三十", subject="语言 · 下", title="一个字是怎么定下来的？",
         hook="谁把话写成了规矩", line="形体 · 规范 · 媒介",
         intro="这一册讲「写下来的语言」：文字怎么诞生、字怎么定标准、词典怎么编、印刷怎么改变一切、"
               "「对」是谁定的、改革怎么算账、文字怎么死与生、屏幕怎么改字。方法主轴只有一句——"
               "谁在什么时候，把什么写成了规矩。每章都回到：这个规矩之前是什么样，定了之后谁方便、谁吃亏。",
         quote="谁在什么时候，把什么写成了规矩", w="28,974", fig="36", card="30", page="113",
         chapters=[("把话写下来", "文字是「用符号把话切开来记」；切法不同，命运就不同"),
                   ("一个字怎么定下来", "正字法是「选一个」，不是「发现一个」"),
                   ("词典是怎么编成的", "词典不是「意义的法律」，是「用法的小传」"),
                   ("印刷改变一切", "字模一致，印出来才一致；印得多了，标准就立住了"),
                   ("谁决定哪个字算「对」", "「对」是约定、权威、考试三层叠出来的"),
                   ("文字改革", "效率与记忆总要选一个偏重；改字是系统迁移"),
                   ("一种文字的死与生", "死是「没人读了」；生，是有人把对应关系找回来"),
                   ("屏幕：文字回到流动", "媒介不只装字，它改字")]),
    dict(slug="art1", vol="三十一", subject="艺术 · 上", title="画家是怎么骗过眼睛的？",
         hook="看画四问", line="材料 · 技法 · 观看",
         intro="这一册只换一个镜头：每章一张「前一个时代怎么看 / 这个时代怎么看 / 争议在哪」的对照。"
               "材料、透视、错觉、变形、构图、颜色、观看方式、画外——读完你获得的不只是「识破」，"
               "而是「看懂一套配合」：先问材料，再问技术，然后问意图，最后问自己。",
         quote="看画四问：材料 → 技术 → 意图 → 自己", w="28,672", fig="36", card="30", page="123",
         chapters=[("画在什么上面", "材料替画家开门也关门；「画在什么上面」从来不是小事"),
                   ("怎么画得像", "「像」是三套技术合谋的：透视立空间，明暗造体积，解剖给证据"),
                   ("眼睛怎么被骗到", "视觉不是照相机：画家顺着它的脾气下手"),
                   ("怎么画得不像", "变形、抽象、留白、笔墨——每一处不像都对应一个「要什么」"),
                   ("你的眼睛先看哪里", "构图是给眼睛排行程；你以为自己在看，其实在被引导"),
                   ("颜色从哪来", "颜色三本账：材料的、关系的、眼睛的"),
                   ("观看的时间与距离", "载体决定观看；先看「这是给怎么看设计的」"),
                   ("没画出来的部分", "边框是切口，留白是呼吸，补全是邀请")]),
    dict(slug="art2", vol="三十二", subject="艺术 · 下", title="一幅画凭什么挂进博物馆？",
         hook="认定权一路流转", line="钱 · 复制 · 认定",
         intro="这一册沿「谁出钱 → 谁认定 → 谁复制 → 谁修复 → 谁保存」把画的一生拆开：教堂、宫廷与市场三种赞助，"
               "学院与沙龙的集中，独立展览的撬动，复制与摄影的稀释，批评、美术馆与市场的三方认定，"
               "修复与真伪的专业接力。不给「美」，给「看法」。",
         quote="画的命运，是看的方式与认定的来路共同写就的", w="28,181", fig="36", card="30", page="122",
         chapters=[("谁出钱，谁来看", "赞助的流向，是画的命运的第一股力"),
                   ("学院与沙龙", "集中与分散，是认定权的永恒循环"),
                   ("独立展览", "独立展是认定权被抢回的一条通道"),
                   ("画被复制之后", "复制让画离开原作、走进大众，也给原作定了价"),
                   ("照片抢走了画像", "「像」不再是唯一标准，绘画因此找到新的活法"),
                   ("谁说这幅算艺术", "分量是三方拉扯中的临时平衡，认定权在流动"),
                   ("修一幅画有多难", "修复、真伪、署名三件事撑起画的一生"),
                   ("图像越来越多之后", "媒介升级，画就要重新算账")]),
    dict(slug="music1", vol="三十三", subject="音乐 · 上", title="为什么这几个音一起响就好听？",
         hook="只讲组织，不教鉴赏", line="音高 · 组织 · 张力",
         intro="这一册沿五种组织展开：挑音（音阶与律制）、叠音（和声与调性）、排时间（曲式与节奏）、"
               "调说法（力度与配器）、换账本（二十世纪）。每章回答「当时的耳朵为什么接受它」——"
               "好听是四方合作的结果：物理打底，空间调制，身体接收，经验定味。",
         quote="音乐上不给「好听」，给「组织」", w="27,499", fig="36", card="30", page="116",
         chapters=[("为什么是这几个音", "音阶是挑出来的：物理画边界，耳朵做裁判，历史定答案"),
                   ("声音怎么变成乐器", "弦管膜簧各有脾气，共鸣箱是第二副声带"),
                   ("几个音一起响", "和声是「稳与悬」的游戏：张力造出来，再解决回家"),
                   ("一段曲子怎么安排", "曲式是期待的管理学：重复立锚，变化出彩，回家收束"),
                   ("大声与小声", "力度是语气，配器是角色，音色是表情"),
                   ("节奏从哪来", "格子给钟点，呼吸给句子，身体给同步"),
                   ("调性之外", "二十世纪重写了账本：可能性清单扩了十倍"),
                   ("好听的标准", "物理打底，空间调制，身体接收，经验定味")]),
    dict(slug="music2", vol="三十四", subject="音乐 · 下", title="音乐是怎么走到你耳朵里的？",
         hook="跟着一首曲子走", line="记谱 · 听场 · 流传",
         intro="一首曲子怎么活过五百年？三条生命线：口传给温度，谱传给骨架，录音给照片。"
               "这一册跟着曲子走完全程——记谱、听场、生意、录音、耳朵、认定、新声音、流传——"
               "曲子到你耳朵里的每一步，都有人。",
         quote="流传是一场跨越世代的合唱", w="27,101", fig="36", card="30", page="115",
         chapters=[("把声音写下来", "记谱是有损压缩：谱面存骨架，传统存血肉"),
                   ("谁在听，在哪听", "一种墙养一种音乐；换墙如换生态"),
                   ("音乐会怎么变成生意", "票房、版权、唱片——每根管都在给音乐定规格"),
                   ("声音被录下来之后", "声音有了化石层，也有了滤镜"),
                   ("录音改变了什么", "细节被放大、重复变无限、期待被抬高"),
                   ("谁决定什么算好", "认定的四道门：批评、奖项、排行榜、学院"),
                   ("新声音怎么被接受", "被骂、被讨论、被收编——边界每次都更宽"),
                   ("传到今天靠什么", "三条命的最优策略是都走；流传是合唱")]),
    dict(slug="geo1", vol="三十五", subject="地理 · 上", title="为什么这里下雨那里旱？",
         hook="一张地图上的两个世界", line="水 · 热 · 风",
         intro="同一颗地球上，为什么同纬度可以一边是沙漠一边是雨林？这一册每章摆一张「同一颗地球，两种样子」的对照——"
               "撒哈拉对亚马逊、赤道对两极：从地球分层、阳光分配、大气与风、水循环、洋流，到地表、土壤植被与气候刻度，"
               "一层层拆出每一种分布背后的物理理由。",
         quote="地理上不给「答案」，给「分布」", w="27,428", fig="36", card="30", page="112",
         chapters=[("地球的分层", "岩石圈、水圈、大气圈：地表是三层系统的交界面"),
                   ("阳光怎么分配", "纬度、四季、气候带：太阳是第一推动"),
                   ("大气与风", "大气环流、信风、季风：风是热驱动的搬运工"),
                   ("水的旅行", "蒸发、降水、径流、地下水：水循环是地球的传送带"),
                   ("海洋", "洋流与海气交换：最大的水库怎么当恒温器"),
                   ("地表的样子", "板块、造山、侵蚀：地貌是抬升与削平的拔河"),
                   ("土壤与植被", "气候决定景观：从雨林到荒漠的一条谱线"),
                   ("气候的刻度", "观测、分类、变迁：把「天气」和「气候」分开")]),
    dict(slug="geo2", vol="三十六", subject="地理 · 下", title="一条河是怎么养活一座城的？",
         hook="城市为什么长在这里", line="址 · 流 · 界",
         intro="城市为什么长在这里？这一册每章回答一个「为什么偏偏在这里」：选址、田野与市场、交通改写地理、"
               "资源城市的一生、人口流动、灾害、边界区域、地图与观念——从渡口、山口、河口一路讲到城市层级，"
               "读的是「哪里」之间的「为什么」。",
         quote="地理下不给「位置」，给「关系」", w="27,039", fig="36", card="30", page="100",
         chapters=[("选址的逻辑", "水、路、资源——三样东西决定第一批定居点"),
                   ("田野与市场", "离城远近决定地里种什么——农业区位的账"),
                   ("交通改写地理", "运河、铁路、航线：每次提速都重画一次地图"),
                   ("资源城市的一生", "煤都、油城、矿镇——兴起、繁荣、转型"),
                   ("人口的流动", "迁移、城市化：人为什么往亮处走"),
                   ("灾害与选址", "洪泛区、地震带——人们为什么还住在那里"),
                   ("边界与区域", "行政区、经济圈——看不见的线怎么切分地面"),
                   ("地图与观念", "制图、投影、媒介——大地是怎么被画进纸里的")]),
    dict(slug="stat1", vol="三十七", subject="统计 · 上", title="平均数会骗人吗？",
         hook="两张平均分一样的成绩单", line="数 · 样 · 断",
         intro="平均数会骗人吗？这一册每章从一个「听起来合理的结论」出发，一路拆到漏掉的那一步："
               "数据从哪来、集中与分散、图表的诚实、概率的直觉坑、相关不是因果、大数与小样本、p 值、悖论展览。"
               "读完不背公式，只多一份对数字的警觉。",
         quote="统计上不给「结论」，给「可靠性」", w="26,624", fig="36", card="30", page="113",
         chapters=[("数据从哪来", "总体与样本——你数的永远只是一部分"),
                   ("集中与分散", "均值、中位数、方差——一个数概括一群数的代价"),
                   ("图表的诚实", "坐标轴截断、面积失真——图也会说话也会撒谎"),
                   ("概率的直觉坑", "赌徒谬误、幸存者偏差——直觉在概率面前不可靠"),
                   ("相关不是因果", "冰淇淋与溺水——第三变量是最大嫌疑人"),
                   ("大数与小样本", "大数定律的直觉——样本多大才够"),
                   ("一个显著的结论", "p 值到底在说什么"),
                   ("悖论展览", "辛普森悖论、安斯库姆四重奏——分组与合并打架")]),
    dict(slug="stat2", vol="三十八", subject="统计 · 下", title="样本凭什么代表总体？",
         hook="一次著名的翻车", line="证 · 试 · 偏",
         intro="民调为什么会翻车？这一册每章讲一种「收集证据的套路」，也讲这种套路自带哪根软肋："
               "抽样的艺术、对照实验、观察研究的边界、置信区间、贝叶斯更新、把数画清楚、数据伦理，"
               "最后回到统计的两百年。",
         quote="统计下不给「真相」，给「证据等级」", w="29,306", fig="36", card="30", page="117",
         chapters=[("抽样的艺术", "随机、分层、加权——怎么让样本像总体"),
                   ("对照实验", "随机对照试验——为什么是证据的金标准"),
                   ("观察研究的边界", "看不见的选择偏差——谁主动走进样本"),
                   ("预测的诚实", "置信区间——给结论带上误差条"),
                   ("更新与先验", "贝叶斯的直觉——观点怎么随证据移动"),
                   ("把数画清楚", "可视化——好图是论证的一部分"),
                   ("数据的伦理", "隐私、误导、算法偏差——统计的社会责任"),
                   ("统计的两百年", "从一张台球桌到一次模型选择——问题换了，方法跟着换")]),
    dict(slug="soc1", vol="三十九", subject="社会 · 上", title="一群人是怎么「社会」起来的？",
         hook="没有人下令的秩序", line="群 · 层 · 变",
         intro="一家新店门口，头一个人站住，队伍就慢慢长出来——没人喊口令，可谁插队都会招来眼神。"
               "这一册从身边的小场景出发，放大成群体机制：社会化、角色、群体、分层、城市、组织、变迁，"
               "最后练一副「社会学的想象力」。读完看人不再只问好坏，先问位置。",
         quote="社会上不给「应该」，给「机制」", w="26,606", fig="36", card="30", page="112",
         chapters=[("从人到社会人", "你怎么学会了像大家一样"),
                   ("角色与身份", "一个人怎么占着好几个位置"),
                   ("群体的形状", "多一个人，为什么换了几何"),
                   ("分层与流动", "看得见与看不见的台阶"),
                   ("城市与社区", "大城市怎么改变了关系"),
                   ("组织无处不在", "家庭学校公司，科层为什么长这样"),
                   ("社会怎么变", "技术观念代际，变迁从哪里开始"),
                   ("社会学的想象力", "个人烦恼怎么连到公共议题")]),
    dict(slug="soc2", vol="四十", subject="社会 · 下", title="偏见是怎么长出来的？",
         hook="一句没说完的话", line="见 · 制 · 迁",
         intro="「听说他们那儿的人都——」话没说完，那位新同学已经被这句话站好了位置。"
               "这一册把偏见的机制与制度的沿革一层层拆开：分类、立法、媒体、记忆、运动、标签、全球，"
               "最后照见社会学的边界。不评当下、不贴标签，只给来路。",
         quote="社会下不给「立场」，给「来路」", w="26,672", fig="36", card="30", page="113",
         chapters=[("偏见的机制", "分类是本能，偏见是习惯"),
                   ("规矩怎么变的", "反歧视立法的沿革——规矩跟着观念走"),
                   ("媒体与议程", "谁在决定大家都在谈什么"),
                   ("集体记忆", "一个社会怎么记住，怎么忘"),
                   ("变革怎么发生", "运动的机制：组织、话语、时机"),
                   ("越轨与控制", "规范、惩罚、标签——秩序的另一面"),
                   ("全球与本地", "连通的时代，地方性还剩多少"),
                   ("社会学的边界", "这门学问能解释什么、不能解释什么")]),
    dict(slug="mgr1", vol="四十一", subject="管理 · 上", title="一群人怎么把一件事做成？",
         hook="五个人的小组作业", line="工 · 序 · 人",
         intro="五个人做一张海报，两节课下来还不如一个人做得好——人数相加，为什么不等于力量相加？"
               "这一册从小组作业式的小场景出发，长出组织机制：分工、协调、激励、拍板、形状、领导、变革、边界。"
               "每种手段背后，都对应一道协作难题。",
         quote="管理上不给「套路」，给「机制」", w="26,647", fig="36", card="30", page="102",
         chapters=[("分工的账", "制针厂的启示——分工为什么提效"),
                   ("协调的账", "计划流程会议——让各干各的接起来"),
                   ("激励的账", "为什么发奖金不总是管用"),
                   ("信息与拍板", "谁拍板、怎么传话，信息怎么走样"),
                   ("组织的形状", "科层扁平矩阵，一百年换了几副骨架"),
                   ("领导从哪来", "职位权力与个人威信——跟随为什么发生"),
                   ("变革的难", "组织为什么改不动，又怎么改得动"),
                   ("管理的边界", "哪些事管不了——管理不是万能胶")]),
    dict(slug="mgr2", vol="四十二", subject="管理 · 下", title="一家公司是怎么长大的？",
         hook="从手艺到生意", line="值 · 择 · 长",
         intro="老木匠的椅子做得最好，却没开成公司；隔壁年轻人手艺不如他，生意却做起来了——差的是什么？"
               "这一册跟着一家公司从生到长到转身：价值、竞争、规模、战略、品牌、结构、危机，"
               "最后回望管理学的百年。案例全部截止历史，不给成功学。",
         quote="管理下不给「成功学」，给「历史」", w="26,605", fig="36", card="30", page="99",
         chapters=[("生意从哪来", "先有人付钱，才有公司"),
                   ("竞争的规矩", "为什么价格战大家都输"),
                   ("规模的病", "长大之后，官僚迟钝与创新的两难"),
                   ("战略是取舍", "做什么、不做什么"),
                   ("品牌与信任", "名字凭什么值钱"),
                   ("结构跟着战略走", "钱德勒命题——战略变了骨架得换"),
                   ("危机与转身", "转型的生死时刻"),
                   ("管理学的百年", "从车间到学院，这门学问怎么长出来")]),
]


def poster_book(b):
    rows = []
    for i, (t, q) in enumerate(b["chapters"], 1):
        rows.append(f"""
        <div class="chrow">
          <div class="cnum ghost">{i:02d}</div>
          <div class="cmain"><div class="ct serif">{esc(t)}</div><div class="cq">{esc(q)}</div></div>
        </div>""")
    body = f"""
    <div class="band"><i class="r"></i><i class="t"></i><i class="g"></i></div>
    <div class="canvas pb">
      <div class="left">
        <div class="head">
          <div class="eyebrow">KKBOOKS　·　第{b['vol']}册 · {esc(b['subject'])}</div>
          <h1 class="big">《{esc(b['title'])}》</h1>
          <div class="hook">—　{esc(b['hook'])}</div>
          <div class="line">{esc(b['line'])}</div>
          <div class="rule"></div>
        </div>
        <div class="intro">
          <div class="ilabel">这 一 册 讲 什 么</div>
          <p>{esc(b['intro'])}</p>
        </div>
        <div class="tail">
          <div class="plabel">这 一 册 的 收 束</div>
          <div class="pull serif">{esc(b['quote'])}</div>
          <div class="stats">
            <div class="stat"><b>{b['w']}</b><span>字数</span></div><div class="sq-sep"></div>
            <div class="stat"><b>{b['fig']}</b><span>图版</span></div>
            <div class="stat"><b>{b['card']}</b><span>人物卡</span></div>
            <div class="stat"><b>{b['page']}</b><span>页</span></div>
          </div>
        </div>
      </div>
      <div class="right">
        <div class="rhead"><span>八 章 一 路</span><span class="rmeta">第{b['vol']}册 · {b['fig']} 图 · {b['card']} 卡</span></div>
        {''.join(rows)}
      </div>
    </div>
    <div class="foot"><span><b>kkbooks</b>　第{b['vol']}册 · {esc(b['subject'])}　《{esc(b['title'])}》</span>
      <span>kimmking.cn/kkbooks</span></div>
    """
    css = """
    .pb{display:grid;grid-template-columns:640px 1fr;gap:56px}
    .pb .left{display:flex;flex-direction:column;justify-content:space-between}
    .pb .big{font-size:40px;margin-top:20px;line-height:1.22;letter-spacing:0}
    .pb .hook{font-family:var(--serif);font-size:19px;color:var(--ink3);margin-top:16px;letter-spacing:.02em}
    .pb .line{font-size:13px;letter-spacing:.14em;color:var(--red);margin-top:12px}
    .pb .rule{margin-top:18px}
    .pb .intro{max-width:560px}
    .pb .intro p{font-size:14.5px;line-height:2.0;color:var(--ink2);text-align:justify}
    .pb .plabel{font-size:11px;letter-spacing:.24em;color:var(--ink3);font-weight:700;margin-bottom:10px}
    .pb .tail .pull{font-size:25px;font-weight:600;letter-spacing:.01em;line-height:1.5;max-width:580px;
                    color:var(--ink)}
    .pb .tail .stats{margin-top:22px}
    .pb .right{display:flex;flex-direction:column}
    .pb .rhead{display:flex;justify-content:space-between;align-items:baseline;
               font-size:12px;letter-spacing:.24em;color:var(--ink3);font-weight:700;margin-bottom:8px}
    .pb .rhead .rmeta{letter-spacing:.02em;font-weight:400}
    .chrow{flex:1;display:grid;grid-template-columns:60px 1fr;gap:16px;align-items:center;
           border-top:1px solid var(--line)}
    .chrow:last-child{border-bottom:1px solid var(--line)}
    .cnum{font-size:32px;text-align:center;line-height:1;color:var(--line)}
    .ct{font-size:19px;font-weight:600;line-height:1.3}
    .cq{font-size:12px;color:var(--ink3);margin-top:5px;line-height:1.45}
    """
    return shell("kkbooks · %s《%s》· 海报" % (b["subject"], b["title"]), css, body)


def build_book_gallery():
    """生成 design/book-posters.html：三十八册缩略图画廊。"""
    groups = [("第一辑 · 五卷", 0, 5), ("第二辑 · 八册", 5, 13),
              ("第三辑 · 八册", 13, 21), ("第四辑 · 七册", 21, 28),
              ("第五辑 · 六册", 28, 34), ("第六辑 · 八册", 34, 42)]
    secs = []
    for label, a, z in groups:
        figs = []
        for b in BOOKS[a:z]:
            figs.append(f"""
      <figure>
        <a href="book-{b['slug']}.png"><img src="book-{b['slug']}.png" alt="第{b['vol']}册 {esc(b['subject'])}"></a>
        <figcaption><span class="t"><b>第{b['vol']}册 · {esc(b['subject'])}</b>　《{esc(b['title'])}》</span>
          <span class="l"><a href="book-{b['slug']}.png">PNG</a><a href="book-{b['slug']}.html">HTML</a></span></figcaption>
      </figure>""")
        secs.append(f'<h2>{label}</h2>\n    <div class="grid">{"".join(figs)}</div>')
    html_doc = """<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0"><title>kkbooks · 三十八册海报</title>
<style>
  :root{--paper:#f6f2e8;--ink:#1b1a17;--ink2:#4a463f;--ink3:#8a8478;--line:#d8d0bd;--teal:#1f4b57;
        --red:#a84b2f;--serif:"Songti SC","Noto Serif SC",Georgia,serif;
        --sans:"PingFang SC","Noto Sans SC",system-ui,sans-serif}
  *{box-sizing:border-box;margin:0;padding:0}
  body{background:#e9e5db;color:var(--ink);font-family:var(--sans);padding:44px 24px 80px}
  .wrap{max-width:1200px;margin:0 auto}
  h1{font-family:var(--serif);font-size:32px;font-weight:600;margin-bottom:6px}
  .sub{color:var(--ink3);font-size:14px;margin-bottom:34px}
  h2{font-family:var(--serif);font-size:20px;font-weight:600;color:var(--red);margin:30px 0 16px;
     border-bottom:1px solid var(--line);padding-bottom:10px}
  .grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(360px,1fr));gap:20px}
  figure{background:var(--paper);border:1px solid var(--line);overflow:hidden}
  figure img{display:block;width:100%;height:auto}
  figcaption{padding:12px 14px;border-top:1px solid var(--line);font-size:12px;color:var(--ink2)}
  figcaption .t{display:block;line-height:1.55}
  figcaption b{font-family:var(--serif);font-size:14px;color:var(--ink)}
  figcaption .l{display:flex;gap:14px;margin-top:7px}
  figcaption a{color:var(--teal);text-decoration:none;white-space:nowrap;letter-spacing:.06em}
  figcaption a:hover{text-decoration:underline}
  .home{float:right;font-size:12px;color:var(--teal);text-decoration:none;letter-spacing:.06em;
        border:1px solid var(--line);border-radius:999px;padding:6px 14px;margin-top:6px}
  .home:hover{border-color:var(--teal)}
</style></head><body><div class="wrap">
  <a class="home" href="index.html">← 返回书架</a>
  <h1>kkbooks · 三十八册单册海报</h1>
  <div class="sub">每册一张 16:9　·　3200×1800　·　左栏讲这一册的思想脉络与金句，右栏八章一路</div>
  @@SECS@@
</div></body></html>"""
    html_doc = html_doc.replace("@@SECS@@", "\n  ".join(secs))
    path = os.path.join(ROOT, "book-posters.html")
    with open(path, "w", encoding="utf-8") as f:
        f.write(html_doc)
    print("built %s  %.1f KB" % (path, os.path.getsize(path) / 1024))


CS_CSS = r"""
:root{
  --paper:#e9e5db; --sheet:#ffffff; --ink:#1b1a17; --ink2:#4a463f; --ink3:#8a8478;
  --line:#d8d0bd; --accent:#a84b2f;
}
html[data-theme="dark"]{
  --paper:#0c0b07; --sheet:#17160f; --ink:#ece7db; --ink2:#bdb7aa; --ink3:#8f887b;
  --line:#39342a; --accent:#d4765a;
}
@media print{
  :root,html[data-theme="dark"]{
    --paper:#fff; --sheet:#fff; --ink:#1b1a17; --ink2:#4a463f; --ink3:#8a8478;
    --line:#d8d0bd; --accent:#a84b2f;
  }
}
@page{size:A4;margin:14mm 12mm}
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:var(--paper)}
body{font-family:"PingFang SC","Noto Sans SC",system-ui,sans-serif;color:var(--ink);
     -webkit-font-smoothing:antialiased}
.theme-btn{position:fixed;top:14px;right:16px;z-index:20;font:inherit;font-size:12px;letter-spacing:.06em;
  background:var(--sheet);color:var(--ink2);border:1px solid var(--line);border-radius:999px;
  padding:7px 15px;cursor:pointer;box-shadow:0 1px 6px rgba(0,0,0,.08);transition:.18s}
.theme-btn:hover{border-color:var(--accent);color:var(--ink)}
.home-btn{position:fixed;top:14px;left:16px;z-index:20;font-size:12px;letter-spacing:.06em;
  background:var(--sheet);color:var(--ink3);border:1px solid var(--line);border-radius:999px;
  padding:7px 15px;text-decoration:none;box-shadow:0 1px 6px rgba(0,0,0,.08);transition:.18s}
.home-btn:hover{border-color:var(--accent);color:var(--ink)}
.sheet{width:210mm;min-height:297mm;margin:16px auto;background:var(--sheet);
       padding:16mm 14mm;box-shadow:0 4px 22px rgba(0,0,0,.12)}
.hd{display:flex;justify-content:space-between;align-items:flex-end;
    border-bottom:2px solid var(--ink);padding-bottom:10pt;margin-bottom:6pt}
.hd h1{font-family:"Songti SC","Noto Serif SC",Georgia,serif;font-size:20pt;font-weight:700;
        letter-spacing:.02em;color:var(--ink)}
.byline{font-size:8pt;letter-spacing:.2em;color:var(--accent);font-weight:700;margin-top:5pt}
.hd .meta{font-size:8.5pt;color:var(--ink3);text-align:right;line-height:1.6;letter-spacing:.04em}
.lede{font-size:9pt;color:var(--ink2);line-height:1.7;margin:8pt 0 14pt;text-align:justify}
.sec{margin-top:14pt}
.sec.brk{page-break-before:always;break-before:page;margin-top:0}
.sec h2{font-family:"Songti SC","Noto Serif SC",Georgia,serif;font-size:12pt;font-weight:700;
        color:var(--ink);margin-bottom:2pt}
.sec h2 span{font-family:"PingFang SC",system-ui,sans-serif;font-size:8.5pt;font-weight:400;
             color:var(--ink3);letter-spacing:.1em;margin-left:8pt}
table{width:100%;border-collapse:collapse;margin-top:4pt}
thead th{font-size:7.8pt;letter-spacing:.14em;color:var(--ink3);text-align:left;
         border-bottom:1.5px solid var(--ink);padding:5pt 6pt;font-weight:700}
thead{display:table-header-group}
td{border-top:1px solid var(--line);padding:7pt 6pt;vertical-align:top}
tr{break-inside:avoid}
.who .vol{font-size:7.8pt;letter-spacing:.08em;color:var(--accent);font-weight:700}
.who .bk{font-family:"Songti SC","Noto Serif SC",Georgia,serif;font-size:10pt;font-weight:700;
         line-height:1.35;margin:2pt 0;color:var(--ink)}
.who .hk{font-size:7.8pt;color:var(--ink3)}
.what{font-size:9pt;line-height:1.62;color:var(--ink2);text-align:justify}
.quote .q{font-family:"Songti SC","Noto Serif SC",Georgia,serif;font-size:9.8pt;font-weight:700;
          line-height:1.45;border-left:3px solid var(--accent);padding-left:8pt;color:var(--ink)}
.sec.s1 td{padding:11pt 6pt}
.sec.s1 .what{font-size:9.2pt;line-height:1.78}
.sec.s1 .who .bk{font-size:10.6pt}
.sheet .ft{margin-top:12pt;border-top:1px solid var(--line);padding-top:8pt;
           font-size:8pt;color:var(--ink3);display:flex;justify-content:space-between}
.note{margin-top:16pt;border-top:1px dashed var(--line);padding-top:10pt}
.note .nt{font-size:8pt;letter-spacing:.16em;color:var(--accent);font-weight:700;margin-bottom:5pt}
.note p{font-size:9pt;line-height:1.85;color:var(--ink2);text-align:justify}
.note b{color:var(--ink)}
@media print{
  html,body{background:#fff}
  .sheet{width:auto;min-height:0;margin:0;padding:0;box-shadow:none}
  .theme-btn{display:none}
  .home-btn{display:none}
}
"""


def build_cheatsheet(export_pdf=False):
    def row(b):
        return f"""
          <tr>
            <td class="who">
              <div class="vol">第{b['vol']}册 · {esc(b['subject'])}</div>
              <div class="bk">《{esc(b['title'])}》</div>
              <div class="hk">— {esc(b['hook'])}</div>
            </td>
            <td class="what">{esc(b['intro'])}</td>
            <td class="quote"><div class="q">{esc(b['quote'])}</div></td>
          </tr>"""

    r1 = "".join(row(b) for b in BOOKS[:5])
    r2 = "".join(row(b) for b in BOOKS[5:13])
    r3 = "".join(row(b) for b in BOOKS[13:21])
    r4 = "".join(row(b) for b in BOOKS[21:28])
    r5 = "".join(row(b) for b in BOOKS[28:34])
    r6 = "".join(row(b) for b in BOOKS[34:42])
    th = ('<table><colgroup><col style="width:33%"><col style="width:47%"><col style="width:20%"></colgroup>'
          '<thead><tr><th>册 · 书名</th><th>这一册讲什么</th><th>收束金句</th></tr></thead>'
          '<tbody>@@BODY@@</tbody></table>')
    html_doc = """<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="author" content="kimmking">
<title>kkbooks · 三十八册 主题与收束金句 速查表</title>
<style>@@CSS@@</style></head><body>
<a class="home-btn" href="index.html">← 书架</a>
<button id="themeBtn" class="theme-btn" type="button" aria-label="切换明暗模式">☾ 深色</button>
<div class="sheet">
  <div class="hd">
    <div class="ttl"><h1>kkbooks　三十八册 · 速查表</h1><div class="byline">作 者 · K I M M K I N G</div></div>
    <div class="meta">主题与收束金句 · 六辑 42 册<br>1,165,680 字 / 1,519 图 / 1,309 卡</div>
  </div>
  <p class="lede">一句话读懂这套书的态度：38 句收束金句几乎都是「否定式」——不是、不给、不承诺、不负责、不解释。
  每册先替这门学科划一条边界，讲清它不能给你什么，再谈它能给你什么。</p>

  <div class="sec s1">
    <h2>第一辑 · 五卷 <span>从人走向世界</span></h2>
    @@T1@@
    @@NOTE1@@
  </div>

  <div class="sec brk">
    <h2>第二辑 · 八册 <span>三块基石 — 数学 / 物理 / 化学</span></h2>
    @@T2@@
  </div>

  <div class="sec brk">
    <h2>第三辑 · 八册 <span>人怎么一起活 — 历史上中下 / 政治上中下 / 法律上下</span></h2>
    @@T3@@
  </div>

  <div class="sec brk">
    <h2>第四辑 · 七册 <span>机制怎么造出来 — 金融 / 计算机 / 人工智能</span></h2>
    @@T4@@
  </div>

  <div class="sec brk">
    <h2>第五辑 · 六册 <span>意义怎么长出来 — 语言 / 艺术 / 音乐</span></h2>
    @@T5@@
  </div>

  <div class="sec brk">
    <h2>第六辑 · 八册 <span>秩序怎么长出来 — 地理 / 统计 / 社会 / 管理各上下</span></h2>
    @@T6@@
  </div>

  <div class="ft"><span>作者 kimmking　·　kkbooks　·　全部图版手写内联 SVG · 零外链</span>
    <span>kimmking.cn/kkbooks</span></div>
</div>
<script>
(function(){
  var root=document.documentElement, KEY='kkbooks-theme';
  var mq=window.matchMedia?window.matchMedia('(prefers-color-scheme:dark)'):null;
  function apply(t){root.setAttribute('data-theme',t);
    var b=document.getElementById('themeBtn');
    if(b){b.textContent=(t==='dark'?'☀ 浅色':'☾ 深色');}}
  var saved=null; try{saved=localStorage.getItem(KEY);}catch(e){}
  apply(saved || (mq&&mq.matches?'dark':'light'));
  document.getElementById('themeBtn').addEventListener('click',function(){
    var t=root.getAttribute('data-theme')==='dark'?'light':'dark';
    try{localStorage.setItem(KEY,t);}catch(e){}
    apply(t);
  });
  if(mq&&mq.addEventListener){mq.addEventListener('change',function(e){
    var s=null;try{s=localStorage.getItem(KEY);}catch(x){}
    if(!s)apply(e.matches?'dark':'light');
  });}
})();
</script>
</body></html>"""
    note1 = ('<div class="note"><div class="nt">从 哪 一 册 开 始 读</div>'
             '<p>五卷各自独立，任何一卷都能单独读。第一次接触这套书，从 <b>卷二 心理学</b> 入手最近——'
             '它讲的正是你自己；关心世界怎么运作，读 <b>卷四 生物学</b>；关心钱和选择，读 <b>卷三 经济学</b>；'
             '看过星星想追根，读 <b>卷五 天文学</b>；想读最费脑的，留到最后读 <b>卷一 哲学</b>。</p></div>')
    html_doc = (html_doc.replace("@@CSS@@", CS_CSS)
                .replace("@@T1@@", th.replace("@@BODY@@", r1))
                .replace("@@NOTE1@@", note1)
                .replace("@@T2@@", th.replace("@@BODY@@", r2))
                .replace("@@T3@@", th.replace("@@BODY@@", r3))
                .replace("@@T4@@", th.replace("@@BODY@@", r4))
                .replace("@@T5@@", th.replace("@@BODY@@", r5))
                .replace("@@T6@@", th.replace("@@BODY@@", r6)))
    path = os.path.join(ROOT, "kkbooks-cheatsheet.html")
    with open(path, "w", encoding="utf-8") as f:
        f.write(html_doc)
    print("built %s  %.1f KB" % (path, os.path.getsize(path) / 1024))

    if export_pdf:
        chrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
        if not os.path.exists(chrome):
            print("跳过 PDF：未找到 Chrome")
            return
        pdf = os.path.join(ROOT, "kkbooks-cheatsheet.pdf")
        subprocess.run([chrome, "--headless=new", "--no-sandbox", "--disable-gpu",
                        "--no-proxy-server", "--no-pdf-header-footer",
                        "--print-to-pdf=" + pdf, "file://" + path],
                       capture_output=True, check=False)
        if not os.path.exists(pdf):
            return
        # 写入作者元数据 + 书签（Chrome 的 print-to-pdf 不生成 outline）
        try:
            from pypdf import PdfReader, PdfWriter
            n = len(PdfReader(pdf).pages)
            w = PdfWriter(clone_from=pdf)
            w.add_metadata({
                "/Author": "kimmking",
                "/Title": "kkbooks 三十八册 · 主题与收束金句 速查表",
                "/Subject": "kkbooks 三十八册速查表",
                "/Creator": "kkbooks · build_posters.py",
                "/Keywords": "kkbooks, 通识书稿, 速查表, kimmking",
            })
            import unicodedata
            _rd = PdfReader(pdf)
            _ptxt = [unicodedata.normalize("NFKC", (pg.extract_text() or "")) for pg in _rd.pages]

            def _sec_idx(label):
                for i, t in enumerate(_ptxt):
                    if label in t:
                        return i
                return 0

            secs = [
                ("一", "第一辑 · 五卷 — 从人走向世界", BOOKS[:5]),
                ("二", "第二辑 · 八册 — 三块基石", BOOKS[5:13]),
                ("三", "第三辑 · 八册 — 人怎么一起活", BOOKS[13:21]),
                ("四", "第四辑 · 七册 — 机制怎么造出来", BOOKS[21:28]),
                ("五", "第五辑 · 六册 — 意义怎么长出来", BOOKS[28:34]),
                ("六", "第六辑 · 八册 — 秩序怎么长出来", BOOKS[34:42]),
            ]
            cnt = 0
            top = w.add_outline_item(title="kkbooks · 三十八册 速查表", page_number=0)
            cnt += 1
            for cn, label, books in secs:
                pidx = _sec_idx("第" + cn + "辑")
                sec = w.add_outline_item(title=label, page_number=pidx, parent=top)
                cnt += 1
                for b in books:
                    w.add_outline_item(title="第%s册 · %s《%s》" % (b["vol"], b["subject"], b["title"]),
                                       page_number=pidx, parent=sec)
                    cnt += 1
            with open(pdf, "wb") as f:
                w.write(f)
            print("  + metadata: 作者 kimmking · outline: %d 个书签 / %d 页" % (cnt, n))
        except Exception as e:
            print("  ! PDF 元数据/书签写入失败：%r" % e)
        print("built %s  %.0f KB" % (pdf, os.path.getsize(pdf) / 1024))


FILES = [
    ("poster-first.html", poster_first),
    ("poster-second.html", poster_second),
    ("poster-third.html", poster_third),
    ("poster-fourth.html", poster_fourth),
    ("poster-fifth.html", poster_fifth),
    ("poster-sixth.html", poster_sixth),
    ("poster-all.html", poster_all),
]
FILES += [("book-%s.html" % b["slug"], (lambda b=b: poster_book(b))) for b in BOOKS]


def export_png():
    """渲染后裁到精确 1600×900。headless 的 CSS 视口比 --window-size 矮约 88px，
    故先开高一点再裁掉下方多余区域，保证页脚与底部统计完整。"""
    chrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    if not os.path.exists(chrome):
        print("跳过 PNG：未找到 Chrome")
        return
    try:
        from PIL import Image
    except ImportError:
        Image = None
    for name, _ in FILES:
        html = os.path.join(ROOT, name)
        png = html.replace(".html", ".png")
        subprocess.run([chrome, "--headless=new", "--no-sandbox", "--disable-gpu",
                        "--disable-dev-shm-usage", "--hide-scrollbars", "--no-proxy-server",
                        "--force-device-scale-factor=2", "--virtual-time-budget=6000",
                        "--window-size=1600,1200", "--screenshot=" + png, "file://" + html],
                       capture_output=True, check=False)
        if os.path.exists(png) and Image:
            im = Image.open(png)
            im = im.crop((0, 0, 3200, 1800))
            im.save(png)
        if os.path.exists(png):
            print("built %s  %.0f KB" % (png, os.path.getsize(png) / 1024))


def main():
    for name, fn in FILES:
        path = os.path.join(ROOT, name)
        with open(path, "w", encoding="utf-8") as f:
            f.write(fn())
        print("built %s  %.1f KB" % (path, os.path.getsize(path) / 1024))
    build_book_gallery()
    build_cheatsheet(export_pdf=("--pdf" in sys.argv or "--png" in sys.argv))
    if "--png" in sys.argv:
        export_png()


if __name__ == "__main__":
    main()
