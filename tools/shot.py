# -*- coding: utf-8 -*-
"""shot.py — 把一堆 SVG 拼成一张 contact sheet 截图，用来肉眼检查排版。

用法: python3 tools/shot.py economics-kids/assets out.png [f212 f213 ...]
"""
import os, sys, subprocess, tempfile

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"


def sheet(adir, png, names=None, cols=1, width=1150, height=2400):
    names = names or sorted(n[:-4] for n in os.listdir(adir) if n.endswith(".svg"))
    parts = []
    for n in names:
        p = os.path.join(adir, n + ".svg")
        if not os.path.exists(p):
            print("MISSING", n)
            continue
        s = open(p, encoding="utf-8").read()
        parts.append('<div class="it"><div class="lb">' + n + '</div>' + s + '</div>')
    html = ('<!doctype html><meta charset="utf-8"><style>'
            'body{margin:0;background:#fff;width:%dpx}'
            '.it{border-bottom:2px dashed #bbb;padding:0 0 6px}'
            '.lb{font:11px monospace;color:#888;padding:3px 6px;background:#eee}'
            'svg{display:block;width:100%%;height:auto}</style>' % width) + "".join(parts)
    f = tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8")
    f.write(html)
    f.close()
    subprocess.run([CHROME, "--headless", "--disable-gpu", "--no-sandbox",
                    "--force-color-profile=srgb", "--hide-scrollbars",
                    "--window-size=%d,%d" % (width, height), "--screenshot=" + png,
                    "file://" + f.name], capture_output=True)
    os.unlink(f.name)
    print("ok", png, os.path.exists(png) and os.path.getsize(png))


if __name__ == "__main__":
    a = sys.argv[1] if len(sys.argv) > 1 else "economics-kids/assets"
    png = sys.argv[2] if len(sys.argv) > 2 else "/tmp/sheet.png"
    H = int(os.environ.get("H", "2400"))
    sheet(a, png, sys.argv[3:] or None, height=H)
