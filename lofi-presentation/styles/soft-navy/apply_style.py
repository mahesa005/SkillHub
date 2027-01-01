#!/usr/bin/env python3
"""Turn a finished lo-fi deck into the Soft navy style. Text, sizes, and positions stay the same.

    python3 apply_style.py lofi.pptx styled.pptx [--spec spec.json] [--diagrams SVG_FOLDER]

Everything that can be recognized from the shapes is done automatically. Choices that depend on the
content go in the spec, keyed by slide number. Boxes are [left, top, right, bottom] in inches:

    {
      "containers": {"20": [[5.12, 3.17, 9.66, 4.66]]},          one thin box around table-like text
      "grids":      {"11": [{"box": [1.62, 3.8, 9.58, 4.94], "x": [3.59, 5.6, 7.61], "y": [4.37],
                             "cells": [27, 28, 29], "strong": true}]},   several small cards in one box
      "bands":      {"9": {"shape": 7, "box": [0.34, 0.925, 5.96, 4.77]}},   colored column, flush with its box
      "explain":    {"20": [11, 14]}                             cards that explain: pale fill and a border
    }

--diagrams recolors pictures from their SVG source, matched by size (PNG rendered at double size).
Needs python-pptx, Pillow, and Chrome or Chromium for the diagrams.
"""
import argparse, glob, json, os, re, shutil, subprocess, tempfile
from lxml import etree
from PIL import ImageFont
from pptx import Presentation
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls, qn
from pptx.util import Emu

NAVY, EDGE, BLUE = '2C4468', '456490', '3F6698'
ORANGE, ORANGE_EDGE = 'A65A26', 'B06A30'
PURPLE, PURPLE_EDGE = '665686', '7F6EA3'
GREEN_EDGE = '5B8A6F'
INK, HAIR, RULE, GRID = '1A1A1A', 'C5CEDB', '9FB0C8', '8FA3C0'
PALE = {'blue': 'EBF0F7', 'orange': 'FBF0E4', 'purple': 'F1EDF7'}
EDGES = {'blue': EDGE, 'orange': ORANGE_EDGE, 'purple': PURPLE_EDGE}

TEXT = {'1F2328': INK, '14305E': NAVY, '2F66B3': BLUE, 'B8560F': ORANGE, '6B4C93': PURPLE}
FILL = {'14305E': NAVY, '2F66B3': BLUE, 'B8560F': ORANGE_EDGE, 'E8EEF7': PALE['blue'], 'FBF1E9': PALE['orange'],
        'FDF3E8': PALE['orange'], 'FBE6D3': PALE['orange'], 'F4EDF7': PALE['purple'], 'F5F0F9': PALE['purple'],
        'DCE8F7': 'E4EBF4', 'FBEAD1': PALE['orange'], 'ECE1F1': 'E6DFF0', 'E3EFDC': 'E9F1EA'}
LINE = {'14305E': NAVY, '2F66B3': BLUE, 'B8560F': ORANGE_EDGE, '1F2328': INK, '5B84B1': EDGE,
        'C08A3E': ORANGE_EDGE, '9A80B9': PURPLE_EDGE, '7AA36F': GREEN_EDGE}
SVG = {**{k: v for k, v in FILL.items() if k not in ('B8560F',)}, **LINE, 'B8560F': ORANGE, 'A8651A': ORANGE,
       '9A6A1C': ORANGE, '8A5A12': ORANGE}
E = 914400


def solid(c, alpha=None):
    a = f'<a:alpha val="{alpha}"/>' if alpha else ''
    return parse_xml(f'<a:solidFill {nsdecls("a")}><a:srgbClr val="{c}">{a}</a:srgbClr></a:solidFill>')


def outline(c, pt=1.0, alpha=None):
    ln = parse_xml(f'<a:ln {nsdecls("a")} w="{int(pt * 12700)}"/>')
    ln.append(solid(c, alpha) if c else parse_xml(f'<a:noFill {nsdecls("a")}/>'))
    return ln


def paint(sp, fill=None, line=None):
    """Replace fill and outline, keeping the order PowerPoint expects."""
    fills = [qn('a:' + t) for t in ('noFill', 'solidFill', 'gradFill', 'pattFill', 'blipFill', 'grpFill')]
    geo = [qn('a:' + t) for t in ('xfrm', 'custGeom', 'prstGeom')]
    for new, old, before in ((fill, fills, geo), (line, [qn('a:ln')], geo + fills)):
        if new is None: continue
        for e in [e for e in sp if e.tag in old]: sp.remove(e)
        sp.insert(max([i + 1 for i, e in enumerate(sp) if e.tag in before], default=0), new)


