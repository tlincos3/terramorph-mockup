"""Columbus (Central Ohio) pages, wave 1 (2026-11-30, from Ty's v2 handoff).

14 pages: a hub, 5 Columbus service pages and 8 suburb pages. Source package:
~/projects/terramorph/04-marketing/columbus-handoff-2026-11-29/ (README, page plan,
specs, research and research/do-not-claim.md). Every fact here comes from that
research, checked November 2026.

House rules for these pages (Ty's package plus Trent's review, 2026-11-30):
  * One company, one site: the Perrysburg address and 419 number stay. Never a
    Columbus office, "based in", "local to", "our Columbus crews", Columbus jobs or
    Columbus reviews. Installs are by vetted, insured Central Ohio partner crews.
  * The same honesty line on every page (HONESTY), never reworded.
  * No town-level census values in the copy (Trent: they read like they were written
    for Google). Housing age is kept where it explains the work.
  * Marketplace (Angi / HomeAdvisor) price figures stay off unless Trent turns on
    SHOW_MARKET_PRICES. Every price answer is "fixed, written quote after a site visit".
  * No lawn mowing, fertilizer or weed control on Columbus pages. No neighborhood names.
  * Reviews on these pages are labelled as Northwest Ohio clients.
  * Photos are real Terramorph projects, alt text ends "Terramorph project, Northwest Ohio".

build_pages.py calls build(globals()); v2_pages.apply() skips its generic gallery for
these files and adds the Central Ohio cross-links on the NW Ohio service pages.
"""
import json
import re

SHOW_MARKET_PRICES = False  # Angi / HomeAdvisor Columbus figures. Off by Trent's call, 2026-11-30.

HUB = 'landscaping-columbus-ohio.html'
PATIOS = 'paver-patios-columbus-ohio.html'
WALLS = 'retaining-walls-columbus-ohio.html'
DRAINAGE = 'drainage-solutions-columbus-ohio.html'
DESIGN = 'landscape-design-columbus-ohio.html'
NATIVE = 'native-landscaping-columbus-ohio.html'
SERVICE_FILES = [PATIOS, WALLS, DRAINAGE, DESIGN, NATIVE]
TOWNS = ['Dublin', 'Powell', 'New Albany', 'Upper Arlington', 'Lewis Center', 'Hilliard', 'Bexley', 'Worthington']


def town_file(town):
    return f"landscaping-{town.lower().replace(' ', '-')}-ohio.html"


TOWN_FILES = [town_file(t) for t in TOWNS]
FILES = [HUB] + SERVICE_FILES + TOWN_FILES

COLUMBUS_TOWNS = ['Columbus', 'Dublin', 'Powell', 'New Albany', 'Upper Arlington', 'Lewis Center',
                  'Hilliard', 'Westerville', 'Worthington', 'Gahanna', 'Delaware', 'Bexley', 'Grove City']
COLUMBUS_AREA_SERVED = ([{"@type": "AdministrativeArea", "name": "Franklin County, OH"},
                         {"@type": "AdministrativeArea", "name": "Delaware County, OH"}]
                        + [{"@type": "City", "name": t + ", OH"} for t in COLUMBUS_TOWNS])

HONESTY = ('<b>How Columbus projects work:</b> Terramorph is based in Perrysburg, Ohio. Every Central Ohio project is designed, '
           'quoted and managed by Terramorph, and built by vetted, insured local install partners we hold to the same standard '
           'as our own crews. One contract, one warranty, one point of contact.')
CHECKED = 'Checked November 2026. Rules change, so we confirm with the city for every project.'
QUOTE_LINE = 'Terramorph quotes every project as a fixed, written price after a site visit.'

# Official sources, each read for Ty's research (November 2026).
SRC = {
    'columbus': 'https://www.columbus.gov/files/sharedassets/city/v/2/bzs/building/typical-residential-projects-2026.pdf',
    'dublin': 'https://dublinohiousa.gov/planning/administrative-permits',
    'powell': 'https://www.cityofpowell.us/',
    'newalbany': 'https://newalbanyohio.org/answers/permitting/',
    'newalbany_packet': 'https://newalbanyohio.org/wp-content/uploads/2025/07/Residential-application-packet.pdf',
    'ua': 'https://www.upperarlingtonoh.gov/490/Good-Neighbor-Guidelines',
    'ua_fees': 'https://www.upperarlingtonoh.gov/238/Fees',
    'orange_fees': 'https://www.orangetwp.org/wp-content/uploads/2026/04/2026-Master-Fee-Schedule-1-1.pdf',
    'orange_zoning': 'https://www.orangetwp.org/wp-content/uploads/2026/04/Orange-Zoning-Res-02_03_26.pdf',
    'delaware_drainage': 'https://soilandwater.co.delaware.oh.us/drainage-review-permit/',
    'hilliard': 'https://hilliardohio.gov/building-standards-division/',
    'bexley': 'https://bexley.org/building/',
    'worthington': 'https://worthington.org/468/Permit-Applications',
    'worthington_guide': 'https://worthington.org/DocumentCenter/View/156/Design-Guidelines',
    'gahanna': 'https://gahanna.gov/315/Permits',
    'soils': 'https://websoilsurvey.nrcs.usda.gov',
    'backyards': 'https://www.communitybackyards.org/',
    'tradein': 'https://www.communitybackyards.org/invasive-trade-in-program',
    'raingarden': 'https://www.communitybackyards.org/rain-garden-rebate',
    'greenspot': 'https://www.columbus.gov/Government/Mayors-Office/Sustainable-Columbus/GreenSpot/GreenSpot',
    'epa_fire': 'https://codes.ohio.gov/ohio-administrative-code/rule-3745-19-03',
    'invasive_rule': 'https://codes.ohio.gov/ohio-administrative-code/rule-901:5-30-01',
}


def _a(key, label):
    return f'<a href="{SRC[key]}" target="_blank" rel="noopener">{label}</a>'


def _ph(stem, alt):
    return (f'assets/{stem}.webp', f'{alt}. Terramorph project, Northwest Ohio')


# ---------------------------------------------------------------------------
# Market prices (only shown if SHOW_MARKET_PRICES is turned on)
# ---------------------------------------------------------------------------
MARKET = {
    PATIOS: 'Marketplace site Angi puts a typical Columbus paver patio at $8 to $24 per square foot, with concrete pavers around $8 to $14, brick or clay $10 to $19 and natural stone $14 to $48 (Angi, updated April 2026).',
    WALLS: "Angi's Columbus estimate for a retaining wall averages $3,970, typically $3,500 to $4,440 (updated February 2026). Taller walls need a structural engineer.",
    DRAINAGE: "Angi's Columbus estimates put French drains at $20 to $50 per linear foot and a whole-yard drainage system at about $8,094 on average (updated June 2026).",
    DESIGN: "HomeAdvisor's archived Columbus figure (August 2024) put landscape design at about $2,503 on average.",
}


def _market(name):
    return f'<p>{MARKET[name]} Those are marketplace estimates, not Terramorph prices.</p>' if SHOW_MARKET_PRICES and name in MARKET else ''


# ---------------------------------------------------------------------------
# Shared FAQs
# ---------------------------------------------------------------------------
def _town_shared_faqs(town):
    return [
        (f'Do you have a {town} office?', f'No. Terramorph is based in Perrysburg. {town} projects are designed and managed by our team and installed by vetted, insured Central Ohio partner crews under one Terramorph contract and warranty.'),
        ('How do I get a quote?', 'Use the form or call 419-873-6801 with photos and your address. We schedule a site visit and send a fixed, written quote.'),
        ('Can you handle the city paperwork?', 'We tell you what your project needs from the city and prepare the plans and drawings it asks for. Who applies depends on the city and the project; we will say which when we quote.'),
    ]


# ---------------------------------------------------------------------------
# Page data
# ---------------------------------------------------------------------------
# Each page: title, desc, h1, eyebrow, lead, hero (stem, alt), answer, chapters, faqs,
# service schema (name, extras), crumb label, links, cta.
# Chapter: dict(eyebrow, h2, paras=[...], items=[(b, s)], photo=(src, alt) | None, html='', id='')

def _steps_items():
    return [('1. Tell us about the yard', 'Send photos and your address. Photos help us come prepared.'),
            ('2. Site visit and design', 'A Terramorph designer walks the property, measures, and plans the work.'),
            ('3. One fixed, written quote', 'One price and one contract, before anything is built.'),
            ('4. Install and final walk-through', 'An insured local partner crew builds it. Terramorph runs the schedule and signs off at the final walk-through.')]


def _permit_rows(rows):
    """rows = [(place, rule, source_key or None)] rendered as a stacked list that fits a phone."""
    out = ''.join(f'<div class="tm-permit-row"><b>{p}</b><span>{r}{" " + _a(k, "City page") if k else ""}</span></div>' for p, r, k in rows)
    return f'<div class="tm-permits">{out}</div><p class="tm-checked">{CHECKED}</p>'


PAGES = {}

