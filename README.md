# Ramblings — Static Site Generator

A minimal Python-based static site generator for a personal blog/notebook,
with first-class support for mathematical notation via MathJax and a responsive
dark-mode-aware design.

## How It Works

The generator reads Markdown files from `content/articles/`, processes their
metadata and content, and renders a complete HTML site into `production/` using
Jinja2 templates.

Build steps (executed in order):
1. Clean old `.html` files from `production/` and images from `production/media/`
2. Copy `content/media/` assets into `production/media/`
3. Render static pages: 404, home, about, CV, and articles list
4. Render one HTML page per Markdown article into `production/articles/`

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
└── production/         # Generated output (do not edit manually)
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

The generated site is in `production/`. Open `production/index.html` in a
browser to preview it locally, or deploy the `production/` folder to any
static hosting service (GitHub Pages, Netlify, etc.).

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
"How it All Started" → production/articles/how_it_all_started.html
```

## Pages Generated

| Output file                           | Template                      | Description               |
|---------------------------------------|-------------------------------|---------------------------|
| `production/index.html`               | `home.html`                   | Homepage, last 5 articles |
| `production/about.html`               | `about.html`                  | About page                |
| `production/articles.html`            | `articles.html`               | Full article list         |
| `production/leonardo_restivo_cv.html` | `leonardo_restivo_cv.html`    | CV / résumé               |
| `production/404.html`                 | `404.html`                    | Error page                |
| `production/articles/*.html`          | `article_page.html`           | One page per article      |

## Features

- **MathJax 3** — render LaTeX math expressions in any article
- **Dark mode** — automatic via `prefers-color-scheme` CSS media query
- **Drafts** — add `+draft` to any article to exclude it from the build
- **SEO** — Open Graph, Twitter Card, JSON-LD structured data, meta keywords
- **No build toolchain** — pure Python, no Node.js or bundler required
