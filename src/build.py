"""Builds the Madavi Infra Project Pvt. Ltd. site (static HTML for GitHub Pages / CDN).
   python3 build.py preview  -> ../preview/ (local .html files)
   python3 build.py ghpages  -> ../dist/    (static .html directory URLs for GitHub Pages)"""
import sys, os, re, json, shutil, html
from datetime import date

sys.path.insert(0, os.path.dirname(__file__))
from services import S, LOC, GROUPS
import pages as PG
import calcs as CL

MODE = sys.argv[1] if len(sys.argv) > 1 else "preview"
OUT_DIR = "dist" if MODE == "ghpages" else "preview"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", OUT_DIR)
SITE = "https://madaviinfra.com/"
BASE = os.environ.get("SITE_BASE", "/")
if not BASE.endswith("/"):
    BASE += "/"
IS_LIVE = MODE == "ghpages"
esc = html.escape
src = open(os.path.join(os.path.dirname(__file__), "src_index.html"), encoding="utf-8").read()


def cut(start, end, s=src):
    i = s.index(start)
    j = s.index(end, i) + len(end)
    return s[i:j]


def url_for(slug, depth=0):
    if IS_LIVE:
        return BASE if not slug else f"{BASE}{slug.strip('/')}/"
    base = "../" * depth
    return f"{base}index.html" if not slug else f"{base}{slug.strip('/')}/index.html"


def asset_prefix(depth=0):
    return BASE if IS_LIVE else ("../" * depth)


def fill(txt, depth=0):
    return re.sub(r"\{u:([^}]*)\}", lambda m: url_for(m.group(1), depth), txt)


STYLE = cut("<style>", "</style>")[len("<style>"):-len("</style>")]
SPRITE = cut('<svg width="0"', "</svg>")
HEADER = cut("<header>", "</header>")
CONTACT = cut('<section class="band ct" id="contact">', "</section>")
FOOTER = cut("<footer>", "</footer>")
MBAR = cut('<div class="mbar">', "</div>")
STEPS = cut('<ol class="steps">', "</ol>")

OPTS = [s["name"] for s in S] + ["Company profile / vendor registration", "Other"]
SELECT = '<option value="">Select a service</option>' + "".join(f"<option>{esc(o)}</option>" for o in OPTS)
CONTACT = CONTACT.replace('<select id="s" required></select>', f'<select id="s" required>{SELECT}</select>')
HONEYPOT = '<input id="hp" name="website" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px">'
CONTACT = CONTACT.replace('<div id="fields">', '<div id="fields">' + HONEYPOT)
EXTRA_FIELDS = (
    '<div class="row"><label>Approx. area / scope<input id="k" placeholder="e.g. 10,000 sq.ft. or 500 m"></label>'
    '<label>Needed by<select id="t"><option value="">Select</option><option>Immediately</option><option>Within 1 month</option><option>1–3 months</option><option>Just planning</option></select></label></div>'
    '<label>How did you hear about us?<select id="h"><option value="">Select</option><option>Google search</option><option>Google Maps</option><option>Referral</option><option>Existing client</option><option>Other</option></select></label>'
)
CONTACT = CONTACT.replace('<label>Requirement<textarea', EXTRA_FIELDS + '<label>Requirement<textarea')
CONTACT = CONTACT.replace(
    'You can attach it on WhatsApp after sending.</p>',
    'You can attach it on WhatsApp after sending. See our <a href="{u:privacy-policy}" style="color:var(--red)">privacy policy</a>.</p>',
)

if MODE == "ghpages" and PG.WEB3FORMS_KEY:
    CONTACT = (
        CONTACT.replace("Thank you – your enquiry is ready.", "Thank you – we've received your enquiry.")
        .replace("Send it to us on WhatsApp to get the fastest response, or call us directly.",
                 "Our engineering team will call you back. For a faster response, also send it on WhatsApp or call us.")
    )

COMPANY_LINKS = [
    ("About Us", "about-us-infrastructure-developers-navi-mumbai"),
    ("Featured Projects", "projects"),
    ("Products & Materials", "products"),
    ("Clients", "clients"),
    ("Plant & Machinery", "tools"),
    ("Statutory & Credentials", "statuary"),
    ("Blog & Guides", "madavi-infra-blog"),
    ("Free Calculators", "calculators"),
    ("Careers", "careers"),
    ("Contact Us", "contact-us"),
    ("Privacy Policy", "privacy-policy"),
    ("Terms & Conditions", "terms-and-conditions"),
]

BIZ = {
    "@type": "GeneralContractor",
    "@id": SITE + "#business",
    "name": "Madavi Infra Project Pvt. Ltd.",
    "alternateName": "Madavi Infra",
    "url": SITE,
    "logo": SITE + "img/logo-header.png",
    "image": SITE + "img/logo-header.png",
    "telephone": "+91-9372156520",
    "email": "info@madaviinfra.com",
    "foundingDate": "1997",
    "founder": {"@type": "Person", "name": "Harish Madavi"},
    "address": {
        "@type": "PostalAddress",
        "streetAddress": "Plot No. PAP-38, Above Hotel Jaymatadi, Opp. Aditya Birla Company, MIDC Taloja Industrial Area",
        "addressLocality": "Navi Mumbai",
        "addressRegion": "Maharashtra",
        "postalCode": "410208",
        "addressCountry": "IN",
    },
    "geo": {"@type": "GeoCoordinates", "latitude": 19.0558691, "longitude": 73.1055177},
    "areaServed": ["Navi Mumbai", "Thane", "Raigad", "Mumbai", "Maharashtra"],
}

GA4 = ""
if PG.GA4_ID and IS_LIVE:
    GA4 = (
        f'\n<script async src="https://www.googletagmanager.com/gtag/js?id={PG.GA4_ID}"></script>'
        f"\n<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','{PG.GA4_ID}');</script>"
    )
GSC = f'\n<meta name="google-site-verification" content="{PG.GSC_VERIFY}">' if PG.GSC_VERIFY else ""


def head_html(title, meta, canon, ld, depth=0, noindex=False):
    px = asset_prefix(depth)
    robots = "noindex, follow" if noindex else "index, follow"
    return f"""<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light">
<title>{esc(title)}</title>
<meta name="description" content="{esc(meta)}">
<link rel="canonical" href="{canon}">
<meta name="robots" content="{robots}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Madavi Infra">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(meta)}">
<meta property="og:url" content="{canon}"><meta property="og:image" content="{SITE}img/og-image.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">{GSC}{GA4}
<meta name="geo.region" content="IN-MH"><meta name="geo.placename" content="Navi Mumbai">
<link rel="icon" href="{px}img/emblem.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@600;700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@graph":ld}, ensure_ascii=False)}</script>
<style>{STYLE}</style>
</head>
<body>
<a class="skip" href="#top">Skip to main content</a>
{SPRITE}
"""


def services_menu(depth):
    cols = "".join(
        f'<div><p class="ddh">{esc(g)}</p><ul>'
        + "".join(f'<li><a href="{url_for("services/" + x["slug"], depth)}">{esc(x["name"])}</a></li>' for x in S if x["group"] == g)
        + "</ul></div>"
        for g in GROUPS
    )
    return (
        '<div class="dd"><button type="button" class="ddb" id="ddb" aria-expanded="false" aria-controls="ddp">Services'
        '<svg class="chev" viewBox="0 0 24 24" width="16" height="16"><path d="M6 9l6 6 6-6" fill="none" stroke="currentColor" stroke-width="2"/></svg></button>'
        f'<div class="ddp" id="ddp" hidden><div class="ddg">{cols}</div><a class="ddall" href="{url_for("services", depth)}">View all 10 services →</a></div></div>'
    )