PAGES[HUB] = dict(
    title='Landscaping in Columbus, OH: Design and Build | Terramorph',
    desc='Landscape design, paver patios, retaining walls and drainage across Columbus, Dublin, Powell and New Albany. Written quotes from Terramorph.',
    crumb='Columbus', h1='Design/build landscaping for Columbus and Central Ohio.',
    eyebrow='Now booking Central Ohio for 2027',
    lead='The same design/build team behind 220+ five-star Northwest Ohio reviews now plans and manages patios, walls, drainage and native landscapes across the Columbus suburbs.',
    hero=('real-modern-stone-wall', 'Modern stone retaining wall and planting beds'),
    answer='Terramorph is a design/build landscaping company based in Perrysburg, Ohio, now taking projects in Columbus and its suburbs for the 2027 season: paver patios, retaining walls, yard drainage, landscape design and native gardens. Terramorph designs, quotes and manages every Central Ohio project, and vetted, insured local partner crews do the installs under one Terramorph contract. Every quote is fixed and written after a site visit.',
    service=('Landscaping', ['Landscape Design', 'Paver Patios', 'Retaining Walls', 'Yard Drainage']),
    cta='Request a Site Visit',
    chapters=[
        dict(eyebrow='The process', h2='How a Columbus project works.',
             paras=['Terramorph does not have a Columbus office, and we will not pretend to. What we have is a design and project-management team that has built patios, walls and drainage systems across Northwest Ohio for years, and a set of insured Central Ohio install partners chosen for each type of work.',
                    'You deal with Terramorph from the first call to the final walk-through. We design the project, write one contract, manage the schedule, check the work as it goes, and sign off at the end. The partner crew builds to our plan.'],
             items=_steps_items(), photo=_ph('real-hardscape', 'Paver patio with seat wall and planting beds')),
        dict(eyebrow='Before we quote', h2='Why Central Ohio yards need a plan first.',
             paras=["Most of the Columbus metro sits on glacial till, a dense mix of clay, silt and stone left by the last ice sheet. The USDA's soil survey maps somewhat poorly drained Crosby soils across the west side, Bennington and wetter Pewamo soils on the east side, and Blount soils across much of Delaware County to the north.",
                    f'Somewhat poorly drained means the ground stays wet for long stretches in spring. That decides how deep a patio base needs to go, where a wall needs drainage stone, and whether a low spot needs a drain before anything else. So we check water and base conditions on every property before quoting. You can look up the mapped soils at your own address on the {_a("soils", "USDA Web Soil Survey")}.'],
             photo=_ph('real-drainage', 'Drainage trench with stone and pipe')),
        dict(eyebrow='Permits', h2='Permits in the City of Columbus.',
             paras=[f'Columbus Building and Zoning Services publishes a list of common residential projects. It lists "Install a patio" and "Build a retaining wall 4 feet high or less, from bottom of footer" as projects that do not need a permit. Walls over 4 feet from the bottom of the footer need plans sealed by an architect or engineer. Fences over 6 feet, decks and pools need permits, and historic or overlay districts can add their own approvals. {_a("columbus", "Read the city list")}.',
                    f'The suburbs are different. Most require a zoning certificate or permit for a patio, and each one has its own fees and review times. Each town page below lists what that city publishes. {CHECKED}']),
        dict(eyebrow='Local programs', h2='Programs worth knowing about.',
             paras=[f'Franklin Soil and Water runs {_a("backyards", "Community Backyards")}, which has helped homeowners with rain barrels, native plants and rain gardens, and an invasive plant trade-in that pays residents toward native replacements. The City of Columbus runs {_a("greenspot", "GreenSpot")}. The 2026 rounds of these programs are closed and are expected to reopen in spring 2027, and the amounts and participating communities change each year.',
                    'These programs pay the homeowner directly. Terramorph does not get anyone a rebate, but we can design a planting or rain garden that fits a program\'s rules when it reopens.']),
    ],
    faqs=[
        ('Do you have an office in Columbus?', 'No. Terramorph is based in Perrysburg. Central Ohio projects are designed and managed by our team and installed by vetted, insured local partner crews under one Terramorph contract and warranty.'),
        ('Which Columbus suburbs do you serve?', 'Dublin, Powell, New Albany, Upper Arlington, Lewis Center, Hilliard, Bexley and Worthington first, plus Westerville, Gahanna, Delaware and Grove City. Send your address and we will confirm.'),
        ('Do I need a permit for a patio in Columbus?', 'In the City of Columbus, Building and Zoning Services lists installing a patio as not needing a permit. Most suburbs require a zoning certificate or permit; see your town\'s page. We confirm for every project.'),
        ('Who does the installation?', 'A vetted, insured Central Ohio partner crew, chosen for that type of work. Terramorph designs the project, writes the contract, manages the schedule and signs off at the final walk-through.'),
        ('How do I get a quote?', 'Use the form or call 419-873-6801 with photos and your address. We schedule a site visit and send a written, fixed quote.'),
        ('When should I book for spring 2027?', 'Winter. Several suburbs ask homeowners to apply for zoning approval before the spring rush (Dublin says so directly), and design takes time.'),
    ],
)

PAGES[PATIOS] = dict(
    title='Paver Patios in Columbus, OH | Terramorph',
    desc='Paver patios, walkways and seat walls for Columbus, Dublin, Powell and New Albany homes. Base and drainage planned first. Written quotes.',
    crumb='Paver Patios', h1='Paver patios built for Central Ohio clay.',
    eyebrow='Paver patios in Columbus and Central Ohio',
    lead='Patios, walkways, seat walls and fire pit areas for Columbus-area homes, designed and managed by Terramorph. The base, slope and drainage are planned before a single paver is picked.',
    hero=('real-patio', 'Finished paver patio behind a home'),
    answer='Terramorph designs and manages paver patio projects across Columbus and its suburbs: patios, walkways, seat walls, steps and fire pit areas. Because much of the metro is mapped as somewhat poorly drained clay till, every patio is planned from the base up: excavation depth, a compacted base, edge restraint and slope away from the house. Installs are by vetted, insured Central Ohio hardscape partners. Every quote is fixed and written after a site visit.',
    service=('Paver Patios', ['Walkways']),
    cta='Plan My Columbus Patio',
    chapters=[
        dict(eyebrow='Built from the bottom', h2='What goes into a patio that lasts here.',
             paras=['A patio fails from underneath. When pavers sink, heave or separate, the cause is almost always the base: not dug deep enough, not compacted in layers, or sitting on ground that stays wet.',
                    'Around Columbus that matters more than most places. The USDA maps Crosby, Bennington and Blount soils across large parts of the metro, and all three are rated somewhat poorly drained. Seasonal wetness and freeze-thaw cycles work on a weak base every winter. So the plan starts with excavation depth, a compacted stone base, a solid edge restraint, and a slope that carries water away from the house.'],
             items=[('Excavation', 'Dug to the depth the soil and the use call for.'), ('Compacted base', 'Stone placed and compacted in layers, not dumped in one lift.'),
                    ('Edge restraint', 'Keeps the pavers from creeping apart at the edges.'), ('Slope', 'Planned so water runs away from the house, not toward it.')],
             photo=_ph('real-brick-patio-timber-edge', 'Brick paver patio with a clean edge')),
        dict(eyebrow='Materials', h2='Choosing the paver.',
             paras=['Concrete pavers are the most common choice: many colors and shapes, consistent sizes, and easy to replace one at a time. Brick and clay pavers give a classic look that suits older homes. Natural stone costs more and varies piece to piece, which is exactly why some people want it.',
                    'The material is picked after the base is planned, not before. A good base under a modest paver outlasts an expensive stone set on a weak one.'],
             items=[('Concrete pavers', 'Widest range of looks, consistent, easy to repair.'), ('Brick or clay', 'Classic color that holds over time, suits older homes.'), ('Natural stone', 'Each piece different, the most custom look.')],
             photo=_ph('real-brick-paver-walkway', 'Brick paver walkway leading to a front door')),
        dict(eyebrow='Pricing', h2='What sets the price of a Columbus patio.',
             paras=['Patio prices move with size, material, base depth, access for equipment, and how much drainage work the yard needs. Two patios the same size can be very different jobs.',
                    _market(PATIOS).replace('<p>', '').replace('</p>', '') or 'We do not post a per-square-foot number, because the base and access change it more than the paver does.',
                    QUOTE_LINE],
             items=[('Size and shape', 'Curves and multiple levels take more cutting and labor.'), ('Material', 'Concrete, brick or natural stone.'), ('Base and drainage', 'Deeper bases on wet ground, plus any drains the yard needs.'), ('Access', 'Whether equipment can reach the back yard.')]),
        dict(eyebrow='Permits', h2='Patio permits by town.',
             paras=['Patio rules are set city by city. Here is what each city publishes:'],
             html=_permit_rows([
                 ('Columbus', 'No permit needed for a patio, per Building and Zoning Services.', 'columbus'),
                 ('Dublin', 'Certificate of Zoning Plan Approval; 5 to 7 business day review.', 'dublin'),
                 ('Powell', 'Residential zoning certificate; $75 patio review fee.', 'powell'),
                 ('New Albany', 'Plan review and permit; $30 zoning fee (July 2025 packet).', 'newalbany'),
                 ('Upper Arlington', 'Certificate of Zoning Compliance; $50.', 'ua'),
                 ('Lewis Center (Orange Township)', 'Zoning permit; $100.', 'orange_fees'),
                 ('Hilliard', 'Permit required for patios.', 'hilliard'),
                 ('Westerville', 'Zoning certificate; no fee.', None),
                 ('Gahanna', 'No residential patio permit on the city chart.', 'gahanna'),
             ])),
        dict(eyebrow='Add-ons', h2='Seat walls, steps, fire pits and light.',
             paras=[f'A patio usually works better with something around it: a seat wall at the edge, steps down from the door, a walkway to the drive, or low-voltage lights on the wall caps. For fire pits, Ohio EPA allows recreational fires no more than 3 feet across and 2 feet high, burning clean, seasoned firewood or natural gas ({_a("epa_fire", "Ohio Administrative Code 3745-19-03")}). Cities can add their own rules, so we check yours.'],
             items=[('Seat walls', 'Extra seating that also frames the patio.'), ('Steps and landings', 'Safe transitions from the door to the patio.'), ('Fire pit areas', 'Sized to the Ohio EPA rule and your city\'s.'), ('Walkways', 'A paver path that ties the patio to the rest of the yard.'), ('Lighting', 'Low-voltage lights in walls and along paths.')],
             photo=_ph('real-deck-patio-landing', 'Paver landing at the bottom of deck steps')),
    ],
    faqs=[
        ('Do you need a permit for patio pavers in Columbus?', 'Not in the City of Columbus: its Building and Zoning Services list says installing a patio does not need a permit. Dublin, Powell, New Albany, Upper Arlington, Hilliard and Orange Township do require a zoning certificate or permit. We confirm for each project.'),
        ('What does a paver patio cost in Columbus?', ("Angi's 2026 Columbus estimate is $8 to $24 per square foot depending on material. " if SHOW_MARKET_PRICES else '') + 'Terramorph gives a fixed written price after seeing the site, because base depth, access and drainage change the number.'),
        ('Are pavers good for patios on clay soil?', 'Yes, when the base is built for it. Much of the metro is mapped as somewhat poorly drained till, so we plan excavation depth, compaction and slope before choosing the paver.'),
        ('How long does a patio install take?', 'It depends on size, access and permits. We give a schedule with the quote; permit review alone can be 5 to 7 business days in Dublin and Westerville.'),
        ('Can you add a fire pit or seat wall?', 'Yes. Ohio EPA allows recreational fires up to 3 feet across and 2 feet high with clean seasoned firewood or natural gas; we check your city\'s rules too.'),
        ('Who builds my patio?', 'A vetted, insured Central Ohio hardscape partner, under Terramorph\'s design, contract and final inspection.'),
    ],
)

