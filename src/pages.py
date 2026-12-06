# Content for company pages, projects, blog posts, settings, and legacy 301 redirects.
# URLs preserve madaviinfra.com's exact existing slugs so Google rankings carry over.

GA4_ID = "G-7V0QDN7Z2Y"
GSC_VERIFY = "deklUNIxSPbNVs9vPcevIe-qzNG6Wifm74J-KwSkHc0"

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
