#!/usr/bin/env python3
"""Validate an offline slide deck; optionally render it with installed Playwright."""
import argparse
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import re
from datetime import datetime, timezone


class Node:
    def __init__(self, tag='', attrs=(), parent=None):
        self.tag, self.attrs, self.parent = tag, dict(attrs), parent
        self.children, self.parts = [], []

    def has(self, name):
        return name in self.attrs.get('class', '').split()

    def text(self):
        return ''.join(p.text() if isinstance(p, Node) else p for p in self.parts)

    def walk(self):
        yield self
        for child in self.children:
            yield from child.walk()


class Document(HTMLParser):
    VOID = set('area base br col embed hr img input link meta param source track wbr'.split())

    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.root = self.current = Node()
        self.feed(source)

    def handle_starttag(self, tag, attrs):
        node = Node(tag, attrs, self.current)
        self.current.children.append(node)
        self.current.parts.append(node)
        if tag not in self.VOID:
            self.current = node

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in self.VOID:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        node = self.current
        while node.parent:
            if node.tag == tag:
                self.current = node.parent
                return
            node = node.parent

    def handle_data(self, data):
        self.current.parts.append(data)


def outline_entries(source):
    """Parse the skill's explicit ATX-heading outline subset, not arbitrary Markdown."""
    source = re.sub(r'<!--.*?-->', '', source, flags=re.S)
    lines = source.splitlines()
    if lines and lines[0].strip() == '---':
        end = next((i for i in range(1, len(lines)) if lines[i].strip() == '---'), None)
        if end is None:
            raise ValueError('Unclosed outline metadata block')
        lines = lines[end + 1:]
    entries, fence = [], None
    for line in lines:
        match = re.match(r'^ {0,3}(`{3,}|~{3,})(.*)$', line)
        if fence:
            if match and match[1][0] == fence[0] and len(match[1]) >= len(fence) and not match[2].strip():
                fence = None
            continue
        if match:
            fence = match[1]
            continue
        heading = re.match(r'^ {0,3}(#{1,3})[ \t]+(.+?)\s*$', line)
        if heading:
            title = re.sub(r'[ \t]+#+[ \t]*$', '', heading[2])
            entries.append((['title', 'section', 'content'][len(heading[1]) - 1], title))
        elif not entries and line.strip():
            raise ValueError('Place deck metadata in the opening --- block; slide instructions need a heading')
        elif re.match(r'^ {0,3}(?:=+|-+)\s*$', line):
            raise ValueError('Use explicit #, ##, or ### slide headings; ambiguous Setext headings are unsupported')
    if fence:
        raise ValueError('Unclosed fenced code block')
    if not entries:
        raise ValueError('Outline contains no slide headings')
    return entries


def normalized(text):
    return ' '.join(text.split())


def structural(outline, html):
    errors = []
    entries = outline_entries(outline)
    nodes = list(Document(html).root.walk())
    slides = [n for n in nodes if n.has('slide')]
    actual = []
    for i, slide in enumerate(slides, 1):
        types = [t for t in ('title', 'section', 'content') if slide.has(t)]
        kind = types[0] if len(types) == 1 else 'invalid'
        title = next((n.text() for n in slide.children if n.tag == ('h2' if kind == 'content' else 'h1')), '')
        actual.append((kind, normalized(title)))
        if slide.tag != 'section' or not slide.parent or slide.parent.tag != 'main':
            errors.append(f'Slide {i}: expected section.slide directly inside main')
        if kind == 'content':
            children = slide.children
            if not (len(children) == 2 and children[0].tag == 'h2' and children[1].has('slide-body')):
                errors.append(f'Slide {i}: expected h2, .slide-body')
    if actual != [(k, normalized(t)) for k, t in entries]:
        errors.append('Slide types, titles, count, or order differ from the outline')
    for node in nodes:
        attrs = node.attrs
        if node.tag in ('iframe', 'object', 'embed', 'base'):
            errors.append(f'Unsupported rendering element: {node.tag}')
        if node.tag == 'script' and (attrs.get('src') or attrs.get('type') == 'module'):
            errors.append('Scripts must be inline, non-module JavaScript')
        if node.tag == 'link' and attrs.get('rel', '').lower() in ('stylesheet', 'preload', 'modulepreload'):
            errors.append('External rendering link found')
        for key in ('src', 'poster', 'srcset'):
            if key in attrs and (key == 'srcset' or not attrs[key].startswith('data:')):
                errors.append(f'{node.tag}[{key}] must use an embedded data URI; srcset is unsupported')
        if node.tag in ('image', 'use'):
            for key in ('href', 'xlink:href'):
                if key in attrs and not attrs[key].startswith(('data:', '#')):
                    errors.append('SVG references must be embedded or fragment-local')
        if node.tag == 'img' and not attrs.get('src'):
            errors.append('Image has no source')
    styles = '\n'.join([n.text() for n in nodes if n.tag == 'style'] +
                       [n.attrs['style'] for n in nodes if 'style' in n.attrs])
    if re.search(r'@import\b', styles, re.I):
        errors.append('CSS imports are unsupported')
    for url in re.findall(r'url\(\s*[\"\']?([^\)\"\']+)', styles, re.I):
        if not url.strip().startswith(('data:', '#')):
            errors.append('CSS rendering URLs must be embedded')
    scripts = '\n'.join(n.text() for n in nodes if n.tag == 'script')
    # The editor's autosave PUTs the deck and slide.md through serve.py; not a rendering dependency.
    for editor_call in ("fetch(fileName(), { method: 'PUT'", "fetch('slide.md', {"):
        scripts = scripts.replace(editor_call, '')
    if re.search(r'\b(?:fetch\s*\(|XMLHttpRequest\b|WebSocket\s*\(|import\s*\()', scripts):
        errors.append('Runtime network or import API found; inspect and remove the rendering dependency')
    return errors, entries


