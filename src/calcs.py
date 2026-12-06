# Free interactive planning calculators for Madavi Infra.

CALC_HUB = [
    ("peb-shed-calculator", "PEB & Warehouse Shed Estimator",
     "Estimate shed area, approximate structural steel tonnage, and bay spacing for your industrial warehouse."),
    ("paver-area-calculator", "Paver Block & Driveway Area Estimator",
     "Calculate paved area, recommended block thickness (60/80/100 mm), and approximate paver block count."),
    ("plot-filling-calculator", "Plot Filling & Compound Wall Estimator",
     "Estimate murum/earth filling volume (m³ & brass) and perimeter compound wall length for MIDC plots."),
    ("boom-lift-selector", "Boom Lift Height & Reach Selector",
     "Enter your working height and horizontal outreach to see if our truck-mounted boom lift fits your job."),
]

PEB_BODY = r"""<section class="band calc"><div class="wrap">
 <div class="ab">
  <div>
   <h2 style="margin-top:0">1. Enter shed dimensions</h2>
   <p class="meta">Planning estimate for standard industrial PEB / warehouse sheds.</p>
   <div class="set" style="max-width:none">
    <label for="len">Length (metres)<input id="len" type="number" min="5" step="1" value="40" inputmode="decimal"></label>
    <label for="wid">Width / Span (metres)<input id="wid" type="number" min="5" step="1" value="20" inputmode="decimal"></label>
    <label for="ht">Clear eaves height (metres)<input id="ht" type="number" min="4" step="0.5" value="8" inputmode="decimal"></label>
    <label for="crane">EOT Crane provision<select id="crane"><option value="0">No crane (standard shed)</option><option value="1">Up to 5 Ton crane</option><option value="2">10 Ton+ heavy crane</option></select></label>
   </div>
  </div>
  <div>
   <h2 style="margin-top:0">2. Planning estimate</h2>
   <div class="res" style="grid-template-columns:repeat(2,minmax(0,1fr))" aria-live="polite">
    <div><b id="r_sqm">800 m²</b><span>Floor area (sq.m.)</span></div>
    <div><b id="r_sqft">8,611 sq.ft.</b><span>Floor area (sq.ft.)</span></div>
    <div><b id="r_ton">~30–36 MT</b><span>Approx. PEB steel weight</span></div>
    <div><b id="r_bays">6 bays</b><span>Typical @ ~6.7 m spacing</span></div>
   </div>
   <button class="btn btn-red" type="button" id="pebsend">Send this estimate for a BOQ</button>
   <p class="meta" style="margin-top:12px">Actual steel weight depends on wind load, soil bearing capacity, mezzanine load, and crane duty. Our engineer confirms after a site survey.</p>
  </div>
 </div>
 <p style="margin-top:24px">Related: <a href="{u:services/warehouse-shed-construction-navi-mumbai}" style="color:var(--red)">Warehouse shed construction</a> · <a href="{u:services/structural-steel-fabrication-work-peb-shed-fabrication}" style="color:var(--red)">PEB &amp; structural fabrication</a> · <a href="{u:calculators}" style="color:var(--red)">All calculators</a></p>
</div></section>"""

PEB_JS = r"""<script>
{
const $=id=>document.getElementById(id);
let last={};
function calc(){
 const l=Math.max(0,+$('len').value||0), w=Math.max(0,+$('wid').value||0), h=Math.max(4,+$('ht').value||8), c=+$('crane').value||0;
 const sqm=l*w, sqft=sqm*10.7639;
 const baseKgPerSqm = (w>25?42:36) + Math.max(0,h-7)*2.2 + (c===1?8:c===2?16:0);
 const tonLow=(sqm*(baseKgPerSqm*0.92))/1000, tonHigh=(sqm*(baseKgPerSqm*1.08))/1000;
 const bays=l?Math.max(1,Math.round(l/6.5)):0;
 $('r_sqm').textContent=Math.round(sqm).toLocaleString('en-IN')+' m²';
 $('r_sqft').textContent=Math.round(sqft).toLocaleString('en-IN')+' sq.ft.';
 $('r_ton').textContent=sqm?`~${Math.round(tonLow)}–${Math.round(tonHigh)} MT`:'–';
 $('r_bays').textContent=bays?`${bays} bays`:'–';
 last={l,w,h,c,sqm,sqft,tonLow,tonHigh,bays};
 $('pebsend').disabled=!sqm;
}
['len','wid','ht','crane'].forEach(id=>$(id).addEventListener('input',calc));
$('pebsend').addEventListener('click',()=>{
 window.miTrack&&miTrack('calculator_estimate',{tool:'peb_shed',sqm:Math.round(last.sqm||0)});
 if($('s'))$('s').value='Warehouse Shed Construction';
 const cr=['No crane','Up to 5T crane','10T+ crane'][last.c];
 $('m').value=`PEB Shed Estimate: ${last.l}m x ${last.w}m (${Math.round(last.sqm)} sq.m. / ${Math.round(last.sqft)} sq.ft.), Height ${last.h}m, ${cr}. Approx. steel ~${Math.round(last.tonLow)}-${Math.round(last.tonHigh)} MT.`;
 $('contact').scrollIntoView();setTimeout(()=>$('n').focus({preventScroll:true}),400);
});
calc();
}
</script>"""

