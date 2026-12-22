# 怎么用这个博客

写文章：把 `posts/_template` 复制成 `posts/YYYY-MM-DD-short-name`，改 `index.qmd`，写完删掉 `draft: true`。

带 `draft: true` 的文章是草稿：发布时它的页面和图都不会放到网站上，也不进首页列表、RSS 和搜索，所以没写完的文章不会被误发。
草稿只在下面这条带 `--profile preview` 的预览命令里才显示（页面顶上有一条 Draft 标记）；
用不带这个参数的 `quarto preview` 看草稿，会看到一张白页。

用 VS Code 写：打开整个 `blog` 文件夹（不要只打开单个文件），装 Quarto 扩展。在 qmd 文件里右键选
"Edit in Visual Mode" 可以像 Word 那样写。看效果按 **Cmd+Shift+B**（Windows 上是 Ctrl+Shift+B）：它启动带草稿的预览，并在浏览器里打开；之后每次保存，页面自动刷新。
不用时在下方终端面板点垃圾桶图标关掉它。
扩展自带的 Preview 按钮（编辑器右上角）不带 `--profile preview`，用它看草稿是一张空白页，
深色模式下就是全黑。两种预览不要同时开，会互相抢文件。

每篇文章在开头的 `categories` 里打两个标签，先领域、后类型，只用下面这些词：

| 领域（看模型处理的是什么数据） | 类型（看文章背后做了多少工作） |
|---|---|
| `single-cell` 细胞表达数据 | `paper-notes` 精读一篇论文 |
| `protein` 蛋白序列和结构 | `explainer` 把一个方法或做法讲清楚 |
| `genomics` DNA/RNA 序列 | `reproduction` 自己跑了代码 |
| `llm` 自然语言、agent | `opinion` 看法，几段话 |
| `embodied-ai` 机器人和物理世界 | |
| `deep-learning` 通用方法，含 computer vision | |
| `engineering` 工具和基础设施 | |

例：single-cell foundation model 打 `single-cell`，DNA language model 打 `genomics`，都不打 `llm`。
multi-omics 按数据归 `single-cell` 或 `genomics`。讲博客本身的文章只打 `meta`。
在首页点任意一个标签，列表就只显示带这个标签的文章。

本地预览（改动会自动刷新）：

    quarto preview --profile preview

发布到 GitHub Pages：

    quarto publish gh-pages --no-prompt --no-browser

## 引用论文、给图表和公式编号

- 引用论文：把论文的 BibTeX 条目贴进文章文件夹里的 `references.bib`，正文里写 `[@条目的key]`
  或 `@条目的key`。参考文献列表自动排在文章末尾；鼠标指到正文里的引用上，会弹出完整的文献信息。文章开头要有 `bibliography: references.bib`（模板里已有）。
- 图：`![说明文字](figure.png){#fig-名字 fig-alt="给看不到图的读者的描述"}`，正文里写 `@fig-名字`，
  会变成 "Figure 1" 并带链接。点图可以放大。
- 表：在表的说明文字后面加 `{#tbl-名字}`，正文里写 `@tbl-名字`。
- 公式：在 `$$ ... $$` 后面加 `{#eq-名字}`，正文里写 `@eq-名字`。
- 每篇文章末尾自动有一个 Citation 小节，给出引用这篇文章用的 BibTeX。不想要的文章在开头写 `citation: false`。
- 地点和日期：每篇文章标题下面自动有三项：Author、Published（取自开头的 `date`）、Written in（地点，
  默认 Canberra, Australia）。在别处写的文章，在开头加一行 `location: "Sydney, Australia"`；
  不想显示地点就写 `location: ""`。
- 许可：文字和图是 CC BY 4.0，代码是 MIT，每篇文章末尾自动有 Reuse 小节。文章里用了别人的图、
  不能按 CC BY 再授权时，在那张图的说明文字里写明来源和它自己的许可。