NAV_RE = re.compile(r'<nav id="nav"></nav>')


def tophead(home, depth=0):
    px = asset_prefix(depth)
    nav = (
        '<nav id="nav">'
        + services_menu(depth)
        + f'<a href="{url_for("products", depth)}">Products</a>'
        + f'<a href="{url_for("projects", depth)}">Projects</a>'
        + f'<a href="{url_for("about-us-infrastructure-developers-navi-mumbai", depth)}">About</a>'
        + f'<a href="{url_for("madavi-infra-blog", depth)}">Blog</a>'
        + f'<a href="{url_for("calculators", depth)}">Calculators</a>'
        + f'<a href="{url_for("careers", depth)}">Careers</a>'
        + f'<a href="{url_for("contact-us", depth)}">Contact</a></nav>'
    )
    h = NAV_RE.sub(nav, HEADER).replace('src="img/logo-header.png"', f'src="{px}img/logo-header.png"')
    if not home:
        h = h.replace('href="#top"', f'href="{url_for("", depth)}"')
    return h


def footer_html(depth=0):
    sv = "".join(f'<li><a href="{url_for("services/" + s["slug"], depth)}">{esc(s["name"])}</a></li>' for s in S)
    co = "".join(f'<li><a href="{url_for(sl, depth)}">{esc(t)}</a></li>' for t, sl in COMPANY_LINKS)
    f = FOOTER.replace('<ul id="fsv"></ul>', f'<ul class="sv">{sv}</ul>')
    f = f.replace('<div><h3>Services</h3>', f'<div><h3><a href="{url_for("services", depth)}">Services</a></h3>')
    f = f.replace('<div><h3>Contact</h3>', f'<div><h3>Company</h3><ul>{co}</ul></div><div><h3>Contact</h3>', 1)
    return f


def script_html(depth=0):
    w3 = json.dumps(PG.WEB3FORMS_KEY) if IS_LIVE else '""'
    return """<script>
{
const $=id=>document.getElementById(id);
const WA='919372156520',W3=%s;
for(const a of document.querySelectorAll('a.wa'))a.href=`https://wa.me/${WA}?text=${encodeURIComponent(a.dataset.wa||'Hello Madavi Infra, I would like a quotation for: ')}`;
document.addEventListener('click',ev=>{
 const t=ev.target.closest('[data-svc]');
 if(t&&$('s')){
  if(t.dataset.svc)$('s').value=t.dataset.svc;
  if(t.tagName==='BUTTON'){ev.preventDefault();$('contact').scrollIntoView();}
  setTimeout(()=>$('n').focus({preventScroll:true}),400);
 }
});
const track=(e,p)=>{try{window.gtag&&gtag('event',e,p||{});}catch(x){}};window.miTrack=track;
document.addEventListener('click',e=>{const a=e.target.closest('a');if(!a)return;const h=a.getAttribute('href')||'';
 if(h.startsWith('tel:'))track('contact_call');else if(h.includes('wa.me'))track('contact_whatsapp');else if(h.startsWith('mailto:'))track('contact_email');});
const ddb=$('ddb'),ddp=$('ddp');
if(ddb){const setDD=o=>{ddb.setAttribute('aria-expanded',o);ddp.hidden=!o};
 ddb.addEventListener('click',()=>setDD(ddp.hidden));
 document.addEventListener('click',e=>{if(!e.target.closest('.dd'))setDD(false)});
 document.addEventListener('keydown',e=>{if(e.key==='Escape'&&!ddp.hidden){setDD(false);ddb.focus()}});
 ddp.addEventListener('focusout',e=>{if(!e.relatedTarget||!e.relatedTarget.closest('.dd'))setDD(false)});}
const nav=$('nav'),menu=$('menu');
menu.addEventListener('click',()=>{const o=nav.classList.toggle('open');menu.setAttribute('aria-expanded',o)});
nav.addEventListener('click',e=>{if(e.target.tagName==='A'){nav.classList.remove('open');menu.setAttribute('aria-expanded',false)}});
if($('f')){$('f').addEventListener('submit',ev=>{
 ev.preventDefault();
 const v=k=>$(k)?$(k).value.trim():'';
 const chk=[['n',!v('n'),'Please enter your name.'],['p',v('p').replace(/\\D/g,'').length<10,'Please enter a 10-digit phone number.'],['s',!v('s'),'Please select a service.']];
 let first=null;
 for(const [id,bad,msg] of chk){const el=$(id);el.removeAttribute('aria-invalid');const old=$(id+'-e');if(old)old.remove();
  if(bad){el.setAttribute('aria-invalid','true');el.setAttribute('aria-describedby',id+'-e');el.insertAdjacentHTML('afterend',`<span class="ferr" id="${id}-e">${msg}</span>`);first=first||el;}}
 if(first){$('err').textContent='Please correct the highlighted fields.';first.focus();return;}
 $('err').textContent='';
 const btn=$('f').querySelector('button[type=submit]');btn.disabled=true;const bt=btn.textContent;btn.textContent='Sending…';
 const d={name:v('n'),company:v('c'),phone:v('p'),email:v('e'),service:v('s'),site:v('l'),scope:v('k'),timeline:v('t'),source:v('h'),message:v('m'),page:location.pathname,website:$('hp')?$('hp').value:''};
 const fd=new FormData();for(const [k,val] of Object.entries(d))fd.append(k,val);
 const sent=W3?(fd.append('access_key',W3),fd.append('subject','Website enquiry: '+d.service+' – '+d.name),fetch('https://api.web3forms.com/submit',{method:'POST',body:fd}).then(r=>r.json()).then(r=>({ok:!!r.success})).catch(()=>({ok:false}))):Promise.resolve({ok:true});
 const msg=['Hello Madavi Infra, new enquiry:','Name: '+d.name,d.company&&'Company: '+d.company,'Phone: '+d.phone,d.email&&'Email: '+d.email,'Service: '+d.service,d.site&&'Site: '+d.site,d.scope&&'Scope: '+d.scope,d.timeline&&'Needed by: '+d.timeline,d.message&&'Requirement: '+d.message].filter(Boolean).join('\\n');
 $('send').href=`https://wa.me/${WA}?text=${encodeURIComponent(msg)}`;
 sent.then(res=>{btn.disabled=false;btn.textContent=bt;track('generate_lead',{service:d.service});const h=$('done').querySelector('h3'),pp=$('done').querySelector('p');
  if(!(res&&res.ok)){h.textContent='We could not email your enquiry';pp.textContent='Please send it to us on WhatsApp below (your details are filled in), or call us directly.';}$('fields').style.display='none';$('done').classList.add('show');$('done').querySelector('h3').setAttribute('tabindex','-1');$('done').querySelector('h3').focus();});
});
$('edit').addEventListener('click',()=>{$('fields').style.display='';$('done').classList.remove('show')});}
$('yr').textContent=new Date().getFullYear();
const sl=document.querySelectorAll('.slides .scene');
if(sl.length>1){let i=0;setInterval(()=>{sl[i].classList.remove('on');i=(i+1)%%sl.length;sl[i].classList.add('on');},1500);}
}
</script>""" % (w3,)


def faq_html(faq):
    return "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faq)


def faq_ld(faq):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}


