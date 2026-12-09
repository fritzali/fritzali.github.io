---
title: How This Website Works
description: A tour of the pieces behind this site, from plain HTML and CSS to formulas and photos, which doubles as a test of every element an article can contain.
image: blog/website/preview
author: Fritz Agildere
---

This site is deliberately simple and lightweight: Static pages only, built by [Jekyll](https://jekyllrb.com/) on GitHub Pages and written in plain HTML and CSS without a single line of JavaScript. The layout and styles are defined from scratch, so this first post doubles as a test page for all the elements an article can contain.[^1] I built it with the help of [Claude Code](https://claude.com/claude-code) as an assistant. Some details of the website build are bound to change with future iterations, and once enough differences accumulate, there will be an updated post like this.

### Principles

A few rules shaped every decision:

- **Static.** Every page is plain HTML and CSS, rendered once by Jekyll, and works the same with scripts disabled in any modern browser.
- **Custom.** All layouts, styles, and icons are adapted by hand, built only with what Jekyll offers on GitHub Pages out of the box.
- **Readable.** One reading column of comfortable width, generous line spacing, calm typography, and a quiet palette that keeps the focus on the text.

> Keep it clean, minimal, and academic, and make the work itself the focus.

### Pipeline

Pages are written in Markdown with a bit of Liquid, the template language of Jekyll. Since GitHub only runs Jekyll itself, formulas and pictures are prepared on my machine before I commit: Running `make math` renders every formula to an SVG graphic, and `make images` resizes and converts the photos. Both write data files that Jekyll then reads like any other content to build each page.

{% include figure.html src="blog/website/pipeline" alt="Diagram of the build pipeline" caption="Workflow from sources to the published site." %}

### Pages

Each part of the site comes from its own source, so ideally, adding content never means touching a layout:

| Page | Source | Content |
|:-----|:-------|:--------|
| Home | `index.html` | short intro with latest projects and posts |
| About | `about/` | longer informational text with a portrait |
| Blog | `_posts/` | articles like this one sorted newest first |
| Contact | `_data/contact.yml` | links shared with the résumé header |
| Projects | `_projects/` | one article per project shown as cards |
| Résumé | `_data/cv.yml` | generated from a single data file |
| Imprint & Privacy | `imprint/` `privacy/` | legal pages linked in the footer |

### Interactivity

Everything that moves or reacts on this site is done in CSS alone:

- **Menu.** The current page stays highlighted in the menu, and its links rearrange themselves on small phone screens.
- **Progress.** A thin line under the menu grows as you scroll, showing how far through the current page you have read so far.
- **Motion.** Links within a page jump smoothly to their targets, unless your system settings ask for reduced motion instead.
- **Sidebar.** The section list next to the résumé collapses and expands with a click, since a hidden checkbox holds its state.
- **Highlight.** While you scroll through the résumé, the section list marks the part you are reading in the highlight color.
- **Print.** Printing the résumé gives a clean light version that keeps the same line breaks and page layout as the PDF file.

Browsers that do not support scroll driven animations yet simply show the page without the progress line and highlight.

### Formulas

Formulas are written in LaTeX and rendered to SVG ahead of time, so they look identical everywhere and follow the color of the surrounding text. Inline math like {% include m.html tex="a^2 + b^2 = c^2" %} or {% include m.html tex="E = mc^2" %} sits on the baseline without stretching the line, while display math with tall symbols gets a line of its own:

{% include md.html tex="\sum_{n=0}^{\infty} x^n = \frac{1}{1 - x} \qquad |x| < 1" %}

{% include md.html tex="\Gamma(z) = \int_0^{\infty} t^{z-1} \, e^{-t} \, \mathrm{d}t" %}

In the source, each formula is a single line. Inline math uses the short include:

```liquid
{% raw %}{% include m.html tex="E = mc^2" %}{% endraw %}
```

Display math uses its own include, so the formula is centered on a separate line:

```liquid
{% raw %}{% include md.html tex="\Gamma(z) = \int_0^{\infty} t^{z-1} \, e^{-t} \, \mathrm{d}t" %}{% endraw %}
```

### Pictures

Photos and graphics go through a small pipeline before they appear here:

1. I crop and edit the originals by hand, and they stay on my own machine instead of going into the public repository.
2. Running `make images` converts the colors to the standard web profile and removes all metadata, including the location.
3. Photos are resized for normal and sharp screens and saved as AVIF with a JPEG fallback, but graphics stay vectors.
4. The browser picks the format and size that fit the screen, and only loads a picture once it comes close to being in view.

In a post, a picture with a caption is a single include, which is split over a few lines here to keep it easy to read:

```liquid
{% raw %}{% include figure.html
    src="blog/website/preview"
    alt="Preview picture of this post"
    caption="Preview of this post, served as AVIF with a JPEG fallback." %}{% endraw %}
```

{% include figure.html src="blog/website/preview" alt="Preview picture of this post" caption="Preview of this post, served as AVIF with a JPEG fallback." %}

### Metadata

Behind the visible pages, a few tags and small files help search engines and messengers:

- **Descriptions.** Every page carries a short summary in its front matter, which search engines show below the page title.
- **Previews.** Shared links show a card with title, summary, and picture, with my portrait as a fallback for pages without one.
- **Addresses.** Each page names its canonical address, so search engines count every variant of it as the same page.
- **Sitemap.** A sitemap and a robots file point search engines to all public pages, created by Jekyll without any plugins.
- **Exclusions.** The Imprint, Privacy, and Missing pages ask search engines not to index them, so they stay out of results.
- **Missing.** Addresses that do not exist lead to that small Missing page, with the same menus as all the other pages.

### Privacy

This site sets no cookies, runs no analytics or tracking, and loads nothing from other servers. Fonts, icons, formulas, and pictures are all served from the same place, so the only party that learns about your visit is GitHub, which hosts the pages and keeps server logs for security. The [Privacy](/privacy/) page explains this in more detail, including what happens when you send me an email.

### Posts

A new post starts as a Markdown file in `_drafts/` with a few lines of front matter:

```yaml
---
title: How This Website Works
description: A tour of the pieces behind this site.
image: blog/website/preview
author: Fritz Agildere
---
```

Drafts have no date and only appear when I run `make serve` to preview the site locally. To publish one, I move it to `_posts/` and put the publishing date in front of its file name, which Jekyll then uses as the date of the post. The byline shows my name unless the front matter sets another author.[^2]

[^1]: The source code is public in a [GitHub repository](https://github.com/fritzali/fritzali.github.io) for anyone to read.
[^2]: A post dated in the future stays hidden until the site is rebuilt on or after that date.
