# Held Out

Source for [Held Out](https://lijiayudeng.github.io/blog/), a blog of notes and opinions
on machine learning, from detailed write-ups to short takes.

- **Read it:** <https://lijiayudeng.github.io/blog/> ([RSS](https://lijiayudeng.github.io/blog/index.xml))
- **Found a mistake?** [Open an issue](https://github.com/LijiayuDeng/blog/issues/new).
- **Reuse:** text and figures are under CC BY 4.0, code is under the MIT License. See [LICENSE](LICENSE).

## How it is built

The site is generated with [Quarto](https://quarto.org) and served by GitHub Pages.

| Path | What it is |
|---|---|
| `posts/` | One folder per post: `index.qmd`, its figures, and the small result files its figures are drawn from |
| `posts/_template/` | Starting point for a new post |
| `_quarto.yml`, `theme.scss`, `theme-dark.scss` | Site settings and appearance |
| `main` branch | Source |
| `gh-pages` branch | The generated site, written by `quarto publish` |

`HOWTO.md` holds the author's working notes (in Chinese).
