#!/usr/bin/env python3
"""Render LaTeX from m.html and md.html includes to inline SVG in _data/math.json."""
import hashlib, html, json, pathlib, re, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
DATA = ROOT / '_data' / 'math.json'
PREAMBLE = (ROOT / 'source' / 'math' / 'preamble.tex').read_text()
EX = 4.30554                # x-height of Computer Modern at 10pt, in pt
TALL = 3.2                  # inline formulas taller than this (in ex) stretch the line
INCLUDE = re.compile(r"""\{%-?\s*include\s+(md?)\.html\s+tex=(["'])(.*?)\2\s*-?%\}""", re.S)
SKIP = {'_site', '_includes', 'source', '.git', '.jekyll-cache'}


def sources():
    for path in sorted(ROOT.rglob('*')):
        if path.suffix in {'.md', '.markdown', '.html'} and not SKIP & set(path.relative_to(ROOT).parts):
            for kind, _, tex in INCLUDE.findall(path.read_text()):
                yield path.relative_to(ROOT), ('i:' if kind == 'm' else 'd:') + tex


def latex(keys, tmp):
    pages = '\n'.join(r'\begin{preview}$%s%s$\end{preview}' % ('' if k[0] == 'i' else r'\displaystyle ', k[2:]) for k in keys)
    doc = '\\documentclass{article}\n%s\\usepackage[active,tightpage,dvips]{preview}\n\\begin{document}\n%s\n\\end{document}\n' % (PREAMBLE, pages)
    (tmp / 'm.tex').write_text(doc)
    run = subprocess.run(['latex', '-interaction=nonstopmode', '-halt-on-error', 'm.tex'], cwd=tmp, capture_output=True, text=True)
    return run.returncode == 0, run.stdout


def svg(key, tmp, page):
    out = subprocess.run(['dvisvgm', '--no-fonts=1', '--bbox=preview', '--precision=2', '--optimize',
                          f'--page={page}', '--stdout', 'm.dvi'], cwd=tmp, capture_output=True, text=True, check=True).stdout
    x, y, w, h = map(float, re.search(r"viewBox='([^']+)'", out).group(1).split())
    body = re.search(r'<g id=\'page\d+\'>(.*)</g>\s*</svg>', out, re.S).group(1)
    body = re.sub(r'>\s+<', '><', body.strip())
    style = f'width:{w / EX:.3f}ex;height:{h / EX:.3f}ex'
    if key[0] == 'i':
        style += f';vertical-align:{-(h + y) / EX:.3f}ex'
        if h / EX > TALL:
            print(f'  tall inline formula ({h / EX:.1f}ex), consider \\tfrac or display math: {key[2:]}')
    label = html.escape(key[2:], quote=True)
    return (f"<svg class='math' viewBox='{x:g} {y:g} {w:g} {h:g}' style='{style}' fill='currentColor' "
            f"role='img' aria-label='{label}'>{body}</svg>")


def render(keys):
    result = {}
    with tempfile.TemporaryDirectory() as t:
        tmp = pathlib.Path(t)
        ok, log = latex(keys, tmp)
        if ok:
            for page, key in enumerate(keys, 1):
                result[key] = svg(key, tmp, page)
            return result
        for key in keys:
            ok, log = latex([key], tmp)
            if ok:
                result[key] = svg(key, tmp, 1)
            else:
                error = next((l for l in log.splitlines() if l.startswith('!')), 'unknown error')
                print(f'  LaTeX error in {key[2:]}: {error}')
    return result


def main():
    full = '--all' in sys.argv
    found = {}
    for path, key in sources():
        found.setdefault(key, path)
    stamp = hashlib.sha1(PREAMBLE.encode()).hexdigest()[:12]
    old = json.loads(DATA.read_text()) if DATA.exists() else {}
    if full or old.get('_preamble') != stamp:
        old = {}
    new = [k for k in found if k not in old]
    print(f'{len(found)} formulas in use, rendering {len(new)}')
    rendered = render(new) if new else {}
    data = {k: old.get(k) or rendered.get(k) for k in found if old.get(k) or rendered.get(k)}
    failed = sorted(set(found) - set(data))
    data = {'_preamble': stamp, **dict(sorted(data.items()))}
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=0) + '\n')
    removed = len(set(old) - set(found) - {'_preamble'})
    print(f'wrote {DATA.relative_to(ROOT)}: {len(data) - 1} formulas, {removed} unused removed, {len(failed)} failed')
    for key in failed:
        print(f'  failed in {found[key]}: {key[2:]}')
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