- 文章发布后做了更正，在开头加 `date-modified: 日期`，标题下面会显示修改日期。

全站设置在 `_quarto.yml`：标题、导航栏、打赏链接（已写好，注释着）。

## 论文原文、数据和实验放哪

| 东西 | 放哪 | 进 git 吗 |
|---|---|---|
| 论文 PDF 和读书笔记 | `_papers/引用的key/`，里面是 `paper.pdf` 和 `notes.md` | 不进（版权；笔记是草稿） |
| 数据集 | `_data/<数据集名>/`，在 `_data/README.md` 的表里登记来源 | 不进（太大，多数不许再分发） |
| 文章正文、图、`references.bib` | 文章自己的文件夹 | 进 |
| 跑实验的脚本 `run.py` | 文章自己的文件夹 | 进 |
| 实验的结果表（小的 `.csv`，几 MB 以内） | 文章文件夹里的 `results/` | 进 |
| 实验的大文件（模型权重、中间数组） | 文章文件夹里的 `outputs/` | 不进 |

耗时的计算不放在文章里直接跑。做法是分两步：`run.py` 跑一次，把结果存成小的 `.csv`；
文章里的代码只读这个 `.csv` 来画图。这样重新生成网站只要几秒，不用重跑实验，
换一台没有数据的电脑也能生成。

## 在文章里运行 Python

代码块写成 ```` ```{python} ````（带花括号）就会在渲染时执行，输出和图自动进文章；
写成 ```` ```python ````（不带花括号）只展示、不执行。

执行用的是本文件夹里的虚拟环境 `.venv`，由 `_environment.local` 指给 Quarto，不用手动激活。

给这个环境装新的包：

    .venv/bin/python -m pip install 包名

`requirements.txt` 记录了当前装的版本。`.venv` 和 `_environment.local` 不进 git；
换电脑或移动文件夹后，重建环境并把 `_environment.local` 里的路径改成新位置：

    python3.12 -m venv .venv
    .venv/bin/python -m pip install -r requirements.txt

`_environment.local` 只有一行：`QUARTO_PYTHON=博客文件夹的完整路径/.venv/bin/python`。
Mac 自带的 `python3` 太旧，装不了这些包，所以上面写的是 `python3.12`。
在 Windows 上，把 `.venv/bin/python` 都换成 `.venv\Scripts\python.exe`。

执行结果缓存在 `_freeze/`（要进 git），所以没改过的文章不会重跑。

## 外观

- `theme.scss`：颜色、字号、文章列表的排版（浅色和深色共用）。
- `theme-dark.scss`：只放深色模式的颜色。
- 这两个文件里的变量要带 `!default`，否则深色模式的颜色不会生效。
- 导航栏名字旁边的小开关用来切换浅色和深色。
- 字体：正文和标题用衬线体 Source Serif 4，导航栏、日期、图表说明用无衬线体 Source Sans 3，
  都从 Google Fonts 加载（在 `theme.scss` 第一段）。
- 文章里的脚注在宽屏上显示在正文右侧的页边，手机上显示在段落下面；目录在左侧。
  这两项在 `posts/_metadata.yml` 里设置。
- `posts/_style-check/` 是一张样式测试页（公式、代码、表格、图、脚注各一个），不会发布。
  改了外观想看全部元素的效果时：把它复制成 `posts/2000-01-01-style-check`，预览，看完删掉这个副本。

注意：直接双击 `_site/index.html` 打开，有时样式加载不出来，页面会像没排版的纯文字。
要看真实效果请用 `quarto preview`。

## 待改的占位内容

下面三处的文字是代写的，用的是你的第一人称，要你用自己的话改一遍：

- `index.qmd`：首页介绍。
- `about.qmd`：About 页。
- `posts/2026-12-04-hello/index.qmd`：起步文章。

改完运行 `quarto publish gh-pages --no-prompt --no-browser` 更新线上版本。