CHECK = '<svg class="i"><use href="#i-check"/></svg>'
AREAS = """<ul class="areas">
<li><b>Navi Mumbai &amp; Mumbai</b><a href="{u:civil-contractor-in-mumbai}">Taloja MIDC, Turbhe, Vashi, Kalamboli, Panvel &amp; Mumbai</a></li>
<li><b>Raigad</b><a href="{u:civil-contractor-in-raigad}">Patalganga, Khopoli, Alibaug, Roha &amp; Mahad industrial belts</a></li>
<li><b>Thane</b><a href="{u:civil-contractor-in-thane}">Thane district, Ambarnath, Bhiwandi &amp; Dombivli</a></li>
<li><b>Maharashtra</b><a href="{u:civil-contractor-in-maharashtra}">Pune, Ahmednagar &amp; highway sites depending on scope</a></li></ul>"""

CLIENT_LOGOS = [
    ("13.webp", "Indian Oil Corporation Ltd."),
    ("5.webp", "MIDC – Maharashtra Industrial Development Corporation"),
    ("21.webp", "Steel Authority of India Ltd. (SAIL)"),
    ("10.webp", "Central Warehousing Corporation (CWC)"),
]


def client_logos_html(depth=0):
    px = asset_prefix(depth)
    return '<ul class="cl-logos">' + "".join(
        f'<li><img src="{px}img/clients/{f}" alt="{esc(n)} – Madavi Infra client" width="160" height="98" loading="lazy" decoding="async"></li>'
        for f, n in CLIENT_LOGOS
    ) + "</ul>"


TOOL_CARDS = {
    "warehouse-shed-construction-navi-mumbai": ("peb-shed-calculator", "PEB & Warehouse Shed Estimator", "Estimate approximate shed area, steel tonnage, and civil foundation scope."),
    "structural-steel-fabrication-work-peb-shed-fabrication": ("peb-shed-calculator", "PEB & Warehouse Shed Estimator", "Estimate structural steel weight and bay spacing for your industrial shed."),
    "driveway-development-paver-block-installation-navi-mumbai": ("paver-area-calculator", "Paver & Driveway Area Estimator", "Calculate total interlocking paver blocks, sand bedding, and kerb length."),
    "road-construction-in-navi-mumbai": ("paver-area-calculator", "Paver & Driveway Area Estimator", "Estimate paver block count and sub-base area for industrial yards."),
    "petrolpump-construction-navi-mumbai": ("paver-area-calculator", "Forecourt Paver Estimator", "Estimate 80mm/100mm interlocking paver blocks for fuel station forecourts."),
    "plot-development-navi-mumbai": ("plot-filling-calculator", "Plot Filling & Compound Wall Estimator", "Estimate murum filling volume and perimeter compound wall length."),
    "boom-lift-rental": ("boom-lift-selector", "Boom Lift Reach & Hire Selector", "Check working height, outreach, and hire duration for your site task."),
}


def tool_card(slug, depth=0):
    t = TOOL_CARDS.get(slug)
    if not t:
        return ""
    return (
        f'<div class="card"><p class="meta" style="margin:0 0 4px">Free tool</p><h3>{esc(t[1])}</h3>'
        f'<p style="color:var(--mute);font-size:15px;margin:0">{esc(t[2])}</p>'
        f'<a class="btn btn-line" href="{url_for(t[0], depth)}">Open the calculator</a></div>'
    )


def gallery_html(depth=0):
    px = asset_prefix(depth)
    items = "".join(
        f'<li><figure><img src="{px}img/photos/{"stock/" if st else ""}{f}" alt="{esc(c)}" width="800" height="500" loading="lazy" decoding="async"><figcaption>{esc(c)}</figcaption></figure></li>'
        for f, c, st in PG.GALLERY
    )
    return f'<h2>Site &amp; execution gallery</h2><p class="meta">Civil, PEB, road, pipeline, and boom lift operations</p><ul class="gal">{items}</ul>'

REG_ROWS = [
    ("Company", "Madavi Infra Project Pvt. Ltd."),
    ("Established", "1997 (MIDC Taloja, Navi Mumbai)"),
    ("Founder & CEO", "Harish Madavi"),
    ("Projects delivered", "230+ civil, PEB, road & fabrication projects"),
    ("Key sectors", "Oil & gas depots, MIDC plants, warehouses, petrol pumps"),
    ("Credentials", "CIN, GSTIN, PWD & vendor documents shared on request"),
]


def reg_table():
    return "<table>" + "".join(f"<tr><th>{esc(a)}</th><td>{esc(b)}</td></tr>" for a, b in REG_ROWS) + "</table>"


def polish(h):
    h = re.sub(r'<svg(?![^>]*aria-hidden)(?![^>]*role="img")', '<svg aria-hidden="true" focusable="false"', h)
    h = re.sub(r'<thead>.*?</thead>', lambda m: m.group(0).replace("<th>", '<th scope="col">'), h, flags=re.S)
    h = h.replace("<th>", '<th scope="row">')
    names = {"n": "name", "c": "company", "p": "phone", "e": "email", "s": "service", "l": "site", "k": "scope", "t": "timeline", "h": "source", "m": "message"}
    for i, n in names.items():
        if f'id="{i}"' in h:
            h = h.replace(f'id="{i}"', f'id="{i}" name="{n}"', 1)
    h = re.sub(r'<label>((?:(?!</label>).)*?)<(input|select|textarea) id="(\w+)"', r'<label for="\3">\1<\2 id="\3"', h, flags=re.S)
    for i in ("n", "p", "s"):
        if f'id="{i}"' in h:
            h = h.replace(f'id="{i}"', f'id="{i}" aria-required="true"', 1)
    return h


def write_page(slug, content):
    if not slug:
        p = os.path.join(OUT, "index.html")
    elif slug == "404":
        p = os.path.join(OUT, "404.html")
    else:
        d = os.path.join(OUT, *slug.strip("/").split("/"))
        os.makedirs(d, exist_ok=True)
        p = os.path.join(d, "index.html")
    open(p, "w", encoding="utf-8").write(polish(content))


