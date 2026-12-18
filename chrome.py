# Shared page chrome for build.py (English) and build_i18n.py (French, German):
# header with search and language switcher, four-column footer, home page sections.
import html, json
def esc(s): return html.escape(str(s))

HUBS=["sizes","fabric-care","stains","alteration-costs"]
CLUSTER_OF={"sizes":"Sizes","fabric-care":"Fabric care","stains":"Stains","alteration-costs":"Alteration costs"}
LANG_NAMES={"en":"English","fr":"Français","de":"Deutsch"}
# where the subject sits in a wide cover, so the tall desktop crop keeps it in frame
FOCUS={"necklace-length-18-inches":"10% 50%","how-to-remove-ink-from-clothes":"20% 50%","how-to-remove-coffee-stain":"75% 50%",
       "how-to-remove-deodorant-stains":"65% 50%","how-to-remove-sunscreen-stain":"80% 50%"}
def focus(slug): return f' style="object-position:{FOCUS[slug]}"' if slug in FOCUS else ""
POPULAR=["womens-clothing-size-converter","eu-38-clothing-size-in-us","how-to-wash-cashmere","how-to-remove-red-wine-stain","cost-to-hem-pants"]
TRUST_LINKS=["about","editorial-standards","affiliate-disclosure","contact"]

S={
"en":dict(
 nav=["Sizes","Fabric care","Stains","Alterations & repair"],
 home="home",nav_label="Main navigation",lang_label="Choose language",search="Search guides",
 placeholder="Try “EU 38”, “wash silk”, “wine stain”",
 none="No guide found. Try a size, a fabric or a stain.",
 promise="Practical answers on sizes, fabric care, stains and alterations — shown, sourced and dated.",
 f_cat="Categories",f_pop="Popular guides",f_trust="Trust & company",
 popular=["Clothing size converter","EU 38 in US and UK sizes","How to wash cashmere","Remove a red wine stain","Cost to hem pants"],
 trust=["About","Editorial standards","Affiliate disclosure","Contact"],privacy="Privacy",
 n_guides="{n} guides",see_all="See all {n} guides",
 tiles_eyebrow="Browse by need",tiles_h="Four kinds of answer",
 tiles=["US, UK, EU and IT conversions, with measurements","Wash, dry and compare fabrics","The right method for each stain and fabric","What a hem, zip or waist job should cost"],
 trust_eyebrow="How we check",trust_h="Measured, sourced and dated",
 trust_cards=[("Editorial standards","Measurements first, honest ranges, dated prices and named sources on every guide."),("Affiliate transparency","Guides are brand-free and complete without buying anything. Any affiliate link is disclosed.")],
 read="Read more"),
"fr":dict(
 nav=["Tailles","Entretien des tissus","Taches","Retouches et réparations"],
 home="accueil",nav_label="Navigation principale",lang_label="Choisir la langue",search="Rechercher un guide",
 placeholder="Essayez « taille 38 », « laver la soie », « tache de vin »",
 none="Aucun guide trouvé. Essayez une taille, un tissu ou une tache.",
 promise="Des réponses pratiques sur les tailles, l’entretien, les taches et les retouches : montrées, sourcées et datées.",
 f_cat="Rubriques",f_pop="Guides populaires",f_trust="À propos et confiance",
 popular=["Convertisseur de tailles","Taille 38 EU en US et UK","Laver le cachemire","Enlever une tache de vin rouge","Prix d’un ourlet de pantalon"],
 trust=["À propos","Normes éditoriales","Transparence affiliation","Contact"],privacy="Confidentialité",
 n_guides="{n} guides",see_all="Voir les {n} guides",
 tiles_eyebrow="Par besoin",tiles_h="Quatre types de réponses",
 tiles=["Conversions US, UK, EU et IT, avec les mensurations","Laver, sécher et comparer les tissus","La bonne méthode selon la tache et le tissu","Le juste prix d’un ourlet, d’une fermeture ou d’une reprise"],
 trust_eyebrow="Notre méthode",trust_h="Mesuré, sourcé et daté",
 trust_cards=[("Normes éditoriales","Les mesures d’abord, des fourchettes honnêtes, des prix datés et des sources citées dans chaque guide."),("Transparence affiliation","Les guides ne citent aucune marque et se suffisent sans achat. Tout lien affilié est signalé.")],
 read="En savoir plus"),
"de":dict(
 nav=["Größen","Stoffpflege","Flecken","Änderungen & Reparaturen"],
 home="Start",nav_label="Hauptnavigation",lang_label="Sprache wählen",search="Ratgeber suchen",
 placeholder="z. B. „EU 38“, „Seide waschen“, „Rotweinfleck“",
 none="Kein Ratgeber gefunden. Versuch es mit einer Größe, einem Stoff oder einem Fleck.",
 promise="Praktische Antworten zu Größen, Stoffpflege, Flecken und Änderungen – gezeigt, belegt und datiert.",
 f_cat="Rubriken",f_pop="Beliebte Ratgeber",f_trust="Über uns & Vertrauen",
 popular=["Größenumrechner","EU 38 in US und UK","Kaschmir waschen","Rotweinfleck entfernen","Hose kürzen: Kosten"],
 trust=["Über uns","Redaktionelle Standards","Affiliate-Offenlegung","Kontakt"],privacy="Datenschutz",
 n_guides="{n} Ratgeber",see_all="Alle {n} Ratgeber ansehen",
 tiles_eyebrow="Nach Thema",tiles_h="Vier Arten von Antworten",
 tiles=["Umrechnung US, UK, EU und IT, mit Maßen","Stoffe waschen, trocknen und vergleichen","Die richtige Methode je nach Fleck und Stoff","Was Saum, Reißverschluss oder Taille kosten sollten"],
 trust_eyebrow="So prüfen wir",trust_h="Gemessen, belegt und datiert",
 trust_cards=[("Redaktionelle Standards","Maße zuerst, ehrliche Spannen, datierte Preise und genannte Quellen in jedem Ratgeber."),("Affiliate-Offenlegung","Die Ratgeber nennen keine Marken und sind ohne Kauf vollständig. Jeder Affiliate-Link ist gekennzeichnet.")],
 read="Mehr erfahren"),
}

