"""Unique local sections for the town x service pages that people actually search (2026-11-30).

Search Console (connected 2026-11-30) showed Google crawling these pages and declining to
index most of them: the seo_expansion town template made sibling pages 55-83% identical.
Each page listed here gets its own local section (real, general facts about the town and
the work, no invented jobs, prices or permits), and every town x service page drops the
shared review marquee and the generic "needs local judgment" block.

Search demand behind the picks: Search Console queries (90 days to 2026-11-28) and the
Google Ads search terms (04-marketing/search-terms-2026-11/summary.md).

v2_pages.apply() calls apply(name, html) on every page.
"""
import re

TOWN_SERVICE_PREFIXES = ('paver-patios-', 'drainage-solutions-', 'landscaping-', 'lawn-maintenance-',
                         'leaf-removal-', 'snow-removal-', 'retaining-walls-', 'spring-fall-cleanups-')
COLUMBUS_SKIP = ('columbus', 'dublin', 'powell', 'new-albany', 'upper-arlington', 'lewis-center', 'hilliard', 'bexley', 'worthington')


def _section(eyebrow, h2, paras, items, links=None):
    body = ''.join(f'<p>{p}</p>' for p in paras)
    lst = ''.join(f'<div><b>{b}</b><span>{s}</span></div>' for b, s in items)
    row = ('<p class="internal-link-row"><b>Related:</b> ' + ' &middot; '.join(f'<a href="{h}">{t}</a>' for h, t in links) + '</p>') if links else ''
    return (f'<section class="section town-depth-section"><div class="container local-grid"><div><p class="eyebrow">{eyebrow}</p>'
            f'<h2>{h2}</h2>{body}{row}</div><div class="authority-list">{lst}</div></div></section>\n')