def home_page():
    body = cut("<main", "</main>")
    seen = {"site-work"}
    extra_slides = []
    for item in [*S, *PG.PROJECTS]:
        ph = item["photo"]
        if ph not in seen:
            seen.add(ph)
            extra_slides.append(
                f'   <img class="scene" src="{asset_prefix(0)}img/photos/{ph}.webp" alt="{esc(item["name"])}" width="800" height="500" decoding="async">'
            )
    if extra_slides:
        body = body.replace(
            'fetchpriority="high">\n  </div>',
            'fetchpriority="high">\n' + "\n".join(extra_slides) + "\n  </div>",
            1,
        )
    gphoto = {
        "Industrial & PEB": "site-work",
        "Civil & Road Works": "stock/concrete-work",
        "Commercial & Turnkey": "stock/site-survey",
        "Equipment Hire": "boom-lift",
    }
    icons = {"Industrial & PEB": "shed", "Civil & Road Works": "road", "Commercial & Turnkey": "build", "Equipment Hire": "lift"}
    blurbs = {
        "Industrial & PEB": "Warehouse sheds, structural steel, PEB erection, and industrial pipe racks.",
        "Civil & Road Works": "MIDC plot development, heavy-duty RCC/bitumen roads, and paver driveways.",
        "Commercial & Turnkey": "Petrol pump civil works, buildings, bungalows, swimming pools, and waterproofing.",
        "Equipment Hire": "Truck-mounted boom lift on hire with operator for safe high-reach access.",
    }
    cards = []
    for g in GROUPS:
        items = "".join(f'<li><a href="{url_for("services/" + s["slug"], 0)}">{esc(s["name"])}</a></li>' for s in S if s["group"] == g)
        cards.append(
            f'<article class="svc"><img src="{asset_prefix(0)}img/photos/{gphoto[g]}.webp" alt="Representative photo – {esc(g.lower())}" width="400" height="250" loading="lazy" decoding="async">'
            f'<div class="ic"><svg><use href="#i-{icons[g]}"/></svg></div><h3>{esc(g)}</h3>'
            f'<p style="color:var(--mute);font-size:15px">{blurbs[g]}</p><ul>{items}</ul>'
            f'<button type="button" data-svc="">Request a quote →</button></article>'
        )
    body = body.replace('<div class="sgrid" id="sgrid"></div>', '<div class="sgrid">' + "".join(cards) + f'</div><p style="margin-top:24px"><a class="btn btn-line" href="{url_for("services", 0)}">View all 10 services</a></p>')

    proj_cards = "".join(
        f'<article class="scard"><img src="{asset_prefix(0)}img/photos/{p["photo"]}.webp" alt="{esc(p["name"])}" width="400" height="250" loading="lazy" decoding="async">'
        f'<div><p class="meta">{esc(p["sector"])} · {esc(p["location"])}</p><h3><a href="{url_for(p["slug"], 0)}">{esc(p["name"])}</a></h3><p>{esc(p["intro"])}</p><span aria-hidden="true">View project →</span></div></article>'
        for p in PG.PROJECTS
    )
    body = body.replace('<div id="projgrid"></div>', f'<div class="scards scards-2">{proj_cards}</div><p style="margin-top:22px"><a class="btn btn-line" href="{url_for("projects", 0)}">See all projects</a></p>')

    gov = "".join(f"<li>{esc(n)}{f' <small>– {esc(w)}</small>' if w else ''}</li>" for n, w in PG.GOV)
    pvt = "".join(f"<li>{esc(n)}{f' <small>– {esc(w)}</small>' if w else ''}</li>" for n, w in PG.PVT)
    body = body.replace('<ul class="chips" id="gov"></ul>', f'<ul class="chips">{gov}</ul>')
    body = body.replace('<ul class="chips" id="pvt"></ul>', f'<ul class="chips">{pvt}</ul>')
    body = body.replace('<div id="cl-logos"></div>', client_logos_html(0) + f'<p style="margin-top:20px"><a class="btn btn-line" href="{url_for("clients", 0)}">View all clients &amp; credentials</a></p>')
    body = body.replace('<div id="ab_table"></div>', f'<div><h3 style="margin-bottom:12px">Company overview</h3>{reg_table()}</div>')

    f_items = [
        ("Which areas do you serve?", "We execute projects across Navi Mumbai, Thane, Raigad, Mumbai, and across Maharashtra depending on project scope."),
        ("Do you handle both civil foundations and PEB steel sheds?", "Yes. We execute plot development, RCC foundations, industrial flooring, and PEB/structural steel erection under one roof."),
        ("Have you worked on PSU and oil & gas projects?", "Yes. We have delivered fabrication and road construction projects for Indian Oil Corporation Ltd. (Vashi Grease Plant & Ahmednagar Depot) as well as work for MIDC, SAIL, and CWC."),
        ("Can we rent a boom lift without a full civil contract?", "Yes. Our truck-mounted boom lift is available on daily, weekly, or monthly hire with a trained operator."),
        ("How do we request a quotation or BOQ estimate?", "Use the enquiry form below, call +91 93721 56520, or WhatsApp us your site location and drawings."),
    ]
    body = body.replace('<div id="faq"></div>', faq_html(f_items))
    body = body.replace(cut('<section class="band ct" id="contact">', "</section>", body), fill(CONTACT, 0))
    body = body.replace('src="img/', f'src="{asset_prefix(0)}img/')
    return head_html(PG.HOME_TITLE, PG.HOME_META, SITE, [BIZ, faq_ld(f_items)], 0) + tophead(True, 0) + body + "\n" + footer_html(0) + "\n" + MBAR + "\n" + script_html(0) + "\n</body>\n</html>\n"


def simple_page(slug, title, meta, h1, intro, body, extra_js="", contact=True, crumb="", ld_extra=None, noindex=False, mid=None):
    depth = 0 if slug in ("", "404") else len(slug.strip("/").split("/"))
    canon = SITE + ("" if not slug else slug.strip("/") + "/")
    items = [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE}]
    if mid:
        items.append({"@type": "ListItem", "position": 2, "name": mid[0], "item": SITE + mid[1].strip("/") + "/"})
    items.append({"@type": "ListItem", "position": len(items) + 1, "name": crumb or h1, "item": canon})
    ld = [BIZ, {"@type": "BreadcrumbList", "itemListElement": items}] + (ld_extra or [])
    mid_html = f'<a href="{url_for(mid[1], depth)}">{esc(mid[0])}</a> › ' if mid else ""
    page = (
        head_html(title, meta, canon, ld, depth, noindex=noindex)
        + tophead(False, depth)
        + f"""<main id="top">
<section class="phero"><div class="wrap" style="grid-template-columns:minmax(0,1fr)">
 <div><p class="crumb"><a href="{url_for("", depth)}">Home</a> › {mid_html}{esc(crumb or h1)}</p><h1>{esc(h1)}</h1><p>{esc(intro)}</p></div>
</div></section>
{fill(body, depth)}
"""
        + (fill(CONTACT, depth) if contact else "")
        + "\n</main>\n"
        + footer_html(depth)
        + "\n"
        + MBAR
        + "\n"
        + script_html(depth)
        + extra_js
        + "\n</body>\n</html>\n"
    )
    if not contact:
        page = page.replace('href="#contact"', f'href="{url_for("", depth)}#contact"')
    return page


def service_page(s):
    slug = "services/" + s["slug"]
    depth = 2
    canon = SITE + slug + "/"
    px = asset_prefix(depth)
    others = "".join(
        f'<li><a href="{url_for("services/" + o["slug"], depth)}"{" aria-current=page" if o is s else ""}>{esc(o["name"])}</a></li>'
        for o in S
    )
    secs = "".join(f"<h2>{esc(h)}</h2>{fill(b, depth)}" for h, b in s["sections"])
    ld = [
        BIZ,
        {"@type": "Service", "name": s["h1"], "serviceType": s["name"], "description": s["meta"], "provider": {"@id": SITE + "#business"}, "areaServed": ["Navi Mumbai", "Thane", "Raigad"], "url": canon},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
            {"@type": "ListItem", "position": 2, "name": "Services", "item": SITE + "services/"},
            {"@type": "ListItem", "position": 3, "name": s["name"], "item": canon},
        ]},
        faq_ld(s["faq"]),
    ]
    name = esc(s["name"])
    return (
        head_html(s["title"], s["meta"], canon, ld, depth)
        + tophead(False, depth)
        + f"""<main id="top">
<section class="phero"><div class="wrap">
 <div>
  <p class="crumb"><a href="{url_for("", depth)}">Home</a> › <a href="{url_for("services", depth)}">Services</a> › {name}</p>
  <h1>{esc(s["h1"])}</h1>
  <p>{esc(s["intro"])}</p>
  <div class="cta">
   <a class="btn btn-red" href="#contact" data-svc="{name}"><svg class="i"><use href="#i-quote"/></svg>Request a quote</a>
   <a class="btn btn-line wa" data-wa="Hello Madavi Infra, I need a quotation for {name}. Site location: " href="https://wa.me/919372156520" target="_blank" rel="noopener"><svg class="i"><use href="#i-wa"/></svg>WhatsApp us</a>
  </div>
 </div>
 <div class="glance"><img src="{px}img/photos/{s["photo"]}.webp" alt="Representative photo – {name.lower()}" width="400" height="250" fetchpriority="high"><div class="gb"><b>At a glance</b><ul>{"".join(f"<li>{CHECK}<span>{esc(g)}</span></li>" for g in s["glance"])}</ul></div></div>
</div></section>
<section class="band"><div class="wrap sv-main">
 <article>
  {secs}
  <h2>Areas we serve – {LOC}</h2>
  <p>From our office in MIDC Taloja, Navi Mumbai, we execute projects across:</p>
  {fill(AREAS, depth)}
  <h2>Frequently asked questions</h2>
  {faq_html(s["faq"])}
 </article>
 <aside>
  <div class="card">
   <h3>Get a quote for {name}</h3>
   <p style="color:var(--mute);font-size:15px;margin:0">Share your scope, drawings, or site location.</p>
   <a class="btn btn-red" href="#contact" data-svc="{name}">Request a quote</a>
   <a class="btn btn-line" href="tel:+919372156520">Call +91 93721 56520</a>
  </div>
  {tool_card(s["slug"], depth)}
  <div class="card"><h3>Our services</h3><ul>{others}</ul></div>
 </aside>
</div></section>
<section class="band" style="background:var(--soft)"><div class="wrap"><h2>How a project runs</h2>{STEPS}</div></section>
{fill(CONTACT, depth)}
</main>
{footer_html(depth)}
{MBAR}
{script_html(depth)}
</body>
</html>
"""
    )


