# kkbooks

给 12—15 岁读者写的通识读物，图文为主，全部图版手写内联 SVG、零外链、零 JS。

## 第一册：哲学卷《为什么世界是这样的？》

西方哲学 2600 年 · 25 个想不通的问题。不做人物词典，做问题链：
本体（世界是什么）、认识（我怎么知道）、伦理（我该怎么活）三条线索贯穿全书。

当前进度：序章 + 第 1 章（万物从哪来）+ 第 2 章（雅典街头），12 张图。

| 路径 | 说明 |
|---|---|
| `philosophy-kids/src/` | 正文 Markdown 源（可编辑） |
| `philosophy-kids/assets/` | 12 张手写 SVG 插图 |
| `philosophy-kids/template.html` | 版式模板（排版、配色、明暗双主题） |
| `philosophy-kids/build.py` | 构建链：Markdown → 单文件 HTML |
| `philosophy-kids/philosophy.html` | 构建产物，双击即可阅读 |
| `philosophy-kids/design/` | 设计方案与视觉样张 |

## 构建

```bash
cd philosophy-kids
python3 build.py        # 产出 philosophy.html（自包含单文件）
```

构建脚本自带一个 Markdown 子集解析器，支持 `{{FIG:名称|图注}}`、`{{PEOPLE:名单}}`、
`:::cn` / `:::do` / `:::shadow` / `:::deep` 等标记；内联 SVG 时自动给类名加图编号前缀，
避免多张图的 `<style>` 互相覆盖。

## 许可

Apache License 2.0，见 [LICENSE](LICENSE)。
