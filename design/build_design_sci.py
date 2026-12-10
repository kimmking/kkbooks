# -*- coding: utf-8 -*-
"""
build_design_sci.py — 数理化三辑设计文档构建：Markdown（design/数理化八册设计方案.md）→ 单文件 HTML
无第三方依赖。Markdown 解析器直接复用 build_design.py 的子集（只改路径与插图）。
"""
import os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_design as _bd  # noqa: E402

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "数理化八册设计方案.md")
OUT = os.path.join(ROOT, "数理化八册设计方案.html")

SERIF = "Songti SC,Noto Serif SC,serif"
SANS = "PingFang SC,Noto Sans SC,sans-serif"
PAPER = "#f6f2e8"
INK = "#1b1a17"
INK3 = "#8a8478"
LINE = "#d8d0bd"
RED = "#a84b2f"
TEAL = "#1f4b57"
GOLD = "#b8912f"

SVGS = {}

# ---------------------------------------------------------------- 图一：八本 × 三线索
ROWS = [
    ("卷六 · 数学上", "《1+1 为什么等于 2？》", "确定 · 4 5 6", "构造 · 1 2 3", "无穷 · 7 8"),
    ("卷七 · 数学中", "《为什么肥皂泡总是圆的？》", "空间 · 1 2 3", "结构 · 4 6 7", "不可能 · 5 8"),
    ("卷八 · 数学下", "《抓几张牌，才能保证有一对？》", "数清 · 2 3", "猜准 · 6 7", "四把刀 · 1 4 5 8"),
    ("卷九 · 物理上", "《重的先落地，还是轻的？》", "守恒 · 3 4 5", "对称 · 2 6 7", "边界 · 1 8"),
    ("卷十 · 物理中", "《时间为什么只朝一个方向走？》", "方向 · 2 4", "统计 · 1 3 5 6", "涌现 · 7 8"),
    ("卷十一 · 物理下", "《看一眼，它就变了？》", "一份一份 · 1 2 3", "概率 · 5 6 7", "测量 · 4 7 8"),
    ("卷十二 · 化学上", "《钻石为什么能划玻璃？》", "电子 · 1 2 3", "形状 · 4 5 6", "尺度 · 7 8"),
    ("卷十三 · 化学下", "《铁锈是从哪儿长出来的？》", "能量 · 1 5 6", "速率 · 2 3 7", "平衡 · 4 8"),
]

_ov = []
_ov.append('<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="720" viewBox="0 0 1100 720" role="img" aria-label="八本新册与三条线索的对应关系">')
_ov.append('<rect width="1100" height="720" fill="%s"/>' % PAPER)
_ov.append('<text x="40" y="44" font-family="%s" font-size="19" font-weight="600" fill="%s">八本新册，三套骨架</text>' % (SERIF, INK))
_ov.append('<text x="40" y="66" font-family="%s" font-size="12" fill="%s">每一行是一本；三条色带说明这本书的三条线索各带哪几章。骨架与旧五卷完全一样，只是走法不同。</text>' % (SANS, INK3))
_ov.append('<line x1="40" y1="82" x2="1060" y2="82" stroke="%s"/>' % LINE)
_ov.append('<text x="40" y="106" font-family="%s" font-size="11" fill="#a09a8c">第一辑（已完成五卷）：哲学 · 心理学 · 经济学 · 生物学 · 天文学 —— 各 8 章 · 约 3.2 万字 · 36 图 · 140 页</text>' % SANS)
_ov.append('<line x1="40" y1="120" x2="1060" y2="120" stroke="%s"/>' % LINE)
_ov.append('<g font-family="%s" font-size="10" fill="#a09a8c" letter-spacing=".1em">' % SANS)
_ov.append('<text x="40" y="146">册 / 书名</text>')
_ov.append('<text x="530" y="146" text-anchor="middle">第一条线</text>')
_ov.append('<text x="736" y="146" text-anchor="middle">第二条线</text>')
_ov.append('<text x="951" y="146" text-anchor="middle">第三条线</text>')
_ov.append('</g>')
_ov.append('<line x1="40" y1="156" x2="1060" y2="156" stroke="%s"/>' % LINE)

