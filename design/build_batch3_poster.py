# -*- coding: utf-8 -*-
"""build_batch3_poster.py — 第三批（历史/政治/法律）竖版主视觉海报。

与 build_posters.py 的 16:9 系列海报不同，这张是单独的竖版宣传图：
  design/poster-batch3.html   单文件 HTML（内联 CSS / 内联 SVG / 零外链 / 零 JS）
  design/poster-batch3.png    2× PNG（2480×3508）
  design/poster-batch3.pdf    A4 竖版打印稿

用法：python3 design/build_batch3_poster.py [--png] [--pdf]
数据全部内联在 BOOKS / REDLINES / TOTAL 里，不依赖 src/ 树。
"""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
W, H = 1240, 1754  # A4 竖版比例 1 : 1.414

BOOKS = [
    dict(no="Ⅰ", subject="历史", title="你怎么知道唐朝发生过什么？",
         q="凭什么说你记得对", lines=["证据", "叙事", "边界"],
         close="不知道，就说不知道", w="28,542", fig="36", card="30", page="136",
         col="red"),
    dict(no="Ⅱ", subject="政治", title="为什么总要有人说了算？",
         q="凭什么你说了算", lines=["权力", "正当", "代价"],
         close="不给「应该」，只给「代价」", w="28,265", fig="36", card="30", page="130",
         col="teal"),
    dict(no="Ⅲ", subject="法律", title="凭什么这样判？",
         q="凭什么这样判", lines=["规则", "理由", "程序"],
         close="不给「好人」，给「可预期」", w="32,999", fig="36", card="30", page="134",
         col="gold"),
]

REDLINES = [
    ("历史", "不知道就说不知道", "凡推断必标「推测」并给出依据，不许「据说」当证据。"),
    ("政治", "只写机制与代价，不表态", "当代制度一律抽象成 A / B / C，不落国名。"),
    ("法律", "不提供法律意见", "不评在审案件、不引未生效条文，案例标为历史案例。"),
]

TOTAL = [("89,806", "字"), ("108", "图"), ("90", "卡"), ("400", "页")]

