# Content for company pages, projects, blog posts, settings, and legacy 301 redirects.
# URLs preserve madaviinfra.com's exact existing slugs so Google rankings carry over.

GA4_ID = "G-7V0QDN7Z2Y"
GSC_VERIFY = "deklUNIxSPbNVs9vPcevIe-qzNG6Wifm74J-KwSkHc0"
# Optional for GitHub Pages: Web3Forms access key to email form submissions without PHP.
WEB3FORMS_KEY = "3fb75dcf-638f-4f6d-a85d-997e311daeb5"
# Set to "madaviinfra.com" when pointing custom domain DNS to GitHub Pages.
GHPAGES_CNAME = "madaviinfra.com"

HOME_TITLE = "Civil Contractor in Navi Mumbai | Construction Company | Madavi Infra"
HOME_H1 = "Civil Contractor & Construction Company in Navi Mumbai"
HOME_META = "Madavi Infra is a trusted civil contractor in Navi Mumbai offering road construction, petrol pump construction, warehouse sheds, plot development, fabrication and building construction services."

UPDATED = "6 December 2026"

GOV = [
    ("Indian Oil Corporation Ltd.", "Vashi Grease Plant, Ahmednagar Depot"),
    ("MIDC", "Maharashtra Industrial Development Corporation"),
    ("Steel Authority of India Ltd. (SAIL)", "Kalamboli"),
    ("Central Warehousing Corporation (CWC)", "Dronagiri, Kalamboli"),
]

PVT = [
    ("Industrial Warehouses & Logistics", "Taloja MIDC, Panvel, Kalamboli"),
    ("Chemical & Process Plants", "Navi Mumbai & Raigad"),
    ("Retail Fuel Stations", "Maharashtra highways & urban sites"),
    ("Commercial & Residential Developments", "Navi Mumbai & Thane"),
]

PROJECTS = [
    dict(
        slug="projects/fabrication-work",
        name="Fabrication Work – Indian Oil Vashi Grease Plant",
        client="Indian Oil Corporation Ltd.",
        sector="Oil & Gas / Industrial",
        location="Vashi, Navi Mumbai",
        photo="stock/engineers-drawings",
        title="Industrial Fabrication Work at Indian Oil Vashi Grease Plant | Madavi Infra",
        meta="Structural steel and industrial fabrication work executed by Madavi Infra at Indian Oil Corporation Ltd., Vashi Grease Plant, Navi Mumbai.",
        intro="Structural steel and plant fabrication work executed for Indian Oil Corporation Ltd. inside an operating oil & gas facility in Vashi, Navi Mumbai.",
        scope=[
            "Structural steel fabrication and erection inside live plant area",
            "Pipe supports, platforms, and industrial steelwork",
            "Strict adherence to PSU safety and hot-work permit protocols",
        ],
        related="services/structural-steel-fabrication-work-peb-shed-fabrication",
    ),
    dict(
        slug="projects/road-construction-site",
        name="Road Construction – Indian Oil Ahmednagar Depot",
        client="Indian Oil Corporation Ltd.",
        sector="Infrastructure / Road Construction",
        location="Ahmednagar, Maharashtra",
        photo="stock/site-survey",
        title="Depot Road Construction at Indian Oil Ahmednagar | Madavi Infra",
        meta="Heavy-duty industrial depot road construction executed by Madavi Infra for Indian Oil Corporation Ltd. at Ahmednagar Depot, Maharashtra.",
        intro="Heavy-duty industrial road construction for tanker movement and depot operations at Indian Oil Corporation Ltd., Ahmednagar Depot.",
        scope=[
            "Sub-base preparation, compaction, and heavy-duty pavement execution",
            "Designed for continuous fuel tanker axle loads",
            "Drainage and edge-restraint finishing for all-weather durability",
        ],
        related="services/road-construction-in-navi-mumbai",
    ),
]

