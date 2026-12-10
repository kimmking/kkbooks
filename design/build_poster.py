# -*- coding: utf-8 -*-
"""
build_poster.py — kkbooks 五卷通识绘本 · 一页海报

数据驱动生成一张手写内联 SVG（A3 竖版），再包成单文件 HTML。
零外链、零 JS、零位图。所有数字来自五卷交付终值，不手抄。

用法：
  python3 design/build_poster.py            # 生成 design/poster.html + poster.svg
  python3 design/build_poster.py --pdf      # 再用本机 Chrome 出 poster.pdf + poster.png
"""
import os, sys, subprocess

ROOT = os.path.dirname(os.path.abspath(__file__))
HTML = os.path.join(ROOT, "poster.html")
SVG  = os.path.join(ROOT, "poster.svg")
PDF  = os.path.join(ROOT, "poster.pdf")
PNG  = os.path.join(ROOT, "poster.png")

W, H = 1190, 1684                      # A3 竖版 297×420mm 的比例
PAPER, INK, INK2, INK3, LINE = "#f6f2e8", "#1b1a17", "#4a453b", "#8a8478", "#d8d0bd"
RED, TEAL, GOLD = "#a84b2f", "#1f4b57", "#b8912f"
SERIF = "'Songti SC','Noto Serif SC','Source Han Serif SC',serif"
SANS  = "'PingFang SC','Noto Sans SC','Hiragino Sans GB',sans-serif"

# 五卷终值，与 design/五卷交付清单.md 的 §1 总表同源
VOLS = [
    dict(no="01", name="哲学", book="为什么世界是这样的？", q="世界有没有统一的原料？",
         lines=[("本体", RED), ("认识", TEAL), ("伦理", GOLD)],
         w="39,441", fig="39", card="45", page="170",
         tail="哲学是健身房，不是药房"),
    dict(no="02", name="心理学", book="你的脑子里住着谁？", q="我为什么是这样一个人？",
         lines=[("脑", TEAL), ("行为", RED), ("关系", GOLD)],
         w="33,555", fig="38", card="48", page="147",
         tail="心理学不是读心术"),
    dict(no="03", name="经济学", book="为什么东西不白给？", q="一块披萨，该怎么分？",
         lines=[("激励", RED), ("均衡", TEAL), ("时间", GOLD)],
         w="31,611", fig="36", card="31", page="138",
         tail="经济学不是算命"),
    dict(no="04", name="生物学", book="一克牙垢里有多少种生命？", q="你身上，谁的细胞更多？",
         lines=[("机制", TEAL), ("演化", RED), ("生态", GOLD)],
         w="29,242", fig="38", card="35", page="134",
         tail="生物学不给意义"),
    dict(no="05", name="天文学", book="我们在宇宙的哪个角落？", q="为什么我们不在中心，也没关系？",
         lines=[("尺度", RED), ("机制", TEAL), ("未知", GOLD)],
         w="34,605", fig="36", card="31", page="153",
         tail="天文学不负责安慰"),
]

TOTAL = [("168,454", "正文字数"), ("742", "PDF 页数"), ("187", "手写 SVG"),
         ("190", "人物卡"), ("55", "章")]
GENERAL = [
    "全部图版手写内联 SVG · 零外链 · 零 JS",
    "每卷：序章 + 八章 + 尾声 + 附录 · 三件套 html / md / pdf",
    "只读正文即完整 · 深水区追证据 · 灰字旁注可跳过",
]
FOOT = "github.com/kimmking/kkbooks  ·  给 12 — 15 岁的通识读物"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def txt(x, y, s, size=15, fill=INK, font=SANS, weight="400",
        anchor="start", spacing="0", extra=""):
    return ('<text x="%s" y="%s" font-family="%s" font-size="%s" fill="%s" '
            'font-weight="%s" text-anchor="%s" letter-spacing="%s" %s>%s</text>'
            % (x, y, font, size, fill, weight, anchor, spacing, extra, esc(s)))