CSS = r"""
:root{
  --paper:#f6f2e8; --ink:#1b1a17; --ink2:#4a463f; --ink3:#8a8478; --line:#d8d0bd;
  --red:#a84b2f; --teal:#1f4b57; --gold:#b8912f;
  --serif:"Songti SC","Noto Serif SC","Source Han Serif SC",Georgia,serif;
  --sans:"PingFang SC","Noto Sans SC","Hiragino Sans GB",system-ui,sans-serif;
}
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#e2ddcf}
.poster{position:relative;width:1240px;height:1754px;background:var(--paper);color:var(--ink);
        font-family:var(--sans);overflow:hidden}
.poster::after{content:"";position:absolute;inset:0;pointer-events:none;
  background:radial-gradient(120% 80% at 88% 0%,rgba(0,0,0,.03),transparent 55%),
             radial-gradient(100% 70% at 0% 100%,rgba(0,0,0,.02),transparent 60%)}
.band{position:absolute;left:0;top:0;height:10px;width:100%;display:flex}
.band i{flex:1}
.band .r{background:var(--red)}.band .t{background:var(--teal)}.band .g{background:var(--gold)}
.sheet{position:absolute;inset:76px 76px 70px;display:flex;flex-direction:column}
.eyebrow{font-size:14px;letter-spacing:.32em;font-weight:700;color:var(--red)}
.serif{font-family:var(--serif)}
.hero{display:flex;justify-content:space-between;align-items:flex-start;margin-top:26px}
.hero h1{font-family:var(--serif);font-size:112px;line-height:1.02;font-weight:600;letter-spacing:.01em}
.hero .side{text-align:right;padding-top:20px}
.hero .side .n{font-family:var(--serif);font-size:110px;line-height:.85;color:var(--line)}
.hero .side .cap{font-size:15px;color:var(--ink3);line-height:1.7;margin-top:8px}
.deck{font-size:18px;color:var(--ink2);margin-top:16px;letter-spacing:.05em}
.rule{height:1.5px;background:var(--ink);margin-top:28px}
.sig{display:flex;align-items:center;gap:22px;margin-top:18px}
.sig .dot{width:11px;height:11px;border-radius:50%;display:inline-block;flex:none}
.sig .q{font-family:var(--serif);font-size:21px;color:var(--ink);white-space:nowrap}
.sig .sep{width:22px;height:1px;background:var(--line)}
.diagram{margin:28px 0 4px;height:270px}
.books{display:flex;gap:18px;margin-top:14px}
.bk{flex:1;border:1px solid var(--line);border-top-width:5px;padding:20px 20px 18px;
    display:flex;flex-direction:column;min-width:0;background:rgba(255,255,255,.24)}
.bk .no{font-family:var(--serif);font-size:32px;line-height:1;color:var(--line)}
.bk .sub{font-size:15px;letter-spacing:.18em;font-weight:700;margin-top:10px}
.bk .ttl{font-family:var(--serif);font-size:18.5px;font-weight:600;line-height:1.4;margin-top:8px}
.bk .ask{font-size:15px;color:var(--ink2);margin-top:12px;padding-bottom:12px;border-bottom:1px dashed var(--line)}
.bk .threads{display:flex;flex-wrap:wrap;gap:6px;margin-top:10px}
.bk .chip{font-size:12px;color:var(--ink2);border:1px solid var(--line);padding:3px 8px}
.bk .close{font-family:var(--serif);font-size:17px;font-weight:600;margin-top:auto;padding-top:14px;line-height:1.5}
.bk .data{font-size:11px;color:var(--ink3);margin-top:12px;border-top:1px solid var(--line);padding-top:10px}
.c-red{color:var(--red)}.c-teal{color:var(--teal)}.c-gold{color:var(--gold)}
.bg-red{border-top-color:var(--red)}.bg-teal{border-top-color:var(--teal)}.bg-gold{border-top-color:var(--gold)}
.d-red{background:var(--red)}.d-teal{background:var(--teal)}.d-gold{background:var(--gold)}
.lines{margin-top:30px;border-top:1px solid var(--ink);padding-top:16px}
.lines h2{font-family:var(--serif);font-size:19px;font-weight:600;margin-bottom:10px}
.lrow{display:grid;grid-template-columns:70px 260px 1fr;gap:12px;align-items:baseline;
      padding:8px 0;border-top:1px solid var(--line);font-size:12.5px}
.lrow b{font-size:13px}
.lrow .t{color:var(--ink2);font-weight:600}
.lrow .d{color:var(--ink3);line-height:1.5}
.footspace{flex:1;min-height:14px}
.totalbar{border-top:1.5px solid var(--ink);border-bottom:1px solid var(--line);
          padding:16px 0;display:flex;gap:0}
.totalbar .stat{flex:1;display:flex;flex-direction:column;gap:2px}
.totalbar .stat b{font-family:var(--serif);font-size:34px;font-weight:600;line-height:1}
.totalbar .stat span{font-size:12px;color:var(--ink3);letter-spacing:.12em}
.bottom{display:flex;justify-content:space-between;align-items:flex-end;margin-top:18px;
        font-size:12px;color:var(--ink3)}
.bottom b{font-family:var(--serif);color:var(--ink);font-size:15px}
@page{size:A4 portrait;margin:0}
@media print{html,body{background:#fff}.poster{width:210mm;height:297mm}}
"""


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def diagram_svg():
    """手写内联 SVG：三环汇于一问，三册是同一句话的三个问法。"""
    return """<svg viewBox="0 0 1088 270" width="100%" height="270" aria-hidden="true">
  <g fill="none" stroke="#d8d0bd" stroke-width="1.2">
    <circle cx="544" cy="135" r="118"/>
    <circle cx="544" cy="135" r="88" stroke-dasharray="5 6"/>
  </g>
  <g stroke-width="2" fill="none">
    <path d="M120 52 C300 52 380 100 456 124" stroke="#a84b2f"/>
    <path d="M120 218 C300 218 380 170 456 146" stroke="#1f4b57"/>
    <path d="M968 135 C790 135 710 135 632 135" stroke="#b8912f"/>
  </g>
  <g font-family="Songti SC,Noto Serif SC,serif" text-anchor="middle">
    <text x="544" y="158" font-size="76" font-weight="600" fill="#1b1a17">凭什么？</text>
    <text x="112" y="57" font-size="17" fill="#a84b2f">记得对</text>
    <text x="112" y="223" font-size="17" fill="#1f4b57">说了算</text>
    <text x="976" y="129" font-size="17" fill="#b8912f">这样判</text>
  </g>
  <g font-family="PingFang SC,Noto Sans SC,sans-serif" font-size="13" fill="#8a8478" text-anchor="middle">
    <text x="300" y="252">同一句话的三个问法</text>
    <text x="790" y="252">把结论拆成理由，把理由摊开给人看</text>
  </g>
</svg>"""


