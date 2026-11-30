"""Irrigation and hydroseeding service pages (2026-11-30).

Search Console (90 days to 2026-11-28) showed Perrysburg searches Terramorph had no page
for: "irrigation services perrysburg" (53 impressions, position 67), "irrigation companies
perrysburg", "irrigation system installation perrysburg", "sprinkler companies perrysburg",
"hydroseeding perrysburg oh" (position 62) and "hydroseeding near me" (Google Ads).
Trent confirmed 2026-11-30 that Terramorph installs irrigation and does hydroseeding.

Rules: no prices, brands, permit specifics or guarantees. Photos are real Terramorph shots;
irrigation has no system photos yet, so its chapters are copy-only.
build_pages.py calls build(globals()); svc_v2 lays both pages out in the v2 design.
"""

IRRIGATION_FILE = 'irrigation-sprinkler-systems-perrysburg-ohio.html'
HYDROSEED_FILE = 'hydroseeding-perrysburg-ohio.html'
IRRIGATION_TITLE = 'Irrigation and Sprinkler Systems'
HYDROSEED_TITLE = 'Hydroseeding'
FILES = [IRRIGATION_FILE, HYDROSEED_FILE]

PHOTOS = {
    'irrigation': [
        ('Green striped front lawn', 'assets/real-striped-lawn-front.webp'),
        ('Planting beds along a front walk', 'assets/real-front-walk-bed.webp'),
        ('Lawn and beds beside a backyard pool', 'assets/real-pool-lawn-stripes.webp'),
    ],
    'hydroseed': [
        ('Hydroseeded lawn after grading', 'assets/real-hydroseed.webp'),
        ('Hydroseed on a regraded slope', 'assets/real-hydroseed-slope.webp'),
        ('Thick striped lawn at a new home', 'assets/real-navy-home-stripes.webp'),
    ],
}
HEADINGS = {'irrigation': 'Lawns and beds that stay green through August.', 'hydroseed': 'Hydroseeding and the lawns it grows.'}

FAQS = {
    IRRIGATION_TITLE: [
        ('Do you install sprinkler systems in Perrysburg?', 'Yes. Terramorph designs and installs in-ground irrigation for lawns and planting beds in Perrysburg, Toledo, Maumee, Sylvania and across Wood and Lucas County, and repairs existing systems.'),
        ('Is irrigation worth it on clay soil?', 'It can be, if it is set up for clay. Clay takes water in slowly, so a system that runs too long at once sends water down the driveway. Shorter cycles that let water soak in, zoned separately for lawn, beds, sun and shade, keep a clay lawn green without waste.'),
        ('Does an irrigation system need a backflow preventer?', 'Systems tied to public water need a backflow preventer so lawn water can never flow back into the drinking water. Water suppliers set their own testing rules, and we plan the system around them.'),
        ('Can you add irrigation to an existing yard?', 'Yes. Lines can be pulled or trenched through an established lawn and restored afterward. It is easiest when it is planned with new landscaping or a new lawn, before beds and pavers go in.'),
        ('Can you fix my existing sprinkler system?', 'Yes. Broken heads, leaking lines, zones that will not come on, and coverage that misses half the lawn are common repairs. Send a description or photos when you request an estimate.'),
        ('How do I get an irrigation estimate?', 'Use the form or call 419-873-6801. We walk the property, look at the lawn, beds and water source, and send a written estimate. Estimates are free.'),
    ],
    HYDROSEED_TITLE: [
        ('What is hydroseeding?', 'Hydroseeding sprays a mix of grass seed, mulch fiber, a binder and water across bare ground. The mulch holds moisture against the seed and the binder holds it in place, so seed germinates faster and stays put on slopes and in wind.'),
        ('Is hydroseeding better than sod?', 'They solve different problems. Sod gives an instant lawn and costs more per square foot. Hydroseeding costs less over large areas, works well on slopes and odd shapes, and grows roots in your own soil from day one, but it takes a few weeks to fill in.'),
        ('How long does hydroseed take to grow?', 'Faster grasses like perennial ryegrass usually come up in about a week to ten days, and the lawn fills in over the following weeks with steady watering. Slower grasses like bluegrass take longer.'),
        ('When is the best time to hydroseed in Northwest Ohio?', 'Late August through September is the best window, with spring second. Warm soil and cool nights give new grass time to root before winter or before summer heat.'),
        ('How do I water new hydroseed?', 'Keep the surface damp for the first few weeks, usually light watering once or twice a day, then water deeper and less often as the grass comes in. Stay off it as much as you can until it has been mowed a few times.'),
        ('Do you hydroseed new construction lots?', 'Yes. New homes, regraded yards after drainage work, and slopes that need erosion control are the most common hydroseeding jobs.'),
    ],
}