def build_svg():
    p = []
    A = p.append
    A('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" '
      'role="img" aria-label="kkbooks 五卷通识绘本书系海报">' % (W, H))
    A('<title>kkbooks 五卷通识绘本</title>')
    A('<rect width="%d" height="%d" fill="%s"/>' % (W, H, PAPER))

    # 顶部三色带：对应三条线索
    cw = W / 3
    for i, c in enumerate((RED, TEAL, GOLD)):
        A('<rect x="%.1f" y="0" width="%.1f" height="16" fill="%s"/>' % (i * cw, cw, c))

    # 页眉 + 主标题
    A(txt(64, 78, "K K B O O K S   ·   通 识 绘 本 系 列", 15, RED, SANS, "600", spacing="3"))
    A(txt(64, 168, "给 12—15 岁的", 54, INK, SERIF, "600"))
    A(txt(64, 242, "五卷通识绘本", 76, INK, SERIF, "600", spacing="4"))
    A(txt(66, 284, "哲学  ·  心理学  ·  经济学  ·  生物学  ·  天文学",
          19, INK2, SANS, "400", spacing="1"))
    A('<line x1="64" y1="316" x2="%d" y2="316" stroke="%s" stroke-width="1.5"/>' % (W - 64, INK))

    # 五个总数字
    n = len(TOTAL)
    colw = (W - 128) / n
    for i, (val, label) in enumerate(TOTAL):
        x = 64 + i * colw
        A(txt(x, 382, val, 42, INK, SERIF, "600"))
        A(txt(x, 412, label, 14, INK3, SANS, "400"))
        if i:
            A('<line x1="%.1f" y1="342" x2="%.1f" y2="420" stroke="%s" stroke-width="1"/>'
              % (x - 20, x - 20, LINE))
    A('<line x1="64" y1="446" x2="%d" y2="446" stroke="%s" stroke-width="1"/>' % (W - 64, LINE))

    # 五卷卡片
    top, ch = 474, 200
    for i, v in enumerate(VOLS):
        y = top + i * ch
        if i:
            A('<line x1="64" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1"/>'
              % (y - 14, W - 64, y - 14, LINE))
        # 大卷号
        A(txt(64, y + 96, v["no"], 88, LINE, SERIF, "600"))
        A('<rect x="176" y="%d" width="4" height="150" fill="%s"/>' % (y + 14, v["lines"][0][1]))
        # 卷名 + 书名
        A(txt(200, y + 42, v["name"], 32, INK, SERIF, "600"))
        A(txt(324, y + 42, "《%s》" % v["book"], 21, INK2, SERIF, "400"))
        A(txt(200, y + 76, v["q"], 16, INK3, SANS, "400"))
        # 三线索小方块
        lx = 200
        for label, color in v["lines"]:
            A('<rect x="%d" y="%d" width="11" height="11" fill="%s"/>' % (lx, y + 96, color))
            A(txt(lx + 18, y + 106, label, 14, INK2, SANS, "500"))
            lx += 18 + len(label) * 17 + 26
        # 收束句
        A(txt(200, y + 145, "「%s」" % v["tail"], 17, v["lines"][0][1], SERIF, "600"))
        # 右侧四项数据
        A(txt(W - 64, y + 42, "%s 字" % v["w"], 25, INK, SERIF, "600", "end"))
        A(txt(W - 64, y + 74, "%s 图  ·  %s 卡  ·  %s 页" % (v["fig"], v["card"], v["page"]),
              14, INK3, SANS, "400", "end"))

    # 底部说明
    by = top + 5 * ch + 20
    A('<line x1="64" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1.5"/>'
      % (by, W - 64, by, INK))
    for j, s in enumerate(GENERAL):
        A(txt(64, by + 36 + j * 28, "·  " + s, 15, INK2, SANS, "400"))
    A('<line x1="64" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1"/>'
      % (by + 126, W - 64, by + 126, LINE))
    A(txt(64, by + 160, "kkbooks  ·  五卷全本完成", 16, INK, SERIF, "600"))
    A(txt(W - 64, by + 160, FOOT, 13, INK3, SANS, "400", "end"))
    A('</svg>')
    return "\n".join(p)


def build_html(svg):
    return """<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8">
<title>kkbooks 五卷通识绘本 · 海报</title>
<style>
  @page{size:A3 portrait;margin:0}
  html,body{margin:0;padding:0;background:%s}
  svg{display:block;width:100%%;height:auto}
  @media print{html,body{background:%s}svg{width:210mm;height:297mm}}
</style></head>
<body>
%s
</body></html>
""" % (PAPER, PAPER, svg)


def export(svg_html):
    chrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    if not os.path.exists(chrome):
        print("跳过 PDF/PNG：未找到 Chrome"); return
    for args in (
        ["--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
         "--print-to-pdf=" + PDF, "file://" + HTML],
        ["--headless", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
         "--window-size=%d,%d" % (W, H), "--screenshot=" + PNG, "file://" + HTML],
    ):
        subprocess.run([chrome] + args, capture_output=True, check=False)
    for f in (PDF, PNG):
        if os.path.exists(f):
            print("built %s  %.1f KB" % (f, os.path.getsize(f) / 1024))


def main():
    svg = build_svg()
    for f, data in ((SVG, svg + "\n"), (HTML, build_html(svg))):
        open(f, "w", encoding="utf-8").write(data)
        print("built %s  %.1f KB" % (f, os.path.getsize(f) / 1024))
    if "--pdf" in sys.argv:
        export(HTML)


if __name__ == "__main__":
    main()