BLOGS = [
    dict(
        slug="when-to-use-a-boom-lift-in-navi-mumbai",
        date="2026-11-18",
        title="When to Use a Boom Lift in Navi Mumbai Industrial Sites | Madavi Infra",
        meta="When a truck-mounted boom lift is faster and safer than scaffolding for factory maintenance, painting, shed repairs, and electrical work in Navi Mumbai.",
        h1="When to use a boom lift on industrial sites in Navi Mumbai",
        short="Compare boom lifts vs. scaffolding for factory shed repairs, exterior painting, and high-bay maintenance.",
        minutes=4,
        sections=[
            ("Why boom lifts beat scaffolding for short-duration height work", "<p>Erecting and dismantling tubular scaffolding for a 2-day roof leak repair, facade painting job, or high-bay light replacement costs more in labour and downtime than the repair itself. A truck-mounted boom lift positions technicians safely at height in minutes.</p>"),
            ("Best applications", "<ul><li>Industrial warehouse roofing, gutter, and cladding repairs</li><li>Exterior building painting and waterproofing</li><li>High-mast lighting, CCTV, and overhead pipe-rack inspection</li><li>Signage and structural steel touch-ups</li></ul>"),
            ("Need a boom lift in Taloja, Navi Mumbai or Thane?", "<p>Check your working height with our <a href=\"{u:boom-lift-selector}\">Boom Lift Height &amp; Reach Selector</a> or view our <a href=\"{u:services/boom-lift-rental}\">boom lift rental service</a>.</p>"),
        ],
    ),
    dict(
        slug="civil-contractor-in-navi-mumbai-for-industrial-projects",
        date="2026-11-21",
        title="How to Choose a Civil Contractor in Navi Mumbai for Industrial Projects | Madavi Infra",
        meta="Key checklist for selecting an industrial civil contractor in Navi Mumbai & MIDC Taloja: PSU experience, safety compliance, plant & machinery, and single-window execution.",
        h1="Choosing a civil contractor in Navi Mumbai for industrial projects",
        short="What plant heads and procurement teams should verify before awarding MIDC civil, shed, or road contracts.",
        minutes=5,
        sections=[
            ("1. Proven MIDC & PSU site experience", "<p>Industrial civil work—heavy machine foundations, container-grade RCC roads, and live-plant fabrication—requires different tolerances than residential construction. Verify past work with PSUs or established industrial clients.</p>"),
            ("2. Single-window civil + structural capability", "<p>Splitting plot development, RCC foundations, PEB shed erection, and internal roads across four small vendors creates finger-pointing and schedule slips. Working with one contractor who handles civil and structural steel keeps accountability clear.</p>"),
            ("3. In-house equipment and safety supervision", "<p>Confirm the contractor has their own site crew, testing/compaction arrangements, and access equipment such as <a href=\"{u:services/boom-lift-rental}\">boom lifts</a>.</p>"),
        ],
    ),
    dict(
        slug="warehouse-industrial-shed-design-key-factors-every-business-in-navi-mumbai-should-know",
        date="2026-11-24",
        title="Warehouse & Industrial Shed Design: Key Factors in Navi Mumbai | Madavi Infra",
        meta="Key design and civil factors for warehouse and PEB industrial sheds in Navi Mumbai: floor load capacity, clear height, drainage, and ventilation.",
        h1="Warehouse & industrial shed design: key factors to plan",
        short="Floor slab load, clear eaves height, column spacing, and monsoon drainage considerations for MIDC warehouses.",
        minutes=5,
        sections=[
            ("1. Clear height & racking layout", "<p>Plan eaves height around your pallet racking or EOT crane hook height before ordering PEB steel. Adding height later is expensive.</p>"),
            ("2. Industrial flooring & point loads", "<p>Forklift aisles and heavy racking legs create concentrated point loads. Design the sub-base compaction and trimix/VDF RCC slab thickness for actual rack loads.</p>"),
            ("3. Monsoon drainage & ventilation", "<p>Navi Mumbai receives heavy monsoon rainfall. Oversized box gutters, downcomers, turbo ventilators, and raised plinth levels protect stored inventory.</p><p>Try our <a href=\"{u:peb-shed-calculator}\">PEB &amp; Warehouse Shed Estimator</a> to size your shed.</p>"),
        ],
    ),
    dict(
        slug="from-ground-to-greatness-how-madavi-infra-executes-quality-plot-development-in-navi-mumbai",
        date="2026-11-27",
        title="How Quality Plot Development Is Executed in Navi Mumbai | Madavi Infra",
        meta="Step-by-step industrial plot development in MIDC Navi Mumbai: surveying, jungle clearing, layered murum filling, compaction, and compound walls.",
        h1="How quality plot development is executed in Navi Mumbai",
        short="From raw MIDC plot to compacted, build-ready industrial land with drainage and boundary walls.",
        minutes=4,
        sections=[
            ("1. Topographical survey & formation levels", "<p>Every plot starts with checking existing ground levels against road/drain levels so the finished factory plinth stays safely above monsoon waterlines.</p>"),
            ("2. Layered filling & vibratory compaction", "<p>Dumping loose earth in one thick layer causes future floor settlement. Filling should be laid in controlled layers and compacted with vibratory rollers.</p>"),
            ("3. Perimeter compound wall & storm drains", "<p>Securing the plot with an RCC or masonry compound wall and perimeter drainage prevents encroachment and erosion. See our <a href=\"{u:services/plot-development-navi-mumbai}\">plot development service</a>.</p>"),
        ],
    ),
    dict(
        slug="sustainable-infrastructure-in-navi-mumbai",
        date="2026-11-30",
        title="Durable & Sustainable Industrial Infrastructure in Navi Mumbai | Madavi Infra",
        meta="Building longer-lasting industrial roads, rainwater harvesting, daylighted PEB sheds, and waterproofed buildings in Navi Mumbai.",
        h1="Building durable, low-maintenance industrial infrastructure",
        short="Practical engineering choices that cut lifecycle maintenance costs on industrial sites.",
        minutes=4,
        sections=[
            ("Lifecycle durability over lowest first cost", "<p>In coastal and high-rainfall belts like Navi Mumbai and Raigad, cutting corners on sub-base compaction, concrete cover, or steel primer leads to premature repairs within two monsoons.</p>"),
            ("Practical steps on every site", "<ul><li>Natural daylight polycarbonate skylight panels in <a href=\"{u:services/warehouse-shed-construction-navi-mumbai}\">warehouse sheds</a></li><li>Storm-water harvesting pits integrated into <a href=\"{u:services/plot-development-navi-mumbai}\">plot development</a></li><li>Proper camber and sub-base in <a href=\"{u:services/road-construction-in-navi-mumbai}\">RCC/bitumen roads</a></li></ul>"),
        ],
    ),
    dict(
        slug="professional-civil-contractors-navi-mumbai",
        date="2026-12-02",
        title="What to Expect from Professional Civil Contractors in Navi Mumbai | Madavi Infra",
        meta="How professional civil contractors in Navi Mumbai manage BOQ transparency, timelines, quality checks, and site safety.",
        h1="Working with professional civil contractors in Navi Mumbai",
        short="Transparent BOQs, milestone schedules, and quality supervision for industrial and commercial builds.",
        minutes=4,
        sections=[
            ("Clear scope & item-wise BOQ", "<p>A reliable contractor quotes against clear drawings and item-wise quantities so there are no surprise extras mid-project.</p>"),
            ("Site supervision & handover", "<p>From excavation and reinforcement checks to cube testing and final site handover, disciplined site management keeps industrial schedules predictable. <a href=\"{u:contact-us}\">Contact our team</a> to discuss your site.</p>"),
        ],
    ),
    dict(
        slug="rcc-vs-bitumen-vs-paver-block-industrial-roads",
        date="2026-12-04",
        title="RCC Road vs Bitumen Road vs 80mm Paver Blocks for Industrial Yards | Madavi Infra",
        meta="Compare RCC concrete roads, bitumen asphalt roads, and 80mm/100mm interlocking paver blocks for MIDC factories, container yards, and petrol pumps.",
        h1="RCC road vs. bitumen road vs. 80mm paver blocks for industrial yards",
        short="Which pavement lasts longest under heavy trucks, monsoon water, and oil/fuel spills in Navi Mumbai.",
        minutes=5,
        sections=[
            ("1. RCC (Concrete) Roads", "<p>Reinforced cement concrete (M30/M40) rigid pavements handle heavy static wheel loads, turning trailers, and fuel/chemical spills without rutting. Higher initial cost, but lowest 15–20 year maintenance.</p>"),
            ("2. Bitumen (Asphalt) Roads", "<p>Faster to lay and lower upfront cost for long approach roads, provided the GSB/WBM sub-base and side drainage are properly compacted. Requires periodic resurfacing in heavy-monsoon zones like Taloja and Raigad.</p>"),
            ("3. Heavy-Duty Interlocking Pavers (80–100 mm)", "<p>Ideal for petrol pump forecourts and utility corridors where underground cables or pipes may need future access—blocks can be lifted and relaid cleanly.</p><p>Estimate your paved area with our <a href=\"{u:paver-area-calculator}\">Paver &amp; Driveway Area Estimator</a> or view <a href=\"{u:services/road-construction-in-navi-mumbai}\">road construction</a>.</p>"),
        ],
    ),
    dict(
        slug="peb-shed-vs-conventional-steel-structure",
        date="2026-12-05",
        title="PEB Shed vs Conventional Steel Structure for Warehouses | Madavi Infra",
        meta="PEB (Pre-Engineered Building) vs conventional structural steel sheds for factories and warehouses in Navi Mumbai: cost, speed, span, and crane suitability.",
        h1="PEB shed vs. conventional steel structure: what fits your warehouse?",
        short="Comparing erection speed, steel tonnage, clear spans, and EOT crane support for MIDC industrial sheds.",
        minutes=5,
        sections=[
            ("1. Speed & Steel Efficiency", "<p>Pre-Engineered Buildings (PEB) use tapered built-up sections optimized for bending moments, typically saving 15–25% structural steel weight and cutting on-site erection time on clear-span warehouses.</p>"),
            ("2. When Conventional Structural Steel Makes Sense", "<p>For multi-level process plants, heavy EOT cranes, irregular plot shapes, or frequent future pipe/equipment hangers, conventional rolled sections (ISMB/ISMC) offer easier site modification.</p>"),
            ("3. Estimating Your Shed", "<p>Use our <a href=\"{u:peb-shed-calculator}\">PEB &amp; Warehouse Shed Estimator</a> or explore <a href=\"{u:services/warehouse-shed-construction-navi-mumbai}\">warehouse shed construction</a>.</p>"),
        ],
    ),
    dict(
        slug="petrol-pump-civil-construction-checklist",
        date="2026-12-06",
        title="Civil Construction Checklist for New Petrol Pumps (IOCL / BPCL / HPCL) | Madavi Infra",
        meta="Key civil works for retail fuel stations: underground tank pits, anti-buoyancy slabs, canopy pedestals, forecourt paving, and oil-water separators.",
        h1="Civil construction checklist for new petrol pumps",
        short="From underground tank pits and canopy foundations to 80mm forecourt paving and OWS pits.",
        minutes=5,
        sections=[
            ("1. Underground Storage Tank (UST) Pit & Anti-Buoyancy", "<p>In high water-table areas around Navi Mumbai and coastal Maharashtra, RCC tank pits need proper dewatering, PCC, and dead-weight anti-buoyancy slabs before backfilling with clean river sand.</p>"),
            ("2. Canopy Pedestals & Dispenser Islands", "<p>Anchor bolts for canopy columns must match exact template coordinates from the canopy vendor before pouring pedestals.</p>"),
            ("3. Forecourt Paving & Drainage", "<p>Fueling bays require 80–100 mm M40/M50 interlocking pavers or RCC slabs sloped to perimeter drains and an Oil-Water Separator (OWS) pit. See our <a href=\"{u:services/petrolpump-construction-navi-mumbai}\">petrol pump construction service</a>.</p>"),
        ],
    ),
    dict(
        slug="midc-plot-development-leveling-compound-wall-guide",
        date="2026-12-07",
        title="MIDC Plot Development: Leveling, Compound Wall & Drainage Guide | Madavi Infra",
        meta="Practical checklist for developing raw MIDC industrial plots in Navi Mumbai & Raigad: formation levels, murum compaction, retaining walls, and storm drains.",
        h1="MIDC plot development: leveling, compound walls & drainage",
        short="How to prepare an uneven industrial plot for factory construction without future floor settlement.",
        minutes=4,
        sections=[
            ("1. Setting the Formation Level", "<p>Always benchmark plot finished ground level (FGL) above the adjacent MIDC road crown and monsoon storm-drain flood line.</p>"),
            ("2. Layered Murum Filling & Compaction", "<p>Fill in 200–300 mm layers with watering and vibratory roller passes rather than dumping loose earth at once.</p>"),
            ("3. Estimate Filling & Boundary Length", "<p>Use our <a href=\"{u:plot-filling-calculator}\">Plot Filling &amp; Compound Wall Estimator</a> or view <a href=\"{u:services/plot-development-navi-mumbai}\">plot development services</a>.</p>"),
        ],
    ),
    dict(
        slug="industrial-flooring-vdf-trimix-vs-laser-screed",
        date="2026-12-08",
        title="VDF Trimix Flooring vs Laser Screed Flooring for Warehouses | Madavi Infra",
        meta="Compare Vacuum Dewatered Flooring (VDF / Trimix) and laser screed industrial concrete floors for MIDC warehouses and logistics sheds.",
        h1="VDF Trimix vs. laser screed flooring for warehouses",
        short="Choosing slab thickness, reinforcement, joint spacing, and surface hardener for forklift-ready warehouse floors.",
        minutes=5,
        sections=[
            ("1. Vacuum Dewatered Flooring (VDF / Trimix)", "<p>VDF removes excess mix water after pouring using vacuum mats, increasing early compressive strength and abrasion resistance for standard MIDC factories and godowns.</p>"),
            ("2. Laser Screed & High-Bay Racking", "<p>For narrow-aisle high-bay racking above 8–10 m, tighter floor flatness (FF/FL) tolerances and fibre-reinforced slabs reduce forklift mast sway and joint spalling.</p>"),
            ("3. Curing, Saw Cuts & Densifier", "<p>Control joints must be saw-cut within 12–24 hours of pour and sealed with elastomeric joint sealant. See our <a href=\"{u:services/warehouse-shed-construction-navi-mumbai}\">warehouse shed construction</a> page.</p>"),
        ],
    ),
    dict(
        slug="structural-steel-fabrication-erection-quality-checks",
        date="2026-12-09",
        title="Structural Steel & PEB Erection Quality Checklist | Madavi Infra",
        meta="Essential quality checks for industrial structural steel fabrication and PEB erection: anchor bolts, weld NDT, primer DFT, and plumbness.",
        h1="Structural steel & PEB erection quality checklist",
        short="Key fabrication shop and site erection checks before sheeting and crane beam commissioning.",
        minutes=4,
        sections=[
            ("1. Anchor Bolt Alignment Before Pour", "<p>Verify anchor bolt PCD, projection above pedestal FFL, and diagonal checks with a steel template before concreting pedestals.</p>"),
            ("2. Welding & Surface Preparation", "<p>Check full-penetration welds on built-up rafters/columns, clean mill scale before applying zinc-phosphate primer, and verify dry film thickness (DFT).</p>"),
            ("3. Plumbness, Torque & Bracing", "<p>Torque high-strength friction-grip (HSFG) bolts and tighten roof/wall sag rods and X-bracing before installing roofing sheets. View <a href=\"{u:services/structural-steel-fabrication-work-peb-shed-fabrication}\">structural steel &amp; PEB fabrication</a>.</p>"),
        ],
    ),
    dict(
        slug="monsoon-waterproofing-industrial-roofs-terraces",
        date="2026-12-10",
        title="Monsoon Waterproofing for Industrial Roofs & RCC Terraces | Madavi Infra",
        meta="Preventing leaks in Navi Mumbai & Raigad factories: brickbat coba, elastomeric coatings, PU injection grouting, and metal roof flashing.",
        h1="Monsoon waterproofing for industrial roofs & RCC terraces",
        short="Practical waterproofing methods for heavy coastal rainfall in Taloja, Panvel, and Thane.",
        minutes=4,
        sections=[
            ("1. RCC Terrace & Overhead Tank Waterproofing", "<p>Strip failed screed down to mother slab, treat cracks with polymer-modified mortar or PU/epoxy injection grouting, and relay sloped brickbat coba or elastomeric membrane.</p>"),
            ("2. Metal PEB Roofs & Valley Gutters", "<p>Most PEB shed leaks start at clogged valley gutters, degraded EPDM fastener washers, or missing ridge flashing—inspect and reseal before June.</p>"),
            ("3. Exterior Wall Cracks & Expansion Joints", "<p>Use elastomeric exterior coatings after filling hairline cracks. See <a href=\"{u:services/building-renovation-navi-mumbai}\">building renovation &amp; waterproofing</a>.</p>"),
        ],
    ),
    dict(
        slug="industrial-pipe-rack-fabrication-alignment-guide",
        date="2026-12-11",
        title="Industrial Pipe Rack & Pipeline Support Fabrication Guide | Madavi Infra",
        meta="Design and site fabrication considerations for industrial pipe racks, shoe supports, anchor points, and expansion loops in chemical plants.",
        h1="Industrial pipe rack & pipeline support fabrication guide",
        short="Keeping process and utility piping aligned, accessible, and safe inside operating MIDC plants.",
        minutes=4,
        sections=[
            ("1. Foundation & Grouting", "<p>Pipe rack columns carry combined dead load, thermal thrust, and wind load—baseplates require non-shrink grout after plumb alignment.</p>"),
            ("2. Hot-Work Safety in Live Plants", "<p>Inside operating chemical and oil &amp; gas facilities, pre-fabricate spools off-site where possible to minimize hot-work permits. See <a href=\"{u:services/pipeline-fabrication-pipe-suports-suporting-structure}\">pipeline fabrication &amp; supports</a>.</p>"),
        ],
    ),
    dict(
        slug="boom-lift-vs-scaffolding-industrial-maintenance",
        date="2026-12-12",
        title="Truck-Mounted Boom Lift vs Scaffolding for Factory Maintenance | Madavi Infra",
        meta="Compare truck-mounted boom lift rental against tubular scaffolding for high-bay lighting, roof repairs, and facade painting in Navi Mumbai.",
        h1="Boom lift vs. scaffolding for factory & warehouse maintenance",
        short="When hiring a truck-mounted boom lift saves days of erection time and keeps aisles clear.",
        minutes=4,
        sections=[
            ("1. Speed & Zero Floor Obstruction", "<p>Tubular scaffolding can take 1–2 days to erect and blocks forklifts; a truck-mounted boom lift sets up in minutes and moves bay-to-bay.</p>"),
            ("2. Selecting the Right Working Height", "<p>Check both working height and horizontal outreach before booking. Try our <a href=\"{u:boom-lift-selector}\">Boom Lift Reach &amp; Hire Selector</a> or view <a href=\"{u:services/boom-lift-rental}\">boom lift rental</a>.</p>"),
        ],
    ),
    dict(
        slug="swimming-pool-civil-waterproofing-construction-steps",
        date="2026-12-13",
        title="RCC Swimming Pool Civil Construction & Waterproofing Steps | Madavi Infra",
        meta="Step-by-step civil construction for residential, bungalow, and club swimming pools: RCC shell, waterstops, hydro-testing, and tiling.",
        h1="RCC swimming pool civil construction & waterproofing steps",
        short="How to build a leak-free reinforced concrete pool shell with balance tank and filtration piping.",
        minutes=4,
        sections=[
            ("1. Monolithic RCC Shell & Waterstops", "<p>Use M25/M30 waterproof concrete with PVC waterstops at wall-to-floor construction joints to prevent seepage.</p>"),
            ("2. 7-Day Hydro-Testing Before Tiling", "<p>Always plaster, waterproof, and fill the pool for a 7-day standing water test before laying glass mosaic or ceramic tiles. See <a href=\"{u:services/building-bungalow-swimming-pool-construction-work}\">building, bungalow &amp; swimming pool work</a>.</p>"),
        ],
    ),
]

