#!/usr/bin/env python3
"""Convert images in source/image/originals to web sizes in assets/images, listed in _data/images.json.

An animated AVIF next to a still image of the same name (plot.avif beside plot.svg) is copied as its animation, at the same width as the still or a multiple of it for sharper frames.

Images whose original is missing are kept unless --prune is given, so a fresh clone without originals loses nothing."""
import hashlib, json, pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
ORIGINALS = ROOT / 'source' / 'image' / 'originals'
ASSETS = ROOT / 'assets' / 'images'
DATA = ROOT / '_data' / 'images.json'
WIDTHS = (700, 1400)        # one column at normal and double pixel density
PHOTO = {'.jpg', '.jpeg', '.tif', '.tiff', '.heic', '.webp'}
GRAPHIC = {'.png'}
MOTION = {'.avif'}
QUIET = {'.py', '.npz', '.html'}    # generator scripts and data kept next to the originals
SRGB = subprocess.run(['kpsewhich', 'sRGB.icc'], capture_output=True, text=True).stdout.strip()


def magick(*args):
    return subprocess.run(['magick', *map(str, args)], capture_output=True, text=True, check=True).stdout


def digest(path):
    return hashlib.sha1(path.read_bytes()).hexdigest()[:12]


def svg_size(path):
    text = path.read_text()
    box = re.search(r'viewBox=["\']([^"\']+)["\']', text)
    if box:
        return [round(float(v)) for v in box.group(1).replace(',', ' ').split()[2:4]]
    return [round(float(re.search(fr'{a}=["\']([\d.]+)', text).group(1))) for a in ('width', 'height')]


def convert(path, key):
    out = ASSETS / key
    out.parent.mkdir(parents=True, exist_ok=True)
    if path.suffix.lower() == '.svg':
        target = out.with_suffix('.svg')
        target.write_text(path.read_text())
        w, h = svg_size(path)
        return {'width': w, 'height': h, 'format': 'svg'}, [target]
    fallback = 'png' if path.suffix.lower() in GRAPHIC else 'jpg'
    base = ['-auto-orient'] + (['-profile', SRGB] if SRGB else []) + ['-strip']
    w, h = map(int, magick(path, *base, '-format', '%w %h', 'info:').split())
    widths = sorted({min(t, w) for t in WIDTHS})
    files = []
    for width in widths:
        resize = base + ['-resize', f'{width}x', '-filter', 'Lanczos']
        stem = out.parent / f'{out.name}-{width}'
        magick(path, *resize, '-quality', 70 if fallback == 'png' else 55, stem.with_suffix('.avif'))
        if fallback == 'png':
            magick(path, *resize, '-define', 'png:compression-level=9', stem.with_suffix('.png'))
        else:
            magick(path, *resize, '-quality', 82, '-interlace', 'Plane', '-sampling-factor', '4:2:0', stem.with_suffix('.jpg'))
        files += [stem.with_suffix('.avif'), stem.with_suffix('.' + fallback)]
    return {'width': widths[-1], 'height': round(h * widths[-1] / w), 'widths': widths, 'format': fallback}, files


def attach(motions, data, failed):
    """add each animation to the entry of its still image, keeping unchanged copies"""
    made, keys = 0, set()
    for path in motions:
        key = path.relative_to(ORIGINALS).with_suffix('').as_posix()
        if key not in data:
            failed.append(f'animation without a still image of the same name: {key}')
            continue
        keys.add(key)
        entry, target = data[key], ASSETS / f'{key}-motion.avif'
        name = target.relative_to(ASSETS).as_posix()
        if entry.get('motion', {}).get('source') != digest(path) or not target.exists():
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(path.read_bytes())
            probe = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', path],
                                   capture_output=True, text=True, check=True).stdout
            w, h = map(int, probe.strip().split(',')[:2])
            density = w / entry['width']
            entry['motion'] = {'width': entry['width'], 'height': round(h / density), 'density': f'{density:g}', 'source': digest(path)}
            made += 1
            print(f'  {key}: animation {w}×{h} at {density:g}x')
        entry['files'] = sorted(set(entry['files']) | {name})
    for key, entry in data.items():
        if key not in keys and 'motion' in entry:
            del entry['motion']
            entry['files'] = [f for f in entry['files'] if not f.endswith('-motion.avif')]
    return made


def main():
    full = '--all' in sys.argv
    prune = '--prune' in sys.argv
    old = json.loads(DATA.read_text()) if DATA.exists() else {}
    data, made, failed, skipped, motions = {}, 0, [], [], []
    for path in sorted(ORIGINALS.rglob('*')) if ORIGINALS.exists() else []:
        suffix = path.suffix.lower()
        if not path.is_file() or path.name.startswith('.'):
            continue
        if suffix in MOTION:
            motions.append(path)
            continue
        if suffix in QUIET:
            continue
        if suffix not in PHOTO | GRAPHIC | {'.svg'}:
            skipped.append(f'skipped, not an image: {path.relative_to(ORIGINALS)}')
            continue
        key = path.relative_to(ORIGINALS).with_suffix('').as_posix()
        if key in data:
            failed.append(f'two originals for {key}, rename one')
            continue
        entry = old.get(key)
        files = [ASSETS / f for f in entry.get('files', [])] if entry else []
        if entry and not full and entry.get('source') == digest(path) and all(f.exists() for f in files):
            data[key] = entry
            continue
        try:
            info, files = convert(path, key)
        except subprocess.CalledProcessError as e:
            failed.append(f'{key}: {e.stderr.strip().splitlines()[-1] if e.stderr.strip() else e}')
            if entry:
                data[key] = entry
            continue
        info['source'] = digest(path)
        info['files'] = [f.relative_to(ASSETS).as_posix() for f in files]
        data[key] = info
        made += 1
        print(f'  {key}: {info["width"]}×{info["height"]} {info["format"]}')
    made += attach(motions, data, failed)
    orphans = sorted(set(old) - set(data))
    if not prune:
        data.update({key: old[key] for key in orphans})
    keep = {ASSETS / f for entry in data.values() for f in entry['files']}
    removed = 0
    for entry in old.values():
        for f in entry.get('files', []):
            if ASSETS / f not in keep and (ASSETS / f).exists():
                (ASSETS / f).unlink()
                removed += 1
    DATA.write_text(json.dumps(dict(sorted(data.items())), indent=1) + '\n')
    print(f'wrote {DATA.relative_to(ROOT)}: {len(data)} images, {made} converted, {removed} old files removed')
    if orphans and not prune:
        print(f'  kept {len(orphans)} images without originals, run with --prune to remove them: {", ".join(orphans)}')
    for message in skipped + failed:
        print(f'  {message}')
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