PAGES = {
    'paver-patios-perrysburg-ohio.html': [
        _section('Perrysburg hardscapes', 'Patios, walkways and decorative hardscapes for Perrysburg homes.',
                 ['Most hardscape work in Perrysburg starts with the same ground: flat lots on the old Great Black Swamp lake plain, with heavy clay under a thin layer of topsoil. Clay holds water, and water under a patio is what makes pavers sink, heave and separate after a few winters. So every Perrysburg patio is built from the base up: dug to the right depth, a compacted stone base, a solid edge restraint, and a slope that carries water away from the house.',
                  'Newer subdivisions off Hull Prairie, Roachton and Five Point Road usually come with a small builder patio or none at all. Those yards are where most of our patio, seat wall and walkway work happens. Older homes closer to downtown and the river tend to need replacements: settled concrete, cracked walks and steps that no longer line up.'],
                 [('Paver patios', 'Concrete pavers, brick or natural stone, sized for how the space gets used.'),
                  ('Walkways and steps', 'Front walks, side-yard paths and landings that tie the yard together.'),
                  ('Seat walls and fire pit areas', 'Seating built into the patio edge, with room for a fire pit.'),
                  ('Decorative edging', 'Stone, paver or steel edging that keeps beds and lawn clean along the hardscape.'),
                  ('Lighting built in', 'Low-voltage lights in walls, steps and along paths, wired before the pavers go down.')],
                 [('retaining-walls-perrysburg-ohio.html', 'Retaining walls in Perrysburg'), ('outdoor-living.html', 'Outdoor living'), ('fire-pit-installation-toledo-ohio.html', 'Fire pits'), ('outdoor-kitchens-toledo-ohio.html', 'Outdoor kitchens'), ('landscape-lighting-toledo-ohio.html', 'Landscape lighting')]),
    ],
    'retaining-walls-perrysburg-ohio.html': [
        _section('Perrysburg walls', 'Where retaining walls make sense on flat Perrysburg lots.',
                 ['Perrysburg is mostly flat, so a retaining wall here is less often about holding back a hillside and more often about shaping the yard: a raised planting bed along the house, a seat wall around a patio, a step-down where a new home was graded higher than the lot behind it, or a terrace where the yard slopes toward a ditch or the river.',
                  'Along the Maumee, homes off River Road and the downtown bluff do have real grade to deal with, and walls there carry more soil and more water. Either way the wall is built the same way: a compacted base below frost, clean drainage stone and a perforated pipe behind the block, and a block rated for the height. On Perrysburg clay, the drainage behind the wall is what keeps it standing straight.'],
                 [('Seat walls', 'Seating that frames a patio or fire pit.'),
                  ('Raised beds', 'Planting beds lifted out of wet clay so plants drain.'),
                  ('Grade changes', 'Steps and short walls where a new home sits higher than the yard.'),
                  ('River-side slopes', 'Taller walls and terraces where the lot drops toward the Maumee.'),
                  ('Decorative stone walls', 'Natural stone or block walls that finish a front bed.')],
                 [('paver-patios-perrysburg-ohio.html', 'Patios in Perrysburg'), ('retaining-walls.html', 'Retaining walls'), ('drainage-solutions-perrysburg-ohio.html', 'Drainage in Perrysburg')]),
    ],
    'landscaping-perrysburg-ohio.html': [
        _section('Perrysburg yards', 'What Perrysburg landscaping work actually looks like.',
                 ['Terramorph is based in Perrysburg, so this is the town we know best. The jobs here follow the way the town grew. Newer neighborhoods off Hull Prairie, Roachton and Five Point Road were built on flat, heavy clay, and many yards still have builder grading, thin topsoil and a single row of shrubs along the foundation. Those yards usually need drainage sorted out first, then front beds with real depth, a patio out back, and lighting.',
                  'Established homes near downtown, Fort Meigs and River Road have the opposite problem: mature trees, more shade than the original beds were planned for, and decades of overgrowth. That work is redesign, cutting back and replanting rather than starting from bare dirt. Commercial properties around Levis Commons and along the main roads need beds and lawns that stay clean through the season.'],
                 [('New-construction yards', 'Grading, drainage, foundation beds and first plantings.'),
                  ('Front-entry curb appeal', 'Beds, edging, rock or mulch and lighting that finish the house from the street.'),
                  ('Established yards', 'Redesigns and replanting under mature trees.'),
                  ('Patios and outdoor living', 'Paver patios, seat walls and fire pit areas.'),
                  ('Year-round care', 'Mowing, cleanups, mulch and snow removal from the same team.')],
                 [('paver-patios-perrysburg-ohio.html', 'Patios in Perrysburg'), ('drainage-solutions-perrysburg-ohio.html', 'Drainage in Perrysburg'), ('lawn-maintenance-perrysburg-ohio.html', 'Lawn care in Perrysburg'), ('landscaping-cost-perrysburg-ohio.html', 'Landscaping cost in Perrysburg')]),
    ],
    'drainage-solutions-perrysburg-ohio.html': [
        _section('Perrysburg drainage', 'Why Perrysburg yards hold water, and what fixes it.',
                 ['Perrysburg sits on the flat lake plain that used to be the Great Black Swamp. The clay soil takes in water slowly, and a flat lot gives water nowhere to run. Add builder grading that leaves the yard slightly lower than the street, and downspouts that empty right next to the foundation, and you get the standing water and soggy lawns most Perrysburg drainage calls are about.',
                  'The fix depends on where the water comes from. Roof water is usually the biggest source, so buried downspout lines that carry it to the curb or a low outlet solve a lot. Low spots get regrading or a catch basin. Wet areas that stay saturated get a French drain or a swale. We find the cause first, then choose the fix, and never push water onto a neighbor\'s yard.'],
                 [('Downspout lines', 'Roof water carried underground away from the house.'),
                  ('Regrading', 'The yard reshaped so water runs off instead of pooling.'),
                  ('French drains', 'Perforated pipe in stone where the ground stays wet.'),
                  ('Catch basins and swales', 'Surface water collected and moved.'),
                  ('Dry creek beds', 'A rock channel that moves water and looks like a feature.')],
                 [('drainage-solutions.html', 'Drainage solutions'), ('french-drain-cost-toledo-ohio.html', 'French drain cost'), ('landscaping-perrysburg-ohio.html', 'Landscaping in Perrysburg')]),
    ],
    'drainage-solutions-toledo-ohio.html': [
        _section('Toledo drainage', 'Drainage problems on older Toledo lots.',
                 ['Toledo\'s drainage problems look different from the newer suburbs. Many homes are older, on narrower city lots, with basements, mature trees and decades of patios, additions and driveways that each moved water a little closer to the house. Clay soil under the lawn drains slowly, so water that runs toward the foundation tends to stay there.',
                  'Most Toledo drainage work starts at the house: downspouts that dump next to the basement wall, patios or walks that slope the wrong way, and side yards too narrow for water to get past. Fixes are usually buried downspout lines, regrading along the foundation, and French drains or catch basins where water collects, planned around tight access and mature tree roots.'],
                 [('Foundation grading', 'Soil pitched away from the house so water stops sitting at the wall.'),
                  ('Downspout lines', 'Roof water carried underground to a safe outlet.'),
                  ('Tight side yards', 'Drainage planned for narrow lots and hand-dug where needed.'),
                  ('Sloped walks and patios', 'Hardscape that sends water toward the house, corrected.'),
                  ('Around tree roots', 'Trenches routed to protect mature trees.')],
                 [('drainage-solutions.html', 'Drainage solutions'), ('move-water-away-from-house.html', 'Moving water away from the house'), ('landscaping-toledo-ohio.html', 'Landscaping in Toledo')]),
    ],
    'paver-patios-toledo-ohio.html': [
        _section('Toledo patios', 'Patios and walkways for Toledo homes.',
                 ['A lot of Toledo patio work is replacement: an old concrete slab that has cracked or settled toward the house, a brick walk that heaved, or steps that no longer line up. Older city lots also tend to be narrow, with mature trees and limited access, so the plan covers how materials and equipment get to the back yard before anything else.',
                  'Whatever the size, the patio is built from the base up on Toledo\'s clay: excavated to the right depth, a compacted stone base, an edge restraint so the pavers stay tight, and a slope that moves water away from the house and basement.'],
                 [('Slab replacements', 'Old concrete removed and replaced with pavers on a proper base.'),
                  ('Walkways and steps', 'Front walks, side paths and landings rebuilt level.'),
                  ('Small-yard layouts', 'Patios sized to fit narrow city lots.'),
                  ('Access planning', 'Tight gates and side yards planned for before the job starts.')],
                 [('paver-patio-cost-toledo-ohio.html', 'Paver patio cost in Toledo'), ('paver-patio-vs-concrete-patio.html', 'Pavers vs. concrete'), ('retaining-walls-toledo-ohio.html', 'Retaining walls in Toledo')]),
    ],
    'landscaping-toledo-ohio.html': [
        _section('Toledo yards', 'Landscaping for Toledo homes and businesses.',
                 ['Toledo is the biggest and most varied part of our area. Older neighborhoods have mature trees, shade and beds that have been in place for decades, so much of the work is cutting back overgrowth, replanting for shade, and replacing worn walks and patios. Newer edges of the city and nearby subdivisions look more like the suburbs: flat clay lots, builder grading and first plantings.',
                  'Commercial properties across Toledo need something different again: clean beds, consistent mowing and snow plans that keep entrances open. Terramorph handles homes and businesses from the same Perrysburg base, with drainage checked before planting on every job.'],
                 [('Shade replanting', 'Beds redesigned for mature trees and less sun.'),
                  ('Overgrowth cleanup', 'Shrubs cut back, beds cleared and reset.'),
                  ('Walks and patios', 'Worn hardscape replaced on a proper base.'),
                  ('Commercial grounds', 'Beds, mowing and snow for business properties.')],
                 [('lawn-maintenance-toledo-ohio.html', 'Lawn care in Toledo'), ('leaf-removal-toledo-ohio.html', 'Leaf removal in Toledo'), ('commercial-landscaping-toledo-ohio.html', 'Commercial landscaping'), ('drainage-solutions-toledo-ohio.html', 'Drainage in Toledo')]),
    ],
    'landscaping-sylvania-ohio.html': [
        _section('Sylvania yards', 'Landscaping for Sylvania\'s wooded, established lots.',
                 ['Sylvania is known for trees. Many neighborhoods were built around mature woods, and Ten Mile Creek runs through town, so a typical Sylvania yard has more shade, more roots and more leaf litter than the newer lots around Perrysburg. Beds planned for full sun twenty years ago are now under a canopy, and lawns thin out where the shade is heaviest.',
                  'That shapes the work: shade-tolerant planting, beds that work around roots instead of cutting through them, natural stone and mulch that suit a wooded setting, and serious fall cleanups when the leaves come down. Drainage still matters on the flatter parts of town, especially where downspouts empty near the house.'],
                 [('Shade planting', 'Plants chosen for the light the yard actually gets.'),
                  ('Root-aware beds', 'Bed work that protects mature trees.'),
                  ('Natural stone and mulch', 'Materials that fit a wooded lot.'),
                  ('Fall cleanups', 'Heavy leaf removal for wooded properties.'),
                  ('Thin lawns under trees', 'Overseeding with shade blends, or planting beds where grass won\'t grow.')],
                 [('leaf-removal-sylvania-ohio.html', 'Leaf removal in Sylvania'), ('snow-removal-sylvania-ohio.html', 'Snow removal in Sylvania'), ('lawn-maintenance.html', 'Lawn maintenance')]),
    ],
}