GALLERY = [
    ("site-work.webp", "Industrial civil and infrastructure site execution", False),
    ("boom-lift.webp", "Truck-mounted boom lift for high-reach access", False),
    ("road-works.webp", "Heavy-duty industrial road construction", True),
    ("road-works-2.webp", "Bitumen and sub-base compaction work", True),
    ("road-works-3.webp", "Industrial approach road paving", True),
    ("road-works-4.webp", "Finished industrial carriageway and kerbs", True),
    ("road-survey.webp", "Road alignment and level survey", True),
    ("concrete-work.webp", "RCC slab, foundation, and concrete works", True),
    ("pipeline-laying.webp", "Industrial utility and process pipeline laying", True),
    ("pipeline-welding.webp", "Structural and pipeline welding at site", True),
    ("pipeline-welding-2.webp", "Fabricated pipework and flange assembly", True),
    ("engineers-drawings.webp", "Engineering review of structural & civil drawings", True),
    ("engineering-team.webp", "Site engineering and supervision team", True),
    ("site-survey.webp", "Plot leveling and topographic site survey", True),
    ("site-team.webp", "On-site civil and fabrication crew", True),
]

TOOLS = [
    ("Truck-mounted boom lift (13 m)", 1, "Unit"),
    ("Concrete mixer machine (10/7 CFT)", 3, "Nos."),
    ("Needle concrete vibrators", 6, "Nos."),
    ("Plate & vibratory earth compactors", 3, "Nos."),
    ("Power trowel / Trimix VDF setup", 2, "Sets"),
    ("ARC & MIG welding machines", 8, "Nos."),
    ("Oxy-acetylene gas cutting sets", 4, "Sets"),
    ("Magnetic core drilling machines", 3, "Nos."),
    ("Chain pulley blocks (2T / 5T)", 6, "Nos."),
    ("Auto-level & total station survey kit", 3, "Sets"),
    ("Steel shuttering & MS centering plates", 12000, "Sq.ft"),
    ("H-frame tubular scaffolding", 400, "Sets"),
    ("Dewatering & submersible pumps", 5, "Nos."),
    ("Asphalt / concrete road cutter", 2, "Nos."),
    ("Air compressor & breaker guns", 2, "Sets"),
    ("Safety harnesses, helmets & barricading", 60, "Sets"),
]

