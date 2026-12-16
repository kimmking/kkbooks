#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""构建 kkbooks 静态站点：书架首页 + 四十二册单文件 HTML。

用法：python3 tools/build_site.py
产出：dist/site/index.html + dist/site/<slug>.html

每册 HTML 都是自包含的（内联 CSS / 内联 SVG / 零外链 / 零 JS），
这里只做复制，不改写正文，保证线上与书稿逐字一致。
"""
from __future__ import annotations

import html
import re
import shutil
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "dist" / "site"

# (slug, 目录, 册号, 学科/归属, 一句话主题, 线索)
BOOKS = [
    # 第一辑：五卷，从人走向世界
    ("philosophy",  "philosophy-kids", "卷一",  "哲学",   "追 2600 年的问题链",        "四条线索交织"),
    ("psychology",  "psychology-kids", "卷二",  "心理学", "「我」是怎么来的",          "25 个关于自己的问题"),
    ("economics",   "economics-kids",  "卷三",  "经济学", "讲代价，而不是钱",          "从一块披萨怎么分讲起"),
    ("biology",     "biology-kids",    "卷四",  "生物学", "从一克牙垢放大到生态网",    "方法：换尺度"),
    ("astronomy",   "astronomy-kids",  "卷五",  "天文学", "把尺度拉到 138 亿年",       "从「地球不是中心」讲起"),
    # 第二辑：八册，三块基石
    ("math1",       "math1-kids",      "卷六",  "数学上", "确定 · 构造 · 无穷",        "会证：三次完整证明"),
    ("math2",       "math2-kids",      "卷七",  "数学中", "空间 · 结构 · 不可能",      "会看：几何与图论"),
    ("math3",       "math3-kids",      "卷八",  "数学下", "数清 · 猜准 · 四把刀",      "会数会猜：组合与概率"),
    ("phys1",       "phys1-kids",      "卷九",  "物理上", "守恒 · 对称 · 边界",        "重的先落地，还是轻的？"),
    ("phys2",       "phys2-kids",      "卷十",  "物理中", "方向 · 统计 · 涌现",        "时间为什么只朝一个方向走？"),
    ("phys3",       "phys3-kids",      "卷十一", "物理下", "一份一份 · 概率 · 测量",    "看一眼，它就变了？"),
    ("chem1",       "chem1-kids",      "卷十二", "化学上", "电子 · 形状 · 尺度",        "118 个元素只讲 12 个"),
    ("chem2",       "chem2-kids",      "卷十三", "化学下", "能量 · 速率 · 平衡",        "铁锈是从哪儿长出来的？"),
    # 第三辑：八册（三学科各拆上中下），人怎么一起活
    ("hist",        "hist-kids",       "卷十四", "历史",   "证据 / 叙事 / 边界",        "给每个说法标可靠度"),
    ("hist2",       "hist2-kids",      "卷十七", "历史中", "因果 / 叙事 / 比较",        "把「因为」摆成可比较的解释"),
    ("hist3",       "hist3-kids",      "卷十八", "历史下", "记忆 / 机构 / 争论",        "过去是怎么被今天用起来的？"),
    ("polit",       "polit-kids",      "卷十五", "政治",   "权力 / 正当 / 代价",        "每个方案都有价签"),
    ("polit2",      "polit2-kids",     "卷十九", "政治中", "选票 / 程序 / 公款",        "每个决定都有代价清单"),
    ("polit3",      "polit3-kids",     "卷二十", "政治下", "主权 / 条约 / 秩序",        "没有裁判的世界怎么不散架"),
    ("law",         "law-kids",        "卷十六", "法律",   "规则 / 理由 / 程序",        "把「我觉得」换成「因为」"),
    ("law2",        "law2-kids",       "卷二十一", "法律下", "宪法 / 边界 / 守护",       "权利从哪来、到哪止、撞上怎么办"),
    # 第四辑：七册，机制怎么造出来
    ("fin1",        "fin1-kids",       "卷二十二", "金融上", "信用 · 时间 · 风险",      "钱是认出来的，不是印出来的"),
    ("fin2",        "fin2-kids",       "卷二十三", "金融中", "定价 · 时间 · 分散",      "价格是预期的碰撞"),
    ("fin3",        "fin3-kids",       "卷二十四", "金融下", "狂热 · 传染 · 修补",      "泡沫是结构的产物"),
    ("comp1",       "comp1-kids",      "卷二十五", "计算机上", "表示 · 步骤 · 边界",    "机器不神奇，是被造出来的"),
    ("comp2",       "comp2-kids",      "卷二十六", "计算机下", "结构 · 秩序 · 信任",    "信任分层，各有依据"),
    ("ai1",         "ai1-kids",        "卷二十七", "人工智能上", "规则 · 规律 · 概率",  "它凭什么在这次做对了？"),
    ("ai2",         "ai2-kids",        "卷二十八", "人工智能下", "责任 · 偏差 · 共识",  "它做的决定算谁的？"),
    # 第五辑：六册，意义怎么长出来
    ("lang1",       "lang1-kids",      "卷二十九", "语言上",   "声音 · 语法 · 变化",    "语言像树，也像网"),
    ("lang2",       "lang2-kids",      "卷三十",   "语言下",   "形体 · 规范 · 媒介",    "谁在什么时候，把什么写成了规矩"),
    ("art1",        "art1-kids",       "卷三十一", "艺术上",   "材料 · 技法 · 观看",    "看画四问：材料 → 技术 → 意图 → 自己"),
    ("art2",        "art2-kids",       "卷三十二", "艺术下",   "钱 · 复制 · 认定",      "认定权一路流转"),
    ("music1",      "music1-kids",     "卷三十三", "音乐上",   "音高 · 组织 · 张力",    "只讲组织，不教鉴赏"),
    ("music2",      "music2-kids",     "卷三十四", "音乐下",   "记谱 · 听场 · 流传",    "流传是一场跨越世代的合唱"),
    # 第六辑：秩序怎么长出来（八册全交付）
    ("geo1",        "geo1-kids",       "卷三十五", "地理上",   "水 · 热 · 风",          "每一种分布背后都有一条物理理由"),
    ("geo2",        "geo2-kids",       "卷三十六", "地理下",   "址 · 流 · 界",          "为什么偏偏在这里"),
    ("stat1",       "stat1-kids",      "卷三十七", "统计上",   "数 · 样 · 断",          "每个数字先问：样本多大、怎么来的"),
    ("stat2",       "stat2-kids",      "卷三十八", "统计下",   "证 · 试 · 偏",          "会给证据排级，才不会被数字牵着走"),
    ("soc1",        "soc1-kids",       "卷三十九", "社会上",   "群 · 层 · 变",          "看人先看清位置，再谈选择"),
    ("soc2",        "soc2-kids",       "卷四十",   "社会下",   "见 · 制 · 迁",          "偏见有机制，制度有历史——先给来路"),
    ("mgr1",        "mgr1-kids",       "卷四十一", "管理上",   "工 · 序 · 人",          "每种管理手段背后都有一道协作难题"),
    ("mgr2",        "mgr2-kids",       "卷四十二", "管理下",   "值 · 择 · 长",          "每家公司都在解题，没有标准答案"),
]

TITLE_RE = re.compile(r"<title>(.*?)</title>", re.S)

# 站点附加件：(源文件, 目标文件名, 说明)——海报图册 / 单张海报 / 速查表
EXTRA = [
    ("posters.html",            "posters.html",            "七张系列海报（六辑 + 总览）"),
    ("book-posters.html",       "book-posters.html",       "四十二册逐册海报"),
    ("kkbooks-cheatsheet.html", "kkbooks-cheatsheet.html", "四十二册主题与收束金句速查表"),
    ("kkbooks-cheatsheet.pdf",  "kkbooks-cheatsheet.pdf",  "速查表 PDF（A4 七页，带书签）"),
    ("poster-fifth.html",       "poster-fifth.html",       "第五辑竖版主视觉（语言/艺术/音乐）"),
    ("poster-fifth.png",        "poster-fifth.png",        ""),
    ("poster-batch3.html",      "poster-batch3.html",      "第三批竖版海报（历史/政治/法律）"),
    ("poster-batch3.png",       "poster-batch3.png",       ""),
    ("poster-batch3.pdf",       "poster-batch3.pdf",       ""),
]
EXTRA += [(f"poster-{k}.html", f"poster-{k}.html", "") for k in ("first", "second", "third", "fourth", "fifth", "sixth", "all")]
EXTRA += [(f"poster-{k}.png", f"poster-{k}.png", "") for k in ("first", "second", "third", "fourth", "fifth", "sixth", "all")]

BOOK_SLUGS = ["philosophy", "psychology", "economics", "biology", "astronomy",
              "math1", "math2", "math3", "phys1", "phys2", "phys3", "chem1", "chem2",
              "hist", "hist2", "hist3", "polit", "polit2", "polit3", "law", "law2",
              "fin1", "fin2", "fin3", "comp1", "comp2", "ai1", "ai2",
              "lang1", "lang2", "art1", "art2", "music1", "music2",
              "geo1", "geo2", "stat1", "stat2", "soc1", "soc2", "mgr1", "mgr2"]
EXTRA += [(f"book-{s}.{ext}", f"book-{s}.{ext}", "")
          for s in BOOK_SLUGS for ext in ("html", "png")]


def extra_card(href: str, kicker: str, title: str, desc: str, cta: str) -> str:
    return f"""      <a class="xcard" href="{href}">
        <span class="xk">{html.escape(kicker)}</span>
        <span class="xt">{html.escape(title)}</span>
        <span class="xd">{html.escape(desc)}</span>
        <span class="go">{html.escape(cta)} <b aria-hidden="true">→</b></span>
      </a>"""


EXTRAS_SECTION = """
  <section id="extras">
    <div class="sec-head"><h2>附 · 海报与速查表</h2><p>16:9 海报四十九张（七张系列 + 四十二册逐册）· 第三批竖版主视觉 · A4 速查表</p></div>
    <div class="grid">