def base(lang): return "/" if lang=="en" else f"/{lang}/"
def _icon(paths): return f'<svg class="i" viewBox="0 0 24 24" aria-hidden="true">{paths}</svg>'
# Tabler icons: search, world
I_SEARCH=_icon('<path d="M3 10a7 7 0 1 0 14 0a7 7 0 1 0 -14 0"/><path d="M21 21l-6 -6"/>')
I_WORLD=_icon('<path d="M3 12a9 9 0 1 0 18 0a9 9 0 0 0 -18 0"/><path d="M3.6 9h16.8"/><path d="M3.6 15h16.8"/><path d="M11.5 3a17 17 0 0 0 0 18"/><path d="M12.5 3a17 17 0 0 1 0 18"/>')
LOGO_MARK='<svg class="logo-mark" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 5h8l7 7-8 8-7-7z" fill="#6c3df5"/><circle cx="10" cy="9" r="1.5" fill="#ffd166"/></svg>'

def _lang_links(lang,slug,full=False):
    tail=(slug+"/") if slug else ""
    out=""
    for l in ("en","fr","de"):
        cur=' aria-current="page"' if l==lang else ""
        text=LANG_NAMES[l] if full else l.upper()
        out+=f'<a href="{base(l)}{tail}" lang="{l}" hreflang="{l}" title="{LANG_NAMES[l]}" aria-label="{LANG_NAMES[l]}"{cur}>{text}</a>'
    return out

