# 莲生灵光体 · Liansheng Lingguangti

由莲生设计的手写风格开源字体。当前版本 **2.2.14**，支持 **400–650 可变字重**，可免费用于个人及商业项目。

## 安装

[字体官网](https://font.kimwing.cn/)

下载 [2.2.14 安装包](https://github.com/kim-wing/liansheng-lingguangti/releases/tag/v2.2.14)，解压后双击 TTF 安装到 macOS 字体册或 Windows 字体设置。支持可变字体的应用可调节字重。

## 源文件与构建

2.2.14 以已整合的 2.2.13 中日韩字体为底，合入 `dist/2.2.14-glyph-revisions.ttf` 中的 33 个修订字形。上游授权见 `vendor/`。

使用 Python 3.10 或更新版本：

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python build-lingguang-2.2.14.py
```

可变字体输出到 `fonts/`，安装包输出到 `dist/lingguang-2.2.14/`。压缩包含安装说明及授权文件。

## 正式发布

版本 2.2.14，在同一个 TTF 中支持简体、繁体、日文及现代韩文，提供 400–650 可变字重。本次统一「爬、裹」的笔宽和起收笔，重修「居」的口部，并调整「屡、屢」等尸字头的留白与碎折。构建验证见 `BUILD-VERIFICATION.md`。

## 版权与授权

莲生的原创贡献：Copyright © 2026 莲生。字库沿用的上游笔画数据来自 Make Me a Hanzi，其 graphics 数据衍生自文鼎字体，因此本字体及衍生字形依 **Arphic Public License** 分发，请阅读 `LICENSE`、`LICENSE-zh_CN.txt` 及 `vendor/` 中的原始声明。免费商用不等于放弃版权；修改、再分发须保留授权和版权声明，标明修改内容与日期并遵循原授权。

网站上的《莲生灵光体开源许可证》仅适用于明确另行发布且有权独立授权的原创内容，不替代本仓库字体的上游授权。为避免许可冲突，本次发布字体与构建材料统一按随附 Arphic Public License 提供；第三方文件保留原许可。仓库不包含上游 LGPL 词典数据，保留其来源说明作为来源记录。

## English

A free handwritten-style variable font by Liansheng, version 2.2.14, weight range 400–650. Install the TTF in `fonts/` for Simplified and Traditional Chinese, Japanese and modern Korean. The packaging build applies the 33 revised outlines to the integrated CJK TrueType master. The archive is generated in `dist/lingguang-2.2.14/`.

The font derives from Make Me a Hanzi graphics and upstream Arphic fonts. The font and covered derivative materials are distributed under the accompanying Arphic Public License, including its conditions for modification and redistribution. Copyright © 2026 莲生 (Liansheng) for original contributions; upstream notices remain intact. The separate license displayed on the local website does not replace these terms.

## 反馈

请通过 GitHub Issues 提交字符、字重和截图，便于复现问题。