def band(inner, soft=False):
    return f'<section class="band"{" style=\"background:var(--soft)\"" if soft else ""}><div class="wrap">{inner}</div></section>'


if os.path.exists(OUT):
    shutil.rmtree(OUT)
os.makedirs(OUT, exist_ok=True)
shutil.copytree(os.path.join(os.path.dirname(__file__), "img"), os.path.join(OUT, "img"))

write_page("", home_page())
for s in S:
    write_page("services/" + s["slug"], service_page(s))

# Services hub
def services_hub():
    out = []
    for g in GROUPS:
        cards = "".join(
            f'<article class="scard"><img src="{asset_prefix(1)}img/photos/{x["photo"]}.webp" alt="" width="400" height="250" loading="lazy" decoding="async">'
            f'<div><h3><a href="{url_for("services/" + x["slug"], 1)}">{esc(x["name"])}</a></h3><p>{esc(x["intro"])}</p><span aria-hidden="true">View details →</span></div></article>'
            for x in S if x["group"] == g
        )
        out.append(f'<section class="sgroup"><h2>{esc(g)}</h2><div class="scards">{cards}</div></section>')
    return band("".join(out))


write_page("services", simple_page(
    "services",
    f"Civil, PEB & Industrial Services in {LOC} | Madavi Infra",
    f"All 10 services of Madavi Infra Project Pvt. Ltd. in {LOC}: warehouse sheds, PEB fabrication, road construction, plot development, petrol pumps, renovations, and boom lift rental.",
    "Our services",
    f"Civil, structural steel, road, and turnkey infrastructure services across {LOC}.",
    services_hub(),
    crumb="Services",
))

# Projects hub + 2 project pages
proj_hub = band(
    '<div class="scards" style="grid-template-columns:repeat(2,minmax(0,1fr))">'
    + "".join(
        f'<article class="scard"><img src="{asset_prefix(1)}img/photos/{p["photo"]}.webp" alt="{esc(p["name"])}" width="400" height="250" loading="lazy" decoding="async">'
        f'<div><p class="meta">{esc(p["sector"])} · {esc(p["location"])}</p><h3><a href="{url_for(p["slug"], 1)}">{esc(p["name"])}</a></h3><p>{esc(p["intro"])}</p><span aria-hidden="true">View project →</span></div></article>'
        for p in PG.PROJECTS
    )
    + "</div>"
)
write_page("projects", simple_page(
    "projects",
    "Featured Projects | Madavi Infra Project Pvt. Ltd.",
    "Selected industrial fabrication and road construction projects executed by Madavi Infra for Indian Oil Corporation Ltd. and industrial clients.",
    "Featured projects",
    "Industrial fabrication and infrastructure projects delivered across Maharashtra.",
    proj_hub,
    crumb="Projects",
))

for p in PG.PROJECTS:
    p_body = band(
        f'<div class="ab"><div class="prose"><h2 style="margin-top:0">Project scope</h2><ul>'
        + "".join(f"<li>{esc(x)}</li>" for x in p["scope"])
        + f'</ul><p><a href="{url_for(p["related"], 2)}" style="color:var(--red)">Explore related service →</a></p></div>'
        + f'<div><table><tr><th>Client</th><td>{esc(p["client"])}</td></tr><tr><th>Sector</th><td>{esc(p["sector"])}</td></tr><tr><th>Location</th><td>{esc(p["location"])}</td></tr></table></div></div>'
    )
    write_page(p["slug"], simple_page(p["slug"], p["title"], p["meta"], p["name"], p["intro"], p_body, crumb=p["name"], mid=("Projects", "projects")))

# Calculators
calc_hub = band(
    '<div class="scards">'
    + "".join(
        f'<article class="scard"><div><h3><a href="{url_for(sl, 1)}">{esc(t)}</a></h3><p>{esc(d)}</p><span aria-hidden="true">Open →</span></div></article>'
        for sl, t, d in CL.CALC_HUB
    )
    + '</div><p class="meta" style="margin-top:20px">Free planning estimates. Our engineering team confirms every figure after a site survey.</p>'
)
write_page("calculators", simple_page(
    "calculators",
    "Free Civil & PEB Calculators | Madavi Infra",
    "Free planning calculators from Madavi Infra: PEB & warehouse shed estimator, paver block & driveway area calculator, and boom lift height selector.",
    "Free planning calculators",
    "Quick estimation tools for industrial sheds, paving works, and boom lift access.",
    calc_hub,
    crumb="Calculators",
))
write_page("peb-shed-calculator", simple_page(
    "peb-shed-calculator",
    "PEB & Warehouse Shed Estimator | Madavi Infra",
    "Free PEB and industrial warehouse shed calculator: estimate floor area, approximate structural steel tonnage, and bay count.",
    "PEB & warehouse shed estimator",
    "Estimate shed area, approximate steel tonnage, and bay spacing for your industrial warehouse.",
    CL.PEB_BODY,
    CL.PEB_JS,
    crumb="PEB shed calculator",
    mid=("Calculators", "calculators"),
))
write_page("paver-area-calculator", simple_page(
    "paver-area-calculator",
    "Paver Block & Driveway Area Calculator | Madavi Infra",
    "Free interlocking paver block calculator: estimate area, recommended thickness (60/80/100 mm), and approximate block quantity.",
    "Paver block & driveway area estimator",
    "Calculate paved area, recommended heavy-duty block thickness, and approximate block count.",
    CL.PAVER_BODY,
    CL.PAVER_JS,
    crumb="Paver calculator",
    mid=("Calculators", "calculators"),
))
write_page("plot-filling-calculator", simple_page(
    "plot-filling-calculator",
    "Plot Filling & Compound Wall Estimator | Madavi Infra",
    "Free MIDC plot development calculator: estimate murum/earth filling volume in m³ and brass plus perimeter compound wall length.",
    "Plot filling & compound wall estimator",
    "Estimate earthwork filling volume (with compaction) and boundary wall length for industrial plots.",
    CL.PLOT_BODY,
    CL.PLOT_JS,
    crumb="Plot filling calculator",
    mid=("Calculators", "calculators"),
))
write_page("boom-lift-selector", simple_page(
    "boom-lift-selector",
    "Boom Lift Height & Reach Selector | Madavi Infra",
    "Check whether our 13 m truck-mounted boom lift fits your working height and horizontal outreach requirements.",
    "Boom lift height & reach selector",
    "Check your working height and outreach before booking a truck-mounted boom lift.",
    CL.BOOM_BODY,
    CL.BOOM_JS,
    crumb="Boom lift selector",
    mid=("Calculators", "calculators"),
))