def color_of(e):
    c = e.find(qn('a:solidFill') + '/' + qn('a:srgbClr')) if e is not None else None
    return c.get('val') if c is not None else None


def recolor(e, table):
    for c in e.iter(qn('a:srgbClr')): c.set('val', table.get(c.get('val').upper(), c.get('val')))


def strip_theme(shape):
    st = shape._element.find(qn('p:style'))
    if st is not None: shape._element.remove(st)


def rounded(shape, inches):
    g = shape._element.find(qn('p:spPr')).find(qn('a:prstGeom')); g.set('prst', 'roundRect')
    av = g.find(qn('a:avLst'))
    if av is None: av = etree.SubElement(g, qn('a:avLst'))
    for e in list(av): av.remove(e)
    gd = etree.SubElement(av, qn('a:gd')); gd.set('name', 'adj')
    gd.set('fmla', f'val {int(inches * E / min(shape.width, shape.height) * 100000)}')


def put_behind(slide, shape, index=2):
    e = shape._element; e.getparent().remove(e); slide.shapes._spTree.insert(index, e)


def container(slide, box, color=HAIR, pt=.75):
    x0, y0, x1, y1 = box
    b = slide.shapes.add_shape(1, *[Emu(int(v * E)) for v in (x0, y0, x1 - x0, y1 - y0)])
    b.name = 'style_container'; strip_theme(b); paint(b._element.find(qn('p:spPr')), solid('FFFFFF'), outline(color, pt))
    rounded(b, .08); put_behind(slide, b)


def rule(slide, x0, y0, x1, y1, color, pt, behind=False):
    g = slide.shapes.add_connector(1, *[Emu(int(v * E)) for v in (x0, y0, x1, y1)])
    g.name = 'style_rule'; strip_theme(g); paint(g._element.find(qn('p:spPr')), None, outline(color, pt))
    if behind: put_behind(slide, g)


def flush_band(shape, left, box):
    """Make a colored column reach the top, right, and bottom of its container, rounded corners included."""
    i = .004; x1, y0, y1 = box[2] - i, box[1] + i, box[3] - i
    shape.left, shape.top, shape.width, shape.height = [Emu(int(v * E)) for v in (left, y0, x1 - left, y1 - y0)]
    w, h, r = shape.width, shape.height, int(.076 * E); sp = shape._element.find(qn('p:spPr'))
    to = lambda x, y: f'<a:lnTo><a:pt x="{x}" y="{y}"/></a:lnTo>'
    arc = lambda a: f'<a:arcTo wR="{r}" hR="{r}" stAng="{a}" swAng="5400000"/>'
    sp.replace(sp.find(qn('a:prstGeom')), parse_xml(
        f'<a:custGeom {nsdecls("a")}><a:avLst/><a:gdLst/><a:ahLst/><a:cxnLst/><a:rect l="0" t="0" r="r" b="b"/><a:pathLst>'
        f'<a:path w="{w}" h="{h}"><a:moveTo><a:pt x="0" y="0"/></a:moveTo>{to(w - r, 0)}{arc(16200000)}{to(w, h - r)}{arc(0)}'
        f'{to(0, h)}<a:close/></a:path></a:pathLst></a:custGeom>'))


def font_file():
    for n in ('Carlito-Bold.ttf', 'calibrib.ttf', 'Calibri Bold.ttf'):
        try: ImageFont.truetype(n, 20); return n
        except OSError: pass


FONT = font_file()


def text_width(shape):
    w = 0
    for p in shape.text_frame.paragraphs:
        for r in p.runs:
            pt = r.font.size.pt if r.font.size else 12.5
            w += (ImageFont.truetype(FONT, 200).getlength(r.text) / 200 if FONT else .52 * len(r.text)) * pt / 72
    return w


def headings(slide, boxes):
    """The line under a section heading becomes a thin line beside it. Inside a container it is dropped."""
    shapes = list(slide.shapes)
    for g in shapes:
        if not g._element.tag.endswith('cxnSp') or g.height or g.width < 1.5 * E: continue
        ln = g._element.find(qn('p:spPr')).find(qn('a:ln'))
        if color_of(ln) not in ('14305E', 'B8560F', '2F66B3'): continue
        own = [h for h in shapes if h.has_text_frame and h.text_frame.text.strip() and h.left == g.left
               and abs(h.width - g.width) < .15 * E and 0 <= g.top - h.top - h.height < .12 * E]
        if not own: continue
        h = own[0]; accent = color_of(ln) == 'B8560F'; g._element.getparent().remove(g._element)
        x0, x1, y = h.left / E, (g.left + g.width) / E, (h.top + h.height / 2) / E + .01
        if any(a <= x0 and b <= y <= d and x1 <= c for a, b, c, d in boxes): continue
        start = x0 + text_width(h) + .12
        if x1 - start > .1: rule(slide, start, y, x1, y, 'D9B48F' if accent else RULE, 1)