PAGES[WALLS] = dict(
    title='Retaining Walls in Columbus, OH | Terramorph',
    desc='Segmental block and stone retaining walls for Columbus-area slopes, ravines and terraces. Footings and drainage planned first. Written quotes.',
    crumb='Retaining Walls', h1='Retaining walls for Columbus slopes, ravines and terraced yards.',
    eyebrow='Retaining walls in Columbus and Central Ohio',
    lead='Block and stone retaining walls that hold a slope, level a yard or terrace a planting bed, designed and managed by Terramorph and built by insured Central Ohio hardscape partners.',
    hero=('real-retaining-block', 'Segmental block retaining wall'),
    answer='Terramorph designs and manages retaining wall projects in Columbus and its suburbs: segmental block walls, natural stone walls, terraced beds, seat walls and steps. Walls are planned around what makes them fail, which is water behind the wall, a weak base, or a block not rated for the height. In the City of Columbus, walls over 4 feet measured from the bottom of the footer need sealed plans. Installs are by vetted, insured Central Ohio partners, and every quote is fixed and written after a site visit.',
    service=('Retaining Walls', []),
    cta='Plan My Retaining Wall',
    chapters=[
        dict(eyebrow='Built to stay straight', h2='Why walls fail, and how we prevent it.',
             paras=['A retaining wall holds back soil, and wet soil is heavy. Most walls that lean, bulge or crack fail for one of three reasons: water builds up behind the wall with nowhere to go, the base under the first course was too shallow or not compacted, or the wall was built taller than its block and design can handle.',
                    'Each of those is decided before the first block is set. The plan covers the base and footing, clean drainage stone behind the wall, a perforated drain to carry water out, and a block or stone rated for the height.'],
             items=[('Drainage behind the wall', 'Stone and a perforated pipe so water never builds up pressure.'), ('Base and footing', 'Dug and compacted for the height and the soil.'), ('The right block', 'Rated for the wall height, with geogrid where the design calls for it.')],
             photo=_ph('real-retaining', 'Block retaining wall holding a planted slope')),
        dict(eyebrow='The ground', h2='Central Ohio ground conditions.',
             paras=["The USDA soil survey maps steep Lybrand soils, on 12 to 25 percent slopes, along the ravines that run toward the Olentangy and Scioto rivers. Those slopes are where many Columbus-area walls get built, and they bring both erosion and extra soil pressure.",
                    f'Near the Scioto in Dublin, the survey also maps Milton and Ritchey soils, where limestone can sit close to the surface. Shallow rock changes how deep a footing can go and how the digging is done. We look at the mapped soils and the site itself before designing a wall. You can check your own address on the {_a("soils", "USDA Web Soil Survey")}.']),
        dict(eyebrow='Permits', h2='The 4-foot rule in Columbus.',
             paras=[f'In the City of Columbus, Building and Zoning Services lists retaining walls "4 feet high or less, from bottom of footer" as not needing a permit. Taller walls need plans sealed by an architect or engineer. {_a("columbus", "Read the city list")}.',
                    'The measurement starts at the bottom of the footer, not at the ground. A wall that shows about 3 feet above grade can still cross the 4-foot line once the buried footing is counted. New Albany\'s fee schedule likewise lists a line for "Walls over 4ft (from bottom of footing to top of wall)." Other suburbs set their own rules, and we confirm with your city before quoting.',
                    CHECKED]),
        dict(eyebrow='Pricing', h2='What sets the price of a retaining wall.',
             paras=['Length and height drive most of the cost, then the block or stone, the drainage behind the wall, and access for equipment. Taller walls also need a structural engineer.',
                    _market(WALLS).replace('<p>', '').replace('</p>', '') or 'We do not post an average, because wall height alone can change the price several times over.',
                    QUOTE_LINE],
             items=[('Length and height', 'Taller walls need more block, deeper bases and often geogrid.'), ('Material', 'Segmental block or natural stone.'), ('Drainage', 'Stone and pipe behind the wall, and where it outlets.'), ('Engineering', 'Required for walls over the 4-foot line in Columbus.')]),
        dict(eyebrow='More than a wall', h2='Walls that do more.',
             paras=['A wall can also be a seat at the edge of a patio, a set of terraced planting beds on a slope, or steps that make a hill walkable. Walls on wet ground are often paired with drainage work so the water that caused the problem goes somewhere useful.'],
             items=[('Seat walls', 'Seating around a patio or fire pit.'), ('Terraced beds', 'A steep slope turned into level planting areas.'), ('Steps', 'Built into the wall so the slope is usable.'), ('Walls with drainage', 'Planned together with our drainage work.')],
             photo=_ph('real-estate-stone-wall', 'Natural stone wall along a lawn')),
    ],
    faqs=[
        ('Do I need a permit for a retaining wall in Columbus?', 'In the City of Columbus, walls 4 feet or less measured from the bottom of the footer do not need one; taller walls need a permit with sealed plans. Suburbs differ, so we confirm with your city.'),
        ('How much does a retaining wall cost in Columbus?', ("Angi's 2026 Columbus estimate averages about $3,970. " if SHOW_MARKET_PRICES else '') + 'Length, height, block and drainage set the real number; we quote a fixed price after a site visit.'),
        ('Who is responsible for replacing a retaining wall?', 'Usually the owner of the property the wall sits on, but shared walls and HOA areas vary. Check your deed or HOA documents. We can assess a failing wall and quote a rebuild.'),
        ('Why do retaining walls lean or bulge?', 'Most often water pressure behind the wall, a weak base, or a wall too tall for its design. Drainage stone, a perforated drain and a proper base prevent it.'),
        ("What's the best material for a wall here?", 'Segmental concrete block suits most residential walls; natural stone suits lower, decorative walls. We pick for height and look.'),
        ('Who builds the wall?', 'A vetted, insured Central Ohio hardscape partner, built to Terramorph\'s design and inspected by Terramorph.'),
    ],
)

PAGES[DRAINAGE] = dict(
    title='Yard Drainage in Columbus, OH | Terramorph',
    desc='Standing water, soggy lawns and downspout runoff fixed across Columbus, Powell, Hilliard and Lewis Center. Diagnosis first, then the right drain.',
    crumb='Drainage', h1="Yard drainage and French drains for Central Ohio's wet clay.",
    eyebrow='Yard drainage in Columbus and Central Ohio',
    lead='Standing water, soggy lawns, wet foundations and downspout runoff, traced to the cause first and then fixed with the right drain, grade or planting.',
    hero=('real-drainage', 'Drainage trench with stone and pipe'),
    answer='Terramorph diagnoses and fixes yard drainage problems in Columbus and its suburbs: standing water, soggy lawns, downspout runoff and low spots. Much of the metro sits on glacial till that the USDA rates somewhat poorly to very poorly drained, so water stays put until it is given a path. We find where the water comes from first, then plan the fix: regrading, buried downspouts, French drains, swales, catch basins, dry wells or rain gardens. Installs are by vetted, insured Central Ohio partners under a fixed, written quote.',
    service=('Yard Drainage', ['French Drain Installation']),
    cta='Fix My Yard Drainage',
    chapters=[
        dict(eyebrow='The cause', h2='Why Columbus yards hold water.',
             paras=["The USDA soil survey explains most of it. West of the Scioto, around Dublin, Hilliard and Upper Arlington, it maps Crosby soils (somewhat poorly drained) and Kokomo soils (very poorly drained). On the east side it maps Bennington (somewhat poorly drained) and Pewamo (very poorly drained). Across Delaware County, including Powell and Lewis Center, it maps Blount, also somewhat poorly drained.",
                    f'Dense clay till takes water in slowly, so rain that lands faster than the ground can absorb it collects in low spots and along foundations. Newer lots add builder grading and downspouts that dump right next to the house. You can look up your own address on the {_a("soils", "USDA Web Soil Survey")}.'],
             photo=_ph('real-drainage-home', 'Drainage work along the side of a home')),
        dict(eyebrow='Diagnosis first', h2='Find the cause, then pick the fix.',
             paras=['A French drain is not the answer to every wet yard. Before choosing a fix we look at where the roof water goes, how the yard is graded, where the low spots are, whether the soil is compacted, and where the water can legally and practically go.',
                    'Then the fix matches the cause. Sometimes it is as simple as extending downspouts underground. Sometimes the yard needs regrading, a swale, a catch basin, a French drain or a dry well. For roof and lawn runoff away from the house, a rain garden can hold water and look good doing it.'],
             items=[('Downspout lines', 'Roof water carried underground and away from the foundation.'), ('Regrading', 'The yard reshaped so water runs away from the house.'), ('French drains', 'Perforated pipe in stone to collect and move groundwater.'), ('Swales and catch basins', 'Surface water guided and collected.'), ('Dry wells', 'Water stored underground to soak in slowly.'), ('Rain gardens', 'A planted low area that holds runoff. See our native and rain garden page.')],
             photo=_ph('real-river-rock-bed', 'River rock bed directing water across a yard')),
        dict(eyebrow='Pricing', h2='What sets the price of a drainage fix.',
             paras=['Drainage prices depend on the fix the yard actually needs, the length and depth of any drain line, where it can outlet, and how much restoration the lawn and beds need afterward.',
                    _market(DRAINAGE).replace('<p>', '').replace('</p>', '') or 'We price the fix after finding the cause, not before.',
                    QUOTE_LINE],
             items=[('Type of fix', 'Downspout lines, grading, French drain, basin or dry well.'), ('Length and depth', 'How far the water has to travel.'), ('Outlet', 'Where the water can go on your own property.'), ('Restoration', 'Lawn and beds put back after the trenching.')]),
        dict(eyebrow='Rules', h2='Permits and rules for drainage work.',
             paras=[f'Powell lists "Changes to yard grading and/or drainage" among the projects that need a residential zoning certificate. It is the only suburb we researched that names drainage changes directly. {_a("powell", "City of Powell")}.',
                    f'Delaware County requires a Drainage Review Permit ($125) for unplatted parcels of 1 acre or more when a building permit changes the footprint. Subdivision lots are exempt. {_a("delaware_drainage", "Delaware Soil and Water")}.',
                    'Ohio law requires a call to OUPS (811 or 1-800-362-2764) at least 48 hours before digging, so buried lines are marked before any trench is cut. Water is never sent onto a neighbor\'s lot.',
                    CHECKED]),
    ],
    faqs=[
        ('Why does my Columbus yard stay soggy after rain?', 'Much of the metro sits on glacial till that NRCS rates somewhat poorly to very poorly drained, so water sits until it is given a path. Downspouts and grading usually make it worse.'),
        ('What does a French drain cost in Columbus?', ("Angi's 2026 Columbus estimate is $20 to $50 per linear foot. " if SHOW_MARKET_PRICES else '') + 'Length, depth, outlet and access set the price; we quote a fixed price after finding the cause.'),
        ('Where should a French drain empty?', 'To daylight on your own property, a dry well, or another approved outlet, never onto a neighbor\'s lot. Local rules vary; we plan the outlet first.'),
        ('Do I need a permit for drainage work?', 'In Powell, yes: a zoning certificate covers changes to grading and drainage. Elsewhere it depends on the work; we check with your city.'),
        ('Is a rain garden an option?', 'Often, for roof and lawn runoff away from the house. See our native landscaping and rain garden page.'),
        ('Who does the work?', 'A vetted, insured Central Ohio partner crew, to Terramorph\'s drainage plan, managed and inspected by Terramorph.'),
    ],
)