PAVER_BODY = r"""<section class="band calc"><div class="wrap">
 <div class="ab">
  <div>
   <h2 style="margin-top:0">1. Enter driveway or yard details</h2>
   <div class="set" style="max-width:none">
    <label for="plen">Length (metres)<input id="plen" type="number" min="1" step="0.5" value="30" inputmode="decimal"></label>
    <label for="pwid">Width (metres)<input id="pwid" type="number" min="1" step="0.5" value="8" inputmode="decimal"></label>
    <label for="puse">Traffic / application<select id="puse"><option value="60">Walkway / light car parking (60 mm)</option><option value="80" selected>Truck / forklift / petrol pump (80 mm)</option><option value="100">Heavy container / trailer yard (100 mm)</option></select></label>
    <label for="pwst">Wastage allowance (%)<input id="pwst" type="number" min="0" max="15" value="5" inputmode="numeric"></label>
   </div>
  </div>
  <div>
   <h2 style="margin-top:0">2. Material &amp; spec estimate</h2>
   <div class="res" style="grid-template-columns:repeat(2,minmax(0,1fr))" aria-live="polite">
    <div><b id="p_sqm">240 m²</b><span>Paved area (sq.m.)</span></div>
    <div><b id="p_sqft">2,583 sq.ft.</b><span>Paved area (sq.ft.)</span></div>
    <div><b id="p_thk">80 mm (M40)</b><span>Recommended block spec</span></div>
    <div><b id="p_cnt">~7,560 pcs</b><span>Approx. blocks (incl. wastage)</span></div>
   </div>
   <button class="btn btn-red" type="button" id="paversend">Request paving quote</button>
   <p class="meta" style="margin-top:12px">Estimate assumes standard ~30 interlocking blocks per sq.m. Exact count varies by block shape (zig-zag, I-shape, square) and edge cuts.</p>
  </div>
 </div>
 <p style="margin-top:24px">Related: <a href="{u:services/driveway-development-paver-block-installation-navi-mumbai}" style="color:var(--red)">Driveway &amp; paver block installation</a> · <a href="{u:services/road-construction-in-navi-mumbai}" style="color:var(--red)">Road construction</a> · <a href="{u:calculators}" style="color:var(--red)">All calculators</a></p>
</div></section>"""

PAVER_JS = r"""<script>
{
const $=id=>document.getElementById(id);
let last={};
function calc(){
 const l=Math.max(0,+$('plen').value||0), w=Math.max(0,+$('pwid').value||0), thk=+$('puse').value||80, wst=Math.min(15,Math.max(0,+$('pwst').value||0));
 const sqm=l*w, sqft=sqm*10.7639;
 const cnt=Math.ceil(sqm*30*(1+wst/100));
 const grade=thk===60?'M30/M35':thk===80?'M40':'M50';
 $('p_sqm').textContent=Math.round(sqm).toLocaleString('en-IN')+' m²';
 $('p_sqft').textContent=Math.round(sqft).toLocaleString('en-IN')+' sq.ft.';
 $('p_thk').textContent=`${thk} mm (${grade})`;
 $('p_cnt').textContent=cnt?`~${cnt.toLocaleString('en-IN')} pcs`:'–';
 last={l,w,thk,grade,sqm,sqft,cnt};
 $('paversend').disabled=!sqm;
}
['plen','pwid','puse','pwst'].forEach(id=>$(id).addEventListener('input',calc));
$('paversend').addEventListener('click',()=>{
 window.miTrack&&miTrack('calculator_estimate',{tool:'paver_area',sqm:Math.round(last.sqm||0)});
 if($('s'))$('s').value='Driveway & Paver Block';
 $('m').value=`Paver / Driveway Estimate: ${last.l}m x ${last.w}m (${Math.round(last.sqm)} sq.m. / ${Math.round(last.sqft)} sq.ft.), ${last.thk} mm (${last.grade}), approx. ${last.cnt} blocks.`;
 $('contact').scrollIntoView();setTimeout(()=>$('n').focus({preventScroll:true}),400);
});
calc();
}
</script>"""