# About, Statutory, Careers, Contact, Blog, Legal, 404
about_body = band(
    f'<div class="ab"><div class="prose"><h2 style="margin-top:0">Our story</h2>'
    f'<p>Madavi Infra Project Pvt. Ltd. was established in 1997 in the MIDC Taloja Industrial Area, Navi Mumbai, by Harish Madavi. Over 25+ years we have delivered 230+ civil, structural steel, road, and turnkey projects for PSUs, government bodies, and private industry.</p>'
    f'<div class="dir"><img class="dir-photo" src="{asset_prefix(1)}img/harish-madavi.png" alt="Harish Madavi – Founder &amp; CEO, Madavi Infra" width="112" height="112" loading="lazy" decoding="async"><div><b>Harish Madavi</b><span>Founder &amp; CEO</span></div></div>'
    f'<h2>What we execute</h2><p>PEB &amp; warehouse sheds, structural steel and pipeline fabrication, MIDC plot development, RCC/bitumen roads, paver driveways, petrol pump civil works, building renovations, and boom lift rental.</p></div>'
    f'<div><h3>Company profile</h3>{reg_table()}<p style="margin-top:16px"><a class="btn btn-red" href="#contact" data-svc="Company profile / vendor registration">Request company profile</a></p></div></div>'
) + band(gallery_html(0), soft=True)
write_page("about-us-infrastructure-developers-navi-mumbai", simple_page(
    "about-us-infrastructure-developers-navi-mumbai",
    "About Madavi Infra Project Pvt. Ltd. – Civil Contractor since 1997",
    "About Madavi Infra Project Pvt. Ltd., MIDC Taloja, Navi Mumbai: founded in 1997 by Harish Madavi, 230+ projects across civil, PEB, roads, and fabrication.",
    "About Madavi Infra Project Pvt. Ltd.",
    "Industrial civil, PEB, road, and turnkey infrastructure contractor established in 1997 in MIDC Taloja, Navi Mumbai.",
    about_body,
    crumb="About us",
))

clients_body = band(
    f'<div class="cl" style="margin-top:0">'
    f'<div><h2 style="font-size:24px">Government &amp; PSU</h2><ul class="chips">' + "".join(f"<li>{esc(n)}{f' <small>– {esc(w)}</small>' if w else ''}</li>" for n, w in PG.GOV) + '</ul></div>'
    f'<div><h2 style="font-size:24px">Industrial &amp; Commercial</h2><ul class="chips">' + "".join(f"<li>{esc(n)}{f' <small>– {esc(w)}</small>' if w else ''}</li>" for n, w in PG.PVT) + '</ul></div></div>'
    + client_logos_html(0)
    + f'<p style="margin-top:28px;color:var(--mute)">We execute civil, PEB, road, and fabrication projects across <a href="{url_for("civil-contractor-in-mumbai", 0)}" style="color:var(--acc)">Mumbai &amp; Navi Mumbai</a>, <a href="{url_for("civil-contractor-in-thane", 0)}" style="color:var(--acc)">Thane</a>, <a href="{url_for("civil-contractor-in-raigad", 0)}" style="color:var(--acc)">Raigad</a>, and <a href="{url_for("civil-contractor-in-maharashtra", 0)}" style="color:var(--acc)">Maharashtra</a>. See our <a href="{url_for("statuary", 0)}" style="color:var(--acc)">statutory details</a> or <a href="{url_for("tools", 0)}" style="color:var(--acc)">plant &amp; machinery</a>.</p>'
)
write_page("clients", simple_page(
    "clients",
    "Clients & PSU Experience | Madavi Infra Project Pvt. Ltd.",
    "PSUs, government corporations, and industrial clients served by Madavi Infra across Navi Mumbai, Thane, Raigad, and Maharashtra since 1997.",
    "Clients & PSU experience",
    "Long-standing execution record for Indian Oil, MIDC, SAIL, CWC, and private manufacturing & logistics facilities.",
    clients_body,
    crumb="Clients",
))

tools_rows = "".join(f'<tr><td>{i}</td><td>{esc(n)}</td><td style="text-align:right">{q}</td><td>{esc(un)}</td></tr>' for i, (n, q, un) in enumerate(PG.TOOLS, 1))
tools_body = band(
    f'<div class="ab"><div class="scroll"><table><thead><tr><th>Sr.</th><th>Machinery / equipment</th><th style="text-align:right">Qty</th><th>Unit</th></tr></thead>{tools_rows}</table></div>'
    f'<div class="prose"><h2 style="margin-top:0">Site-ready civil &amp; fabrication plant</h2>'
    f'<p>Our in-house fleet of concrete mixers, vibrators, Trimix/VDF flooring units, ARC/MIG welding sets, total stations, and steel shuttering keeps schedules predictable across MIDC industrial sites.</p>'
    f'<h2>Equipment on hire</h2><p>Our 13 m <a href="{url_for("services/boom-lift-rental", 0)}">truck-mounted boom lift</a> is available on daily, weekly, or monthly hire with a trained operator.</p>'
    f'<p><a class="btn btn-red" href="#contact" data-svc="Company profile / vendor registration">Request plant list for tender</a></p></div></div>'
)
write_page("tools", simple_page(
    "tools",
    "Plant, Machinery & Site Equipment | Madavi Infra",
    "In-house civil construction, structural steel fabrication, survey, and boom lift equipment deployed by Madavi Infra Project Pvt. Ltd.",
    "Plant, machinery & site equipment",
    "In-house civil, road, fabrication, and high-reach equipment maintained for industrial and PSU projects.",
    tools_body,
    crumb="Plant & Machinery",
))

def products_body_fn():
    px = asset_prefix(1)
    p_imgs = {
        "PEB & Structural Steel": (f"{px}img/photos/site-work.webp", "PEB warehouse and structural steel fabrication"),
        "Pipeline Supports & Industrial Fabrication": (f"{px}img/photos/stock/pipeline-welding.webp", "Industrial pipe racks, supports, and welding"),
        "Civil, Road & Paving Materials": (f"{px}img/photos/stock/road-works.webp", "Industrial road construction, pavers, and civil materials"),
        "Access & Site Equipment (Hire)": (f"{px}img/photos/boom-lift.webp", "Truck-mounted boom lift and site equipment"),
    }
    cards = []
    for g, items in PG.PRODUCTS:
        li = "".join(f'<li>{f"""<a href="{url_for(sl, 1)}">{esc(n)}</a>""" if sl else esc(n)}</li>' for n, sl in items)
        im, alt = p_imgs[g]
        cards.append(
            f'<div class="card2" style="overflow:hidden;padding:0">'
            f'<img src="{im}" alt="{esc(alt)}" width="800" height="500" loading="lazy" decoding="async" style="display:block;width:100%;height:auto;aspect-ratio:8/5;object-fit:cover">'
            f'<div style="padding:20px 22px 22px"><h2 style="font-size:20px">{esc(g)}</h2><ul class="plist" style="columns:1">{li}</ul></div></div>'
        )
    featured = [
        (f"{px}img/photos/site-work.webp", "PEB & industrial warehouse sheds"),
        (f"{px}img/photos/stock/engineers-drawings.webp", "Fabricated structural steel frames"),
        (f"{px}img/photos/stock/pipeline-laying.webp", "Process & utility pipeline installation"),
        (f"{px}img/photos/stock/pipeline-welding-2.webp", "Pipe rack supports & flange assemblies"),
        (f"{px}img/photos/stock/concrete-work.webp", "RCC slabs, foundations & Trimix flooring"),
        (f"{px}img/photos/stock/road-works-3.webp", "Heavy-duty roads & paver driveways"),
        (f"{px}img/photos/stock/site-survey.webp", "MIDC plot development & compaction"),
        (f"{px}img/photos/boom-lift.webp", "13 m truck-mounted boom lift on hire"),
    ]
    gal = "".join(
        f'<li><figure><img src="{im}" alt="{esc(c)}" width="800" height="500" loading="lazy" decoding="async"><figcaption>{esc(c)}</figcaption></figure></li>'
        for im, c in featured
    )
    return band(
        f'<div class="g2">{"".join(cards)}</div>'
        f'<h2 style="margin-top:44px">Featured structures, materials &amp; equipment</h2>'
        f'<ul class="gal">{gal}</ul>'
        f'<p style="margin-top:26px"><a class="btn btn-red" href="#contact" data-svc="Other">Request a supply quotation</a></p>'
    )

