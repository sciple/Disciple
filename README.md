# Ramblings — Static Site Generator

A minimal Python-based static site generator for a personal blog/notebook,
with first-class support for mathematical notation via MathJax and a responsive
dark-mode-aware design.

## How It Works

The generator reads Markdown files from `content/articles/`, processes their
metadata and content, and renders a complete HTML site into `docs/` using
Jinja2 templates. Only `docs/` is served publicly (as the GitHub Pages
site) — everything else in this repo is source material for local
development.

Build steps (executed in order):
1. Clean old `.html` files from `docs/` and images from `docs/media/`
2. Copy `content/media/` assets into `docs/media/`
3. Render static pages: 404, home, about, CV, and articles list
4. Render one HTML page per Markdown article into `docs/articles/`

## Project Structure

```
ramblings-website/
├── content/
│   ├── articles/       # Markdown source files (one per article)
│   └── media/          # Images and other media assets
├── src/
│   └── main.py         # Build script — the only file you need to run
├── templates/          # Jinja2 HTML templates
│   ├── base.html       # Base layout (header, nav, footer, MathJax)
│   ├── home.html       # Homepage (latest 5 articles)
│   ├── article_page.html
│   ├── articles.html   # Full articles list
│   ├── about.html
│   ├── 404.html
│   └── leonardo_restivo_cv.html
└── docs/               # Generated output (do not edit manually) — served by GitHub Pages
```

## Installation

**Requirements:** Python 3.x

Install the single dependency:

```bash
pip install Jinja2
```

## Running the Build

Run the build script from the **`src/` directory**:

```bash
cd src
python main.py
```

On success you'll see:

```
>>> All articles successfully updated! <<<
```

The generated site is in `docs/`. Open `docs/index.html` in a
browser to preview it locally.

### Deploying to GitHub Pages

This repo is set up to serve the site straight from the `docs/` folder:

1. Push `main` (including the generated `docs/` folder) to GitHub.
2. In the repo, go to **Settings → Pages**.
3. Under **Build and deployment → Source**, choose **Deploy from a branch**.
4. Set **Branch** to `main` and the folder to **`/docs`**, then save.
5. The site will be published at `https://<username>.github.io/<repo-name>/`.

Whenever you change an article or template, re-run the build (`cd src &&
python main.py`), commit the updated `docs/` output, and push.

## Writing Articles

Create a `.md` file in `content/articles/`. The format is:

```markdown
# Article Title

+date 2026-01-15
+tags mathematics | geometry | primes
+frontpage ![](../media/my_image.png)
+caption A caption for the image

Your article content here. Inline math uses $x^2$ and display math uses:

$$\sum_{n=1}^{\infty} \frac{1}{n^2} = \frac{\pi^2}{6}$$
```

### Metadata Fields

| Field        | Required | Description                                      |
|--------------|----------|--------------------------------------------------|
| `# Title`    | Yes      | Article title (first H1 in the file)             |
| `+date`      | Yes      | Publication date (`YYYY-MM-DD`); used for sorting|
| `+tags`      | No       | Pipe-separated tag list                          |
| `+frontpage` | No       | Featured image (`![](../media/filename.png)`)    |
| `+caption`   | No       | Caption for the featured image                   |
| `+draft`     | No       | Presence of this line excludes the article       |

### Math Notation

- **Inline math:** `$expression$` — rendered by MathJax as an inline expression
- **Display math:** `$$expression$$` — rendered as a centred block

### Article URL

The output filename is derived from the lowercased, punctuation-stripped,
underscore-joined title. Example:

```
"How it All Started" → docs/articles/how_it_all_started.html
```

## Pages Generated

| Output file                           | Template                      | Description               |
|---------------------------------------|-------------------------------|---------------------------|
| `docs/index.html`               | `home.html`                   | Homepage, last 5 articles |
| `docs/about.html`               | `about.html`                  | About page                |
| `docs/articles.html`            | `articles.html`               | Full article list         |
| `docs/leonardo_restivo_cv.html` | `leonardo_restivo_cv.html`    | CV / résumé               |
| `docs/404.html`                 | `404.html`                    | Error page                |
| `docs/articles/*.html`          | `article_page.html`           | One page per article      |

## Features

- **MathJax 3** — render LaTeX math expressions in any article
- **Dark mode** — automatic via `prefers-color-scheme` CSS media query
- **Drafts** — add `+draft` to any article to exclude it from the build
- **SEO** — Open Graph, Twitter Card, JSON-LD structured data, meta keywords
- **No build toolchain** — pure Python, no Node.js or bundler required