def build_html():
    books = []
    for b in BOOKS:
        chips = "".join('<span class="chip">%s</span>' % esc(x) for x in b["lines"])
        books.append("""
      <div class="bk bg-%s">
        <div class="no">%s</div>
        <div class="sub c-%s">%s</div>
        <div class="ttl">《%s》</div>
        <div class="ask">问：%s</div>
        <div class="threads">%s</div>
        <div class="close c-%s">%s</div>
        <div class="data">%s 字 · %s 图 · %s 卡 · %s 页</div>
      </div>""" % (b["col"], b["no"], b["col"], esc(b["subject"]), esc(b["title"]),
                   esc(b["q"]), chips, b["col"], esc(b["close"]),
                   b["w"], b["fig"], b["card"], b["page"]))

    sig = []
    for i, b in enumerate(BOOKS):
        sig.append('<span class="dot d-%s"></span><span class="q">%s</span>' % (b["col"], esc(b["q"])))
        if i < len(BOOKS) - 1:
            sig.append('<span class="sep"></span>')
    sig_html = "\n".join(sig)

    rows = []
    for tag, tl, desc in REDLINES:
        rows.append('<div class="lrow"><b class="c-%s">%s</b><span class="t">%s</span><span class="d">%s</span></div>'
                    % ({"历史": "red", "政治": "teal", "法律": "gold"}[tag], esc(tag), esc(tl), esc(desc)))

    stats = "".join('<div class="stat"><b>%s</b><span>%s</span></div>' % (v, esc(l)) for v, l in TOTAL)

    body = """
    <div class="band"><i class="r"></i><i class="t"></i><i class="g"></i></div>
    <div class="sheet">
      <div class="eyebrow">KKBOOKS　·　第三批 · 三册</div>
      <div class="hero">
        <h1>人怎么<br>一起活</h1>
        <div class="side"><div class="n">3</div><div class="cap">册　·　八章各一<br>二十四条常见误解</div></div>
      </div>
      <div class="deck">历史 · 政治 · 法律 —— 记住过去，分配权力，判定对错</div>
      <div class="rule"></div>
      <div class="sig">@@SIG@@</div>
      <div class="diagram">@@DIAGRAM@@</div>
      <div class="books">@@BOOKS@@</div>
      <div class="lines">
        <h2>三条红线</h2>
        @@ROWS@@
      </div>
      <div class="footspace"></div>
      <div class="totalbar">@@STATS@@</div>
      <div class="bottom">
        <span><b>kkbooks</b>　第三批 · 人怎么一起活 · 全本完成</span>
        <span>kimmking.cn/kkbooks</span>
      </div>
    </div>"""
    body = (body.replace("@@SIG@@", sig_html)
                .replace("@@DIAGRAM@@", diagram_svg())
                .replace("@@BOOKS@@", "\n".join(books))
                .replace("@@ROWS@@", "\n".join(rows))
                .replace("@@STATS@@", stats))
    return ("<!DOCTYPE html><html lang=\"zh-CN\"><head><meta charset=\"utf-8\">"
            "<meta name=\"viewport\" content=\"width=device-width,initial-scale=1.0\">"
            "<title>kkbooks · 第三批 · 人怎么一起活 · 海报</title>"
            "<style>%s</style></head><body><div class=\"poster\">%s</div></body></html>" % (CSS, body))


def export_png(path):
    if not os.path.exists(CHROME):
        print("跳过 PNG：未找到 Chrome")
        return
    try:
        from PIL import Image
    except ImportError:
        Image = None
    png = path.replace(".html", ".png")
    # headless CSS 视口比 --window-size 矮约 88px：先渲染高一点再裁到 2× 精确尺寸
    subprocess.run([CHROME, "--headless=new", "--no-sandbox", "--disable-gpu",
                    "--disable-dev-shm-usage", "--hide-scrollbars", "--no-proxy-server",
                    "--force-device-scale-factor=2", "--virtual-time-budget=6000",
                    "--window-size=%d,%d" % (W, H + 200), "--screenshot=" + png,
                    "file://" + path], capture_output=True, check=False)
    if os.path.exists(png) and Image:
        im = Image.open(png)
        im.crop((0, 0, W * 2, H * 2)).save(png)
    if os.path.exists(png):
        print("built %s  %.0f KB" % (png, os.path.getsize(png) / 1024))


def export_pdf(path):
    if not os.path.exists(CHROME):
        print("跳过 PDF：未找到 Chrome")
        return
    pdf = path.replace(".html", ".pdf")
    subprocess.run([CHROME, "--headless=new", "--no-sandbox", "--disable-gpu",
                    "--no-proxy-server", "--no-pdf-header-footer",
                    "--print-to-pdf=" + pdf, "file://" + path],
                   capture_output=True, check=False)
    if os.path.exists(pdf):
        print("built %s  %.0f KB" % (pdf, os.path.getsize(pdf) / 1024))


def main():
    path = os.path.join(ROOT, "poster-batch3.html")
    with open(path, "w", encoding="utf-8") as f:
        f.write(build_html())
    print("built %s  %.1f KB" % (path, os.path.getsize(path) / 1024))
    if "--png" in sys.argv:
        export_png(path)
    if "--pdf" in sys.argv:
        export_pdf(path)


if __name__ == "__main__":
    main()