write_page("products", simple_page(
    "products",
    "Products, Fabricated Structures & Materials | Madavi Infra",
    "PEB steel structures, pipe racks & supports, interlocking paver blocks, civil materials, and boom lift hire from Madavi Infra in Navi Mumbai.",
    "Products, structures & materials",
    "Fabricated PEB & steel structures, pipe supports, heavy-duty paving/civil materials, and site access equipment.",
    products_body_fn(),
    crumb="Products",
))

REGIONAL_PAGES = [
    (
        "civil-contractor-in-mumbai",
        "Civil & PEB Contractor in Mumbai & Navi Mumbai | Madavi Infra",
        "Civil contractor in Mumbai and Navi Mumbai for industrial sheds, PEB fabrication, MIDC plot development, RCC roads, and petrol pump civil works.",
        "Civil & PEB contractor in Mumbai & Navi Mumbai",
        "Executing industrial sheds, structural steel, RCC/bitumen roads, and turnkey civil works from our MIDC Taloja base since 1997.",
        "Mumbai & Navi Mumbai",
        "Taloja MIDC, Turbhe, Vashi, Kalamboli, Panvel, Andheri MIDC, Chembur, Wadala, and port/logistics corridors.",
    ),
    (
        "civil-contractor-in-thane",
        "Civil & Industrial Contractor in Thane, Bhiwandi & Ambarnath | Madavi Infra",
        "Industrial civil contractor serving Thane, Wagle Estate, Bhiwandi warehousing, Dombivli, and Ambarnath MIDC for sheds, roads, and renovations.",
        "Civil & industrial contractor in Thane",
        "Warehouse sheds, structural steel, factory flooring, waterproofing, and road construction across Thane, Bhiwandi, Dombivli, and Ambarnath.",
        "Thane",
        "Wagle Industrial Estate, Bhiwandi logistics parks, Dombivli MIDC, Ambarnath MIDC, and Badlapur.",
    ),
    (
        "civil-contractor-in-raigad",
        "Civil & PEB Contractor in Raigad, Patalganga, Khopoli & Roha | Madavi Infra",
        "Civil, PEB, pipeline support, and road construction contractor for Patalganga, Khopoli, Roha, Mahad, and Alibaug industrial belts in Raigad.",
        "Civil & industrial contractor in Raigad",
        "Plot development, chemical plant civil works, pipe racks, roads, and PEB sheds across Raigad MIDC estates.",
        "Raigad",
        "Patalganga MIDC, Khopoli, Roha, Mahad, Rasayani, Nagothane, and Alibaug.",
    ),
    (
        "civil-contractor-in-maharashtra",
        "Industrial Civil & Infrastructure Contractor in Maharashtra | Madavi Infra",
        "Turnkey industrial civil, PEB warehouse, road construction, and petrol pump contractor executing projects across Maharashtra since 1997.",
        "Industrial civil contractor across Maharashtra",
        "Delivering PSU depot roads, PEB warehouses, fuel stations, and structural fabrication across Maharashtra industrial hubs.",
        "Maharashtra",
        "Pune, Chakan, Ahmednagar, Nashik, Chhatrapati Sambhajinagar, Nagpur, and highway fuel station corridors.",
    ),
]
for r_slug, r_title, r_meta, r_h1, r_intro, r_name, r_hubs in REGIONAL_PAGES:
    svc_links = "".join(f'<li><a href="{url_for("services/" + s["slug"], 0)}">{esc(s["name"])}</a></li>' for s in S)
    r_body = band(
        f'<div class="ab"><div class="prose"><h2 style="margin-top:0">Industrial &amp; civil services in {esc(r_name)}</h2>'
        f'<p>From our headquarters in MIDC Taloja, Navi Mumbai, we mobilize experienced site engineers, fabrication crews, and in-house machinery for projects in <b>{esc(r_hubs)}</b></p>'
        f'<h2>Services executed</h2><ul>{svc_links}</ul></div>'
        f'<div><h3>Key facts</h3>{reg_table()}<p style="margin-top:16px"><a class="btn btn-red" href="#contact">Request a site visit</a></p></div></div>'
    )
    write_page(r_slug, simple_page(r_slug, r_title, r_meta, r_h1, r_intro, r_body, crumb=r_name))

stat_body = band(
    f'<div class="ab"><div>{reg_table()}</div><div class="prose"><h2 style="margin-top:0">Vendor registration &amp; compliance</h2>'
    f'<p>Copies of company incorporation, GST registration, and statutory compliance documents are available on request for PSU, corporate, and tender vendor empanelment.</p>'
    f'<p><a class="btn btn-red" href="#contact" data-svc="Company profile / vendor registration">Request documents</a></p></div></div>'
)
write_page("statuary", simple_page(
    "statuary",
    "Statutory Details & Credentials | Madavi Infra",
    "Statutory details and vendor registration information for Madavi Infra Project Pvt. Ltd., MIDC Taloja, Navi Mumbai.",
    "Statutory details & credentials",
    "Company registration and vendor empanelment details for tenders and corporate procurement.",
    stat_body,
    crumb="Statutory details",
    mid=("About us", "about-us-infrastructure-developers-navi-mumbai"),
))

careers_body = band(
    '<div class="ab"><div class="prose"><h2 style="margin-top:0">Work on industrial &amp; civil sites</h2>'
    '<p>We hire site engineers, supervisors, welders/fitters, boom lift operators, and office staff for projects across Navi Mumbai, Thane, and Raigad.</p>'
    '<h2>Typical roles</h2><ul><li>Site Civil Engineer / Supervisor</li><li>Structural Welder / Fitter</li><li>Boom Lift Operator</li><li>Office &amp; Tender Coordination</li></ul></div>'
    '<div class="card2"><h2 style="margin-top:0">Apply now</h2><p>Send your CV or experience summary on WhatsApp or email:</p>'
    '<p><a class="btn btn-red wa" data-wa="Hello Madavi Infra, I want to apply for a job. Name: , Role: , Experience: " href="https://wa.me/919372156520" target="_blank" rel="noopener">Apply on WhatsApp</a></p>'
    '<p><a class="btn btn-line" href="mailto:info@madaviinfra.com?subject=Job%20application">Email info@madaviinfra.com</a></p></div></div>'
)
write_page("careers", simple_page(
    "careers",
    "Careers – Civil & Fabrication Jobs in Navi Mumbai | Madavi Infra",
    "Careers at Madavi Infra Project Pvt. Ltd., MIDC Taloja, Navi Mumbai: site engineers, welders, fitters, and operators.",
    "Careers at Madavi Infra",
    "Join our civil, fabrication, and site execution teams across Navi Mumbai, Thane, and Raigad.",
    careers_body,
    contact=False,
    crumb="Careers",
))