def search_box(lang,cls,input_id):
    s=S[lang]
    return (f'<div class="{cls}" data-search role="search"><label class="sr" for="{input_id}">{s["search"]}</label>'
            f'<input id="{input_id}" type="search" autocomplete="off" enterkeyhint="search" placeholder="{esc(s["placeholder"])}">'
            f'<ul class="search-results" hidden data-none="{esc(s["none"])}"></ul></div>')

def header(lang,slug="",active=""):
    s=S[lang]; slug=slug.strip("/"); b=base(lang)
    cur=' aria-current="page"'
    nav="".join(f'<a href="{b}{h}/"{cur if active==h else ""}>{esc(label)}</a>' for h,label in zip(HUBS,s["nav"]))
    return (f'<header class="top"><a class="logo" href="{b}" aria-label="Tenues à la Carte — {s["home"]}">{LOGO_MARK}<span class="logo-text">Tenues à la Carte</span></a>'
            f'<nav class="primary-nav" aria-label="{s["nav_label"]}">{nav}</nav>'
            f'<div class="header-controls"><a class="search-btn" href="{b}#search" role="button" aria-label="{s["search"]}" title="{s["search"]}" aria-expanded="false">{I_SEARCH}</a>'
            f'<nav class="language-switcher" aria-label="{s["lang_label"]}">{I_WORLD}{_lang_links(lang,slug)}</nav>'
            f'<details class="lang-menu"><summary aria-label="{s["lang_label"]}" title="{s["lang_label"]}">{I_WORLD}<span>{lang.upper()}</span></summary><nav class="lang-panel" aria-label="{s["lang_label"]}">{_lang_links(lang,slug,True)}</nav></details></div>'
            +search_box(lang,"search-panel","site-q").replace('data-search','data-search hidden',1)+'</header>')

def footer(lang,counts,slug=""):
    """counts: {hub: number of guides}; slug keeps the language links on the same page."""
    s=S[lang]; b=base(lang); slug=slug.strip("/")
    cats="".join(f'<li><a href="{b}{h}/">{esc(label)}<span class="foot-count">{counts[h]}</span></a></li>' for h,label in zip(HUBS,s["nav"]))
    pop="".join(f'<li><a href="{b}{g}/">{esc(label)}</a></li>' for g,label in zip(POPULAR,s["popular"]))
    trust="".join(f'<li><a href="{b}{t}/">{esc(label)}</a></li>' for t,label in zip(TRUST_LINKS,s["trust"]))
    return (f'<footer><div class="foot"><div class="foot-brand"><a class="logo" href="{b}">{LOGO_MARK}<span class="logo-text">Tenues à la Carte</span></a><p>{esc(s["promise"])}</p>'
            f'<nav class="foot-lang" aria-label="{s["lang_label"]}">{_lang_links(lang,slug,True)}</nav></div>'
            f'<div><p class="foot-h">{s["f_cat"]}</p><ul>{cats}</ul></div>'
            f'<div><p class="foot-h">{s["f_pop"]}</p><ul>{pop}</ul></div>'
            f'<div><p class="foot-h">{s["f_trust"]}</p><ul>{trust}</ul></div></div>'
            f'<div class="foot-bar"><span>© 2026 Tenues à la Carte</span><a href="{b}privacy/">{esc(s["privacy"])}</a></div></footer>'+SCRIPT)

def home_sections(lang,counts,rows):
    """rows: {hub: html of that section's guide cards}."""
    s=S[lang]; b=base(lang)
    eyebrow=lambda t:f'<span class="mono" style="color:var(--accent)">{esc(t)}</span>'
    tiles="".join(f'<a class="tile" href="{b}{h}/"><span class="tile-n">{counts[h]}</span><b>{esc(label)}</b><span>{esc(desc)}</span></a>' for h,label,desc in zip(HUBS,s["nav"],s["tiles"]))
    out=f'<section>{eyebrow(s["tiles_eyebrow"])}<h2>{esc(s["tiles_h"])}</h2><div class="tiles">{tiles}</div></section>'
    for h,label in zip(HUBS,s["nav"]):
        out+=(f'<section class="row"><div class="row-head"><h2 class="row-h">{esc(label)}</h2><a class="row-all" href="{b}{h}/">{esc(s["see_all"].format(n=counts[h]))} →</a></div>'
              f'<div class="grid">{rows[h]}</div></section>')
    cards="".join(f'<a class="trust-card" href="{b}{t}/"><b>{esc(title)}</b><span>{esc(text)}</span><span class="trust-more">{esc(s["read"])} →</span></a>' for t,(title,text) in zip(("editorial-standards","affiliate-disclosure"),s["trust_cards"]))
    out+=f'<section>{eyebrow(s["trust_eyebrow"])}<h2>{esc(s["trust_h"])}</h2><div class="trust-strip">{cards}</div></section>'
    return out

