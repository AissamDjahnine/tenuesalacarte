# Shared page chrome for build.py (English) and build_i18n.py (French, German):
# header with search and language switcher, four-column footer, home page sections.
import html, json, pathlib, functools

@functools.lru_cache(None)
def image_size(name):
    """Read the dimensions from the WebP header without an imaging dependency."""
    with (pathlib.Path(__file__).parent / "assets" / name).open("rb") as f:
        data=f.read(30)
    def number(start, n):
        return int.from_bytes(data[start:start+n], "little")
    if data[8:12]!=b"WEBP":
        raise ValueError(f"Expected a WebP image: {name}")
    if data[12:16]==b"VP8 ":
        w,h=number(26,2)&16383,number(28,2)&16383
    elif data[12:16]==b"VP8X":
        w,h=1+number(24,3),1+number(27,3)
    elif data[12:16]==b"VP8L":
        packed=number(21,4)
        w,h=1+(packed&16383),1+((packed>>14)&16383)
    else:
        raise ValueError(f"Unsupported WebP header: {name}")
    return f'width="{w}" height="{h}"'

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
            f'<ul class="search-results" aria-live="polite" hidden data-none="{esc(s["none"])}"></ul></div>')

def header(lang,slug="",active=""):
    s=S[lang]; slug=slug.strip("/"); b=base(lang)
    cur=' aria-current="page"'
    compact={"en":["Sizes","Care","Stains","Alterations"],
             "fr":["Tailles","Entretien","Taches","Retouches"],
             "de":["Größen","Pflege","Flecken","Änderungen"]}[lang]
    nav=""
    for h,label,short in zip(HUBS,s["nav"],compact):
        text = esc(label) if label==short else f'<span class="long-nav">{esc(label)}</span><span class="short-nav">{esc(short)}</span>'
        nav+=f'<a href="{b}{h}/"{cur if active==h else ""}>{text}</a>'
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
.short-nav{display:none}
#measurements,#estimate{scroll-margin-top:130px}
.tool-link{display:inline-block;margin-top:12px;padding:10px 0;color:#4d27c5;font-weight:700;text-decoration:underline;text-underline-offset:4px}
.guide-intro>section.wrap{margin:0 auto 20px}
.calc select,.calc input{max-width:100%}
.calc-out{line-height:1.28;overflow-wrap:anywhere}
.calc :focus-visible{outline:3px solid var(--accent);outline-offset:3px}
.copy .answer b{color:#49209e}
@media(max-width:900px){
 .guide-intro{display:flex;flex-direction:column;gap:16px;padding:16px}
 .guide-intro .hero{display:contents}
 .guide-intro .heroimg{order:1;aspect-ratio:16/7;border-radius:22px}
 .guide-intro>section.wrap{margin:0;padding:0;width:100%}
 .copy{padding:26px;border-radius:26px}
 .copy .crumb{margin-bottom:10px;line-height:1.4}
 .copy h1{font-size:clamp(29px,7.8vw,42px);line-height:1.06;hyphens:manual;text-wrap:balance;margin:10px 0 16px}
 .copy .answer{padding:16px 18px;font-size:17px;line-height:1.5;border-radius:18px;margin:12px 0 0}
 .copy .answer .mono{margin-bottom:5px}
 .copy>p{font-size:17px!important;line-height:1.5;margin:12px 0}
 .copy>p:last-child{margin-bottom:0}
 .hero-search{margin:16px 0 10px}
 .wrap{padding:0 16px}
 section{padding:28px 0}
 .calc,.diagram,.kit{padding:20px;border-radius:22px}
 .calc-out{font-size:clamp(25px,6.7vw,34px)}
 .calc label{max-width:100%}
 .calc p:last-child{margin-bottom:0}
 h2{font-size:clamp(25px,6.6vw,36px);line-height:1.1;overflow-wrap:anywhere}
 th,td{padding:11px 9px}
 .tile,.step,.card,.kit>div{min-width:0;overflow-wrap:anywhere}
}
@media(max-width:600px){
 .short-nav{display:inline}.long-nav{display:none}
 .primary-nav{justify-content:space-between;gap:4px;padding:0 12px 8px;overflow:visible}
 .primary-nav a{min-height:40px;padding:0 8px;font-size:13px;flex:1}
 .top .logo{height:52px}
 .search-panel{top:52px}
 .copy{padding:20px}
 .copy .crumb{font-size:12px;margin:0 0 6px}
 .copy .mono{letter-spacing:.1em;font-size:10px}
 .copy .answer{padding:14px 16px;font-size:16px}
 .hero-search input{font-size:16px;padding:14px}
 .calc label select{margin-right:0}
 .sf-f input{margin:0}
 .sf-in{grid-template-columns:repeat(3,minmax(0,1fr))}
 .sf-f span{overflow-wrap:anywhere}
 .calc.sf .sf-head{flex-wrap:wrap}
 .calc.sf .sf-unit button{min-height:44px}
}
@media(max-width:365px){
 .top .logo{font-size:16px;gap:4px}.top .logo-mark{width:24px}
 .header-controls{gap:0}.lang-menu summary{padding:0 5px}
 .primary-nav a{padding:0 4px;font-size:12px}
 .guide-intro,.hero{padding:10px}
 .calc,.copy{padding:16px}
}
"""

SCRIPT="""<script>(()=>{const L=document.documentElement.lang||"en";let idx;
const fold=s=>s.toLowerCase().replace(/\\u00ad/g,"").normalize("NFD").replace(/[\\u0300-\\u036f]/g,"").replace(/ß/g,"ss")
  .replace(/([a-z])(\\d)/g,"$1 $2").replace(/(\\d)([a-z])/g,"$1 $2").replace(/[^a-z0-9]+/g," ").trim();
const h=s=>s.replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const load=()=>idx||(idx=fetch("/search-"+L+".json").then(r=>r.json()).then(d=>d.map(([t,u,c,k])=>({
  t,u,c,title:" "+fold(t)+" ",terms:" "+fold([t,c,k].join(" "))+" "
}))).catch(()=>{idx=null;return null}));
const stop=new Set(({en:"a the on from in to of how do i my",fr:"les le la de des du dans sur un une en d l",de:"aus auf der dem den die das im in von"})[L].split(" "));
// Words people type that the guide titles spell another way.
const syn=({en:{price:"cost",prices:"price cost",cost:"price",costs:"cost price"},
  fr:{prix:"tarif cout",tarif:"prix cout",tarifs:"tarif prix cout",cout:"prix tarif",couts:"cout prix tarif"},
  de:{preis:"kosten kostet",preise:"preis kosten kostet",kosten:"preis kostet",schneiderei:"schneider anderung",anderungsschneiderei:"anderung"}})[L]||{};
const alts=t=>{const a=[t];if(L==="de"){const u=t.replace(/([aou])e/g,"$1");if(u!==t)a.push(u)}
  for(const v of [...a])if(syn[v])a.push(...syn[v].split(" "));return a};
// English matches from the start of a word, so "ring" does not find "wring".
const one=(x,c,start)=>{const token=" "+c+" ",short=c.length===1||/^\\d+$/.test(c);
  if(!x.terms.includes(short?token:start||L==="en"?" "+c:c))return 0;
  return x.title.includes(token)?6:x.title.includes(" "+c)?4:x.title.includes(c)?3:1};
// The typed word scores in full; a synonym never outranks an exact title match.
const word=(x,t,start)=>Math.max(...alts(t).map((c,n)=>{const v=one(x,c,start);return c===t?v:Math.min(v,n>1?3:4)}));
function rank(entries,ts){
  const hits=[],related=[];
  for(const x of entries){
    let score=0,matched=0,strong=false;
    for(const t of ts){
      const exact=x.title.includes(" "+t+" ");
      let best=word(x,t);
      // German compounds: "Änderungskosten" matches a guide that has both parts.
      if(!best&&L==="de"&&t.length>=9)for(let i=4;i<=t.length-5;i++){
        const b=word(x,t.slice(i),1);if(!b)continue;
        const a=word(x,t.slice(0,i),1)||(t[i-1]==="s"&&i>5?word(x,t.slice(0,i-1),1):0);
        if(a)best=Math.max(best,Math.min(a,b));
      }
      if(!best)continue;
      matched++;
      score+=best;
      if(exact&&t.length>=3&&!["size","stain","taille","tache","grosse","fleck"].includes(t))strong=true;
    }
    if(matched===ts.length)hits.push([score,x]);
    else if(strong&&matched>=ts.length/2){
      // For a stain plus a fabric, show removal first and care advice second.
      const stain=x.u.includes("/how-to-remove-");
      related.push([score+(stain?2:0),x]);
    }
  }
  return (hits.length?hits:related).sort((a,b)=>b[0]-a[0]).slice(0,7);
}
const run=(q,box)=>{
  box.query=q;
  const ts=fold(q).split(" ").filter(t=>t&&!stop.has(t));
  if(!ts.length){box.hidden=true;box.innerHTML="";return}
  load().then(d=>{
    if(box.query!==q)return;
    const r=d?rank(d,ts):[];
    const error={en:"Search unavailable. Try again.",fr:"Recherche indisponible. Réessayez.",de:"Suche nicht verfügbar. Versuche es erneut."};
    box.innerHTML=r.length?r.map(([,x])=>'<li><a href="'+h(x.u)+'">'+h(x.t)+"<small>"+h(x.c)+"</small></a></li>").join(""):'<li class="none">'+h(d?box.dataset.none:error[L])+'</li>';
    box.hidden=false;
  });
};
const btn=document.querySelector(".search-btn"),panel=document.querySelector(".search-panel");
function toggle(on,keep){if(!panel)return;panel.hidden=!on;btn.setAttribute("aria-expanded",on);if(on)panel.querySelector("input").focus();else if(!keep)btn.focus()}
document.querySelectorAll("[data-search]").forEach(w=>{const i=w.querySelector("input"),box=w.querySelector(".search-results"),inPanel=w.classList.contains("search-panel");
i.addEventListener("focus",()=>{load();if(i.value.trim()&&box.hidden)run(i.value,box)});i.addEventListener("input",()=>run(i.value,box));
w.addEventListener("keydown",e=>{const k=e.key,items=[i,...box.querySelectorAll("a")],n=items.indexOf(document.activeElement);
if(k==="ArrowDown"||k==="ArrowUp"){if(items.length>1){e.preventDefault();items[(n+(k==="ArrowDown"?1:-1)+items.length)%items.length].focus()}}
else if(k==="Enter"&&e.target===i){const a=box.querySelector("a");if(a)location.href=a.href}
else if(k==="Escape"){i.value="";run("",box);if(inPanel)toggle(false);else i.focus()}});
w.addEventListener("focusout",e=>{if(e.relatedTarget&&e.relatedTarget!==btn&&!w.contains(e.relatedTarget)){box.query=null;box.hidden=true;if(inPanel)toggle(false,true)}})});
if(btn&&panel){btn.addEventListener("click",e=>{e.preventDefault();toggle(panel.hidden)});
btn.addEventListener("keydown",e=>{if(e.key===" "){e.preventDefault();toggle(panel.hidden)}})}
document.addEventListener("click",e=>{if(panel&&!panel.hidden&&!panel.contains(e.target)&&!btn.contains(e.target))toggle(false,true);
document.querySelectorAll(".lang-menu[open]").forEach(d=>{if(!d.contains(e.target))d.open=false});
document.querySelectorAll(".hero-search .search-results").forEach(b=>{if(!b.parentNode.contains(e.target)){b.query=null;b.hidden=true}})});
document.addEventListener("keydown",e=>{if(e.key==="Escape")document.querySelectorAll(".lang-menu[open]").forEach(d=>{d.open=false;d.querySelector("summary").focus()})})})();</script>"""


# ---- Per-page "updated" dates -------------------------------------------------------------
# updated.json maps "lang/slug" to [hash of the guide's own content, date it last changed].
# A build that finds a different hash stamps today's date, so the date moves only when the
# guide's text, tables, questions or sources change, never for a layout change.
import hashlib, datetime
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

# Euro price ranges for the alteration guides. Source: published price lists of 22 French and 18 German
# alteration shops, read in December 2026; each range is the middle half (25th-75th percentile) of the
# observed prices. '*' marks a range resting on fewer than six shops. Never derive these by converting $ or £.
EURO_PRICES={
'fr':{1:'10–13 €',2:'9–13 €',3:'15–20 € *',4:'13–20 €',5:'12–16 €',6:'18–26 €',7:'28–30 € *',8:'15–24 €',9:'10–16 €',10:'15–20 €',11:'17–24 €',12:'28–50 €',13:'9–10 € *',14:'15–25 €',15:'17–20 € *',16:'10–16 €',17:'12–20 €',18:'18–29 €',19:'24–30 €','zip':'15–50 €','sleeve':'12–30 €','quote':'Sur devis'},
'de':{1:'8–15 €',2:'8–16 €',3:'13–18 €',4:'12–18 €',5:'12–20 €',6:'17–25 € *',7:'25–50 €',8:'14–21 €',9:'14–16 € *',10:'14–20 €',11:'12–24 €',12:'26–40 €',13:'6–10 € *',14:'12–18 €',15:'25–29 € *',16:'8–10 € *',17:'9–16 €',18:'15–20 €',19:'15–25 €','zip':'12–40 €','sleeve':'9–25 €','quote':'Nach Angebot'},
}
# Guide -> price key for each table row, in row order.
EURO_ROWS={
'cost-to-hem-pants':[1,2,3,4],
'cost-to-alter-a-dress':[5,6,8,9,11],
'cost-to-replace-zipper':[10,11,12,13],
'cost-to-take-in-waist-pants':[14,15,16],
'clothing-alteration-price-list':[1,5,14,'zip','sleeve'],
'cost-to-hem-a-dress':[5,6,7],
'cost-to-shorten-sleeves':[17,18,19],
'cost-jeans-original-hem':[2,3],
'bridesmaid-dress-alterations-cost':[7,'quote','quote','quote'],
}

PRICE_GUIDE = 'clothing-alteration-price-list'

def next_tool(lang, guide):
    if guide['slug'] in ('what-size-is-a-medium', 'eu-38-clothing-size-in-us', 'how-to-measure-bust-waist-hips'):
        target="womens-clothing-size-converter/#measurements"
        text={'en':'Find your size from measurements','fr':'Trouver ma taille avec mes mensurations',
              'de':'Größe anhand deiner Maße finden'}
    elif guide['cluster']=='Alteration costs' and guide['slug']!=PRICE_GUIDE:
        target=PRICE_GUIDE+'/#estimate'
        text={'en':'Estimate the cost of common alterations','fr':'Estimer le coût des retouches courantes',
              'de':'Kosten für gängige Änderungen berechnen'}
    else:
        return ''
    return f'<a class="tool-link" href="../{target}">{text[lang]} →</a>'

def price_ranges(guides):
    """Match the illustrated price list and the two detailed hem tables, in local currencies."""
    import re
    def bounds(text):
        match = re.fullmatch(r'[$£]?(\d+)[–-](\d+)(?: €)?', text)
        if not match:
            raise ValueError(f'Check calculator price: {text}')
        return list(map(int, match.groups()))
    rates = []
    for slug, row in [(PRICE_GUIDE, 0), ('cost-to-hem-pants', 3), (PRICE_GUIDE, 1),
                      ('cost-to-alter-a-dress', 1), (PRICE_GUIDE, 2), (PRICE_GUIDE, 3), (PRICE_GUIDE, 4)]:
        _, us, uk = guides[slug]['rows'][row].split('|')
        key = EURO_ROWS[slug][row]
        prices=[us,uk,EURO_PRICES['fr'][key],EURO_PRICES['de'][key]]
        rates.append([bounds(v.removesuffix(' *')) + ([True] if v.endswith(' *') else []) for v in prices])
    return rates

def price_calculator(lang, rates):
    words = {
        'en': ('Estimate alteration costs', 'Country', ['United States','United Kingdom','France','Germany'],
               'Alteration', 'Quantity', 'Add another alteration', 'Remove', 'Estimated total',
               'Enter a whole quantity from 1 to 99.',
               'December 2026 local prices. Materials and rush fees may cost extra. Ask your tailor for an itemised quote.',
               'Fewer than six shops reported this price.',
               ['Plain pants hem','Lined or cuffed pants hem','Simple dress hem','Lined or layered dress hem',
                'Take in waist','Replace a zip','Shorten sleeves']),
        'fr': ('Estimer le prix des retouches', 'Pays', ['États-Unis','Royaume-Uni','France','Allemagne'],
               'Retouche', 'Quantité', 'Ajouter une retouche', 'Supprimer', 'Total estimé',
               'Saisissez un nombre entier de 1 à 99.',
               'Tarifs locaux de décembre 2026. Fournitures et service express en supplément possible. Demandez un devis détaillé.',
               'Moins de six ateliers ont publié ce tarif.',
               ['Ourlet simple de pantalon','Ourlet de pantalon doublé ou à revers','Ourlet simple de robe',
                'Ourlet de robe doublée ou à plusieurs épaisseurs','Reprise de la taille','Remplacement de fermeture éclair','Raccourcissement des manches']),
        'de': ('Änderungskosten berechnen', 'Land', ['USA','Großbritannien','Frankreich','Deutschland'],
               'Änderung', 'Anzahl', 'Änderung hinzufügen', 'Entfernen', 'Geschätzte Gesamtkosten',
               'Gib eine ganze Zahl von 1 bis 99 ein.',
               'Lokale Preise vom Dezember 2026. Material und Expressservice können extra kosten. Frag nach einem detaillierten Angebot.',
               'Weniger als sechs Betriebe haben diesen Preis veröffentlicht.',
               ['Einfacher Hosensaum','Gefütterte Hose oder Umschlag','Einfacher Kleidsaum','Gefütterter oder mehrlagiger Kleidsaum',
                'Taille enger machen','Reißverschluss ersetzen','Ärmel kürzen'])
    }
    title, country, markets, job, qty, add, remove, total, error, note, limited, labels = words[lang]
    assert len(labels)==len(rates)
    default = {'en':0,'fr':2,'de':3}[lang]
    options = ''.join(f'<option value="{i}"{" selected" if i==default else ""}>{v}</option>' for i,v in enumerate(markets))
    jobs = ''.join(f'<option value="{i}">{esc(v)}</option>' for i,v in enumerate(labels))
    return f'''<section class="wrap" id="estimate" hidden><div class="calc">
<style>
#estimate .est-head,#estimate .est-total{{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:12px}}
#estimate h2{{font-size:clamp(26px,4vw,40px);margin:0}}
#estimate label{{display:grid;font-size:14px;font-weight:600;min-width:0}}
#estimate select,#estimate input{{width:100%;margin:4px 0;color:var(--ink);border-color:#b9afc9;min-height:44px}}
.est-row{{display:grid;grid-template-columns:minmax(0,1fr) 92px minmax(150px,auto) auto;gap:16px;align-items:end;border-top:1px solid var(--line);margin:16px 0;padding-top:14px}}
.est-line{{padding:10px 0;font-weight:700;font-variant-numeric:tabular-nums}}
#estimate button{{cursor:pointer;border:none;font:inherit;font-weight:700;min-height:44px;padding:8px 14px;border-radius:26px;background:var(--sand);color:#4d27c5}}
#estimate button:hover{{background:#e8ddff}}
#estimate .est-total{{background:var(--sand);border-radius:20px;margin-top:18px;padding:16px 20px;font-weight:700}}
#estimate output{{font-size:clamp(22px,4vw,36px);line-height:1.2;color:#4822a2;overflow-wrap:anywhere}}
#estimate p{{margin-bottom:0;font-size:15px}}
@media(max-width:800px){{.est-row{{grid-template-columns:minmax(0,1fr) auto;gap:6px 12px}}.est-row label:last-of-type{{width:86px}}#estimate select{{white-space:normal}}}}
@media(max-width:480px){{.est-row label:first-child{{grid-column:1/-1}}.est-line{{text-align:right}}.est-row button{{grid-column:1/-1;justify-self:start}}}}
</style>
<div class="est-head"><h2>{title}</h2><label>{country}<select id="market">{options}</select></label></div>
<template id="est-item"><div class="est-row">
<label>{job}<select>{jobs}</select></label>
<label>{qty}<input type="number" inputmode="numeric" min="1" max="99" step="1" required value="1"></label>
<span class="est-line"></span><button type="button">{remove}</button></div></template>
<div id="est-items"></div><button id="est-add" type="button">+ {add}</button>
<div class="est-total"><span>{total}</span><output id="est-result" aria-live="polite" data-error="{error}"></output></div>
<p id="est-limited" hidden>* {limited}</p><p>{note}</p></div></section>
<script>(()=>{{const rates={json.dumps(rates)};''' + """
const $=id=>document.getElementById(id),items=$("est-items"),market=$("market"),result=$("est-result");
function update(){
  const m=+market.value, format=(a,b)=>m<2?["$","£"][m]+a+"–"+b:a+"–"+b+" €";
  let low=0,high=0,valid=true,limited=false;
  for(const row of items.children){
    const job=+row.querySelector("select").value,qty=row.querySelector("input");
    const [a,b,indicative=false]=rates[job][m],n=qty.valueAsNumber,ok=qty.validity.valid;
    row.querySelector("button").hidden=items.childElementCount===1;
    row.querySelector(".est-line").textContent=ok?format(a*n,b*n)+(indicative?" *":""):"—";
    if(ok){low+=a*n;high+=b*n;limited||=indicative}else{valid=false}
  }
  $("est-limited").hidden=!limited;
  result.textContent=valid?format(low,high):result.dataset.error;
}
function addRow(focus){
  const row=$("est-item").content.firstElementChild.cloneNode(true);
  items.appendChild(row);
  row.querySelector("button").onclick=()=>{row.remove();update();$("est-add").focus()};
  if(focus)row.querySelector("select").focus();
  update();
}
$("est-add").onclick=()=>addRow(true);
market.onchange=items.oninput=items.onchange=update;
addRow(false);$("estimate").hidden=false;
})();</script>"""