def table(slide, h):
    t = h.table; x0, y0 = h.left / E, h.top / E
    box = [x0 - .08, y0 - .03, (h.left + h.width) / E + .08, y0 + sum(r.height for r in t.rows) / E + .06]
    for z in h._element.iter(qn('a:tcPr')): recolor(z, {'14305E': NAVY, 'FBE6D3': PALE['orange'], 'F4EDF7': PALE['purple'], 'E8EEF7': PALE['blue']})
    for z in h._element.findall('.//' + qn('a:tr'))[-1].iter(qn('a:lnB')):
        for c in z.findall(qn('a:solidFill')): z.replace(c, parse_xml(f'<a:noFill {nsdecls("a")}/>'))
    container(slide, box)
    last = [r.cells[len(t.columns) - 1]._tc.tcPr for r in t.rows]; fill = color_of(last[-1])
    if fill and fill != 'FFFFFF':   # a filled last column becomes one flush band
        for z in last:
            for c in z.findall(qn('a:solidFill')): z.replace(c, parse_xml(f'<a:noFill {nsdecls("a")}/>'))
        b = slide.shapes.add_shape(1, 0, 0, 9, 9); b.name = 'style_band'; strip_theme(b)
        paint(b._element.find(qn('p:spPr')), solid(fill), outline(None))
        flush_band(b, (h.left + sum(c.width for c in list(t.columns)[:-1])) / E, box); put_behind(slide, b, 3)


def chrome():
    for n in ('google-chrome', 'chromium', 'chromium-browser', 'chrome'):
        if shutil.which(n): return n
    raise SystemExit('Chrome or Chromium is needed to render the diagrams')


def svg_heading(m):
    """A heading drawn inside a diagram gets the same side line."""
    size, y, end = float(m['size']), float(m['y']), m['end']
    try: w = ImageFont.truetype('LiberationSans-Bold.ttf', 200).getlength(m['words']) / 200 * size
    except OSError: w = .58 * size * len(m['words'])
    return f'{m["text"]}{m["gap"]}<path d="M{2 + w + 22:.0f},{y - size * .3:.0f} H{end}" fill="none" stroke="#{RULE}" stroke-width="2.8"/>'


def recolor_svg(s):
    s = re.sub(r'(?P<text><text x="2" y="(?P<y>\d+)" font-size="(?P<size>\d+)"[^>]*font-weight="700"[^>]*>(?P<words>[^<]+)</text>)'
               r'(?P<gap>\s*)<path d="M2,\d+ H(?P<end>\d+)"[^>]*/>', svg_heading, s)
    return re.sub(r'#([0-9a-fA-F]{6})', lambda m: '#' + SVG.get(m[1].upper(), m[1]), s)