@@XCARDS@@
    </div>
  </section>
"""


def book_title(path: Path) -> str:
    m = TITLE_RE.search(path.read_text(encoding="utf-8"))
    if not m:
        raise RuntimeError(f"找不到 <title>: {path}")
    return html.unescape(m.group(1)).strip()


def card(slug: str, vol: str, subject: str, title: str, theme: str, clue: str, idx: int) -> str:
    return f"""      <a class="card" href="{slug}.html" aria-label="打开《{html.escape(title)}》">
        <span class="num">{idx:02d}</span>
        <span class="vol">{html.escape(vol)} · {html.escape(subject)}</span>
        <span class="ttl">{html.escape(title)}</span>
        <span class="thm">{html.escape(theme)}</span>
        <span class="clue">{html.escape(clue)}</span>
        <span class="go">打开阅读 <b aria-hidden="true">→</b></span>
      </a>"""


def build() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    cards1, cards2, cards3, cards4, cards5, cards6 = [], [], [], [], [], []
    for i, (slug, folder, vol, subject, theme, clue) in enumerate(BOOKS, start=1):
        src = ROOT / folder / f"{slug}.html"
        if not src.is_file():
            raise FileNotFoundError(src)
        shutil.copy2(src, OUT / f"{slug}.html")
        title = book_title(src)
        target = (cards1 if i <= 5 else cards2 if i <= 13 else cards3 if i <= 21
                  else cards4 if i <= 28 else cards5 if i <= 34 else cards6)
        target.append(card(slug, vol, subject, title, theme, clue, i))

    # 附加件：海报 / 速查表（源在 design/）
    missing = []
    for name, dst, _ in EXTRA:
        src = ROOT / "design" / name
        if not src.is_file():
            missing.append(name)
            continue
        if src.suffix == ".html":
            # 图册里的 PNG 加懒加载，首屏只拉前几张
            text = src.read_text(encoding="utf-8").replace("<img src=", '<img loading="lazy" src=')
            (OUT / dst).write_text(text, encoding="utf-8")
        else:
            shutil.copy2(src, OUT / dst)
    if missing:
        print("⚠️  缺少附加件（先跑 design/build_posters.py --pdf）：" + "、".join(missing))

    xcards = [
        extra_card("posters.html", "海报 · 系列", "七张系列海报",
                   "第一辑五卷、第二辑八册、第三辑八册、第四辑七册、第五辑六册、第六辑八册、四十二册总览，16:9 横版。",
                   "看图册"),
        extra_card("book-posters.html", "海报 · 逐册", "四十二册逐册海报",
                   "每册一张：讲什么 + 八章一路 + 这一册的收束。",
                   "看图册"),
        extra_card("kkbooks-cheatsheet.html", "速查 · 网页版", "主题与收束金句速查表",
                   "四十二册一页看清讲什么、收在哪一句。支持明暗切换。",
                   "打开速查表"),
        extra_card("kkbooks-cheatsheet.pdf", "速查 · PDF", "速查表 PDF（A4 · 七页）",
                   "带书签目录，直接打印或归档；作者 kimmking。",
                   "下载 PDF"),
        extra_card("poster-batch3.html", "海报 · 第三批", "人怎么一起活 · 竖版主视觉",
                   "历史 / 政治 / 法律：同一个问法的三次追问。A4 竖版，可打印。",
                   "看海报"),
    ]

    page = (PAGE_TEMPLATE
            .replace("@@BUILD_DATE@@", date.today().isoformat())
            .replace("@@CARDS1@@", "\n".join(cards1))
            .replace("@@CARDS2@@", "\n".join(cards2))
            .replace("@@CARDS3@@", "\n".join(cards3))
            .replace("@@CARDS4@@", "\n".join(cards4))
            .replace("@@CARDS5@@", "\n".join(cards5))
            .replace("@@CARDS6@@", "\n".join(cards6))
            .replace("@@EXTRAS@@", EXTRAS_SECTION.replace("@@XCARDS@@", "\n".join(xcards))))
    (OUT / "index.html").write_text(page, encoding="utf-8")
    n_extra = len(EXTRA) - len(missing)
    print(f"已生成 {OUT} ：index.html + {len(BOOKS)} 册 HTML + {n_extra} 个附加件")


PAGE_TEMPLATE = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>通识书稿 · 四十二册</title>
<meta name="description" content="给 12—15 岁读者写的通识读物，四十二册，全部图版手写内联 SVG。">
<style>
  :root{
    --paper:#f6f2e8; --ink:#1b1a17; --ink2:#4a463f; --ink3:#8a8478;
    --red:#a84b2f; --teal:#1f4b57; --gold:#b8912f; --line:#d8d0bd;
    --serif:"Songti SC","Noto Serif SC","Source Han Serif SC",Georgia,serif;
    --sans:"PingFang SC","Noto Sans SC","Hiragino Sans GB",system-ui,sans-serif;
  }
  @media (prefers-color-scheme:dark){
    :root{ --paper:#14130f; --ink:#ece7db; --ink2:#b8b2a5; --ink3:#918a7c; --line:#3a362e;
           --red:#d4765a; --teal:#5da3b0; --gold:#d9b455; }
  }
  *{box-sizing:border-box;margin:0;padding:0}
  html{scroll-behavior:smooth}
  body{background:var(--paper);color:var(--ink);font-family:var(--sans);line-height:1.75;
       -webkit-font-smoothing:antialiased}
  .wrap{max-width:1120px;margin:0 auto;padding:0 24px}
  header{padding:72px 0 44px;border-bottom:1px solid var(--line);position:relative;overflow:hidden}
  header .deco{position:absolute;right:0;top:36px;opacity:.12;pointer-events:none}
  .kicker{font-size:12px;letter-spacing:.28em;color:var(--red);font-weight:700;margin-bottom:18px}
  h1{font-family:var(--serif);font-size:clamp(34px,6vw,58px);line-height:1.25;letter-spacing:.02em;font-weight:600}
  h1 small{display:block;font-family:var(--sans);font-size:15px;letter-spacing:.06em;color:var(--ink2);
           font-weight:400;margin-top:14px}
  .stats{display:flex;flex-wrap:wrap;gap:0;margin-top:38px;border-top:1px solid var(--line);padding-top:22px}
  .stat{padding-right:36px;margin-right:36px;border-right:1px solid var(--line)}
  .stat:last-child{border-right:0}
  .stat b{font-family:var(--serif);font-size:30px;display:block;line-height:1.2}
  .stat span{font-size:12px;color:var(--ink3);letter-spacing:.1em}
  section{padding:54px 0 10px}
  .sec-head{display:flex;align-items:baseline;gap:16px;margin-bottom:28px}
  .sec-head h2{font-family:var(--serif);font-size:26px;font-weight:600}
  .sec-head p{font-size:13px;color:var(--ink3)}
  .grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px}
  a.card{position:relative;display:flex;flex-direction:column;gap:8px;padding:24px 24px 20px;
         border:1px solid var(--line);border-radius:3px;background:transparent;color:inherit;
         text-decoration:none;transition:transform .18s ease,border-color .18s ease,box-shadow .18s ease}
  a.card:hover{transform:translateY(-3px);border-color:var(--red);box-shadow:0 8px 22px rgba(0,0,0,.06)}
  a.card:focus-visible{outline:2px solid var(--red);outline-offset:2px}
  .num{position:absolute;top:20px;right:22px;font-family:var(--serif);font-size:34px;color:var(--line);line-height:1}
  .vol{font-size:12px;letter-spacing:.14em;color:var(--red);font-weight:700}
  .ttl{font-family:var(--serif);font-size:20px;line-height:1.45;font-weight:600;padding-right:40px}
  .thm{font-size:13px;color:var(--ink2)}
  .clue{font-size:12px;color:var(--ink3);margin-top:2px}
  .go{margin-top:16px;font-size:12px;color:var(--teal);letter-spacing:.06em}
  .go b{font-size:15px;margin-left:4px}
  a.xcard{display:flex;flex-direction:column;gap:7px;padding:22px 24px 20px;border:1px solid var(--line);
          border-left:3px solid var(--teal);border-radius:3px;color:inherit;text-decoration:none;
          transition:transform .18s ease,border-color .18s ease,box-shadow .18s ease}
  a.xcard:hover{transform:translateY(-3px);border-color:var(--teal);box-shadow:0 8px 22px rgba(0,0,0,.06)}
  a.xcard:focus-visible{outline:2px solid var(--teal);outline-offset:2px}
  .xk{font-size:11px;letter-spacing:.18em;color:var(--teal);font-weight:700}
  .xt{font-family:var(--serif);font-size:18px;font-weight:600;line-height:1.4}
  .xd{font-size:12.5px;color:var(--ink2);line-height:1.65}
  footer{margin-top:70px;border-top:1px solid var(--line);padding:28px 0 60px;
         font-size:12px;color:var(--ink3);display:flex;flex-wrap:wrap;gap:12px;justify-content:space-between}
  footer a{color:var(--teal)}
  @media (max-width:640px){header{padding-top:48px}header .deco{display:none}.stat{padding-right:20px;margin-right:20px}}
</style>
</head>
<body>
<div class="wrap">
  <header>
    <svg class="deco" width="220" height="150" viewBox="0 0 220 150" aria-hidden="true">
      <g fill="none" stroke="currentColor" stroke-width="2">
        <rect x="10" y="55" width="26" height="90"/><rect x="40" y="35" width="26" height="110"/>
        <rect x="70" y="48" width="26" height="97"/><rect x="100" y="20" width="26" height="125"/>
        <rect x="130" y="60" width="26" height="85"/><rect x="160" y="42" width="26" height="103"/>
      </g>
    </svg>
    <div class="kicker">KKBOOKS · 通识书稿</div>
    <h1>给好奇心的一份书单<small>四十二册通识读物 · 分六辑 · 面向 12—15 岁 · 每册可单独打开阅读</small></h1>
    <div class="stats">
      <div class="stat"><b>42</b><span>册</span></div>
      <div class="stat"><b>116.6 万</b><span>字</span></div>
      <div class="stat"><b>1,519</b><span>张图版</span></div>
      <div class="stat"><b>1,309</b><span>张人物卡</span></div>
      <div class="stat"><b>5,326</b><span>页</span></div>
    </div>
  </header>

  <section>
    <div class="sec-head"><h2>第一辑 · 五卷</h2><p>从人走向世界 —— 观察、归类与换尺度</p></div>
    <div class="grid">
@@CARDS1@@
    </div>
  </section>

  <section>
    <div class="sec-head"><h2>第二辑 · 八册</h2><p>三块基石 —— 数学「会证 / 会看 / 会数会猜」，物理与化学</p></div>
    <div class="grid">
@@CARDS2@@
    </div>
  </section>

  <section>
    <div class="sec-head"><h2>第三辑 · 八册</h2><p>人怎么一起活 —— 记住过去、集体决定、国际秩序、判定对错、保障权利</p></div>
    <div class="grid">
@@CARDS3@@
    </div>
  </section>

  <section>
    <div class="sec-head"><h2>第四辑 · 七册</h2><p>机制怎么造出来 —— 金融、计算机、人工智能，先看清机制再决定信多少</p></div>
    <div class="grid">
@@CARDS4@@
    </div>
  </section>

  <section>
    <div class="sec-head"><h2>第五辑 · 六册</h2><p>意义怎么长出来 —— 语言、艺术、音乐，按历史沿革讲，不排名</p></div>
    <div class="grid">
@@CARDS5@@
    </div>
  </section>

  <section>
    <div class="sec-head"><h2>第六辑 · 八册</h2><p>秩序怎么长出来 —— 地理、统计、社会、管理各上下，八册全交付</p></div>
    <div class="grid">
@@CARDS6@@
    </div>
  </section>
@@EXTRAS@@

  <footer>
    <span>四十二册互相独立，任何一册都能单独读。正文单文件 HTML · 内联 SVG · 零外链 · 零 JS。</span>
    <span>作者 kimmking · build @@BUILD_DATE@@ · <a href="https://github.com/kimmking/kkbooks">github.com/kimmking/kkbooks</a></span>
  </footer>
</div>
</body>
</html>
"""

if __name__ == "__main__":
    build()