PAGES[DESIGN] = dict(
    title='Landscape Design in Columbus, OH | Terramorph',
    desc='Landscape design for Columbus, Dublin and New Albany homes: planting plans, patios, walls and drainage on one plan, then one team to build it.',
    crumb='Landscape Design', h1="Landscape design that's planned to be built.",
    eyebrow='Landscape design in Columbus and Central Ohio',
    lead='One plan for the whole yard: planting, patios, walls, drainage and lighting, drawn by the same team that quotes and manages the build.',
    hero=('real-mature-front-bed', 'Mature front planting bed along a home'),
    answer='Terramorph designs landscapes for homes in Columbus and its suburbs: planting plans, patios, walls, drainage and lighting on one plan, then quoted and managed by the same team. Designs are drawn for Central Ohio conditions: zone 6b across most of the metro, clay till that drains slowly, and the difference between mature older lots and newer builder-grade yards. Design fees are quoted per project after a site visit, and installs are by vetted, insured Central Ohio partners.',
    service=('Landscape Design', []),
    cta='Start My Landscape Design',
    chapters=[
        dict(eyebrow='The plan', h2='What you get from a Terramorph design.',
             paras=['A design starts on site. We walk the property, measure it, note sun and shade, look at how water moves, and talk through how you want to use the yard. That turns into a plan you can actually build from.',
                    'Because the same team quotes and manages the install, the design is drawn to be built: materials that suit the ground, beds sized to the space, and a budget that can be split into phases if you want to do the work over more than one season.'],
             items=[('Site walk', 'Sun, shade, water, access and what you want from the yard.'), ('Measurements', 'The property measured, not guessed.'), ('Planting and hardscape plan', 'Beds, plants, patios, walls and paths on one drawing.'), ('Materials', 'Pavers, stone, mulch or rock picked for the site.'), ('Phased budget', 'The plan broken into stages if you want to build over time.')],
             photo=_ph('real-curved-beds-stripes', 'Curved planting beds and a striped lawn')),
        dict(eyebrow='Central Ohio', h2='Designed for Central Ohio.',
             paras=['Most of the metro is USDA hardiness zone 6b on the 2023 map. New Albany\'s 43054 ZIP returns zone 6a, half a zone colder, so we confirm the zone by address and pick plants hardy enough for it.',
                    'The ground matters as much as the climate. Clay till drains slowly, so beds are graded and plants are chosen for wet springs and dry late summers. The age of the neighborhood changes the job too. Upper Arlington\'s homes mostly date from the late 1950s, with mature trees, shade and old beds to work around. New Albany and Powell are mostly 2000s construction, where the job usually starts with builder-grade grading and thin topsoil.'],
             photo=_ph('real-new-build-planting', 'New planting beds around a newer home')),
        dict(eyebrow='What we leave out', h2="Plants we won't use.",
             paras=[f'Ohio\'s invasive plant rule bans selling or propagating Callery pear and bush honeysuckles, among other plants ({_a("invasive_rule", "Ohio Administrative Code 901:5-30-01")}). We design with natives and non-invasive ornamentals instead, so a new landscape does not seed problems into the neighborhood.',
                    'The rule covers selling and spreading those plants. It does not require you to remove ones already in your yard; whether to replace them is your call, and we can plan for it.']),
        dict(eyebrow='Pricing', h2='What design costs.',
             paras=[_market(DESIGN).replace('<p>', '').replace('</p>', '') or 'Design cost depends on the size of the property and how much of it the plan covers.',
                    'Terramorph design fees are quoted per project, based on yard size and scope, after a site visit.']),
        dict(eyebrow='From plan to install', h2='One team from drawing to final walk-through.',
             paras=['A design is only worth what gets built from it. The team that draws your plan also writes the quote, manages the install by our insured Central Ohio partners, and does the final walk-through. Nothing gets lost between a designer and a separate contractor.'],
             items=[('Patios', 'Paver patios and walkways built from the plan.'), ('Walls', 'Retaining and seat walls with drainage designed in.'), ('Drainage', 'Water problems fixed before the planting goes in.'), ('Native gardens', 'Pollinator beds and rain gardens.')]),
    ],
    faqs=[
        ('What does a landscape designer do?', 'A landscape designer studies the property, its sun, soil and water, and how you want to use it, then draws a plan for planting, patios, walls and paths that can be built in one go or in phases.'),
        ('Do I need a design before a patio?', 'Not always, but a design shows how the patio fits the rest of the yard, where water goes, and what comes next, so the patio does not have to be torn up for a later project.'),
        ('How much does landscape design cost in Columbus?', ("HomeAdvisor's archived 2024 Columbus figure put design at about $2,503 on average. " if SHOW_MARKET_PRICES else '') + 'Terramorph design fees are quoted per project, based on yard size and scope, after a site visit.'),
        ('Can I install in phases?', 'Yes. The plan can be split into stages, such as drainage and hardscape first and planting the next season, with a budget for each.'),
        ('Do you design with native plants?', 'Yes. We design with natives and non-invasive ornamentals, and never use plants on Ohio\'s invasive list such as Callery pear or bush honeysuckle.'),
        ('Who installs the design?', 'A vetted, insured Central Ohio partner crew, managed by Terramorph from the first day to the final walk-through, under one Terramorph contract.'),
    ],
)

PAGES[NATIVE] = dict(
    title='Native Landscaping and Rain Gardens in Columbus | Terramorph',
    desc='Native plant gardens, pollinator gardens and rain gardens for Columbus-area yards, designed and installed by Terramorph. Written quotes.',
    crumb='Native Landscaping', h1='Native gardens, pollinator plantings and rain gardens for Central Ohio.',
    eyebrow='Native landscaping in Columbus and Central Ohio',
    lead='Native beds, pollinator gardens and rain gardens that feed wildlife, need less mowing and hold rain where it lands, designed by Terramorph and installed by insured Central Ohio partners.',
    hero=('ref-native-pollinator-garden', 'Native pollinator garden with purple coneflowers, prairie clover and black-eyed Susans'),
    hero_credit='Reference photo, not a Terramorph project. Photo: Courtney Celley/USFWS (public domain)',
    answer='Terramorph designs native plant gardens, pollinator plantings and rain gardens for yards in Columbus and its suburbs, and manages the install by vetted, insured Central Ohio partners. Native plantings support pollinators, cut down on mowing and hold water where it lands, which matters on the metro\'s slow-draining clay. Franklin Soil and Water\'s rain garden rebate and invasive trade-in pay homeowners in participating communities; both are closed for 2026 and expected to reopen in spring 2027.',
    service=('Native Landscaping', ['Rain Gardens', 'Pollinator Gardens']),
    cta='Plan My Native Garden',
    chapters=[
        dict(eyebrow='Why native', h2='Why go native in Central Ohio.',
             paras=['Native plants evolved with the insects and birds that live here, so they feed pollinators in a way most imported ornamentals do not. Once established, a native bed needs less mowing and less water than lawn, and deep-rooted natives help rain soak into the ground instead of running off.',
                    'Native does not have to mean wild. A designed native garden has edges, paths and a plan, so it reads as intentional from the street. Our Northwest Ohio native landscaping page goes deeper on plants and design.'],
             items=[('Pollinators', 'Food and habitat for native bees, butterflies and birds.'), ('Less mowing', 'Lawn replaced with planting that stays put.'), ('Water held in place', 'Deep roots help rain soak in.'), ('Designed edges', 'Paths and borders that keep it looking intentional.')]),
        dict(eyebrow='Rain gardens', h2='Rain gardens for clay soils.',
             paras=['A rain garden is a shallow, planted low area that catches runoff from a roof or lawn and lets it soak in over a day or two. On the metro\'s somewhat poorly drained clay, placement and sizing matter more than anywhere: it sits well away from the foundation, it is sized to the roof or lawn area draining into it, and the soil is prepared so water actually goes down.',
                    'The plants have to handle both standing water after a storm and dry spells in August, so the plant list is built around species that tolerate both.'],
             items=[('Away from the house', 'Placed so water moves away from the foundation.'), ('Sized to the runoff', 'Matched to the roof or lawn area that drains into it.'), ('Wet and dry plants', 'Species that handle both flooding and drought.')],
             photo=_ph('real-river-rock-bed', 'River rock bed with planting')),
        dict(eyebrow='Invasives', h2='Replacing invasive plants.',
             paras=[f'Franklin Soil and Water\'s {_a("tradein", "invasive trade-in program")} targets Callery pear, bush honeysuckle, tree of heaven, burning bush and barberry. In 2026 it reimbursed residents toward native replacements: New Albany $500, Upper Arlington $150, $100 in several communities, and Westerville $100 for Callery pear only. The program is closed for 2026 and expected to reopen in March 2027.',
                    'The program pays the homeowner, not the contractor, and amounts change each year. Ohio bans selling and propagating Callery pear; it does not require removing trees already planted.']),
        dict(eyebrow='Local programs', h2='Programs that help.',
             paras=[f'{_a("backyards", "Community Backyards")}, run by Franklin Soil and Water, has offered rain barrels, compost bins, native plants and rain gardens, and is expected to reopen around Earth Day 2027. Its {_a("raingarden", "rain garden rebate")} paid up to $250 in participating communities in 2026, including Upper Arlington, Hilliard, New Albany and Westerville. Dublin, Worthington, Grandview Heights and Powell were not on the 2026 list.',
                    f'Rebates need a Franklin Soil and Water site visit and an install within 60 days of approval. The City of Columbus also runs {_a("greenspot", "GreenSpot")}. We can design a garden that fits a program\'s rules, but the rebate itself is between you and the program.']),
        dict(eyebrow='The process', h2='How a native garden comes together.',
             paras=['It starts with the site: sun, soil, where water goes, and what you want to see from the house. Then a plant list built for those conditions, an install by our insured Central Ohio partners, and first-season care guidance, because the first year is when a native planting needs the most help.'],
             items=[('Design', 'Layout, paths and edges planned for your yard.'), ('Plant list', 'Natives matched to sun, soil and water.'), ('Install', 'Planted by an insured Central Ohio partner crew.'), ('First-season care', 'What to water, weed and leave alone in year one.')]),
    ],
    faqs=[
        ('What is native landscaping?', 'Planting with species that grew in this region before European settlement. They support local pollinators and birds and, once established, need less water and mowing than lawn.'),
        ('Do native gardens look messy?', 'Not when they are designed. Clean edges, paths and planned plant groupings make a native garden look intentional.'),
        ('Can a rain garden fix my wet spot?', 'Often, when the water comes from a roof or lawn and the garden can sit away from the house. We check the cause first; some wet spots need drainage work instead.'),
        ('Are there rebates for rain gardens in Columbus?', 'In participating communities, yes: Franklin Soil and Water paid up to $250 in 2026. The program reopens in 2027, the list of communities changes, and a rebate is never guaranteed.'),
        ('Does Ohio ban Callery pears?', 'Ohio bans selling, propagating and distributing them. It does not require removing existing trees.'),
        ('Who installs?', 'A vetted, insured Central Ohio partner crew, to Terramorph\'s design and managed by Terramorph.'),
    ],
)

# ---------------------------------------------------------------------------
# Suburb pages
# ---------------------------------------------------------------------------
NEARBY = {
    'Dublin': ['Hilliard', 'Upper Arlington'], 'Powell': ['Lewis Center', 'Dublin'], 'New Albany': ['Lewis Center', 'Upper Arlington'],
    'Upper Arlington': ['Dublin', 'Hilliard'], 'Lewis Center': ['Powell', 'New Albany'], 'Hilliard': ['Dublin', 'Upper Arlington'],
    'Bexley': ['Upper Arlington', 'New Albany'], 'Worthington': ['Powell', 'Upper Arlington'],
}