for i, (vol, title, b1, b2, b3) in enumerate(ROWS):
    y = 168 + i * 60
    _ov.append('<text x="40" y="%d" font-family="%s" font-size="10" fill="%s" letter-spacing=".08em">%s</text>'
               % (y + 20, SANS, INK3, vol))
    _ov.append('<text x="40" y="%d" font-family="%s" font-size="12.5" fill="%s">%s</text>'
               % (y + 40, SERIF, INK, title))
    for x, w, col, txt in ((430, 200, RED, b1), (636, 200, TEAL, b2), (842, 218, GOLD, b3)):
        _ov.append('<rect x="%d" y="%d" width="%d" height="32" fill="%s"/>' % (x, y + 8, w, col))
        _ov.append('<text x="%d" y="%d" font-family="%s" font-size="10.5" fill="%s" text-anchor="middle">%s</text>'
                   % (x + w // 2, y + 29, SANS, PAPER, txt))
_ov.append('<line x1="40" y1="668" x2="1060" y2="668" stroke="%s"/>' % LINE)
_ov.append('<text x="40" y="692" font-family="%s" font-size="12" fill="#3b352c">八本合计 25.6 万字 · 288 图 · 249 张人物卡 · 约 1,120 页。</text>' % SANS)
_ov.append('<text x="40" y="710" font-family="%s" font-size="11" fill="%s">字数口径与旧五卷同一把尺子：正文 md 的汉字数减去图注的汉字。色带里的数字是章号。</text>' % (SANS, INK3))
_ov.append('</svg>')
SVGS["overview"] = "".join(_ov)

# ---------------------------------------------------------------- 图二：三块基石
BANDS = [
    (118, "化学 · 2 本", "从一颗原子到一块芯片",
     [("卷十二 · 化学上", "《钻石为什么能划玻璃？》", "结构：原子 · 电子层 · 键 · 形状 · 材料", 300),
      ("卷十三 · 化学下", "《铁锈是从哪儿长出来的？》", "变化：能量 · 速率 · 平衡 · 规模", 300)]),
    (264, "物理 · 3 本", "从斜面到量子",
     [("卷九 · 物理上", "《重的先落地，还是轻的？》", "", 210),
      ("卷十 · 物理中", "《时间为什么只朝一个方向走？》", "", 210),
      ("卷十一 · 物理下", "《看一眼，它就变了？》", "", 210)]),
    (410, "数学 · 3 本", "不依赖任何现象",
     [("卷六 · 数学上", "《1+1 为什么等于 2？》", "", 210),
      ("卷七 · 数学中", "《为什么肥皂泡总是圆的？》", "", 210),
      ("卷八 · 数学下", "《抓几张牌，才能保证有一对？》", "", 210)]),
]

_st = []
_st.append('<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="590" viewBox="0 0 1100 590" role="img" aria-label="三块基石的依赖关系">')
_st.append('<rect width="1100" height="590" fill="%s"/>' % PAPER)
_st.append('<text x="40" y="44" font-family="%s" font-size="19" font-weight="600" fill="%s">三块基石，谁垫在谁下面</text>' % (SERIF, INK))
_st.append('<text x="40" y="66" font-family="%s" font-size="12" fill="%s">数学不依赖任何现象；物理靠数学（对称、概率）；化学靠物理（电子、能量、量子）。右边箭头写的是「借上去的东西」。</text>' % (SANS, INK3))
_st.append('<line x1="40" y1="82" x2="1060" y2="82" stroke="%s"/>' % LINE)
_st.append('<text x="40" y="104" font-family="%s" font-size="11" fill="#a09a8c">第一辑（已完成）：哲学 · 心理学 · 经济学 · 生物学 · 天文学 —— 各自借用了其中某一层</text>' % SANS)

for y, name, sub, cards in BANDS:
    _st.append('<rect x="44" y="%d" width="960" height="100" fill="#f1ece0" stroke="%s"/>' % (y, LINE))
    _st.append('<text x="70" y="%d" font-family="%s" font-size="17" fill="%s">%s</text>' % (y + 38, SERIF, INK, name))
    _st.append('<text x="70" y="%d" font-family="%s" font-size="10" fill="%s">%s</text>' % (y + 58, SANS, INK3, sub))
    x = 300
    for vol, t, s, w in cards:
        _st.append('<rect x="%d" y="%d" width="%d" height="60" fill="%s" stroke="%s"/>' % (x, y + 20, w, PAPER, LINE))
        _st.append('<text x="%d" y="%d" font-family="%s" font-size="9" fill="%s" letter-spacing=".06em">%s</text>'
                   % (x + 13, y + 40, SANS, INK3, vol))
        _st.append('<text x="%d" y="%d" font-family="%s" font-size="%s" fill="%s">%s</text>'
                   % (x + 13, y + 59, SERIF, "12.5" if w >= 300 else "11", INK, t))
        if s:
            _st.append('<text x="%d" y="%d" font-family="%s" font-size="9" fill="%s">%s</text>'
                       % (x + 13, y + 74, SANS, INK3, s))
        x += w + 16

# 层间箭头（右侧）：化学 ← 物理，物理 ← 数学
for y_from, y_to, lab in ((260, 222, "电子 · 能量 · 量子"), (406, 368, "对称 · 概率 · 无穷")):
    _st.append('<line x1="1026" y1="%d" x2="1026" y2="%d" stroke="%s" stroke-width="1.6"/>' % (y_from, y_to + 8, INK))
    _st.append('<path d="M1026 %d l-5 9 h10 z" fill="%s"/>' % (y_to, INK))
    _st.append('<text x="1000" y="%d" font-family="%s" font-size="10.5" fill="%s" text-anchor="end">借用：%s</text>'
               % (y_from - 6, SANS, "#3b352c", lab))

_st.append('<line x1="40" y1="532" x2="1060" y2="532" stroke="%s"/>' % LINE)
_st.append('<text x="40" y="556" font-family="%s" font-size="11" fill="%s">数学三本内部也有依赖：中卷第六章的「变换下不变」，就是物理上卷第六章诺特定理的前身。</text>' % (SANS, INK3))
_st.append('<text x="40" y="574" font-family="%s" font-size="11" fill="%s">化学也直接借数学（计数、比例），这一层是跳着借的——图上不画线，写在正文里。</text>' % (SANS, INK3))
_st.append('</svg>')
SVGS["stack"] = "".join(_st)

_bd.SVGS.clear()
_bd.SVGS.update(SVGS)
_bd.FIG_CAP.clear()

TPL = """<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8">
<title>{{TITLE}}</title>
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<style>
  :root{--paper:#f6f2e8;--ink:#1b1a17;--ink2:#4a453b;--ink3:#8a8478;--line:#d8d0bd;
        --red:#a84b2f;--teal:#1f4b57;--gold:#b8912f;
        --serif:"Songti SC","Noto Serif SC","Source Han Serif SC",Georgia,serif;
        --sans:"PingFang SC","Noto Sans SC","Hiragino Sans GB",system-ui,sans-serif;}
  @media (prefers-color-scheme:dark){
    :root{--paper:#14130f;--ink:#ece7db;--ink2:#b8b2a5;--ink3:#918a7c;--line:#3a362e;
          --red:#d4765a;--teal:#5da3b0;--gold:#d9b455;}
  }
  *{box-sizing:border-box;margin:0;padding:0}
  html{scroll-behavior:smooth}
  body{background:var(--paper);color:var(--ink);font-family:var(--sans);
       font-size:16px;line-height:1.9;-webkit-font-smoothing:antialiased}
  .shell{display:grid;grid-template-columns:250px 1fr;max-width:1320px;margin:0 auto}
  aside{position:sticky;top:0;height:100vh;overflow-y:auto;padding:34px 18px 60px 26px;
        border-right:1px solid var(--line);font-size:12.5px}
  aside .bk{font-family:var(--serif);font-size:14.5px;line-height:1.5;letter-spacing:.04em}
  aside .bk small{display:block;font-size:10.5px;color:var(--ink3);letter-spacing:.16em;margin-top:5px}
  aside ol{list-style:none;margin-top:20px}
  aside li{margin-bottom:7px}
  aside a{color:var(--ink2);text-decoration:none;display:block;padding-left:11px;
          border-left:2px solid transparent;line-height:1.5}
  aside a:hover{color:var(--ink)}
  aside a.sub{padding-left:22px;font-size:11.5px;color:var(--ink3);letter-spacing:-.01em}
  main{padding:0 34px}
  .wrap{max-width:960px;margin:0 auto;padding:40px 0 90px}
  h1{font-family:var(--serif);font-size:31px;line-height:1.35;letter-spacing:-.01em;
     margin:8px 0 22px;padding-bottom:16px;border-bottom:2px solid var(--ink)}
  h2{font-family:var(--serif);font-size:23px;line-height:1.4;margin:52px 0 16px;
     padding-top:14px;border-top:1px solid var(--line)}
  h3{font-family:var(--serif);font-size:17.5px;line-height:1.5;margin:30px 0 12px;color:var(--ink)}
  h3::before{content:"·";color:var(--red);margin-right:8px;font-weight:700}
  p{margin-bottom:14px;max-width:860px}
  .drop::first-letter{font-weight:700;color:var(--red);font-size:1.06em}
  strong{font-weight:600}
  em{font-style:normal;border-bottom:1px solid var(--red);padding-bottom:1px}
  ul,ol{margin:8px 0 18px;padding-left:1.4em;max-width:860px}
  li{margin-bottom:6px}
  code{font-family:"SF Mono",Menlo,monospace;font-size:13px;background:rgba(120,110,90,.14);
       padding:1px 5px;border-radius:3px}
  hr{border:0;border-top:1px solid var(--line);margin:38px 0}
  table{width:100%;border-collapse:collapse;margin:22px 0;font-size:13.5px;line-height:1.62}
  th,td{border-bottom:1px solid var(--line);padding:8px 10px;text-align:left;vertical-align:top}
  th{font-family:var(--serif);font-weight:600;font-size:14px;border-bottom:2px solid var(--ink)}
  td:first-child{white-space:normal;font-weight:600}
  blockquote{margin:20px 0;padding:12px 18px;border-left:3px solid var(--gold);
             background:rgba(184,145,47,.07);color:var(--ink2);font-size:14.5px}
  figure.plate{margin:30px 0;background:#f6f2e8;border:1px solid var(--line)}
  figure.plate svg{display:block;width:100%;height:auto}
  figcaption{font-size:12.5px;color:var(--ink3);padding:9px 14px 11px;line-height:1.7;
             border-top:1px solid var(--line);background:rgba(246,242,232,.02)}
  @media (max-width:900px){.shell{grid-template-columns:1fr}aside{position:static;height:auto;
    border-right:0;border-bottom:1px solid var(--line)}main{padding:0 20px}
    table{font-size:12px}th,td{padding:6px 7px}}
  @media print{aside{display:none}.shell{display:block}main{padding:0}.wrap{padding:0}
    h2{break-before:page}figure.plate{break-inside:avoid}}
</style></head>
<body><div class="shell">
<aside><div class="bk">数理化三辑设计方案<small>卷六 — 卷十三 · 八本</small></div>
{{TOC}}</aside>
<main><div class="wrap">
<h1>数理化三辑设计方案</h1>
{{CONTENT}}
</div></main></div></body></html>
"""


def main():
    md = open(SRC, encoding="utf-8").read()
    body = re.sub(r"^#\s+.*\n", "", md, count=1)
    content = _bd.blocks(body.split("\n"))
    out = (TPL.replace("{{TITLE}}", "数理化三辑设计方案 · 卷六至卷十三")
              .replace("{{TOC}}", _bd.build_toc(body))
              .replace("{{CONTENT}}", content))
    open(OUT, "w", encoding="utf-8").write(out)
    print("built %s  %.1f KB" % (OUT, len(out.encode("utf-8")) / 1024))


if __name__ == "__main__":
    main()
