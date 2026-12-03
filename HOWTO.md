# 怎么用这个博客

写文章：把 `posts/_template` 复制成 `posts/YYYY-MM-DD-short-name`，改 `index.qmd`，写完删掉 `draft: true`。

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

    quarto preview

发布到 GitHub Pages（先在 GitHub 上建好仓库并推送过一次）：

    quarto publish gh-pages

全站设置在 `_quarto.yml`：标题、导航栏、打赏链接（已写好，注释着）。

## 在文章里运行 Python

代码块写成 ```` ```{python} ````（带花括号）就会在渲染时执行，输出和图自动进文章；
写成 ```` ```python ````（不带花括号）只展示、不执行。

执行用的是本文件夹里的虚拟环境 `.venv`，由 `_environment.local` 指给 Quarto，不用手动激活。

给这个环境装新的包：

    .venv\Scripts\python.exe -m pip install 包名

`requirements.txt` 记录了当前装的版本。`.venv` 和 `_environment.local` 不进 git；
换电脑或移动文件夹后，重建环境并把 `_environment.local` 里的路径改成新位置：

    python -m venv .venv
    .venv\Scripts\python.exe -m pip install -r requirements.txt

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

- `about.qmd`：关于页只有两句占位介绍，换成你自己的。
- `posts/2026-12-04-hello/index.qmd`：起步文章是代写的，用自己的话改一遍。

改完运行 `quarto publish gh-pages` 更新线上版本。
