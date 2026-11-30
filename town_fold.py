"""Fold thin town x service pages into one page per town (2026-11-30, Trent approved).

Search Console showed Google declining to index most town x service pages: the shared
template left only 4-15% of each page unique. Towns with real search demand (Perrysburg,
Toledo, Sylvania, Maumee) keep their service pages. For the other towns, the patio,
drainage, lawn, leaf and snow pages fold into landscaping-{town}-ohio.html: their
town-specific copy moves into a "Services in {town}" section there (one anchor per
service), the old URLs become noindex redirect stubs to that anchor, and every internal
link is pointed straight at the new home.

build_pages.retire_planning_examples() calls fold(root, redirect_stub) after all pages exist.
"""
import re

FOLD_TOWNS = {'bowling-green': 'Bowling Green', 'holland': 'Holland', 'oregon': 'Oregon',
              'rossford': 'Rossford', 'waterville': 'Waterville', 'whitehouse': 'Whitehouse'}
SERVICES = [  # (file prefix, anchor, label, main service page)
    ('paver-patios-', 'patios', 'Paver patios', 'paver-patios-hardscapes.html'),
    ('drainage-solutions-', 'drainage', 'Drainage', 'drainage-solutions.html'),
    ('lawn-maintenance-', 'lawn', 'Lawn care', 'lawn-maintenance.html'),
    ('leaf-removal-', 'leaf', 'Leaf removal and fall cleanup', 'seasonal-cleanups.html'),
    ('snow-removal-', 'snow', 'Snow removal', 'snow-removal.html'),
]
EXTRA = {'leaf-removal-ottawa-hills-ohio.html': 'seasonal-cleanups.html'}  # no Ottawa Hills town page
# Towns with search demand keep their strong pages and fold only the near-duplicates
# (measured 2026-11-30: 3-11% unique text). Maumee keeps lawn and leaf; Sylvania keeps leaf and snow.
PARTIAL = {'maumee': ('Maumee', ['patios', 'drainage', 'snow']), 'sylvania': ('Sylvania', ['patios', 'drainage', 'lawn'])}
TOWN_NAMES = dict(FOLD_TOWNS, **{k: v[0] for k, v in PARTIAL.items()})


def hub(slug):
    return f'landscaping-{slug}-ohio.html'


def folded():
    out = {f'{pre}{slug}-ohio.html': f'{hub(slug)}#{anchor}' for slug in FOLD_TOWNS for pre, anchor, _, _ in SERVICES}
    for slug, (_, anchors) in PARTIAL.items():
        out.update({f'{pre}{slug}-ohio.html': f'{hub(slug)}#{anchor}' for pre, anchor, _, _ in SERVICES if anchor in anchors})
    out.update(EXTRA)
    return out


FOLDED = folded()


def _txt(s):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', s or '')).strip()


def _extract(html):
    """The town-specific parts of an old page: its H1, hero lead, and any local section."""
    h1 = _txt((re.search(r'<h1[^>]*>(.*?)</h1>', html, re.S) or [None, ''])[1])
    hero = re.search(r'<section class="page-hero.*?</section>', html, re.S)
    lead = ''
    if hero:
        ps = [_txt(p) for p in re.findall(r'<p(?: [^>]*)?>(.*?)</p>', hero.group(0), re.S)]
        ps = [p for p in ps if len(p) > 60 and not p.startswith('Home')]
        lead = ps[0] if ps else ''
    desc = (re.search(r'<meta name="description" content="([^"]*)"', html) or [None, ''])[1]
    if desc and (not lead or lead.startswith('Terramorph helps')):
        lead = re.sub(r'\s*Free estimates\.?$', '', desc).strip()
    local = re.search(r'<section class="section clay-section" id="local">.*?<h2>(.*?)</h2>(.*?)</div>\s*<div class="authority-list">', html, re.S)
    local_h2 = _txt(local.group(1)) if local else ''
    local_ps = [_txt(p) for p in re.findall(r'<p>(.*?)</p>', local.group(2), re.S)] if local else []
    return h1, lead, local_h2, local_ps


def _section(town, blocks):
    parts = []
    for anchor, label, main_page, (h1, lead, local_h2, local_ps) in blocks:
        body = ''.join(f'<p>{p}</p>' for p in ([lead] if lead else []) + local_ps)
        sub = f'<h3>{local_h2}</h3>' if local_h2 and local_h2 != h1 else ''
        parts.append(f'<div class="town-svc-block" id="{anchor}"><h3>{h1 or label}</h3>{body}{sub if not local_ps else ""}'
                     f'<p class="internal-link-row"><a href="{main_page}">{label} at Terramorph &rarr;</a></p></div>')
    return (f'<section class="section town-services-section"><div class="container section-heading compact"><p class="eyebrow">Services in {town}</p>'
            f'<h2>Everything Terramorph does in {town}, on one page.</h2></div><div class="container town-svc-grid">{"".join(parts)}</div></section>\n')


def fold(root, redirect_stub):
    by_town = {}
    for name, target in FOLDED.items():
        p = root / name
        if not p.exists():
            continue
        html = p.read_text()
        if 'http-equiv="refresh"' in html[:800]:
            continue
        for pre, anchor, label, main_page in SERVICES:
            if name.startswith(pre):
                slug = name[len(pre):-len('-ohio.html')]
                if slug in TOWN_NAMES:
                    by_town.setdefault(slug, []).append((anchor, label, main_page, _extract(html)))
                break
    order = [a for _, a, _, _ in SERVICES]
    for slug, blocks in by_town.items():
        hp = root / hub(slug)
        if not hp.exists():
            continue
        t = hp.read_text()
        if 'town-services-section' in t:
            continue
        blocks.sort(key=lambda b: order.index(b[0]))
        sec = _section(TOWN_NAMES[slug], blocks)
        marker = '<section class="section faq-section">'
        t = t.replace(marker, sec + marker, 1) if marker in t else t.replace('</main>', sec + '</main>', 1)
        hp.write_text(t)
    for name, target in FOLDED.items():
        if (root / name).exists():
            page = target.split('#')[0]
            label = 'Terramorph leaf removal and fall cleanup' if page == 'seasonal-cleanups.html' else f'Terramorph in {TOWN_NAMES.get(page[len("landscaping-"):-len("-ohio.html")], "your town")}'
            (root / name).write_text(redirect_stub(target, label))
    # Point every internal link straight at the new home (no redirect hops).
    pat = re.compile(r'href="(' + '|'.join(re.escape(n) for n in FOLDED) + r')"')
    for path in root.glob('*.html'):
        if path.name in FOLDED:
            continue
        t = path.read_text()
        new = pat.sub(lambda m: f'href="{FOLDED[m.group(1)]}"', t)
        if new != t:
            path.write_text(new)