def _town_steps(town):
    # Kept short on town pages: the full 4 steps live on the hub (uniqueness check).
    return dict(eyebrow='The process', h2=f'How a {town} project works.',
                paras=[f'Terramorph serves {town} from Perrysburg, with insured local install partners. You send photos and your address, a Terramorph designer walks the {town} property, and you get one fixed, written quote and one contract. A vetted Central Ohio partner crew builds it to our plan while we run the schedule and do the final walk-through. <a href="{HUB}">How Central Ohio projects work &rarr;</a>'])


TOWN = {}

TOWN['Dublin'] = dict(
    title='Dublin, Ohio Landscaping, Patios and Design | Terramorph',
    desc='Landscape design, paver patios, walls and drainage for Dublin, Ohio homes. Zoning approval planned in. Designed and managed by Terramorph.',
    h1='Landscape design and patios for Dublin homes.', hero=('real-entry-columns-bed', 'Front entry with stone columns and planting beds'),
    lead='Landscape design, paver patios, retaining walls and drainage for Dublin homes, with the city\'s zoning approval planned into the schedule.',
    answer='Terramorph designs and manages landscaping projects for Dublin, Ohio homes: landscape design, paver patios, retaining walls, drainage and native gardens, installed by vetted, insured Central Ohio partners. Dublin requires a Certificate of Zoning Plan Approval before a patio goes in, with a 5 to 7 business day review, and the city asks residents to apply in fall or winter. Near the Scioto, shallow limestone can change how walls and footings are built.',
    needs=['Most Dublin homes were built in the 1990s, so many yards are now about thirty years old: the original foundation plantings are overgrown, builder patios are too small or settling, and the trees planted with the house now shade what used to be sun beds. That makes Dublin a place for redesigns more than first plantings.',
           f'The ground is part of the job. The USDA soil survey maps Crosby, Kokomo and Celina soils near the city center, which drain slowly and stay wet in spring. Near the Scioto it maps Milton and Ritchey soils, where limestone can sit close to the surface and change how a footing or deep drain is dug. Dublin is in hardiness zone 6b. {_a("soils", "Check your address on Web Soil Survey")}.'],
    needs_photo=_ph('real-front-bed-curved-boxwood', 'Curved front bed with boxwoods'),
    permits=[f'Dublin requires a Certificate of Zoning Plan Approval "prior to installing a patio, fence, accessory structure, driveway addition." Review takes 5 to 7 business days, the approval is valid for one year, and the city asks residents to apply in fall or winter to beat the spring rush. {_a("dublin", "Dublin administrative permits")}.',
             'Fences carry a $150 residential fee and need a scaled site plan with setbacks. Electrical, gas, HVAC and right-of-way work can need separate Building Standards permits, which matters for lighting circuits and gas fire features.'],
    services={
        'patios': 'Patios here are often replacements for small builder slabs. We plan the base for Crosby and Kokomo clay and build the zoning approval into the schedule.',
        'walls': 'Near the Scioto, shallow limestone can limit footing depth, so walls are designed after we check the mapped soils and the site.',
        'drainage': 'Slow-draining clay near the city center means spring water sits. We trace it to downspouts and grade before choosing a drain.',
        'design': 'Most Dublin work is redesign: overgrown foundation beds, new shade from mature trees, and a yard that needs to fit how the family lives now.',
        'native': 'Native beds and pollinator plantings fit Dublin lots well, especially where shade has thinned the lawn.',
    },
    programs=[f'Dublin was not on the 2026 lists for the rain garden rebate or the invasive trade-in. Franklin Soil and Water\'s Community Backyards program lists Dublin as a partner community; check {_a("backyards", "communitybackyards.org")} when it reopens in spring 2027.'],
    faqs=[
        ('Do I need approval for a patio in Dublin?', 'Yes. Dublin requires a Certificate of Zoning Plan Approval before installing a patio, fence, accessory structure or driveway addition. The city lists a 5 to 7 business day review.'),
        ('When should I start a Dublin patio project?', 'Fall or winter. The city itself asks residents to apply early to beat the spring and summer rush, and approvals stay valid for a year.'),
        ('Is digging harder in parts of Dublin?', 'It can be. NRCS maps Milton and Ritchey soils near the Scioto, where limestone can be shallow. We check before quoting walls, footings or deep drainage.'),
    ],
)

TOWN['Powell'] = dict(
    title='Powell, Ohio Landscaping, Patios, Drainage | Terramorph',
    desc='Paver patios, drainage fixes and landscape design for Powell, Ohio homes on Delaware County clay. Designed and managed by Terramorph.',
    h1="Patios and drainage for Powell's Delaware County clay.", hero=('real-hardscape', 'Paver patio with seat wall'),
    lead='Paver patios, drainage fixes and landscape design for Powell homes, with the city\'s zoning certificate planned in from the start.',
    answer='Terramorph designs and manages patios, drainage fixes and landscape projects for Powell, Ohio homes, installed by vetted, insured Central Ohio partners. Powell sits on Delaware County clay till that drains slowly, and many lots still have their original builder grading. Powell requires a residential zoning certificate for patios, fences and changes to yard grading or drainage, with a $75 initial patio review fee.',
    needs=['Most Powell homes were built around 2000 or later, which means many yards still have the grading and thin topsoil the builder left. Water that should move away from the house sits in the yard instead, and patios added later were often set on ground that was never prepared for them.',
           f'The USDA soil survey maps Glynwood, Blount and Pewamo soils across Powell, clay till rated somewhat poorly to very poorly drained, plus steep Lybrand slopes along the ravines. On ground like that, drainage and base work come before anything visible. Powell is in hardiness zone 6b. {_a("soils", "Check your address on Web Soil Survey")}.'],
    needs_photo=_ph('real-new-build-corner-bed', 'New planting bed at the corner of a newer home'),
    permits=[f'Powell requires residential zoning certificates for "Patios, Fences, Changes to yard grading and/or drainage." The patio checklist (revised January 31, 2025) asks for a plot plan showing distances to property lines and easements. The initial patio review fee is $75, and if the step from the door to the patio exceeds 16½ inches, a 3-foot landing is required. {_a("powell", "City of Powell")}.',
             'Powell is the only suburb we researched that names drainage changes as needing a certificate, so a drainage fix here is planned together with its paperwork.'],
    services={
        'patios': 'Patios on Blount and Glynwood clay need a deeper, well-compacted base. The plot plan and the 16½-inch landing rule are part of the design.',
        'walls': 'Walls go in where Lybrand ravine slopes need holding, with drainage stone behind them so wet clay does not push them over.',
        'drainage': 'Builder grading on slow-draining clay is the most common Powell problem. Because Powell certifies drainage changes, the fix and the paperwork are planned together.',
        'design': 'Design here usually means turning a builder-grade yard into a finished one: beds with depth, a real patio, and water going where it should.',
        'native': 'Native plantings and rain gardens can soak up roof runoff on lots that stay wet in spring.',
    },
    programs=['We found no current rebate program for Powell. Delaware Soil and Water\'s 2026 backyard pilot covered only Sunbury and Shawnee Hills.'],
    faqs=[
        ('Does Powell require a permit for a patio?', 'Yes, a residential zoning certificate. The 2025 checklist lists a $75 initial review fee and asks for a plot plan showing distances to property lines and easements.'),
        ('Do I need approval to fix drainage in Powell?', 'If the work changes yard grading or drainage, yes. Powell lists those changes as needing a zoning certificate. We plan the fix and the paperwork together.'),
        ('Why does my Powell yard stay wet?', 'Much of Powell is mapped as Blount, Glynwood and Pewamo clay soils that drain slowly, and newer lots often have builder grading. We find where the water comes from before choosing a fix.'),
    ],
)

TOWN['New Albany'] = dict(
    title='Landscaping in New Albany, Ohio | Terramorph',
    desc='Landscape design, patios, walls and native plantings for New Albany homes. Plan review and permits planned in. Designed and managed by Terramorph.',
    h1='Landscape design and outdoor living for New Albany homes.', hero=('real-estate-front-bed', 'Large front planting bed at an estate home'),
    lead='Landscape design, patios, walls and native plantings for New Albany homes, with the city\'s plan review and permits built into the schedule.',
    answer='Terramorph designs and manages landscape projects for New Albany, Ohio homes: landscape design, paver patios, retaining walls and native plantings, installed by vetted, insured Central Ohio partners. New Albany requires a plan review and permit for patios and fences, and lists landscaping itself as a zoning item. The 2023 USDA map returns zone 6a for the 43054 ZIP, half a zone colder than most of the metro, so plants are chosen for it.',
    needs=['New Albany is one of the newest suburbs in the metro; most homes went up around 2005. Yards here are big, built out on open former farmland, and often still waiting for the landscaping the house deserves: beds with depth, a real outdoor living area, and planting that gives the lot some privacy.',
           f'The USDA soil survey maps Centerburg, Bennington, Pewamo and Condit soils, including flat, wet Condit ground that holds water. And the 2023 USDA hardiness map data returns zone 6a for the 43054 ZIP, colder than the 6b found across most of the metro. We confirm the zone by address and choose plants hardy enough for it. {_a("soils", "Check your address on Web Soil Survey")}.'],
    needs_photo=_ph('real-poolside-bed', 'Planting bed beside a backyard pool'),
    permits=[f'The city\'s permitting answers say patios and fences each "require both a plan review and permit." The July 2025 residential packet lists a $30 zoning fee for "Patio, landscaping, fences, sidewalk, driveway," $50 for "Walls over 4ft (from bottom of footing to top of wall)," $75 for a fireplace and $50 for arbors and gazebos. Irrigation needs a plumbing permit for the backflow preventer, and contractors pay a $50 annual registration. {_a("newalbany", "New Albany permitting")} and {_a("newalbany_packet", "the residential packet")}.'],
    services={
        'patios': 'Outdoor living areas here tend to be larger: patios with seat walls, fire features and lighting. Fireplaces and walls over 4 feet carry their own fee lines.',
        'walls': 'Seat walls and terraced beds shape big, flat lots. Walls over 4 feet from the bottom of the footing have their own line in the city\'s fee schedule.',
        'drainage': 'Flat, wet Condit and Pewamo ground means water has nowhere to go. Drainage is planned before patios and beds.',
        'design': 'Most New Albany design work is finishing a newer home: foundation beds with depth, privacy planting and a plan for the back yard.',
        'native': 'New Albany had the highest invasive trade-in reimbursement in 2026 and is on the rain garden list, so native plantings fit well here.',
    },
    programs=[f'New Albany had the highest invasive trade-in reimbursement in 2026, $500 toward a native replacement, and is on the {_a("raingarden", "rain garden rebate")} list (up to $250). Both are closed until spring 2027, and amounts can change.'],
    faqs=[
        ('Does New Albany require a permit for a patio?', 'Yes. The city says patios, fences, decks and roofs each need a plan review and permit. The 2025 packet lists a $30 zoning fee for patios and landscaping.'),
        ('Is New Albany a colder planting zone?', 'The 2023 USDA map data returns zone 6a for the 43054 ZIP, a half zone colder than most of the metro (6b). We confirm by address and pick plants accordingly.'),
        ('Are there rebates for replacing Callery pears in New Albany?', "In 2026, Franklin Soil and Water's invasive trade-in reimbursed New Albany residents up to $500 toward a native replacement. It reopens in March 2027, and amounts can change."),
    ],
)