def hero_search(lang): return '<div id="search">'+search_box(lang,"hero-search","home-q")+'</div>'

def write_index(path,entries):
    """entries: [title, url, category label, extra keywords]"""
    path.write_text(json.dumps(entries,ensure_ascii=False,separators=(",",":")))

CSS="""
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.top{position:sticky;top:0;z-index:20;min-height:80px;background:rgba(255,255,255,.96);backdrop-filter:blur(16px);border-bottom:1px solid var(--line);display:flex;justify-content:space-between;align-items:center;gap:20px;padding:0 34px}
.logo{display:flex;align-items:center;gap:10px;min-height:44px;flex:none;color:var(--ink);font-family:Georgia,serif;font-size:21px;font-weight:700;white-space:nowrap}.logo-mark{width:38px;height:38px;flex:none}.logo-text{color:var(--ink)}
.primary-nav{display:flex;align-items:center;gap:2px;min-width:0;font-size:13px}.primary-nav a,.language-switcher a{display:flex;align-items:center;justify-content:center;min-height:44px;padding:0 12px;border-radius:999px;white-space:nowrap;transition:background .15s,color .15s}.primary-nav a:hover,.language-switcher a:hover,.search-btn:hover,.lang-menu summary:hover{background:var(--sand);color:#4d27c5}.primary-nav a[aria-current="page"]{background:var(--sand);color:#4d27c5;font-weight:700}
.header-controls{display:flex;align-items:center;gap:6px;flex:none}svg.i{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;flex:none}
.search-btn,.lang-menu summary{display:flex;align-items:center;justify-content:center;gap:6px;min-width:44px;height:44px;border-radius:999px;cursor:pointer}.search-btn[aria-expanded="true"]{background:var(--sand);color:#4d27c5}
.language-switcher{display:flex;align-items:center;gap:2px;font:700 12px/1 ui-monospace,Menlo,monospace;letter-spacing:.08em}.language-switcher svg{color:var(--grey);margin:0 4px 0 6px}.language-switcher a{min-width:44px;padding:0 9px}.language-switcher a[aria-current="page"],.lang-panel a[aria-current="page"]{background:#6c3df5;color:#fff}
.lang-menu{display:none;position:relative}.lang-menu summary{list-style:none;padding:0 10px;font:700 12px/1 ui-monospace,Menlo,monospace;letter-spacing:.08em}.lang-menu summary::-webkit-details-marker{display:none}
.lang-panel{position:absolute;right:0;top:calc(100% + 8px);display:grid;gap:4px;min-width:180px;padding:8px;background:#fff;border:1px solid var(--line);border-radius:18px;box-shadow:0 16px 40px rgba(29,20,48,.14)}.lang-panel a{display:flex;align-items:center;min-height:44px;padding:0 14px;border-radius:12px}
.top a:focus-visible,.lang-menu summary:focus-visible,[data-search] input:focus-visible{outline:3px solid #6c3df5;outline-offset:3px}
.search-panel{position:absolute;top:calc(100% + 8px);right:34px;width:min(560px,calc(100vw - 32px));padding:12px;background:#fff;border:1px solid var(--line);border-radius:26px;box-shadow:0 16px 40px rgba(29,20,48,.16)}.search-panel[hidden],.search-results[hidden]{display:none}
[data-search] input{display:block;width:100%;text-overflow:ellipsis;margin:0;padding:14px 20px;border:1px solid var(--line);border-radius:999px;background:#fff;color:var(--ink);font-size:16px}
.search-results{list-style:none;margin:8px 0 0;padding:0;display:grid;gap:2px;max-height:min(60vh,420px);overflow:auto}.search-results a{display:flex;flex-direction:column;justify-content:center;min-height:48px;padding:8px 14px;border-radius:14px;color:var(--ink);font-weight:600;line-height:1.3}.search-results a:hover,.search-results a:focus{background:var(--sand);outline:none}.search-results small{font:400 11px/1.4 ui-monospace,Menlo,monospace;letter-spacing:.12em;text-transform:uppercase;color:var(--grey)}.search-results .none{padding:10px 14px;color:var(--grey)}
.hero-search{position:relative;margin:24px 0 8px}.hero-search input{border-color:transparent;padding:16px 22px;font-size:17px}.hero-search .search-results{position:absolute;left:0;right:0;top:100%;z-index:5;padding:8px;background:#fff;border:1px solid var(--line);border-radius:22px;box-shadow:0 16px 40px rgba(29,20,48,.18)}#search{scroll-margin-top:140px}
@media(max-width:960px){.top{flex-wrap:wrap;gap:0 10px;padding:0 16px;min-height:0}.logo{height:60px}.primary-nav{order:3;flex:0 0 calc(100% + 32px);margin:0 -16px;padding:0 16px 10px;gap:8px;overflow-x:auto;scrollbar-width:none;-webkit-overflow-scrolling:touch}.primary-nav::-webkit-scrollbar{display:none}.primary-nav a{flex:none;padding:0 16px;border:1px solid var(--line);background:#fff}.primary-nav a[aria-current="page"]{border-color:transparent}.search-panel{left:16px;right:16px;width:auto;top:68px}}
@media(max-width:600px){.language-switcher{display:none}.lang-menu{display:block}.top .logo{font-size:18px;gap:8px}.top .logo-mark{width:32px;height:32px}}
.tiles{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}.tile{display:flex;flex-direction:column;gap:6px;padding:24px;background:var(--sand);border-radius:28px;transition:transform .2s,background .2s}.tile:hover{transform:translateY(-4px);background:#ebe2ff}.tile-n{font-family:Georgia,serif;font-size:46px;line-height:1;color:var(--accent)}.tile b{font-size:19px;line-height:1.2}.tile span:last-child{color:var(--grey);font-size:15px;line-height:1.45}
@media(max-width:900px){.tiles{grid-template-columns:1fr 1fr;gap:12px}.tile{padding:18px;border-radius:22px}.tile-n{font-size:36px}.tile b{font-size:16px;overflow-wrap:anywhere}}
section.row{padding:30px 0}.row-head{display:flex;justify-content:space-between;align-items:baseline;gap:8px 20px;flex-wrap:wrap;margin-bottom:18px}h2.row-h{font-size:clamp(26px,3.2vw,38px);margin:0}.row-all{display:inline-flex;align-items:center;min-height:44px;font-weight:700;color:#4d27c5;text-decoration:underline;text-underline-offset:4px}
.trust-strip{display:grid;grid-template-columns:1fr 1fr;gap:16px}.trust-card{display:flex;flex-direction:column;gap:8px;padding:26px;border:1px solid var(--line);border-radius:28px;background:#fff}.trust-card b{font-size:20px}.trust-card span{color:var(--grey)}.trust-card .trust-more{color:#4d27c5;font-weight:700}.trust-card:hover{border-color:#6c3df5}@media(max-width:700px){.trust-strip{grid-template-columns:1fr}}
footer{background:#1d1430;color:#fff;margin-top:60px;border-radius:38px 38px 0 0;padding:52px 34px 22px}
.foot{max-width:1120px;margin:auto;display:grid;grid-template-columns:1.35fr 1fr 1.2fr 1fr;gap:34px}.foot ul{list-style:none;margin:0;padding:0}.foot li a{display:flex;align-items:center;min-height:38px;line-height:1.3}.foot a:hover,.foot-bar a:hover{color:#ffd166}.foot-h{margin:6px 0 10px;font:700 11px/1.4 ui-monospace,Menlo,monospace;letter-spacing:.16em;text-transform:uppercase;color:#b9b0cc}
.foot-brand .logo,.foot-brand .logo-text{color:#fff}.foot-brand p{margin:12px 0 14px;max-width:320px;color:#cfc8dc}.foot-count{margin-left:8px;padding:1px 8px;border-radius:999px;background:rgba(255,255,255,.12);color:#cfc8dc;font-size:12px}
.foot-lang{display:flex;flex-wrap:wrap;gap:6px}.foot-lang a{display:flex;align-items:center;min-height:40px;padding:0 14px;border:1px solid rgba(255,255,255,.22);border-radius:999px;font-size:14px}.foot-lang a[aria-current="page"]{background:#fff;color:#1d1430!important;border-color:#fff}
.foot-bar{max-width:1120px;margin:30px auto 0;padding-top:18px;border-top:1px solid rgba(255,255,255,.14);display:flex;justify-content:space-between;align-items:center;gap:8px 18px;flex-wrap:wrap;color:#b9b0cc;font-size:14px}.foot-bar a{display:flex;align-items:center;min-height:44px}
@media(max-width:900px){footer{padding:38px 20px 18px;border-radius:28px 28px 0 0}.foot{grid-template-columns:1fr 1fr;gap:26px 20px}.foot-brand{grid-column:1/-1}.foot li a,.foot-lang a{min-height:44px}}
@media(max-width:520px){.foot{grid-template-columns:1fr}}
"""

