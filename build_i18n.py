#!/usr/bin/env python3
import json,pathlib,re,html
ROOT=pathlib.Path(__file__).parent
CSS=re.search(r'<style>(.*?)</style>',(ROOT/'index.html').read_text(),re.S).group(1)

DEEP={
'fr':{
'Sizes':("Le tableau complet","Il n'existe pas de norme internationale unique et obligatoire pour les tailles de vêtements femme : chaque pays a construit son système sur des mensurations moyennes différentes, et les marques ajoutent leur propre marge d'aisance. C'est pour cela qu'un EU 38 peut correspondre à un US 6 chez l'une et tailler comme un US 4 ou 8 chez l'autre. Les chaussures et les bagues sont mieux ancrées : la longueur du pied et la circonférence du doigt se mesurent en millimètres, avec des références comme Mondopoint (ISO 9407) et ISO 8653. La méthode fiable reste donc la même partout : mesurer en centimètres, convertir avec le tableau, puis décider selon la coupe — ajustée, droite ou ample — et la matière, élastique ou rigide."),
'Fabric care':("Le tableau complet","L'entretien dépend d'abord de la chimie de la fibre. Les fibres protéiques (laine, cachemire, soie) craignent chaleur, alcalins et frottements ; les fibres cellulosiques (coton, lin) supportent l'eau chaude mais rétrécissent et se froissent ; les fibres régénérées (viscose, modal, lyocell) perdent de la résistance mouillées ; les synthétiques (polyester, nylon) sont solides mais sensibles à la chaleur du fer. L'étiquette d'entretien, régie par les symboles GINETEX / ISO 3758 et, aux États-Unis, par la règle FTC, prime toujours sur les réglages génériques : elle tient compte de la teinture, de la doublure et des finitions du vêtement précis que vous tenez."),
'Stains':("Le tableau complet","Une tache se traite selon sa famille chimique : les graisses demandent un dégraissant, les protéines (sang, lait, œuf) de l'eau froide et des enzymes, les pigments (vin, café, fruits) un traitement rapide avant oxydation, et les colorants (encre, maquillage) un solvant adapté au tissu. Le tissu décide ensuite de l'agressivité possible : coton et lin supportent presque tout, soie et laine exigent douceur et test préalable, synthétiques craignent chaleur et solvants forts. Règles de sécurité absolues : ne jamais mélanger eau de Javel chlorée avec vinaigre, ammoniaque ou alcool ; ne jamais mettre au sèche-linge un vêtement encore taché, la chaleur fixe la tache ; et s'arrêter au pressing quand la pièce vaut plus que le risque."),
'Alteration costs':("Le tableau complet","Le prix d'une retouche, c'est du temps de main-d'œuvre multiplié par la complexité de construction : ourlet simple sur coton droit, quelques minutes ; ourlet de robe doublée en mousseline, démontage, repassage et finitions main, plusieurs fois plus. La ville, le délai express, la doublure, les perles et l'accès à la couture font varier le devis autant que la retouche elle-même. Les fourchettes publiées ici sont datées et présentées en US/UK parce qu'un prix unique serait faux : seul un devis détaillé, vêtement épinglé sur vous, donne le vrai prix. Demandez toujours ce qui est inclus — repassage, ourlet d'origine, retouche de contrôle — avant de comparer deux ateliers."),
'Tools':("Le tableau complet","Les chiffres sur les étiquettes — g/m², momme, oz, mm d'étanchéité — sont des mesures physiques, pas du marketing, à condition de savoir les lire : ils décrivent poids, densité ou résistance, et se comparent uniquement entre produits mesurés de la même façon. Convertissez, placez le chiffre sur l'échelle, puis jugez selon l'usage : un tissu plus lourd n'est pas meilleur, il est plus chaud, plus tombant ou plus fragile selon la fibre.")},
'de':{
'Sizes':("Das vollständige Bild","Es gibt keine einzige verbindliche internationale Norm für Damenkonfektionsgrößen: Jedes Land baute sein System auf anderen Durchschnittsmaßen auf, und Marken fügen ihre eigene Weitenzugabe hinzu. Deshalb kann EU 38 bei einer Marke US 6 entsprechen und bei einer anderen wie US 4 oder 8 sitzen. Schuhe und Ringe sind besser verankert: Fußlänge und Fingerumfang werden in Millimetern gemessen, mit Referenzen wie Mondopoint (ISO 9407) und ISO 8653. Die zuverlässige Methode bleibt überall gleich: in Zentimetern messen, mit der Tabelle umrechnen, dann nach Schnitt — schmal, gerade oder weit — und Material entscheiden."),
'Fabric care':("Das vollständige Bild","Pflege beginnt mit der Faserchemie. Proteinfasern (Wolle, Kaschmir, Seide) vertragen keine Hitze, Laugen und Reibung; Zellulosefasern (Baumwolle, Leinen) vertragen heißes Wasser, laufen aber ein und knitteren; Regeneratfasern (Viskose, Modal, Lyocell) verlieren nass an Festigkeit; Synthetik (Polyester, Nylon) ist robust, aber hitzeempfindlich beim Bügeln. Das Pflegeetikett mit den GINETEX-Symbolen nach ISO 3758 — in den USA durch die FTC-Regel geregelt — geht immer vor generischen Einstellungen, weil es Färbung, Futter und Verarbeitung genau dieses Kleidungsstücks berücksichtigt."),
'Stains':("Das vollständige Bild","Flecken behandelt man nach ihrer chemischen Familie: Fette brauchen einen Fettlöser, Proteine (Blut, Milch, Ei) kaltes Wasser und Enzyme, Pigmente (Wein, Kaffee, Obst) schnelle Behandlung vor Oxidation, Farbstoffe (Tinte, Make-up) ein stoffgerechtes Lösungsmittel. Der Stoff bestimmt, wie aggressiv man vorgehen darf: Baumwolle und Leinen vertragen fast alles, Seide und Wolle verlangen Vorsicht und Vorabtest, Synthetik fürchtet Hitze und starke Lösungsmittel. Absolute Sicherheitsregeln: Chlorbleiche nie mit Essig, Ammoniak oder Alkohol mischen; befleckte Kleidung nie in den Trockner, Hitze fixiert den Fleck; bei wertvollen Stücken rechtzeitig zur Reinigung."),
'Alteration costs':("Das vollständige Bild","Der Preis einer Änderung ist Arbeitszeit mal Konstruktionskomplexität: ein einfacher Saum an gerader Baumwolle dauert Minuten; ein gefütterter Chiffonsaum mit Abtrennen, Bügeln und Handfinish ein Vielfaches. Stadt, Eilzuschlag, Futter, Perlen und Zugang zur Naht verändern das Angebot so stark wie die Änderung selbst. Die hier veröffentlichten Spannen sind datiert und in US/UK angegeben, weil ein Einzelpreis falsch wäre: Nur ein detailliertes Angebot, am Körper abgesteckt, nennt den echten Preis. Fragen Sie immer, was enthalten ist — Bügeln, Originalsaum, Kontrollanprobe — bevor Sie zwei Ateliers vergleichen."),
'Tools':("Das vollständige Bild","Zahlen auf Etiketten — g/m², Momme, oz, mm Wassersäule — sind physikalische Messwerte, kein Marketing, wenn man sie lesen kann: Sie beschreiben Gewicht, Dichte oder Widerstand und sind nur zwischen gleich gemessenen Produkten vergleichbar. Umrechnen, auf der Skala einordnen, dann nach Einsatz urteilen: Schwerer ist nicht besser, sondern je nach Faser wärmer, fallender oder empfindlicher.")}}
TRUST={
'fr':[('about','À propos','Tenues à la Carte publie des réponses pratiques mode pour femmes : conversions de tailles, entretien des tissus, détachage et prix de retouches. Réponse rapide d\'abord, tableau, méthode en quatre gestes, sources fiables. Aucune marque dans le contenu informatif, aucun faux avis.'),
('editorial-standards','Normes éditoriales','Mesures d\'abord, fourchettes honnêtes quand les conventions divergent, prix datés, sources ISO/GINETEX, FTC et American Cleaning Institute. Dernière vérification : 13 déc. 2026. Corrections bienvenues via la page contact.'),
('affiliate-disclosure','Transparence affiliation','Certains liens vers des outils et produits d\'entretien peuvent rapporter une commission, sans coût pour vous. Ils n\'apparaissent que sur les pages outils et achat, sont signalés, et ne changent jamais nos réponses. Aucun faux test, aucun avis inventé.'),
('privacy','Confidentialité','Site statique : pas de compte, pas de suivi publicitaire propre. Les statistiques de mesure, si activées, restent agrégées. Aucune donnée personnelle n\'est vendue.'),
('contact','Contact','Une correction, une taille qui ne correspond pas, un prix de retouche différent dans votre ville ? Écrivez-nous via le formulaire du site principal. Nous revérifions et datons chaque correction.')],
'de':[('about','Über uns','Tenues à la Carte veröffentlicht praktische Mode-Antworten für Frauen: Größenumrechnung, Stoffpflege, Fleckenentfernung und Änderungskosten. Kurze Antwort zuerst, Tabelle, Methode in vier Schritten, vertrauenswürdige Quellen. Keine Marken in informativen Inhalten, keine Fake-Bewertungen.'),
('editorial-standards','Redaktionelle Standards','Maße zuerst, ehrliche Spannen bei abweichenden Konventionen, datierte Preise, Quellen ISO/GINETEX, FTC und American Cleaning Institute. Zuletzt geprüft: 13. Dez. 2026. Korrekturen über die Kontaktseite willkommen.'),
('affiliate-disclosure','Affiliate-Offenlegung','Manche Links zu Werkzeugen und Pflegeprodukten können eine Provision bringen, ohne Kosten für Sie. Sie erscheinen nur auf Werkzeug- und Kaufseiten, sind gekennzeichnet und ändern unsere Antworten nie. Keine Fake-Tests, keine erfundenen Bewertungen.'),
('privacy','Datenschutz','Statische Website: kein Konto, kein eigenes Werbetracking. Messstatistiken, falls aktiviert, bleiben aggregiert. Keine persönlichen Daten werden verkauft.'),
('contact','Kontakt','Eine Korrektur, eine Größe, die nicht passt, ein anderer Änderungspreis in Ihrer Stadt? Schreiben Sie uns über das Formular der Hauptseite. Wir prüfen und datieren jede Korrektur.')]}