PRODUCTS = [
    ("PEB & Structural Steel", [
        ("Pre-engineered building (PEB) frames & tapered rafters", "services/warehouse-shed-construction-navi-mumbai"),
        ("Conventional MS structural steel trusses & EOT crane girders", "services/structural-steel-fabrication-work-peb-shed-fabrication"),
        ("Z/C purlins, wall girts & mezzanine floor decking", ""),
        ("Colour-coated PPGI / Galvalume roofing & cladding sheets", ""),
        ("Ridge vents, valley gutters, skylights & turbo ventilators", ""),
    ]),
    ("Pipeline Supports & Industrial Fabrication", [
        ("Multi-tier industrial pipe racks & steel trestles", "services/pipeline-fabrication-pipe-suports-suporting-structure"),
        ("Pipe shoes, U-clamps, guide & anchor supports", ""),
        ("MS / SS utility & process piping spools", ""),
        ("Fuel station canopy steelwork & structural platforms", "services/petrolpump-construction-navi-mumbai"),
    ]),
    ("Civil, Road & Paving Materials", [
        ("Heavy-duty interlocking paver blocks (60 / 80 / 100 mm, M30–M50)", "services/driveway-development-paver-block-installation-navi-mumbai"),
        ("Precast RCC kerb stones, storm-drain slabs & trench covers", "services/road-construction-in-navi-mumbai"),
        ("Murum, GSB / WBM road aggregates & RCC compound walling", "services/plot-development-navi-mumbai"),
        ("Waterproofing membranes, PU/epoxy grouts & VDF floor hardeners", "services/building-renovation-navi-mumbai"),
    ]),
    ("Access & Site Equipment (Hire)", [
        ("13 m truck-mounted hydraulic boom lift (with operator)", "services/boom-lift-rental"),
        ("H-frame tubular scaffolding & MS shuttering / centering plates", "tools"),
        ("Concrete mixers, needle vibrators & plate compactors", "tools"),
    ]),
]