def diagrams(slides, folder, work):
    sources = {}
    for f in sorted(glob.glob(os.path.join(folder, '*.svg'))):
        s = open(f, encoding='utf-8').read(); w, h = re.search(r'viewBox="0 0 (\d+) (\d+)"', s).groups()
        sources.setdefault((int(w) * 2, int(h) * 2), []).append((f, s))
    for slide in slides:
        for h in slide.shapes:
            if h.shape_type != 13 or not sources.get(h.image.size): continue
            f, s = sources[h.image.size].pop(0); w, t = [v // 2 for v in h.image.size]
            html, png = os.path.join(work, 'd.html'), os.path.join(work, os.path.basename(f) + '.png')
            open(html, 'w', encoding='utf-8').write(f'<meta charset="utf-8"><style>body{{margin:0}}svg{{display:block}}</style>{recolor_svg(s)}')
            subprocess.run([chrome(), '--headless', '--no-sandbox', '--disable-gpu', '--force-device-scale-factor=2', f'--window-size={w},{t}',
                            f'--screenshot={png}', 'file://' + html], check=True, capture_output=True)
            blip = h._element.find('.//' + qn('a:blip')); old = blip.get(qn('r:embed'))
            blip.set(qn('r:embed'), slide.part.get_or_add_image_part(png)[1]); slide.part.drop_rel(old)


def style(slide, n, spec):
    get = lambda k, d: spec.get(k, {}).get(str(n), d)
    boxes, grids, band, explain = get('containers', []), get('grids', []), get('bands', {}), get('explain', [])
    headings(slide, boxes)
    cells = {i for g in grids for i in g['cells']}
    for h in list(slide.shapes):
        if h.name.startswith(('progress_', 'style_')): continue
        if getattr(h, 'has_chart', False) and h.has_chart: recolor(h.chart._chartSpace, {**TEXT, **FILL}); continue
        for q in ('a:rPr', 'a:endParaRPr', 'a:defRPr'):
            for r in h._element.iter(qn(q)): recolor(r, TEXT)
        if getattr(h, 'has_table', False) and h.has_table: table(slide, h); continue
        sp = h._element.find(qn('p:spPr'))
        if sp is None or h.is_placeholder or h.shape_type == 13: continue
        ln = sp.find(qn('a:ln')); fill, edge = color_of(sp), color_of(ln); pt = int(ln.get('w', 12700)) / 12700 if ln is not None else 0
        g = sp.find(qn('a:prstGeom')); kind = g.get('prst') if g is not None else ''; big = h.height > .3 * E and h.width > E
        if h.shape_id in cells: paint(sp, parse_xml(f'<a:noFill {nsdecls("a")}/>'), outline(None)); g.set('prst', 'rect'); continue
        if h.shape_id in explain:
            k = 'orange' if edge == 'B8560F' or fill in ('FBF1E9', 'FDF3E8') else 'purple' if fill in ('F4EDF7', 'F5F0F9') else 'blue'
            paint(sp, solid(PALE[k]), outline(EDGES[k])); rounded(h, .07); continue
        if band and h.shape_id == band['shape']: flush_band(h, h.left / E, band['box']); recolor(sp, FILL); continue
        if h._element.tag == qn('p:sp') and big and kind == 'rect' and fill == '14305E':   # no dark blocks
            paint(sp, solid('FFFFFF'), outline(NAVY, 1.6, 80000)); l, t, r, b = h.left, h.top, h.left + h.width, h.top + h.height
            for o in slide.shapes:   # white text on the block turns navy, also when it sits in its own text box
                if o.has_text_frame and l <= o.left and t <= o.top and o.left + o.width <= r and o.top + o.height <= b:
                    for q in o._element.iter(qn('a:rPr')): recolor(q, {'FFFFFF': NAVY})
            continue
        if h._element.tag == qn('p:sp') and big and fill in ('FBF1E9', 'FDF3E8') and not edge:   # no pale card without a border
            paint(sp, solid(PALE['orange']), outline(ORANGE_EDGE)); continue
        f = sp.find(qn('a:solidFill'))
        if f is not None: recolor(f, FILL)
        if edge:
            c, alpha = LINE.get(edge, edge), None
            if h._element.tag == qn('p:sp') and edge == '14305E':
                if pt >= 2: alpha = 80000       # key point: navy at 80%
                else: c = EDGE                  # ordinary card: soft navy
            thin = h._element.tag == qn('p:sp') and min(h.width, h.height) > .3 * E
            x = ln.find(qn('a:solidFill') + '/' + qn('a:srgbClr')); x.set('val', c)
            if alpha: x.append(parse_xml(f'<a:alpha {nsdecls("a")} val="{alpha}"/>'))
            if thin: ln.set('w', str(int(pt * .8 * 12700)))
    for g in grids:
        x0, y0, x1, y1 = g['box']; c, w = (GRID, 1) if g.get('strong') else (HAIR, .75)
        for x in g.get('x', []): rule(slide, x, y0 + .07, x, y1 - .07, c, w, True)
        for y in g.get('y', []): rule(slide, x0 + .1, y, x1 - .1, y, c, w, True)
        container(slide, g['box'], *((EDGE, 1.25) if g.get('strong') else ()))
    for b in boxes + ([band['box']] if band else []): container(slide, b)


def main():
    a = argparse.ArgumentParser(); a.add_argument('deck'); a.add_argument('out'); a.add_argument('--spec'); a.add_argument('--diagrams')
    a = a.parse_args(); p = Presentation(a.deck); spec = json.load(open(a.spec, encoding='utf-8')) if a.spec else {}
    with tempfile.TemporaryDirectory() as work:
        if a.diagrams: diagrams(p.slides, a.diagrams, work)
    for l in [p.slide_master, *p.slide_layouts]:
        for h in l.shapes:
            for r in h._element.iter(qn('a:rPr'), qn('a:defRPr')): recolor(r, TEXT)
    for n, s in enumerate(p.slides, 1): style(s, n, spec)
    p.save(a.out)


if __name__ == '__main__':
    main()