pages=json.loads((ROOT/'pages.json').read_text())
UI={
'fr':dict(quick='Réponse rapide',table='En un coup d’œil',method='Méthode en quatre gestes',faq='Réponses rapides',next='Guides suivants',home='Accueil',updated='Mis à jour le 13 déc. 2026',sources='Sources et confiance',srcnote='Normes éditoriales : mesures d’abord, fourchettes honnêtes, sources fiables (ISO/GINETEX, FTC, American Cleaning Institute), prix datés, aucune marque dans le contenu informatif, aucun faux avis. Dernière vérification : 13 déc. 2026.' ,clusters={'Sizes':'Tailles','Fabric care':'Entretien des tissus','Stains':'Taches','Alteration costs':'Retouches'}),
'de':dict(quick='Kurze Antwort',table='Auf einen Blick',method='Methode in vier Schritten',faq='Kurze Antworten',next='Weitere Ratgeber',home='Start',updated='Aktualisiert 13. Dez. 2026',sources='Quellen & Vertrauen',srcnote='Redaktionelle Standards: Maße zuerst, ehrliche Spannen, vertrauenswürdige Quellen (ISO/GINETEX, FTC, American Cleaning Institute), datierte Preise, keine Marken in informativen Inhalten, keine Fake-Bewertungen. Zuletzt geprüft: 13. Dez. 2026.' ,clusters={'Sizes':'Größen','Fabric care':'Stoffpflege','Stains':'Flecken','Alteration costs':'Änderungskosten'}),
}
def esc(s): return html.escape(str(s))
for lang in ('fr','de'):
    trans={x['slug']:x for x in json.loads((ROOT/f'{lang}.json').read_text())}
    ui=UI[lang]
    # home + hubs
    for hub,title in [('','Tenues à la Carte'),('sizes',ui['clusters']['Sizes']),('fabric-care',ui['clusters']['Fabric care']),('stains',ui['clusters']['Stains']),('alteration-costs',ui['clusters']['Alteration costs'])]:
        items=[p for p in pages if not hub or ui['clusters'].get(p['cluster'])==title]
        cards=''.join(f'<article class="card"><div class="body"><span class="mono">{esc(ui["clusters"].get(p["cluster"],p["cluster"]))}</span><h3><a href="../{p["slug"]}/">{esc(trans[p["slug"]]["title"])}</a></h3><p>{esc(trans[p["slug"]]["quick"])}</p></div></article>' for p in items[:24])
        if not hub:
            cards=''.join(f'<article class="card"><div class="body"><span class="mono">{esc(ui["clusters"].get(p["cluster"],p["cluster"]))}</span><h3><a href="{p["slug"]}/">{esc(trans[p["slug"]]["title"])}</a></h3><p>{esc(trans[p["slug"]]["quick"])}</p></div></article>' for p in items[:24])
        d=ROOT/lang/hub; d.mkdir(parents=True,exist_ok=True)
        (d/'index.html').write_text(f'''<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(title)} | Tenues à la Carte</title><style>{CSS}</style></head><body>
<header class="top"><a class="logo" href="{'../' if hub else './'}">Tenues <em>à la Carte</em></a><nav><a href="{'../' if hub else ''}sizes/">{ui['clusters']['Sizes']}</a><a href="{'../' if hub else ''}fabric-care/">{ui['clusters']['Fabric care']}</a><a href="{'../' if hub else ''}stains/">{ui['clusters']['Stains']}</a><a href="{'../' if hub else ''}alteration-costs/">{ui['clusters']['Alteration costs']}</a></nav><div class="mono"><a href="../../">EN</a> · <a href="../../fr/">FR</a> · <a href="../../de/">DE</a></div></header>
<main><div class="wrap"><section><h1>{esc(title)}</h1><div class="grid">{cards}</div></section></div></main>
<footer><p style="color:#aaa59a">Size · Fabric · Care · Repair</p></footer></body></html>''')
    for p in pages:
        t=trans[p['slug']]
        en=(ROOT/p['slug']/'index.html').read_text()
        img=re.search(r'heroimg"><img src="\.\./assets/([^"]+)"',en).group(1)
        table=re.search(r'<table>.*?</table>',en,re.S).group(0)
        steps=''.join(f'<div class="step"><div class="n">0{i+1}</div><p>{esc(s)}</p></div>' for i,s in enumerate(t['steps']))
        faqs=''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q,a in t['faqs'])
        rel=[x for x in pages if x['cluster']==p['cluster'] and x['slug']!=p['slug']][:3]
        relcards=''.join(f'<article class="card"><div class="body"><h3><a href="../{x["slug"]}/">{esc(trans[x["slug"]]["title"])}</a></h3></div></article>' for x in rel)
        d=ROOT/lang/p['slug']; d.mkdir(parents=True,exist_ok=True)
        (d/'index.html').write_text(f'''<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(t['title'])} | Tenues à la Carte</title><meta name="description" content="{esc(t['quick'])[:155]}">
<link rel="canonical" href="https://tenuesalacarte.com/{lang}/{p['slug']}/">
<link rel="alternate" hreflang="en" href="https://tenuesalacarte.com/{p['slug']}/">
<link rel="alternate" hreflang="fr" href="https://tenuesalacarte.com/fr/{p['slug']}/">
<link rel="alternate" hreflang="de" href="https://tenuesalacarte.com/de/{p['slug']}/">
<style>{CSS}</style></head><body>
<header class="top"><a class="logo" href="../">Tenues <em>à la Carte</em></a><nav><a href="../sizes/">{ui['clusters']['Sizes']}</a><a href="../fabric-care/">{ui['clusters']['Fabric care']}</a><a href="../stains/">{ui['clusters']['Stains']}</a><a href="../alteration-costs/">{ui['clusters']['Alteration costs']}</a></nav><div class="mono"><a href="../../{p['slug']}/">EN</a> · <a href="../../fr/{p['slug']}/">FR</a> · <a href="../../de/{p['slug']}/">DE</a></div></header>
<main><div class="hero"><div class="copy"><div class="crumb"><a href="../">{ui['home']}</a> / {esc(ui['clusters'].get(p['cluster'],p['cluster']))}</div>
<span class="mono" style="color:var(--accent)">{esc(ui['clusters'].get(p['cluster'],p['cluster']))} · {ui['updated']}</span><h1>{esc(t['title'])}</h1>
<p class="quick"><b>{ui['quick']} :</b> {esc(t['quick'])}</p><div class="answer"><b>{esc(t['quick'])}</b></div></div>
<div class="heroimg"><img src="../../assets/{img}" alt="{esc(t['title'])}"><label>{esc(ui['clusters'].get(p['cluster'],p['cluster']))}</label></div></div>
<div class="wrap"><section><h2>{ui['table']}</h2>{table}</section>
<section><h2>{ui['method']}</h2><div class="steps">{steps}</div></section>
<section><h2>{DEEP[lang].get(p['cluster'],DEEP[lang]['Tools'])[0]}</h2><p style="font-size:19px;max-width:860px">{DEEP[lang].get(p['cluster'],DEEP[lang]['Tools'])[1]}</p></section>
<section><h2>{ui['sources']}</h2><p style="font-size:17px;max-width:880px">{ui['srcnote']}</p></section>
<section><h2>{ui['faq']}</h2><div class="faq">{faqs}</div></section>
<section><h2>{ui['next']}</h2><div class="grid">{relcards}</div></section></div></main>
<footer><p style="color:#aaa59a">Size · Fabric · Care · Repair</p></footer></body></html>''')
    print(lang,'done')

    # trust pages + tools hub
    hdr=f'<header class="top"><a class="logo" href="../">Tenues <em>à la Carte</em></a><div class="mono"><a href="../../">EN</a> · <a href="../../fr/">FR</a> · <a href="../../de/">DE</a></div></header>'
    ftr='<footer><p>Size · Fabric · Care · Repair</p></footer>'
    for slug_t,title_t,body_t in TRUST[lang]:
        d=ROOT/lang/slug_t;d.mkdir(parents=True,exist_ok=True)
        (d/'index.html').write_text(f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(title_t)}</title><meta name="description" content="{esc(body_t[:150])}"><link rel="canonical" href="https://tenuesalacarte.com/{lang}/{slug_t}/"><style>{CSS}</style></head><body>{hdr}<main><div class="wrap"><section><h1>{esc(title_t)}</h1><p style="font-size:20px;max-width:820px">{esc(body_t)}</p></section></div></main>{ftr}</body></html>')
    d=ROOT/lang/'tools';d.mkdir(parents=True,exist_ok=True)
    items=[p for p in pages if p['cluster']=='Tools']
    cards=''.join(f'<article class="card"><div class="body"><h3><a href="../{p["slug"]}/">{esc(trans[p["slug"]]["title"])}</a></h3><p>{esc(trans[p["slug"]]["quick"])}</p></div></article>' for p in items)
    (d/'index.html').write_text(f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Tools</title><link rel="canonical" href="https://tenuesalacarte.com/{lang}/tools/"><style>{CSS}</style></head><body>{hdr}<main><div class="wrap"><section><h1>Tools</h1><div class="grid">{cards}</div></section></div></main>{ftr}</body></html>')
# sitemap append
urls=[]
for lang in ('fr','de'):
    urls.append(f'https://tenuesalacarte.com/{lang}/')
    urls += [f'https://tenuesalacarte.com/{lang}/{p["slug"]}/' for p in pages]
sm=(ROOT/'sitemap.xml').read_text()
add='\n'.join(f'<url><loc>{u}</loc><lastmod>2026-12-13</lastmod></url>' for u in urls)
if '/fr/' not in sm:
    (ROOT/'sitemap.xml').write_text(sm.replace('</urlset>',add+'\n</urlset>'))
print('sitemap urls',(ROOT/'sitemap.xml').read_text().count('<loc>'))