BOOM_BODY = r"""<section class="band calc"><div class="wrap">
 <div class="ab">
  <div>
   <h2 style="margin-top:0">1. Enter your site access needs</h2>
   <div class="set" style="max-width:none">
    <label for="bht">Working height needed (metres)<input id="bht" type="number" min="3" max="40" step="0.5" value="11" inputmode="decimal"></label>
    <label for="bout">Horizontal outreach needed (metres)<input id="bout" type="number" min="0" max="20" step="0.5" value="5" inputmode="decimal"></label>
    <label for="bdays">Estimated duration (days)<input id="bdays" type="number" min="1" step="1" value="3" inputmode="numeric"></label>
    <label for="bjob">Type of work<select id="bjob"><option>Shed / facade repair &amp; painting</option><option>Electrical / high-mast lighting</option><option>Pipeline / structural inspection</option><option>Signage / glazing installation</option></select></label>
   </div>
  </div>
  <div>
   <h2 style="margin-top:0">2. Access recommendation</h2>
   <div class="res" style="grid-template-columns:minmax(0,1fr)" aria-live="polite">
    <div><b id="b_fit" style="white-space:normal">Suitable: 13 m Truck-Mounted Boom Lift</b><span id="b_note">Covers up to 13 m working height with quick relocation across bays.</span></div>
   </div>
   <button class="btn btn-red" type="button" id="bsend">Book boom lift / ask availability</button>
   <p class="meta" style="margin-top:12px">Supplied with trained operator. Mobilized from MIDC Taloja across Navi Mumbai, Thane &amp; Raigad.</p>
  </div>
 </div>
 <p style="margin-top:24px">Related: <a href="{u:services/boom-lift-rental}" style="color:var(--red)">Boom lift rental service</a> · <a href="{u:when-to-use-a-boom-lift-in-navi-mumbai}" style="color:var(--red)">Guide: When to use a boom lift</a> · <a href="{u:calculators}" style="color:var(--red)">All calculators</a></p>
</div></section>"""

BOOM_JS = r"""<script>
{
const $=id=>document.getElementById(id);
let last={};
function calc(){
 const h=+$('bht').value||0, o=+$('bout').value||0, d=+$('bdays').value||1, j=$('bjob').value;
 if(h<=13 && o<=6.5){
  $('b_fit').textContent='Suitable: 13 m Truck-Mounted Boom Lift';
  $('b_note').textContent=`Your ${h} m height and ${o} m outreach fit within our standard 13 m truck-mounted boom lift envelope.`;
 } else {
  $('b_fit').textContent='Higher-reach lift needed (>13 m)';
  $('b_note').textContent=`${h} m height / ${o} m outreach exceeds our 13 m unit; send your requirement and we can advise or arrange suitable equipment.`;
 }
 last={h,o,d,j};
}
['bht','bout','bdays','bjob'].forEach(id=>$(id).addEventListener('input',calc));
$('bsend').addEventListener('click',()=>{
 window.miTrack&&miTrack('calculator_estimate',{tool:'boom_lift',height:last.h});
 if($('s'))$('s').value='Boom Lift Rental';
 $('m').value=`Boom Lift Enquiry: Working height ${last.h} m, outreach ${last.o} m, duration ~${last.d} day(s), work: ${last.j}.`;
 $('contact').scrollIntoView();setTimeout(()=>$('n').focus({preventScroll:true}),400);
});
calc();
}
</script>"""