SCRIPT="""<script>(()=>{const L=document.documentElement.lang||"en";let idx;
const fold=s=>s.toLowerCase().normalize("NFD").replace(/[\\u0300-\\u036f]/g,"").replace(/ß/g,"ss").replace(/[“”„«»"']/g," ");
const h=s=>s.replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const load=()=>idx||(idx=fetch("/search-"+L+".json").then(r=>r.json()).then(d=>d.map(x=>({t:x[0],u:x[1],c:x[2],ft:" "+fold(x[0])+" ",fk:fold(x[0]+" "+x[2]+" "+x[3])}))));
const run=(q,box)=>{const ts=fold(q).split(/\\s+/).filter(Boolean);if(!ts.length){box.hidden=true;box.innerHTML="";return}
load().then(d=>{const r=[];for(const x of d){let s=0,ok=true;for(const t of ts){if(!x.fk.includes(t)){ok=false;break}s+=x.ft.includes(" "+t+" ")?5:x.ft.includes(" "+t)?4:x.ft.includes(t)?3:1}if(ok)r.push([s,x])}
r.sort((a,b)=>b[0]-a[0]);box.innerHTML=r.length?r.slice(0,7).map(([,x])=>'<li><a href="'+h(x.u)+'">'+h(x.t)+"<small>"+h(x.c)+"</small></a></li>").join(""):'<li class="none">'+h(box.dataset.none)+"</li>";box.hidden=false}).catch(()=>{})};
const btn=document.querySelector(".search-btn"),panel=document.querySelector(".search-panel");
function toggle(on,keep){if(!panel)return;panel.hidden=!on;btn.setAttribute("aria-expanded",on);if(on)panel.querySelector("input").focus();else if(!keep)btn.focus()}
document.querySelectorAll("[data-search]").forEach(w=>{const i=w.querySelector("input"),box=w.querySelector(".search-results"),inPanel=w.classList.contains("search-panel");
i.addEventListener("focus",()=>{load();if(i.value.trim()&&box.hidden)run(i.value,box)});i.addEventListener("input",()=>run(i.value,box));
w.addEventListener("keydown",e=>{const k=e.key,items=[i,...box.querySelectorAll("a")],n=items.indexOf(document.activeElement);
if(k==="ArrowDown"||k==="ArrowUp"){if(items.length>1){e.preventDefault();items[(n+(k==="ArrowDown"?1:-1)+items.length)%items.length].focus()}}
else if(k==="Enter"&&e.target===i){const a=box.querySelector("a");if(a)location.href=a.href}
else if(k==="Escape"){i.value="";run("",box);if(inPanel)toggle(false);else i.focus()}});
w.addEventListener("focusout",e=>{if(e.relatedTarget&&e.relatedTarget!==btn&&!w.contains(e.relatedTarget)){if(inPanel)toggle(false,true);else box.hidden=true}})});
if(btn&&panel){btn.addEventListener("click",e=>{e.preventDefault();toggle(panel.hidden)});
btn.addEventListener("keydown",e=>{if(e.key===" "){e.preventDefault();toggle(panel.hidden)}})}
document.addEventListener("click",e=>{if(panel&&!panel.hidden&&!panel.contains(e.target)&&!btn.contains(e.target))toggle(false,true);
document.querySelectorAll(".lang-menu[open]").forEach(d=>{if(!d.contains(e.target))d.open=false});
document.querySelectorAll(".hero-search .search-results").forEach(b=>{if(!b.parentNode.contains(e.target))b.hidden=true})});
document.addEventListener("keydown",e=>{if(e.key==="Escape")document.querySelectorAll(".lang-menu[open]").forEach(d=>{d.open=false;d.querySelector("summary").focus()})})})();</script>"""