ANSWERS = {
    IRRIGATION_FILE: 'Terramorph designs, installs and repairs in-ground irrigation and sprinkler systems for lawns and planting beds in Perrysburg, Toledo, Maumee, Sylvania and across Wood and Lucas County, Ohio. Systems are zoned for lawn and beds, sun and shade, and set up with shorter cycles that let water soak into clay soil instead of running off. Irrigation is easiest to install with new landscaping or a new lawn, but it can be added to an established yard. Estimates are free.',
    HYDROSEED_FILE: 'Terramorph hydroseeds new lawns, regraded yards and slopes in Perrysburg, Toledo, Maumee and across Wood and Lucas County, Ohio. A mix of seed, mulch fiber, binder and water is sprayed over prepared soil, which holds moisture, resists washing out on slopes and costs less than sod over large areas. Late August through September is the best window here. Estimates are free.',
}


def build(g):
    service_page, depth = g['service_page'], g['_depth_section']
    irrigation_depth = ''.join([
        depth('Built for clay', 'Irrigation set up for Northwest Ohio clay.',
              ['Most of Wood and Lucas County sits on heavy lakebed clay. Clay holds water well once it is in, but it takes water in slowly. A sprinkler system that runs one long cycle puts water down faster than the ground can absorb it, and the extra runs off down the drive.',
               'So systems here are zoned and scheduled for clay: lawn and beds on separate zones, sunny and shaded areas apart, and shorter cycles that give water time to soak in between runs. The result is a greener lawn on less water, and no soggy low spots from overwatering.'],
              [('Lawn zones', 'Rotors or sprays sized to each part of the lawn.'),
               ('Bed zones', 'Drip or low-flow lines for shrubs and perennials.'),
               ('Sun and shade apart', 'Shaded areas need less water than full sun.'),
               ('Cycle and soak', 'Shorter runs that let clay absorb the water.'),
               ('Smart controller', 'A controller that adjusts for rain and season.')]),
        depth('When to install', 'Best installed with new landscaping, possible anytime.',
              ['The easiest time to add irrigation is with a new lawn, new beds, or a new patio, before anything is planted or paved over. Lines go in first, then the landscaping goes on top, and nothing has to be torn up later.',
               'Irrigation can also be added to an established yard. Lines are pulled or trenched through the lawn, heads are set flush, and the lawn is restored. Before any digging, buried utilities are marked through Ohio811.'],
              [('With new construction', 'Lines in before sod, seed or beds.'),
               ('With a patio or bed project', 'Sleeves under pavers for future lines.'),
               ('In an existing lawn', 'Pulled or trenched lines, lawn restored.')],
              links=[(HYDROSEED_FILE, 'Hydroseeding'), ('sod-installation-toledo-ohio.html', 'Sod installation'), ('landscape-design.html', 'Landscape design')]),
        depth('Repairs', 'Sprinkler repairs and fixes for systems that stopped working right.',
              ['Most irrigation problems are small: a broken head from a mower or plow, a leaking line, a zone that will not turn on, or heads that spray the house instead of the lawn. Older systems also tend to have coverage gaps, where part of the lawn browns out every August while another part stays soggy.',
               'Repairs start with running each zone and watching what it actually does. Then broken parts are replaced, heads are adjusted or moved, and the schedule is reset for the season.'],
              [('Broken heads', 'Replaced and set to the right height.'),
               ('Leaks', 'Found and repaired, lawn patched.'),
               ('Dead zones', 'Valves and wiring traced and fixed.'),
               ('Bad coverage', 'Heads added or moved so the whole lawn gets water.')]),
        depth('Water and rules', 'Backflow protection and the water supply.',
              ['An irrigation system connected to public water needs a backflow preventer, a device that stops lawn water, and anything in it, from ever flowing back into the drinking water lines. Water suppliers set their own rules for testing it, and the system is planned around those rules from the start.',
               'Before any trenching, buried lines are marked through Ohio811 so gas, electric and cable lines are never hit.'],
              [('Backflow preventer', 'Required where a system ties into public water.'),
               ('Ohio811', 'Utilities marked before any digging.'),
               ('Water source', 'Planned around the home\'s supply and pressure.')]),
    ])
    service_page(
        IRRIGATION_FILE, IRRIGATION_TITLE, 'Irrigation and sprinkler systems', 'real-striped-lawn-front.webp',
        'Irrigation and sprinkler systems for Perrysburg and Northwest Ohio lawns.',
        'Terramorph designs, installs and repairs in-ground irrigation for lawns and planting beds in Perrysburg, Toledo, Maumee, Sylvania and across Wood and Lucas County. Zoned and scheduled for clay soil so the lawn stays green without runoff. Free estimates.',
        'The lawn browns out every August, the hose never reaches the back beds, and the old sprinkler system waters the driveway more than the grass.',
        'A system zoned for your lawn and beds, set up for clay, that keeps the yard green through summer without soggy spots or wasted water.',
        'Request an Irrigation Estimate', True, depth=irrigation_depth,
        seo_title='Irrigation & Sprinkler Systems in Perrysburg, OH | Terramorph',
        seo_desc='Sprinkler and irrigation installation and repair in Perrysburg, Toledo, Maumee and Northwest Ohio. Zoned for clay soil, lawn and beds. Free estimates.',
        crumb_parent=('services.html', 'Services'), crumb='Irrigation &amp; Sprinklers',
        hero_alt='Green striped front lawn',
        service_name='Irrigation System Installation', extra_services=['Sprinkler System Repair'],
        service_desc='In-ground irrigation and sprinkler system design, installation and repair for lawns and planting beds in Wood and Lucas County, Ohio, zoned and scheduled for clay soil.',
        process=('From a dry lawn to a system that runs itself.', 'A walk of the property first, so the system fits the lawn, the beds and the water you have.',
                 [('Walk the property', 'Lawn, beds, sun, shade and the water source.'),
                  ('Lay out the zones', 'Where heads and drip lines go, and how each zone runs.'),
                  ('Install', 'Utilities marked, lines in, heads set flush, lawn restored.'),
                  ('Set the schedule', 'Cycles tuned for clay and the season, and a walkthrough of the controller.')]))

    hydro_depth = ''.join([
        depth('How it works', 'What hydroseeding is, and why it works on bare ground.',
              ['Hydroseeding sprays a slurry of grass seed, mulch fiber, a binder and water across prepared soil. The mulch holds moisture right against the seed, the binder keeps it from washing or blowing away, and the green color shows exactly where it has gone down.',
               'Because the seed stays damp and in place, it germinates faster and more evenly than seed spread dry, especially on slopes, in wind, and over big open areas where dry seed and straw would wash out in the first heavy rain.'],
              [('Seed', 'A blend matched to sun, shade and how the lawn will be used.'),
               ('Mulch fiber', 'Holds moisture against the seed.'),
               ('Binder', 'Keeps everything in place on slopes and in rain.'),
               ('Even coverage', 'Sprayed in a visible green layer, no bare streaks.')]),
        depth('Where it fits', 'New lawns, regraded yards and slopes.',
              ['The most common hydroseeding jobs here are new construction lots, yards regraded after drainage work, and slopes that need erosion control fast. It also works for large areas where sod would cost far more, and for odd shapes that are hard to cover with sod rolls.',
               'Hydroseeding is not a fix for a thin existing lawn. For that, core aeration and overseeding is usually the better choice.'],
              [('New construction', 'Bare, graded lots turned into lawn.'),
               ('After drainage work', 'Regraded areas seeded right away.'),
               ('Slopes and ditches', 'Erosion control that stays put.'),
               ('Large open areas', 'Less cost per square foot than sod.')],
              links=[('lawn-aeration-overseeding-northwest-ohio.html', 'Aeration and overseeding'), ('sod-installation-toledo-ohio.html', 'Sod installation'), ('drainage-solutions.html', 'Drainage'), (IRRIGATION_FILE, 'Irrigation')]),
        depth('Hydroseed vs. sod', 'Hydroseed or sod: which one fits the job.',
              ['Sod gives an instant lawn and is the right choice when the yard has to look finished right away or the area is small. Hydroseeding costs less over large areas, handles slopes well, and grows roots straight into your own soil from the start. The trade-off is time: a few weeks of watering and patience before it looks like a lawn.'],
              [('Sod', 'Instant lawn, higher cost, best for small areas and quick results.'),
               ('Hydroseed', 'Lower cost over big areas, great on slopes, needs a few weeks to fill in.')]),
        depth('Timing and care', 'When to hydroseed here, and how to water it.',
              ['Late August through September is the best window in Northwest Ohio: warm soil, cool nights and fall rain give new grass time to root before winter. Spring is second best. Midsummer seeding is possible with steady watering, but heat makes it harder.',
               'For the first few weeks the surface has to stay damp, usually with light watering once or twice a day. Once the grass is up, water deeper and less often, stay off it as much as possible, and hold off on weed control until it has been mowed a few times.'],
              [('Late August to September', 'The best results.'),
               ('Spring', 'Good, with watering through early summer.'),
               ('First weeks', 'Keep the surface damp.'),
               ('First mow', 'When the new grass reaches normal mowing height.')]),
    ])
    service_page(
        HYDROSEED_FILE, HYDROSEED_TITLE, 'Hydroseeding', 'real-hydroseed-slope.webp',
        'Hydroseeding for new lawns, regraded yards and slopes in Perrysburg and Northwest Ohio.',
        'Terramorph hydroseeds bare and regraded ground in Perrysburg, Toledo, Maumee and across Wood and Lucas County. Seed, mulch and binder sprayed on together, so it stays put on slopes and grows in faster than dry seed. Free estimates.',
        'The yard is bare dirt after construction or drainage work, the slope keeps washing out, and sod for the whole area costs more than it should.',
        'A new lawn growing in your own soil, held in place on slopes, at a lower cost than sod over a big area.',
        'Request a Hydroseeding Estimate', True, depth=hydro_depth,
        seo_title='Hydroseeding in Perrysburg, OH | Terramorph',
        seo_desc='Hydroseeding in Perrysburg, Toledo, Maumee and Northwest Ohio for new lawns, regraded yards and slopes. Faster than dry seed, less than sod. Free estimates.',
        crumb_parent=('lawn-maintenance.html', 'Lawn Maintenance'), crumb='Hydroseeding',
        hero_alt='Hydroseed on a regraded slope',
        service_name='Hydroseeding', extra_services=['Erosion Control Seeding'],
        service_desc='Hydroseeding for new lawns, regraded yards and slopes in Wood and Lucas County, Ohio: grass seed, mulch fiber and binder sprayed over prepared soil.',
        process=('From bare dirt to a growing lawn.', 'The ground is prepared first, because seed only grows as well as the soil under it.',
                 [('Check the ground', 'Grade, drainage and soil looked at before seeding.'),
                  ('Prepare', 'Soil loosened, leveled and cleared of debris.'),
                  ('Spray', 'Seed, mulch and binder applied in an even layer.'),
                  ('Watering plan', 'A simple schedule for the first weeks.')]))