PLOT_BODY = r"""<section class="band calc"><div class="wrap">
 <div class="ab">
  <div>
   <h2 style="margin-top:0">1. Enter plot &amp; filling dimensions</h2>
   <p class="meta">Quick planning estimate for MIDC &amp; industrial plot leveling and boundary walls.</p>
   <div class="set" style="max-width:none">
    <label for="pl_len">Plot length (metres)<input id="pl_len" type="number" min="5" step="1" value="50" inputmode="decimal"></label>
    <label for="pl_wid">Plot width (metres)<input id="pl_wid" type="number" min="5" step="1" value="40" inputmode="decimal"></label>
    <label for="pl_dep">Avg. filling depth (metres)<input id="pl_dep" type="number" min="0" max="5" step="0.1" value="0.6" inputmode="decimal"></label>
    <label for="pl_gate">Gate opening width (metres)<input id="pl_gate" type="number" min="0" max="20" step="0.5" value="6" inputmode="decimal"></label>
   </div>
   <p class="meta">Includes a 20% compaction/shrinkage factor for layered vibratory roller compaction of murum/earth.</p>
  </div>
  <div>
   <h2 style="margin-top:0">2. Earthwork &amp; boundary estimate</h2>
   <div class="res" style="grid-template-columns:repeat(2,minmax(0,1fr))" aria-live="polite">
    <div><b id="pl_sqm">2,000 m²</b><span>Plot area (sq.m.)</span></div>
    <div><b id="pl_vol">1,440 m³</b><span>Loose filling vol. (+20% compaction)</span></div>
    <div><b id="pl_brs">~509 brass</b><span>Approx. filling in brass</span></div>
    <div><b id="pl_wall">174 m</b><span>Compound wall length (excl. gate)</span></div>
   </div>
   <button class="btn btn-red" type="button" id="plsend">Request plot development quote</button>
   <p class="meta" style="margin-top:12px">1 brass = 100 cu.ft. (~2.83 m³). Actual earthwork quantities are confirmed via a topographical level survey.</p>
  </div>
 </div>
 <p style="margin-top:24px">Related: <a href="{u:services/plot-development-navi-mumbai}" style="color:var(--red)">Plot development service</a> · <a href="{u:midc-plot-development-leveling-compound-wall-guide}" style="color:var(--red)">MIDC plot development guide</a> · <a href="{u:calculators}" style="color:var(--red)">All calculators</a></p>
</div></section>"""

PLOT_JS = r"""<script>
{
const $=id=>document.getElementById(id);
let last={};
function calc(){
 const l=Math.max(0,+$('pl_len').value||0), w=Math.max(0,+$('pl_wid').value||0), d=Math.max(0,+$('pl_dep').value||0), g=Math.max(0,+$('pl_gate').value||0);
 const sqm=l*w, vol=sqm*d*1.2, brass=vol/2.83168, wall=Math.max(0,2*(l+w)-g);
 $('pl_sqm').textContent=Math.round(sqm).toLocaleString('en-IN')+' m²';
 $('pl_vol').textContent=Math.round(vol).toLocaleString('en-IN')+' m³';
 $('pl_brs').textContent=vol?`~${Math.round(brass).toLocaleString('en-IN')} brass`:'0 brass';
 $('pl_wall').textContent=Math.round(wall).toLocaleString('en-IN')+' m';
 last={l,w,d,g,sqm,vol,brass,wall};
 $('plsend').disabled=!sqm;
}
['pl_len','pl_wid','pl_dep','pl_gate'].forEach(id=>$(id).addEventListener('input',calc));
$('plsend').addEventListener('click',()=>{
 window.miTrack&&miTrack('calculator_estimate',{tool:'plot_filling',sqm:Math.round(last.sqm||0)});
 if($('s'))$('s').value='Plot Development';
 $('m').value=`Plot Development Estimate: ${last.l}m x ${last.w}m (${Math.round(last.sqm)} sq.m.), avg. filling ${last.d}m (~${Math.round(last.vol)} m³ / ~${Math.round(last.brass)} brass incl. 20% compaction), compound wall ~${Math.round(last.wall)}m.`;
 $('contact').scrollIntoView();setTimeout(()=>$('n').focus({preventScroll:true}),400);
});
calc();
}
</script>"""