# ---- Per-page "updated" dates -------------------------------------------------------------
# updated.json maps "lang/slug" to [hash of the guide's own content, date it last changed].
# A build that finds a different hash stamps today's date, so the date moves only when the
# guide's text, tables, questions or sources change, never for a layout change.
import hashlib, datetime, pathlib
_UPD_PATH=pathlib.Path(__file__).with_name("updated.json")
_UPD=json.loads(_UPD_PATH.read_text()) if _UPD_PATH.exists() else {}
_MONTHS={"en":["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"],
         "fr":["janv.","févr.","mars","avr.","mai","juin","juil.","août","sept.","oct.","nov.","déc."],
         "de":["Jan.","Feb.","März","Apr.","Mai","Juni","Juli","Aug.","Sept.","Okt.","Nov.","Dez."]}
def updated(lang,slug,data):
    """ISO date of the guide's last content change."""
    key=f"{lang}/{slug}"
    h=hashlib.sha1(json.dumps(data,ensure_ascii=False,sort_keys=True,default=str).encode()).hexdigest()[:16]
    cur=_UPD.get(key)
    if not cur: _UPD[key]=[h,datetime.date.today().isoformat()]
    elif cur[0]=="seed": _UPD[key]=[h,cur[1]]          # date taken from the commit history
    elif cur[0]!=h: _UPD[key]=[h,datetime.date.today().isoformat()]
    return _UPD[key][1]
def updated_label(lang,iso):
    y,m,d=(int(x) for x in iso.split("-")); mon=_MONTHS[lang][m-1]
    return {"en":f"Updated {d} {mon} {y}","fr":f"Mis à jour le {d}{'er' if d==1 else ''} {mon} {y}","de":f"Aktualisiert am {d}. {mon} {y}"}[lang]
def lastmod(url):
    """Date for a sitemap entry, or None for pages that carry no date."""
    path=url.split("tenuesalacarte.com/",1)[1].strip("/")
    lang,_,slug=path.partition("/") if path.split("/")[0] in ("fr","de") else ("en","",path)
    return (_UPD.get(f"{lang}/{slug}") or [None,None])[1]
def save_updated(): _UPD_PATH.write_text(json.dumps(_UPD,ensure_ascii=False,indent=0,sort_keys=True)+"\n")