TOWN['Upper Arlington'] = dict(
    title='Landscaping in Upper Arlington, Ohio | Terramorph',
    desc="Drainage fixes, retaining walls, patios and replanting for Upper Arlington's established lots. Designed and managed by Terramorph.",
    h1="Renovation landscaping for Upper Arlington's established lots.", hero=('real-front-walk-bed', 'Front walk lined with established planting beds'),
    lead='Drainage fixes, wall rebuilds, patios and replanting for older Upper Arlington homes, planned around the mature trees and decades of changes already on the lot.',
    answer='Terramorph designs and manages renovation landscaping for Upper Arlington, Ohio homes: drainage correction, retaining wall rebuilds, patios, replanting under mature trees and lighting, installed by vetted, insured Central Ohio partners. Many Upper Arlington lots sit on slow-draining Kokomo and Crosby soils that decades of building have already disturbed. Patios need a $50 Certificate of Zoning Compliance with a detailed site plan.',
    needs=['Upper Arlington\'s homes mostly date from the late 1950s. Lots that old have had decades of additions, new driveways, regraded corners and replaced patios, and each change moved water a little closer to the house. Common work on older lots like these: correcting drainage, rebuilding walls that have leaned, replanting beds under trees that now shade everything, and adding lighting.',
           f'The USDA soil survey maps Kokomo soils (very poorly drained) and Crosby-Urban and Celina-Urban land complexes here. "Urban land" means soil already disturbed by building, so what is under a yard is rarely the original ground. {_a("soils", "Check your address on Web Soil Survey")}.'],
    needs_photo=_ph('real-mature-front-bed', 'Mature front bed along an older home'),
    permits=[f'The city says: "Some improvements may not require a building permit but they do require a Certificate of Zoning Compliance. Examples are driveway expansions, patios, storage sheds, and play equipment." The certificate needs a detailed site plan, is valid for one year, and costs $50. Fences need a fence permit ($50), and the city has guidelines for stacked stone decorative walls and entry features. {_a("ua", "Good Neighbor Guidelines")} and {_a("ua_fees", "city fees")}.'],
    services={
        'patios': 'Most patios here replace an older slab or settled pavers. The new base is built for poorly drained Kokomo and Crosby ground, and the zoning certificate is part of the plan.',
        'walls': 'Leaning walls on older lots are usually a water problem. Rebuilds add drainage stone and pipe, and stacked stone walls follow the city\'s guidelines.',
        'drainage': 'Decades of additions and grade changes push water toward houses. We trace the path before quoting a fix.',
        'design': 'Redesigns work around mature trees: shade-tolerant beds, roots left undamaged, and a layout that fits how the house is used now.',
        'native': 'Upper Arlington is on the rain garden rebate list, and native shade plantings suit lots under big trees.',
    },
    programs=[f'Upper Arlington was on the 2026 {_a("raingarden", "rain garden rebate")} list (up to $250) and the invasive trade-in ($150). Both are closed until spring 2027, and amounts can change.'],
    faqs=[
        ('Do I need a permit for a patio in Upper Arlington?', 'You need a Certificate of Zoning Compliance with a detailed site plan; the city lists the fee at $50.'),
        ('Why do older Upper Arlington yards have drainage problems?', 'Many lots sit on mapped Kokomo and Crosby soils that drain poorly, and decades of additions and grade changes move water toward houses. We trace the path before quoting.'),
        ('Is there a rebate for a rain garden in Upper Arlington?', "Upper Arlington was on the 2026 rain garden rebate list (up to $250, with a Franklin Soil and Water site visit). The program reopens in 2027; it isn't guaranteed."),
    ],
)

TOWN['Lewis Center'] = dict(
    title='Landscaping in Lewis Center, Ohio | Terramorph',
    desc='Patios, drainage and landscape design for Lewis Center and Orange Township homes on Delaware County clay. Designed and managed by Terramorph.',
    h1='Patios, drainage and planting for Lewis Center and Orange Township.', hero=('real-walkway', 'Paver walkway through planting beds'),
    lead='Patios, drainage and landscape design for Lewis Center homes, with Orange Township zoning and Delaware County rules planned in.',
    answer='Terramorph designs and manages patios, drainage and landscape projects for Lewis Center, Ohio homes, installed by vetted, insured Central Ohio partners. Lewis Center is unincorporated: Orange Township handles zoning and Delaware County handles building permits. The township lists a $100 permit for patios, decks and similar projects. Slow-draining Blount clay covers much of the area, so base and drainage come first.',
    needs=['Lewis Center is not a city. It is an unincorporated community, zoned by Orange Township, with building permits from Delaware County. Most homes here were built around 2004, so yards are past their first few years and often ready for the patio, beds and drainage the builder never did.',
           f'The USDA soil survey shows Blount silt loam more uniformly here than anywhere else in the area, along with Glynwood and wetter Pewamo spots. Blount is a clay till rated somewhat poorly drained, so slow drainage drives how patios and beds are built. Lewis Center is in hardiness zone 6b. {_a("soils", "Check your address on Web Soil Survey")}.'],
    needs_photo=_ph('real-side-yard-stepping-stones', 'Stepping stone path through a side yard'),
    permits=[f'Orange Township\'s fee schedule lists "Swimming Pools, Decks, Porches, Sunroom, Patio, etc. $100." The 2026 zoning resolution requires a zoning permit for accessory uses and structures unless they are exempt (under 100 square feet and not in a front yard). {_a("orange_fees", "Township fee schedule")} and {_a("orange_zoning", "zoning resolution")}.',
             f'Delaware County\'s Drainage Review Permit applies only to unplatted parcels of 1 acre or more when a building permit changes the footprint. Subdivision lots are exempt. {_a("delaware_drainage", "Delaware Soil and Water")}.'],
    services={
        'patios': 'On uniform Blount clay, a patio needs a deep, compacted base and a slope away from the house. The township zoning permit is part of the plan.',
        'walls': 'Low walls and terraces level sloped back yards and define patios. Drainage behind them keeps wet clay from pushing them out.',
        'drainage': 'Blount and Pewamo soils mean water needs a planned path. Downspouts, grading and drains are sorted out before beds go in.',
        'design': 'Design here usually finishes a twenty-year-old builder yard: deeper beds, a real patio and planting that fits the house now.',
        'native': 'Rain gardens and native beds can take roof runoff on lots where the ground stays wet.',
    },
    programs=['We found no current rebate program for Lewis Center. Delaware Soil and Water\'s 2026 pilot covered only Sunbury and Shawnee Hills.'],
    faqs=[
        ('Who issues patio permits in Lewis Center?', "Orange Township handles zoning (its schedule lists $100 for patios, decks and similar projects) and Delaware County handles building permits. Lewis Center isn't a city."),
        ('Why is drainage such a common issue here?', 'NRCS maps Blount silt loam across much of the area, a clay till soil rated somewhat poorly drained, along with wetter Pewamo spots. Water needs a planned path.'),
        ('Do I need a county drainage permit?', "Only in specific cases: Delaware County's Drainage Review Permit covers unplatted parcels of an acre or more when a building permit changes the footprint. Subdivision lots are exempt."),
    ],
)

TOWN['Hilliard'] = dict(
    title='Hilliard, Ohio Landscaping and Drainage | Terramorph',
    desc='Paver patios, drainage and landscape design for Hilliard homes on flat, wet ground. Permits planned in. Designed and managed by Terramorph.',
    h1="Patios and drainage built for Hilliard's flat, wet ground.", hero=('real-patio-home', 'Paver patio behind a two-story home'),
    lead='Paver patios, drainage and landscape design for Hilliard homes on a flat till plain, with the city\'s permits planned in.',
    answer='Terramorph designs and manages paver patios, drainage and landscape projects for Hilliard, Ohio homes, installed by vetted, insured Central Ohio partners. Hilliard sits on a flat, wet till plain mapped mostly as Crosby and Kokomo soils, so grading and downspout fixes usually come before patios or beds. Hilliard requires permits for fences, patios, driveways and more, and every contractor working there must be registered with the Building Department.',
    needs=['Most Hilliard homes date from the late 1990s. The land is a flat till plain, and flat ground is the hardest kind to drain: there is no natural slope to carry water away, so it pools in the low corners of the yard and along the foundation after every heavy rain.',
           f'The USDA soil survey maps Crosby silt loam across more of Hilliard than any other area studied, along with Lewisburg-Crosby, Kokomo and Celina soils. That is why grading and downspout work comes first here, before patios or new beds. Hilliard is in hardiness zone 6b. {_a("soils", "Check your address on Web Soil Survey")}.'],
    needs_photo=_ph('real-drainage-home', 'Drainage work beside a home'),
    permits=[f'Hilliard lists "Fence, Patios," "Driveways," "Sidewalk Replacement," "Fireplace" and "Swimming Pools" among the projects that require permits, and its Planning Division handles fence permits. The city says "every contractor in Hilliard must be registered with the Building Department" and "the homeowner is responsible for ensuring that contractor(s) complete any necessary permits." The code in force is the 2019 Residential Code of Ohio. {_a("hilliard", "Hilliard Building Standards")}.',
             'Before any digging, Ohio\'s OUPS call must go in at least 48 hours (and no more than 10 days) ahead.'],
    services={
        'patios': 'A patio on flat Crosby ground needs a slope built into it, a deep compacted base and somewhere for water to go. Patios need a city permit.',
        'walls': 'Walls are less about slopes here and more about raised beds, seat walls and small grade changes that move water.',
        'drainage': 'This is the main Hilliard job: flat lots, slow clay and downspouts that dump next to the house. We grade and route water first.',
        'design': 'Design starts with water on flat lots, then adds beds, a patio and planting that make a late-1990s yard feel finished.',
        'native': 'Hilliard is on the rain garden rebate list, and a rain garden is a natural fit for flat, wet yards.',
    },
    programs=[f'Hilliard was on the 2026 {_a("raingarden", "rain garden rebate")} list (up to $250) and the invasive trade-in ($100). Both are closed until 2027, and amounts can change.'],
    faqs=[
        ('Do patios need a permit in Hilliard?', 'Yes. The city lists fences, patios, driveways, sidewalk replacement, fireplaces and pools among projects that require permits.'),
        ('Do contractors need to be registered in Hilliard?', 'Yes. Every contractor working in Hilliard must be registered with the Building Department, and the city says homeowners are responsible for making sure permits get done.'),
        ('Why does my Hilliard lawn stay wet?', 'Hilliard sits on a flat till plain mapped mostly as Crosby and Kokomo soils, which drain slowly. Grading and downspout fixes come before patios or beds.'),
    ],
)