# Legacy /extra/*.php pages 301-redirected to the canonical new pages so link equity is preserved
OLD_REDIRECTS = {
    "extra/link.php": "services/",
    "extra/peb-shed-manufacturers.php": "services/structural-steel-fabrication-work-peb-shed-fabrication/",
    "extra/advantages-of-peb-shed-construction.php": "services/warehouse-shed-construction-navi-mumbai/",
    "extra/cost-of-warehouse-shed-construction-in-india.php": "peb-shed-calculator/",
    "extra/industrial-shed-fabrication-contractors.php": "services/warehouse-shed-construction-navi-mumbai/",
    "extra/structural-steel-fabrication-companies.php": "services/structural-steel-fabrication-work-peb-shed-fabrication/",
    "extra/roof-top-shed-fabrication.php": "services/building-renovation-navi-mumbai/",
    "extra/industrial-pipeline-fabrication-services.php": "services/pipeline-fabrication-pipe-suports-suporting-structure/",
    "extra/road-construction-company-india.php": "services/road-construction-in-navi-mumbai/",
    "extra/top-road-construction-contractors-in-navi-mumbai.php": "services/road-construction-in-navi-mumbai/",
    "extra/guidelines-for-petrol-pump-construction.php": "services/petrolpump-construction-navi-mumbai/",
    "extra/building-renovation-and-waterproofing-services.php": "services/building-renovation-navi-mumbai/",
    "extra/industrial-building-painting-and-maintenance.php": "services/building-renovation-navi-mumbai/",
    "extra/swimming-pool-construction-contractors.php": "services/building-bungalow-swimming-pool-construction-work/",
    "extra/boom-lift-rental-services-navi-mumbai.php": "services/boom-lift-rental/",
    "extra/when-to-use-a-boom-lift-for-construction-projects.php": "when-to-use-a-boom-lift-in-navi-mumbai/",
    "extra/civil-construction-contractors-india.php": "",
    "extra/construction-companies-in-maharashtra.php": "",
    "extra/infrastructure-development-services-in-india.php": "services/",
    "extra/commercial-project-management-services.php": "services/",
    "extra/how-to-choose-a-civil-contractor-for-industrial-projects.php": "civil-contractor-in-navi-mumbai-for-industrial-projects/",
}