contact_body = band(
    '<div class="g3">'
    '<div class="card2"><h2>Call us</h2><p><a href="tel:+919372156520">+91 93721 56520</a><br><a href="tel:+918104861607">+91 81048 61607</a></p></div>'
    '<div class="card2"><h2>WhatsApp</h2><p><a class="wa" href="https://wa.me/919372156520" target="_blank" rel="noopener">Message +91 93721 56520</a><br><span class="meta">Send your BOQ or drawings here</span></p></div>'
    '<div class="card2"><h2>Email</h2><p><a href="mailto:info@madaviinfra.com">info@madaviinfra.com</a></p></div>'
    '</div><div class="card2" style="margin-top:18px"><h2>Office</h2><p>Plot No. PAP-38, Above Hotel Jaymatadi, Opp. Aditya Birla Company, MIDC Taloja Industrial Area, Navi Mumbai 410208, Maharashtra</p><p><a class="btn btn-line" href="https://www.google.com/maps?q=19.0558691,73.1055177" target="_blank" rel="noopener">Open in Google Maps</a></p></div>'
)
write_page("contact-us", simple_page(
    "contact-us",
    "Contact Madavi Infra – Civil Contractor in MIDC Taloja, Navi Mumbai",
    "Contact Madavi Infra Project Pvt. Ltd., MIDC Taloja, Navi Mumbai: +91 93721 56520, +91 81048 61607, info@madaviinfra.com.",
    "Contact us",
    "Call, WhatsApp, or send your project requirement through the form below.",
    contact_body,
    crumb="Contact us",
))

from datetime import datetime


def fmt_date(iso):
    return datetime.strptime(iso, "%Y-%m-%d").strftime("%d %b %Y").lstrip("0")


SORTED_BLOGS = sorted(PG.BLOGS, key=lambda b: b["date"], reverse=True)

blog_hub = band(
    '<div class="scards">'
    + "".join(
        f'<article class="scard"><div><p class="meta">{fmt_date(b["date"])} · {b["minutes"]} min read</p><h3><a href="{url_for(b["slug"], 1)}">{esc(b["h1"])}</a></h3><p>{esc(b["short"])}</p><span aria-hidden="true">Read article →</span></div></article>'
        for b in SORTED_BLOGS
    )
    + "</div>"
)
write_page("madavi-infra-blog", simple_page(
    "madavi-infra-blog",
    "Infrastructure & Construction Guides | Madavi Infra Blog",
    "Practical articles on PEB warehouse sheds, plot development, industrial civil contracting, and boom lift usage in Navi Mumbai.",
    "Madavi Infra Blog & Guides",
    "Practical guidance for industrial owners and project engineers in Navi Mumbai and Maharashtra.",
    blog_hub,
    crumb="Blog",
))

for b in SORTED_BLOGS:
    secs = "".join(f"<h2>{esc(h)}</h2>{fill(t, 1)}" for h, t in b["sections"])
    b_body = band(
        f'<article class="prose"><p class="meta">By Madavi Infra · Posted {fmt_date(b["date"])} · {b["minutes"]} min read</p>{secs}'
        f'<div class="ctabox"><h2>Planning a project?</h2><p>Talk to our engineering team about your site scope and BOQ.</p><a class="btn btn-red" href="#contact">Request a quote</a></div></article>'
    )
    art = {"@type": "Article", "headline": b["h1"], "description": b["meta"], "author": {"@id": SITE + "#business"}, "publisher": {"@id": SITE + "#business"}, "datePublished": b["date"], "dateModified": b["date"], "mainEntityOfPage": SITE + b["slug"] + "/", "image": SITE + "img/og-image.jpg"}
    write_page(b["slug"], simple_page(b["slug"], b["title"], b["meta"], b["h1"], b["short"], b_body, crumb=b["h1"], ld_extra=[art], mid=("Blog", "madavi-infra-blog")))

privacy_body = band(
    f'<article class="prose"><p class="meta">Last updated: {PG.UPDATED}</p>'
    '<p>Madavi Infra Project Pvt. Ltd. (Plot No. PAP-38, MIDC Taloja Industrial Area, Navi Mumbai 410208) uses details submitted via our enquiry form, WhatsApp, phone, or email solely to respond to your project enquiry, prepare quotations, and evaluate job applications.</p>'
    '<p>We do not sell personal data. You may request access, correction, or deletion under the Digital Personal Data Protection Act, 2023 by emailing <a href="mailto:info@madaviinfra.com">info@madaviinfra.com</a>.</p></article>'
)
write_page("privacy-policy", simple_page("privacy-policy", "Privacy Policy | Madavi Infra", "How Madavi Infra Project Pvt. Ltd. handles enquiry and website data.", "Privacy policy", "How we handle information shared with us.", privacy_body, contact=False, crumb="Privacy policy"))

terms_body = band(
    f'<article class="prose"><p class="meta">Last updated: {PG.UPDATED}</p>'
    '<p>Information and calculator outputs on madaviinfra.com are provided for general planning guidance. Final project specifications, structural designs, and pricing are governed by signed quotations and work orders issued by Madavi Infra Project Pvt. Ltd.</p></article>'
)
write_page("terms-and-conditions", simple_page("terms-and-conditions", "Terms & Conditions | Madavi Infra", "Terms and conditions for using madaviinfra.com.", "Terms & conditions", "General terms for using this website and planning tools.", terms_body, contact=False, crumb="Terms & conditions"))

notfound_body = band(
    '<div class="prose"><p>The page may have moved or the URL may be mistyped. Try one of these links:</p>'
    '<ul><li><a href="{u:}">Home</a></li><li><a href="{u:services}">All services</a></li><li><a href="{u:calculators}">Free calculators</a></li><li><a href="{u:contact-us}">Contact us</a></li></ul></div>'
)
write_page("404", simple_page("404", "Page not found | Madavi Infra", "The page you are looking for could not be found.", "Page not found", "Sorry, we couldn't find that page.", notfound_body, contact=False, crumb="Page not found", noindex=True))

if IS_LIVE:
    from datetime import date
    urls = (
        [SITE]
        + [SITE + "services/" + s["slug"] + "/" for s in S]
        + [SITE + p["slug"] + "/" for p in PG.PROJECTS]
        + [SITE + b["slug"] + "/" for b in PG.BLOGS]
        + [SITE + x + "/" for x in ["services", "projects", "products", "clients", "tools", "calculators", "peb-shed-calculator", "paver-area-calculator", "plot-filling-calculator", "boom-lift-selector", "civil-contractor-in-mumbai", "civil-contractor-in-thane", "civil-contractor-in-raigad", "civil-contractor-in-maharashtra", "about-us-infrastructure-developers-navi-mumbai", "statuary", "careers", "contact-us", "madavi-infra-blog", "privacy-policy", "terms-and-conditions"]]
    )
    open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{u}</loc><lastmod>{date.today()}</lastmod></url>\n" for u in urls)
        + "</urlset>\n"
    )
    open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n")
    open(os.path.join(OUT, ".nojekyll"), "w", encoding="utf-8").write("")
    if PG.GHPAGES_CNAME:
        open(os.path.join(OUT, "CNAME"), "w", encoding="utf-8").write(PG.GHPAGES_CNAME + "\n")

print(f"Built {MODE} into {OUT}")