def is_town_service(name):
    return (name.startswith(TOWN_SERVICE_PREFIXES) and name.endswith('-ohio.html') and '-cost-' not in name
            and 'northwest' not in name and not any(c in name for c in COLUMBUS_SKIP))


def apply(name, t):
    if not is_town_service(name):
        return t
    # Generic "needs local judgment" block is identical on every town page: remove it.
    t = re.sub(r'<section class="section"><div class="container local-grid"><div><p class="eyebrow">Local fit</p><h2>[^<]*outdoor work needs local judgment\.</h2>.*?</section>\s*', '', t, count=1, flags=re.S)
    # The generic "Why homeowners in X choose Terramorph" cards say nothing about the town or the service.
    t = re.sub(r'<section class="ai-answer-section".*?</section>\s*', '', t, count=1, flags=re.S)
    if name in PAGES and 'town-depth-section' not in t:
        block = ''.join(PAGES[name])
        marker = '<section class="section faq-section">'
        t = t.replace(marker, block + marker, 1) if marker in t else t.replace('</main>', block + '</main>', 1)
    # Never link a folded page (town_fold.py) from a town section.
    import town_fold
    t = re.sub(r'href="(' + '|'.join(re.escape(n) for n in town_fold.FOLDED) + r')"', lambda m: f'href="{town_fold.FOLDED[m.group(1)]}"', t)
    return t