def prune_verification(directory, keep):
    """Delete older evidence directories, keeping the newest `keep` runs."""
    runs = sorted((d for d in directory.iterdir() if d.is_dir()), key=lambda d: d.name)
    removed = []
    for run in runs[:-keep] if keep else runs:
        for path in sorted(run.rglob('*'), reverse=True):
            path.unlink() if path.is_file() or path.is_symlink() else path.rmdir()
        run.rmdir()
        removed.append(run.name)
    return removed


def browser_checks(deck, output, count, executable=None):
    # Optional authoring dependency; the delivered HTML remains dependency-free.
    from playwright.sync_api import sync_playwright
    import functools
    from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
    import threading

    class QuietHandler(SimpleHTTPRequestHandler):
        def log_message(self, *args):
            pass

    server = ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(QuietHandler, directory=str(deck.parent)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    checks = []
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(executable_path=str(executable) if executable else None, args=['--disable-dev-shm-usage'])
            for mode, url in [('file', deck.as_uri()), ('http', f'http://127.0.0.1:{server.server_port}/{deck.name}')]:
                for width, height in [(1600, 1000), (800, 600)]:
                    page = browser.new_page(viewport={'width': width, 'height': height})
                    faults = []
                    page.on('pageerror', lambda error: faults.append(str(error)))
                    page.goto(url)
                    page.evaluate('async () => { await document.fonts.ready; await Promise.all([...document.images].map(i => i.decode().catch(() => {}))); }')
                    for _ in [0]:
                        page.evaluate('document.activeElement.blur()')
                        page.keyboard.press('Home')
                        for index in range(count):
                            result = page.evaluate('''() => {
                              const s = document.querySelector('.slide:not([hidden])');
                              const visible = [...s.querySelectorAll('*')].filter(e => e.getClientRects().length && !e.closest('svg'));
                              const overflow = visible.some(e => e.clientWidth && e.clientHeight && (e.scrollWidth > e.clientWidth + 1 || e.scrollHeight > e.clientHeight + 1));
                              const regions = [...s.children].filter(e => e.getClientRects().length);
                              const overlap = regions.some((a, i) => regions.slice(i+1).some(b => { const x=a.getBoundingClientRect(), y=b.getBoundingClientRect(); return Math.min(x.right,y.right)-Math.max(x.left,y.left)>1 && Math.min(x.bottom,y.bottom)-Math.max(x.top,y.top)>1; }));
                              const contained = regions.every(e => { const a=e.getBoundingClientRect(), b=s.getBoundingClientRect(); return a.left>=b.left-1 && a.right<=b.right+1 && a.top>=b.top-1 && a.bottom<=b.bottom+1; });
                              return {slide_index: [...document.querySelectorAll('.slide')].indexOf(s), outside_slide: !contained, overflow: overflow || s.dataset.overflow === 'true', overlap, fit: Number(s.dataset.fit || 1), broken_images: [...s.querySelectorAll('img')].some(i => !i.naturalWidth), navigation_overflow: document.querySelector('nav').scrollWidth > innerWidth};
                            }''')
                            result['wrong_slide'] = result.pop('slide_index') != index
                            active = page.locator('.slide:not([hidden])')
                            filename = f'{mode}-{width}x{height}-slide-{index+1}.png'
                            page.screenshot(path=str(output / filename))
                            checks.append(dict(mode=mode, viewport=[width, height], slide=index+1,
                                               screenshot=filename,
                                               screenshot_sha256=hashlib.sha256((output / filename).read_bytes()).hexdigest(), **result))
                            page.keyboard.press('ArrowRight')
                        page.keyboard.press('End')
                        if not page.locator('#next').is_disabled():
                            faults.append('End navigation failed')
                        page.keyboard.press('Home')
                        if not page.locator('#previous').is_disabled():
                            faults.append('Home navigation failed')
                        if count > 1:
                            page.locator('#next').click()
                            page.locator('#previous').click()
                            if not page.locator('#previous').is_disabled():
                                faults.append('Button navigation failed')
                    if faults:
                        checks.append(dict(mode=mode, viewport=[width, height], errors=faults))
                    page.close()
            browser.close()
    finally:
        server.shutdown()
        server.server_close()
    return checks


def main(layout_check=None, slides_only_check=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('outline', type=Path)
    parser.add_argument('--results-dir', type=Path, help='Deck and evidence folder (defaults to outline directory)')
    parser.add_argument('--browser', action='store_true', help='Use installed Playwright and Chromium for file and HTTP checks')
    parser.add_argument('--output', type=Path, help='New evidence directory; defaults to a timestamped directory beside index.html')
    parser.add_argument('--chromium-executable', type=Path, help='Chromium binary for Playwright when the default cached browser is unavailable')
    parser.add_argument('--keep', type=int, default=2, help='Verification runs to retain under verification/ after this run; 0 keeps all')
    if layout_check is not None:
        modes = parser.add_mutually_exclusive_group()
        if slides_only_check is not None:
            modes.add_argument('--slides-only', action='store_true', help='Check deck and supplied figures only')
        modes.add_argument('--no-layout', action='store_true', help='Skip the fixed folder layout check (migration only)')
    args = parser.parse_args()
    outline = args.outline.resolve()
    folder = (args.results_dir or outline.parent).resolve()
    if not folder.is_dir():
        parser.error(f'Missing results folder: {folder}')
    deck = folder / 'index.html'
    stamp = datetime.now(timezone.utc)
    slides_only = getattr(args, 'slides_only', False)
    if slides_only:
        layout_check = slides_only_check
        if args.output and args.output.resolve().is_relative_to(folder / 'verification'):
            parser.error('Keep slides-only evidence outside full verification/')
    evidence = folder / ('verification-slides' if slides_only else 'verification')
    output = args.output or evidence / stamp.strftime('%Y%m%dT%H%M%S%fZ')
    output.mkdir(parents=True, exist_ok=False)
    record = dict(schema_version=2, timestamp=stamp.isoformat(), inputs={}, errors=[], browser={'status': 'not_run'}, visual_review={'status': 'pending'}, reused_results=[])
    if slides_only:
        record['scope'] = 'slides-only'
    try:
        for name, path in [('outline', outline), ('deck', deck), ('validator', Path(__file__).resolve())]:
            record['inputs'][name] = dict(path=str(path), sha256=hashlib.sha256(path.read_bytes()).hexdigest())
        source = outline.read_text()
        errors, entries = structural(source, deck.read_text())
        if outline.name != 'slide.md':
            errors.append('Outline must be named slide.md; legacy slides.md is no longer supported')
        if layout_check is not None and not args.no_layout:
            errors.extend(layout_check(folder, source))
        record.update(errors=errors, slides=[dict(type=k, title=t) for k, t in entries])
        if args.browser and not errors:
            record['browser'] = {'status': 'failed'}
            checks = browser_checks(deck, output, len(entries), args.chromium_executable)
            record['browser'] = dict(status='completed', checks=checks)
            if any(c.get('errors') or any(c.get(k) for k in ('overflow', 'overlap', 'outside_slide', 'wrong_slide', 'broken_images', 'navigation_overflow')) for c in checks):
                record['errors'].append('Browser checks failed; see recorded checks')
            record['review_required'] = [c['screenshot'] for c in checks if c.get('fit', 1) < 0.85]
    except Exception as exc:
        record['errors'].append(f'{type(exc).__name__}: {exc}')
    record['automated_status'] = 'failed' if record['errors'] else 'passed'
    if output.parent == evidence and args.keep:
        record['pruned_runs'] = prune_verification(output.parent, args.keep)
    text = json.dumps(record, indent=2) + '\n'
    (output / 'verification.json').write_text(text)
    if output.parent == evidence:
        (output.parent / 'latest.json').write_text(text)
    print(f"{record['automated_status']}: {output / 'verification.json'}")
    for error in record['errors']:
        print(error)
    return bool(record['errors'])


if __name__ == '__main__':
    raise SystemExit(main())