TOWN['Bexley'] = dict(
    title='Bexley, Ohio Landscape Design and Lighting | Terramorph',
    desc="Landscape design, patios, lighting and native gardens for Bexley's older homes. City reviews and permits planned in. Designed and managed by Terramorph.",
    h1="Landscape design for Bexley's older homes and mature yards.", hero=('real-lighting-home', 'Landscape lighting on a home at dusk'),
    lead="Landscape design, lighting, patios and native gardens for Bexley's older homes, with the city's reviews and permits planned in.",
    answer="Terramorph designs and manages landscape projects for Bexley, Ohio homes: landscape design, lighting, patios, drainage and native gardens, installed by vetted, insured Central Ohio partners. Bexley has the oldest housing of any town we researched, and it requires a permit for yard light installation, which surprises many homeowners. Patios and driveways need zoning review and a permit but no design review; fences need all three.",
    needs=['Bexley\'s homes mostly date from the 1940s and earlier, the oldest housing of any town we researched. Yards that old come with tired foundation beds, walks and patios that have heaved or crumbled, drainage that decades of additions have changed, and big trees that set the tone for everything around them. Most work here is design-led: making an older property look cared for without losing its character, then lighting it.',
           f'The USDA soil survey maps Bennington, Cardington, Eldean and Sleeth urban-land complexes, ground already disturbed by a century of building, plus occasionally flooded Eel silt loam along Alum Creek. Bexley is in hardiness zone 6b. {_a("soils", "Check your address on Web Soil Survey")}.'],
    needs_photo=_ph('real-bungalow-walkway-beds', 'Walkway and planting beds at an older home'),
    permits=[f'Bexley says "Permits are required for ... driveways, fences, yard light installation, sidewalks, swimming pools and hot tubs." Its review table shows fences need design review, zoning review and a permit, while "Driveway & Patio" need zoning review and a permit but no design review. The city also notes that "a design review approval is not a permit." Sidewalk, approach and curb work goes through a right-of-way application. {_a("bexley", "Bexley Building Department")}.'],
    services={
        'design': 'Design leads here: refreshing foundation beds on older homes, working around mature trees, and a plan that respects the house\'s age.',
        'lighting': '<b>Yard lights need a permit in Bexley.</b> The city lists yard light installation among the projects that require one, so lighting is planned with the paperwork from the start.',
        'patios': 'Old walks and patios are often heaved or crumbling. Replacements need zoning review and a permit, but not design review.',
        'drainage': 'Decades of additions change where water goes on older lots. We trace it before quoting.',
        'native': 'Bexley was on the 2026 rain garden list, and native beds suit older, tree-shaded yards.',
        'walls': 'Low garden walls and steps can be part of a design here as well.',
    },
    programs=[f'Bexley was on Franklin Soil and Water\'s 2026 {_a("raingarden", "rain garden rebate")} list (up to $250) and the invasive trade-in ($100). Both are closed until spring 2027, and amounts can change. The city also has a Tree &amp; Public Gardens Commission and the Bexley Arboretum.'],
    faqs=[
        ('Do I need a permit for landscape lighting in Bexley?', 'Bexley lists yard light installation among the projects that need a permit, so lighting is planned with the city paperwork in mind.'),
        ('Does a patio in Bexley need design review?', "Bexley's table shows patios and driveways need zoning review and a permit but not design review. Fences need all three."),
        ('Can I get a rebate for a rain garden in Bexley?', "Bexley was on Franklin Soil and Water's 2026 rain garden list (up to $250) and its invasive trade-in ($100). Both reopen in 2027, and amounts can change."),
    ],
)

TOWN['Worthington'] = dict(
    title='Landscaping in Worthington, Ohio | Terramorph',
    desc='Patios, drainage, walls and landscape design for Worthington homes, including the Architectural Review District. Designed and managed by Terramorph.',
    h1="Landscaping for Worthington's mid-century homes and historic district.", hero=('real-brick-paver-walkway', 'Brick paver walkway to a front door'),
    lead="Patios, drainage, walls and landscape design for Worthington homes, including designs that fit the Architectural Review District's guidelines.",
    answer="Terramorph designs and manages patios, drainage, retaining walls and landscape design for Worthington, Ohio homes, installed by vetted, insured Central Ohio partners. Inside Worthington's Architectural Review District, the Design Guidelines say patios should be at the rear of the house and built of concrete, stone or brick, and front yard fences are not permitted. Slopes toward the Olentangy often call for walls; flatter ground calls for drainage first.",
    needs=['Most Worthington homes date from the early 1960s, and the city also has a historic district with its own design guidelines. Lots are established, often with mature trees and older patios and walks ready for replacement.',
           f'The ground changes across town. The USDA soil survey maps flatter Bennington and Cardington urban-land complexes and Bennington silt loam, where drainage comes first. Toward the Olentangy it maps steep Alexandria and Miamian slopes and occasionally flooded Ross silt loam, where retaining walls and erosion control do the work. Worthington is in hardiness zone 6b. {_a("soils", "Check your address on Web Soil Survey")}.'],
    needs_photo=_ph('real-side-bed-stone-edge', 'Side planting bed with a stone edge'),
    permits=[f'Worthington\'s permit list includes an "Accessory Structures (shed &lt;200 sf and fence under 6\') Permit" and a separate Right of Way Work Permit. {_a("worthington", "Worthington permit applications")}.',
             f'Inside the Architectural Review District, the {_a("worthington_guide", "Design Guidelines")} say "Decks and patios should be limited to the rear of buildings" and "Patios may be constructed of concrete, stone or brick," and an Architectural Review Board application applies. The guidelines also say "front yard fences are not permitted by city ordinance." Outside the district, we confirm what your address needs before quoting.'],
    services={
        'patios': 'In the historic district, patios go at the rear of the house in concrete, stone or brick. Elsewhere, we confirm the city\'s requirements for your address.',
        'walls': 'Toward the Olentangy, steep Alexandria and Miamian slopes need walls and planted slopes to hold soil and stop erosion.',
        'drainage': 'On flatter Bennington ground, water sits after rain. Drainage is fixed before patios or beds.',
        'design': 'Design for mid-century lots and historic homes: replacing tired beds and walks in a way that suits the house and the guidelines.',
        'native': 'Native beds and slope plantings help hold soil on the steeper lots toward the river.',
    },
    programs=[f'Worthington is a Community Backyards partner but was not on the 2026 rebate lists. Check {_a("backyards", "communitybackyards.org")} when it reopens in spring 2027.'],
    faqs=[
        ("Can I build a patio in Worthington's historic district?", "Yes. The district's Design Guidelines say patios should be at the rear of the house and list concrete, stone or brick as materials. We plan the design to fit those guidelines."),
        ('Can I put a fence in my front yard in Worthington?', "Worthington's Design Guidelines say front yard fences are not permitted by city ordinance. Fences elsewhere need an accessory structure permit."),
        ('Why do some Worthington yards need retaining walls?', 'Toward the Olentangy, NRCS maps steep Alexandria and Miamian slopes. Walls and planted slopes there hold soil and stop erosion.'),
    ],
)

SVC_BLOCKS = [('design', DESIGN, 'Landscape design'), ('lighting', None, 'Lighting'), ('patios', PATIOS, 'Paver patios'),
              ('walls', WALLS, 'Retaining walls'), ('drainage', DRAINAGE, 'Drainage'), ('native', NATIVE, 'Native gardens')]
SERVICE_CARDS = [(PATIOS, 'Paver Patios', 'Patios, walkways and seat walls built on a base planned for clay.'),
                 (WALLS, 'Retaining Walls', 'Block and stone walls for slopes, ravines and terraced beds.'),
                 (DRAINAGE, 'Yard Drainage', 'Standing water and soggy lawns traced to the cause and fixed.'),
                 (DESIGN, 'Landscape Design', 'One plan for planting, patios, walls and drainage.'),
                 (NATIVE, 'Native Gardens and Rain Gardens', 'Pollinator plantings and rain gardens for slow-draining yards.')]


def _town_page(town):
    d = TOWN[town]
    order = ['design', 'lighting', 'patios', 'drainage', 'native', 'walls'] if town == 'Bexley' else ['patios', 'walls', 'drainage', 'design', 'native']
    blocks = []
    for key in order:
        if key not in d['services']:
            continue
        _, href, label = next(b for b in SVC_BLOCKS if b[0] == key)
        more = f' <a href="{href}">{label} in Columbus &rarr;</a>' if href else ''
        blocks.append((label, d['services'][key] + more))
    near = NEARBY[town]
    return dict(
        title=d['title'], desc=d['desc'], crumb=town, h1=d['h1'], eyebrow=f'Landscaping in {town}, Ohio', lead=d['lead'],
        hero=d['hero'], answer=d['answer'], service=('Landscaping', ['Landscape Design', 'Paver Patios']),
        cta=f'Request a {town} Site Visit', town=town,
        chapters=[
            dict(eyebrow=f'{town} yards', h2=f'What {town} yards need.', paras=d['needs'], photo=d['needs_photo']),
            _town_steps(town),
            dict(eyebrow='Permits', h2=f'Permits and approvals in {town}.', paras=d['permits'] + [CHECKED]),
            dict(eyebrow='Services', h2=f'Services in {town}.', paras=[], items=blocks),
            dict(eyebrow='Local programs', h2='Local programs.', paras=d['programs']),
        ],
        faqs=d['faqs'] + _town_shared_faqs(town),
        links=[(town_file(n), f'Landscaping in {n}', '') for n in near] + [(HUB, 'All Central Ohio services and towns', '')],
    )


for _t in TOWNS:
    PAGES[town_file(_t)] = _town_page(_t)

# Service pages link the hub, the other service pages and every suburb page.
for _f in SERVICE_FILES:
    PAGES[_f]['links'] = ([(HUB, 'Landscaping in Columbus', 'How Central Ohio projects work.')]
                          + [(h, t, '') for h, t, _ in SERVICE_CARDS if h != _f]
                          + [(town_file(t), f'Landscaping in {t}', '') for t in TOWNS])
PAGES[HUB]['links'] = []

# Short descriptions (llms.txt and cross-links).
ANSWERS = {k: v['answer'] for k, v in PAGES.items()}


# ---------------------------------------------------------------------------
# Rendering (v2 markup, same classes as svc_v2)
# ---------------------------------------------------------------------------
def _chapter(n, ch):
    lst = ''
    if ch.get('items'):
        lst = '<ol class="tm-ch-list">' + ''.join(f'<li class="tm-reveal"><b>{b}</b><span>{s}</span></li>' for b, s in ch['items']) + '</ol>'
    paras = ''.join(f'<p>{p}</p>' for p in ch.get('paras', []) if p)
    flip = ' tm-ch-flip' if n % 2 == 0 else ''
    if ch.get('photo'):
        src, alt = ch['photo']
        media = f'<figure class="tm-ch-media tm-reveal"><img src="{src}" alt="{alt}" loading="lazy"><span class="tm-ch-num">0{n}</span></figure>'
        solo = ''
    else:
        media = f'<div class="tm-ch-num tm-ch-num-solo" aria-hidden="true">0{n}</div>'
        solo = ' tm-ch-solo'
    return f'''<section class="tm-sec tm-ch{flip}"><div class="tm-wrap tm-ch-grid{solo}">
  {media}
  <div class="tm-ch-copy"><p class="tm-label">{ch['eyebrow']}</p><h2 class="tm-h2">{ch['h2']}</h2>{paras}{ch.get('html', '')}{lst}</div>
</div></section>'''


