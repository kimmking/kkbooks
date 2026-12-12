# -*- coding: utf-8 -*-
"""
build_posters.py — kkbooks 十六比九系列海报（三张）

  1) 第一辑 · 五卷「从人走向世界」
  2) 第二辑 · 八册「三块基石」
  3) 全书 · 十三册「给 12—15 岁的好奇心」

固定 1600×900 画布，单文件 HTML（内联 CSS / 内联 SVG / 零外链 / 零 JS）。
用本机 Chrome 出 2× 位图（3200×1800，适合投影与打印）。

用法：
  python3 design/build_posters.py          # 生成三张 html
  python3 design/build_posters.py --png    # 再出 2× PNG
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

TOTAL = [("402,454", "正文字数"), ("475", "手写 SVG"), ("439", "人物卡"), ("1,865", "PDF 页"), ("143", "章")]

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


# ─────────────────────────── 海报 3：全书 ───────────────────────────
def poster_all():
    g1 = [("一", "哲学"), ("二", "心理学"), ("三", "经济学"), ("四", "生物学"), ("五", "天文学")]
    g2 = [("六", "数学上"), ("七", "数学中"), ("八", "数学下"), ("九", "物理上"),
          ("十", "物理中"), ("十一", "物理下"), ("十二", "化学上"), ("十三", "化学下")]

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
          <div class="sub">十三册 · 分两辑 · 每一册都能单独打开阅读</div>
        </div>
        <div class="tright">
          <div class="gnum ghost">13</div>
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
      </div>

      <div class="creed serif">十三册，一条线：<em>先学会看，再学会想</em>。</div>

      <div class="totalbar">
        {''.join(f'<div class="stat"><b>{v}</b><span>{l}</span></div>' + ('<div class="sq-sep"></div>' if i < len(TOTAL)-1 else '') for i, (v, l) in enumerate(TOTAL))}
      </div>

      <div class="index">{row("第一辑", g1, "red")}{row("第二辑", g2, "teal")}</div>
    </div>
    <div class="foot"><span><b>kkbooks</b>　十三册全本完成　·　单文件 HTML · 内联 SVG · 零外链</span>
      <span>b.kimmking.cn</span></div>
    """
    css = """
    .p3{display:flex;flex-direction:column;justify-content:space-between}
    .top{display:flex;justify-content:space-between;align-items:flex-start}
    .p3 .big{font-size:76px;margin-top:20px;line-height:1.06}
    .p3 .sub{font-size:18px;color:var(--ink2);margin-top:20px;letter-spacing:.03em}
    .tright{text-align:right;display:flex;align-items:flex-start;gap:10px;padding-top:30px}
    .gnum{font-size:236px;line-height:.8;letter-spacing:-.02em}
    .gcap{font-size:26px;color:var(--ink3);margin-top:26px;font-family:var(--serif)}
    .editions{display:grid;grid-template-columns:1fr 1fr;gap:40px}
    .ed{border-top:1px solid var(--line);padding-top:18px}
    .edbar{height:6px;width:64px;margin-bottom:18px}
    .edhead{display:flex;align-items:baseline;gap:14px}
    .edname{font-size:28px;font-weight:600}
    .edtheme{font-size:15px;color:var(--ink3);letter-spacing:.08em}
    .eddesc{font-size:15px;color:var(--ink2);line-height:1.95;margin:14px 0 16px;max-width:640px}
    .ednums{font-size:13.5px;color:var(--ink2)}
    .ednums b{font-family:var(--serif);font-size:21px;color:var(--ink);font-weight:600}
    .creed{font-family:var(--serif);font-size:23px;font-weight:600;letter-spacing:.01em;color:var(--ink)}
    .creed em{font-style:normal;color:var(--red)}
    .totalbar{padding:20px 0 18px;border-top:1.5px solid var(--ink);border-bottom:1px solid var(--line);
              display:flex;align-items:flex-end;gap:0}
    .totalbar .stat{flex:1;align-items:flex-start}
    .totalbar .stat b{font-size:36px}
    .totalbar .sq-sep{margin:0 20px 6px 0}
    .index{display:flex;flex-direction:column;gap:10px}
    .irow{display:flex;gap:22px;align-items:baseline}
    .ilabel{font-size:12px;letter-spacing:.18em;white-space:nowrap;font-weight:700;width:52px}
    .titles{display:flex;flex-wrap:wrap;gap:6px 22px}
    .ti{font-size:14px;color:var(--ink2);white-space:nowrap}
    .ti b{font-family:var(--serif);color:var(--ink);font-weight:600;margin-right:3px}
    """
    return shell("kkbooks · 十三册 · 海报", css, body)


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


FILES = [
    ("poster-first.html", poster_first),
    ("poster-second.html", poster_second),
    ("poster-all.html", poster_all),
]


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
    if "--png" in sys.argv:
        export_png()


if __name__ == "__main__":
    main()
