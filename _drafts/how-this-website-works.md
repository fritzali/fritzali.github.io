---
title: How This Website Works
description: A tour of the pieces behind this site, from plain HTML and CSS to formulas and photos, which doubles as a test of every element an article can contain.
image: blog/website/preview
---

This site is deliberately simple: static pages, built by [Jekyll](https://jekyllrb.com/) on GitHub Pages, written in plain HTML and CSS without a single line of JavaScript. Everything here, from the layout to the icons, is written from scratch, so this first post doubles as a test page for all the elements an article can contain.[^1]

### Principles

A few rules shaped every decision:

- **No JavaScript.** Every page works the same with scripts disabled, in any modern browser.
- **No themes or plugins.** Only what Jekyll does on GitHub Pages out of the box.
- **Content first.** One reading column of about seventy characters, generous line spacing and a quiet palette.

> Keep it clean, minimal and academic, and make the work itself the focus.

### How the pieces fit together

Pages are written in Markdown with a bit of Liquid, Jekyll's template language. Two small scripts prepare formulas and pictures on my machine before I commit, because GitHub only runs Jekyll itself:

{% include figure.html src="blog/website/pipeline" alt="Diagram: LaTeX goes through make math into a data file, image originals through make images into assets, and both join Markdown in the Jekyll build on GitHub" caption="From sources to the published site." %}

### Pages

| Page | Source | Content |
|:-----|:-------|:--------|
| Projects | `_projects/` | One article per project, shown as cards |
| Blog | `_posts/` | Articles like this one, newest first |
| Résumé | `_data/cv.yml` | Generated from a single data file |
| Contact | `_data/contact.yml` | Shared with the résumé header |

### Interactivity without scripts

The section list next to the résumé collapses and expands without JavaScript. A hidden checkbox holds the state, and CSS reacts to it with the `:has()` selector:

```css
.cv-layout:has(.cv-toggle:not(:checked)) {
    grid-template-columns: minmax(0, 1fr) 42rem minmax(0, 1fr);
}
```

The highlight that follows you through the sections uses scroll-driven animations, with a fallback for browsers that don't support them yet.

### Formulas

Formulas are written in LaTeX and rendered to SVG ahead of time, so they look identical everywhere and follow the colour of the surrounding text. Inline math like {% include m.html tex="E(k) \propto k^{-5/3}" %} sits on the baseline, and display math gets its own line:

{% include md.html tex="E(k) = C \, \varepsilon^{2/3} \, k^{-5/3}" %}

In the source, that is one line:

```liquid
{% raw %}{% include md.html tex="E(k) = C \, \varepsilon^{2/3} \, k^{-5/3}" %}{% endraw %}
```

### Pictures

Photos go through a small pipeline before they appear here:

1. I edit them by hand, including the colours, to fit the palette of the site.
2. A script resizes them to two widths, converts them to AVIF with a JPEG fallback and removes all metadata, including the location.
3. The browser picks the size that fits the screen.

### Writing a post

A new post is a Markdown file in `_posts/` with a few lines of front matter:

```yaml
---
title: How This Website Works
description: A tour of the pieces behind this site.
image: blog/website/preview
---
```

The date comes from the file name, and the byline is added automatically.[^2]

[^1]: The source is public on [GitHub](https://github.com/fritzali/fritzali.github.io).
[^2]: Posts dated in the future stay hidden until their day comes.