def _cards(items):
    return ''.join(f'<a class="tm-read tm-reveal" href="{h}"><span>{t}{f"<small>{d}</small>" if d else ""}</span><i aria-hidden="true">&rarr;</i></a>' for h, t, d in items)


def _reviews(g, name):
    # Different reviews on each Columbus page, so pages don't share the same block:
    # town pages get their own two, the hub and service pages rotate three.
    keys = ('patio', 'design', 'drain', 'wall', 'landscap', 'project', 'professional', 'yard', 'work')
    ok = [(q, n) for n, q in g['REVIEW_SNIPPETS'] if len(q) > 60 and 'tree' not in q.lower() and not any(x in q.lower() for x in ('snow', 'plow', 'mow'))]
    pool = [r for r in ok if any(k in r[0].lower() for k in keys)] + [r for r in ok if not any(k in r[0].lower() for k in keys)]
    if not pool:
        return ''
    if name in TOWN_FILES:
        k = TOWN_FILES.index(name) * 2
        picked = [pool[(k + i) % len(pool)] for i in range(2)]
    else:
        k = FILES.index(name) * 3
        picked = [pool[(k + i) % len(pool)] for i in range(3)]
    return ''.join(f'<article class="tm-review tm-reveal"><div class="tm-stars" aria-label="5 stars">★★★★★</div><blockquote>{q}</blockquote><cite>{n} &middot; Northwest Ohio</cite></article>' for q, n in picked)


def _schema(g, name, d):
    crumb_parent = None if name == HUB else (HUB, 'Columbus')
    sname, extras = d['service']
    if d.get('town'):
        sname = f"Landscaping in {d['town']}, Ohio"
    raw = g['schema_for'](name, d['title'], d['desc'], d['faqs'], service=sname, extra_services=extras,
                          crumb_parent=crumb_parent, image=f"assets/{d['hero'][0]}.webp", crumb_name=d['crumb'])
    data = json.loads(raw)
    for node in data['@graph']:
        if node.get('@type') == 'Service':
            node['areaServed'] = COLUMBUS_AREA_SERVED
    return json.dumps(data, separators=(',', ':'))


def _trust_band(g):
    """The site trust band, reworded for Central Ohio (no "Serving Wood and Lucas County", no free-estimate promise)."""
    return f'''
<section class="trust-band" aria-label="Terramorph credibility">
  <div class="container trust-grid">
    <a class="trust-feature trust-link" href="{g['GOOGLE_PROFILE_URL']}" target="_blank" rel="noopener"><strong>220+</strong><span>5-Star Google Reviews</span><small>From Terramorph's Northwest Ohio clients.</small></a>
    <div class="trust-feature"><strong>One</strong><span>Contract and point of contact</span><small>Terramorph designs, quotes and manages every Central Ohio project.</small></div>
    <a class="trust-logo trust-link" href="{g['BBB_PROFILE_URL']}" target="_blank" rel="noopener"><img src="assets/bbb-logo.svg" width="240" height="84" alt="BBB Accredited Business logo"><span>BBB Accredited</span></a>
    <div class="trust-feature"><strong>Insured</strong><span>Central Ohio install partners</span><small>Vetted crews chosen for each type of work.</small></div>
    <div class="trust-feature"><strong>Written</strong><span>Fixed quotes</span><small>A firm, written price after a site visit.</small></div>
  </div>
</section>'''


def _body(g, name, d):
    from v2_pages import form_panel
    stem, alt = d['hero']
    crumbs = '<a href="index.html">Home</a> / ' + ('' if name == HUB else f'<a href="{HUB}">Columbus</a> / ') + d['crumb']
    credit = f'<p class="tm-hero-credit">{d["hero_credit"]}</p>' if d.get('hero_credit') else ''
    out = [f'''<section class="page-hero premium-page-hero tm-svc-hero tm-col-hero">
  <div class="page-hero-image"><img src="assets/{stem}.webp" alt="{alt}{'' if d.get('hero_credit') else '. Terramorph project, Northwest Ohio'}" loading="eager" fetchpriority="high"></div>
  <div class="hero-overlay"></div>
  <div class="container page-hero-content">
    <p class="crumb">{crumbs}</p>
    <p class="eyebrow light">{d['eyebrow']}</p>
    <h1>{d['h1']}</h1>
    <p>{d['lead']}</p>
    <div class="cta-row"><a class="btn btn-gold" href="#request-form">{d['cta']}</a><a class="btn btn-outline-light" href="tel:{g['TEL']}">Call {g['PHONE']}</a></div>{credit}
  </div>
</section>''',
           f'<section class="tm-sec-tight tm-honest-sec"><div class="tm-wrap"><p class="tm-honest">{HONESTY}</p></div></section>',
           f'<section class="tm-sec-tight tm-glance-sec"><div class="tm-wrap"><div class="tm-glance"><div class="tm-glance-card tm-answer tm-reveal"><b>{d["crumb"] if name != HUB else "Terramorph in Central Ohio"}: the short answer</b><span>{d["answer"]}</span><small class="tm-updated">Checked November 2026 &middot; Terramorph LLC, Perrysburg, Ohio</small></div></div></div></section>',
           _trust_band(g)]
    for i, ch in enumerate(d['chapters'], 1):
        out.append(_chapter(i, ch))
    if name == HUB:
        out.append(f'<section class="tm-sec-tight tm-paper"><div class="tm-wrap"><p class="tm-label">Services</p><h2 class="tm-h2" style="margin-bottom:22px">Services in Central Ohio.</h2><div class="tm-reads">{_cards(SERVICE_CARDS)}</div>'
                   '<p class="tm-col-note">Outdoor living (outdoor kitchens and fire pits) and landscape lighting: ask us. Full pages are coming in spring.</p></div></section>')
        out.append(f'<section class="tm-sec-tight"><div class="tm-wrap"><p class="tm-label">Where we work</p><h2 class="tm-h2" style="margin-bottom:22px">Towns we serve.</h2><div class="tm-reads">{_cards([(town_file(t), f"Landscaping in {t}", "") for t in TOWNS])}</div>'
                   '<p class="tm-col-note">Also Grandview Heights, Westerville, Gahanna, Delaware and Grove City. Ask about your address.</p></div></section>')
    revs = _reviews(g, name)
    if revs:
        out.append(f'''<section class="tm-sec tm-dark tm-svc-reviews"><div class="tm-wrap"><div class="tm-head-row tm-reveal"><div><p class="tm-label">Reviews</p><h2 class="tm-h2">What Northwest Ohio clients say.</h2><p class="tm-lead" style="color:rgba(255,255,255,.78)">These reviews are from our Northwest Ohio projects, where Terramorph started.</p></div>
  <div class="tm-rating-big"><b>4.9</b><div><div class="tm-stars">★★★★★</div><a href="{g['GOOGLE_PROFILE_URL']}" target="_blank" rel="noopener" style="color:#fff">Read all 220+ on Google &rarr;</a></div></div></div><div class="tm-reviews">{revs}</div></div></section>''')
    faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in d['faqs'])
    out.append(f'<section class="tm-sec tm-paper"><div class="tm-wrap tm-faq-grid"><div class="tm-reveal"><p class="tm-label">Questions homeowners ask</p><h2 class="tm-h2">Quick answers before you request a site visit.</h2><p class="tm-lead">Still wondering about something? Call <a href="tel:{g["TEL"]}">{g["PHONE"]}</a>.</p></div><div class="tm-faq">{faq}</div></div></section>')
    if d.get('links'):
        label = 'Nearby' if d.get('town') else 'Where we build in Central Ohio'
        out.append(f'<section class="tm-sec-tight"><div class="tm-wrap"><p class="tm-label">{label}</p><h2 class="tm-h2" style="margin-bottom:22px">{"Nearby towns." if d.get("town") else "More in Central Ohio."}</h2><div class="tm-reads">{_cards(d["links"])}</div></div></section>')
    c = dict(g)
    out.append(f'''<section class="tm-sec tm-quote tm-dark">
  <div class="tm-quote-bg"><img src="assets/{stem}.webp" alt="" loading="lazy"></div>
  <div class="tm-wrap tm-quote-grid">
    <div>
      <p class="tm-label">Written quote</p>
      <h2 class="tm-h2">{d['cta']}</h2>
      <ul class="tm-quote-points"><li>Tell us what you want built or fixed, and your address</li><li>Add photos if you have them, they help</li><li>We set up a site visit and send a fixed, written quote</li></ul>
      <a class="tm-btn tm-btn-ghost" href="tel:{g['TEL']}">Rather talk? Call {g['PHONE']}</a>
    </div>
    {form_panel(c, d['cta'], d['crumb'])}
  </div>
</section>''')
    return '\n'.join(out)


def build(g):
    root = g['root']
    for name, d in PAGES.items():
        html = g['page'](d['title'], d['desc'], _body(g, name, d), _schema(g, name, d))
        html = html.replace('<body>', '<body class="tm-svc tm-col">', 1)
        (root / name).write_text(html)


# ---------------------------------------------------------------------------
# Cross-links from existing Northwest Ohio pages (v2_pages.apply)
# ---------------------------------------------------------------------------
CROSS = {
    'paver-patios-hardscapes.html': (PATIOS, 'Paver patios in Columbus'),
    'retaining-walls.html': (WALLS, 'Retaining walls in Columbus'),
    'drainage-solutions.html': (DRAINAGE, 'Yard drainage in Columbus'),
    'landscape-design.html': (DESIGN, 'Landscape design in Columbus'),
    'native-landscaping-toledo-ohio.html': (NATIVE, 'Native landscaping and rain gardens in Columbus'),
}


def crosslink_section(name):
    href, label = CROSS[name]
    return (f'<section class="tm-sec-tight tm-col-cross"><div class="tm-wrap"><p><b>In Central Ohio?</b> Terramorph now designs and manages projects '
            f'across Columbus and its suburbs, installed by insured local partners. See <a href="{href}">{label}</a>.</p></div></section>\n')


def service_areas_section():
    towns = ''.join(f'<a href="{town_file(t)}">{t}</a>' for t in TOWNS)
    return (f'<section class="tm-sec-tight tm-paper" id="central-ohio"><div class="tm-wrap"><p class="tm-label">Central Ohio (Columbus)</p>'
            f'<h2 class="tm-h2" style="margin-bottom:14px">Now booking Columbus-area projects for 2027.</h2>'
            f'<p class="tm-lead" style="margin-bottom:22px">Design/build projects in Columbus and its suburbs, designed and managed by Terramorph and built by vetted, insured local install partners. <a href="{HUB}">How Central Ohio projects work &rarr;</a></p>'
            f'<div class="tm-town-list">{towns}</div></div></section>\n')


def llms_lines(base):
    return '\n'.join(f"- [{PAGES[f]['title'].split(' | ')[0]}]({base}/{f})" for f in FILES)
