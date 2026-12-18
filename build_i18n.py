#!/usr/bin/env python3
import json,pathlib,re,html
ROOT=pathlib.Path(__file__).parent
import sys; sys.dont_write_bytecode=True
import chrome
CSS=re.search(r'<style>(.*?)</style>',(ROOT/'index.html').read_text(),re.S).group(1)

DEEP={
'fr':{
'Sizes':("Le tableau complet","Il n'existe pas de norme internationale unique et obligatoire pour les tailles de vêtements femme : chaque pays a construit son système sur des mensurations moyennes différentes, et les marques ajoutent leur propre marge d'aisance. C'est pour cela qu'un EU 38 peut correspondre à un US 6 chez l'une et tailler comme un US 4 ou 8 chez l'autre. Les chaussures et les bagues sont mieux ancrées : la longueur du pied et la circonférence du doigt se mesurent en millimètres, avec des références comme Mondopoint (ISO 9407) et ISO 8653. La méthode fiable reste donc la même partout : mesurer en centimètres, convertir avec le tableau, puis décider selon la coupe — ajustée, droite ou ample — et la matière, élastique ou rigide."),
'Fabric care':("Le tableau complet","L'entretien dépend d'abord de la chimie de la fibre. Les fibres protéiques (laine, cachemire, soie) craignent chaleur, alcalins et frottements ; les fibres cellulosiques (coton, lin) supportent l'eau chaude mais rétrécissent et se froissent ; les fibres régénérées (viscose, modal, lyocell) perdent de la résistance mouillées ; les synthétiques (polyester, nylon) sont solides mais sensibles à la chaleur du fer. L'étiquette d'entretien, régie par les symboles GINETEX / ISO 3758 et, aux États-Unis, par la règle FTC, prime toujours sur les réglages génériques : elle tient compte de la teinture, de la doublure et des finitions du vêtement précis que vous tenez."),
'Stains':("Le tableau complet","Une tache se traite selon sa famille chimique : les graisses demandent un dégraissant, les protéines (sang, lait, œuf) de l'eau froide et des enzymes, les pigments (vin, café, fruits) un traitement rapide avant oxydation, et les colorants (encre, maquillage) un solvant adapté au tissu. Le tissu décide ensuite de l'agressivité possible : coton et lin supportent presque tout, soie et laine exigent douceur et test préalable, synthétiques craignent chaleur et solvants forts. Règles de sécurité absolues : ne jamais mélanger eau de Javel chlorée avec vinaigre, ammoniaque ou alcool ; ne jamais mettre au sèche-linge un vêtement encore taché, la chaleur fixe la tache ; et s'arrêter au pressing quand la pièce vaut plus que le risque."),
'Alteration costs':("Le tableau complet","Le prix d'une retouche, c'est du temps de main-d'œuvre multiplié par la complexité de construction : ourlet simple sur coton droit, quelques minutes ; ourlet de robe doublée en mousseline, démontage, repassage et finitions main, plusieurs fois plus. La ville, le délai express, la doublure, les perles et l'accès à la couture font varier le devis autant que la retouche elle-même. Les fourchettes publiées ici sont datées et présentées en US/UK parce qu'un prix unique serait faux : seul un devis détaillé, vêtement épinglé sur vous, donne le vrai prix. Demandez toujours ce qui est inclus — repassage, ourlet d'origine, retouche de contrôle — avant de comparer deux ateliers.")},
'de':{
'Sizes':("Das vollständige Bild","Es gibt keine einzige verbindliche internationale Norm für Damenkonfektionsgrößen: Jedes Land baute sein System auf anderen Durchschnittsmaßen auf, und Marken fügen ihre eigene Weitenzugabe hinzu. Deshalb kann EU 38 bei einer Marke US 6 entsprechen und bei einer anderen wie US 4 oder 8 sitzen. Schuhe und Ringe sind besser verankert: Fußlänge und Fingerumfang werden in Millimetern gemessen, mit Referenzen wie Mondopoint (ISO 9407) und ISO 8653. Die zuverlässige Methode bleibt überall gleich: in Zentimetern messen, mit der Tabelle umrechnen, dann nach Schnitt — schmal, gerade oder weit — und Material entscheiden."),
'Fabric care':("Das vollständige Bild","Pflege beginnt mit der Faserchemie. Proteinfasern (Wolle, Kaschmir, Seide) vertragen keine Hitze, Laugen und Reibung; Zellulosefasern (Baumwolle, Leinen) vertragen heißes Wasser, laufen aber ein und knitteren; Regeneratfasern (Viskose, Modal, Lyocell) verlieren nass an Festigkeit; Synthetik (Polyester, Nylon) ist robust, aber hitzeempfindlich beim Bügeln. Das Pflegeetikett mit den GINETEX-Symbolen nach ISO 3758 — in den USA durch die FTC-Regel geregelt — geht immer vor generischen Einstellungen, weil es Färbung, Futter und Verarbeitung genau dieses Kleidungsstücks berücksichtigt."),
'Stains':("Das vollständige Bild","Flecken behandelt man nach ihrer chemischen Familie: Fette brauchen einen Fettlöser, Proteine (Blut, Milch, Ei) kaltes Wasser und Enzyme, Pigmente (Wein, Kaffee, Obst) schnelle Behandlung vor Oxidation, Farbstoffe (Tinte, Make-up) ein stoffgerechtes Lösungsmittel. Der Stoff bestimmt, wie aggressiv man vorgehen darf: Baumwolle und Leinen vertragen fast alles, Seide und Wolle verlangen Vorsicht und Vorabtest, Synthetik fürchtet Hitze und starke Lösungsmittel. Absolute Sicherheitsregeln: Chlorbleiche nie mit Essig, Ammoniak oder Alkohol mischen; befleckte Kleidung nie in den Trockner, Hitze fixiert den Fleck; bei wertvollen Stücken rechtzeitig zur Reinigung."),
'Alteration costs':("Das vollständige Bild","Der Preis einer Änderung ist Arbeitszeit mal Konstruktionskomplexität: ein einfacher Saum an gerader Baumwolle dauert Minuten; ein gefütterter Chiffonsaum mit Abtrennen, Bügeln und Handfinish ein Vielfaches. Stadt, Eilzuschlag, Futter, Perlen und Zugang zur Naht verändern das Angebot so stark wie die Änderung selbst. Die hier veröffentlichten Spannen sind datiert und in US/UK angegeben, weil ein Einzelpreis falsch wäre: Nur ein detailliertes Angebot, am Körper abgesteckt, nennt den echten Preis. Frag immer, was enthalten ist — Bügeln, Originalsaum, Kontrollanprobe — bevor Sie zwei Ateliers vergleichen.")}}
TRUST={
'fr':[('about','À propos','Tenues à la Carte publie des réponses pratiques mode pour femmes : conversions de tailles, entretien des tissus, détachage et prix de retouches. Réponse rapide d\'abord, tableau, méthode en quatre gestes, sources fiables. Aucune marque dans le contenu informatif, aucun faux avis.'),
('editorial-standards','Normes éditoriales','Mesures d\'abord, fourchettes honnêtes quand les conventions divergent, prix datés, sources ISO/GINETEX, FTC et American Cleaning Institute. Dernière vérification : 13 déc. 2026. Corrections bienvenues via la page contact.'),
('affiliate-disclosure','Transparence affiliation','Certains liens vers des outils et produits d\'entretien peuvent rapporter une commission, sans coût pour vous. Ils n\'apparaissent que sur les pages outils et achat, sont signalés, et ne changent jamais nos réponses. Aucun faux test, aucun avis inventé.'),
('privacy','Confidentialité','Site statique : pas de compte, pas de suivi publicitaire propre. Les statistiques de mesure, si activées, restent agrégées. Aucune donnée personnelle n\'est vendue.'),
('contact','Nous contacter','Une correction, une taille qui ne correspond pas, un prix de retouche différent dans votre ville ? Écrivez-nous à contact@tenuesalacarte.com. Nous revérifions et datons chaque correction.')],
'de':[('about','Über uns','Tenues à la Carte veröffentlicht praktische Mode-Antworten für Frauen: Größenumrechnung, Stoffpflege, Fleckenentfernung und Änderungskosten. Kurze Antwort zuerst, Tabelle, Methode in vier Schritten, vertrauenswürdige Quellen. Keine Marken in informativen Inhalten, keine Fake-Bewertungen.'),
('editorial-standards','Redaktionelle Standards','Maße zuerst, ehrliche Spannen bei abweichenden Konventionen, datierte Preise, Quellen ISO/GINETEX, FTC und American Cleaning Institute. Zuletzt geprüft: 13. Dez. 2026. Korrekturen über die Kontaktseite willkommen.'),
('affiliate-disclosure','Affiliate-Offenlegung','Manche Links zu Werkzeugen und Pflegeprodukten können eine Provision bringen, ohne Kosten für dich. Sie erscheinen nur auf Werkzeug- und Kaufseiten, sind gekennzeichnet und ändern unsere Antworten nie. Keine Fake-Tests, keine erfundenen Bewertungen.'),
('privacy','Datenschutz','Statische Website: kein Konto, kein eigenes Werbetracking. Messstatistiken, falls aktiviert, bleiben aggregiert. Keine persönlichen Daten werden verkauft.'),
('contact','Kontakt aufnehmen','Eine Korrektur, eine Größe, die nicht passt, ein anderer Änderungspreis in deiner Stadt? Schreib uns an contact@tenuesalacarte.com. Wir prüfen und datieren jede Korrektur.')]}

pages=json.loads((ROOT/'pages.json').read_text())
UI={
'fr':dict(quick='Réponse rapide',table='En un coup d’œil',method='Méthode en quatre gestes',faq='Réponses rapides',next='Guides suivants',home='Accueil',updated='Mis à jour le 14 déc. 2026',sources='Sources et confiance',footer='Tailles · Tissus · Entretien · Retouches',tools='Outils',tools_desc='Des guides et outils pratiques pour les tailles, les tissus, les taches et les retouches.',nav='Navigation principale',language='Choisir la langue',menu='Ouvrir le menu de navigation',home_title='Trouvez votre taille. Gardez votre robe.',home_intro='Des guides visuels pour les robes, chemises, mailles, jeans et chaussures : convertissez votre taille, comprenez les tissus, lavez-les correctement et faites-les réparer à moindre coût.',hub_intro={'sizes':'Tailles femme US, UK, EU, FR et IT, jeans, chaussures, soutien-gorge, bagues et accessoires — avec mesures et fourchettes réalistes.','fabric-care':'Comment laver, comparer et comprendre les tissus : cachemire, soie, lin, viscose, grammage, momme et symboles d’entretien.','stains':'Graisse, vin, encre, sang, maquillage, herbe et crème solaire : une méthode selon la tache et le tissu.','alteration-costs':'Fourchettes de prix US et UK pour les ourlets, fermetures, tailles et retouches de robes, avec conseils pour décider quoi faire soi-même.'},clusters={'Sizes':'Tailles','Fabric care':'Entretien des tissus','Stains':'Taches','Alteration costs':'Retouches'}),
'de':dict(quick='Kurze Antwort',table='Auf einen Blick',method='Methode in vier Schritten',faq='Kurze Antworten',next='Weitere Ratgeber',home='Start',updated='Aktualisiert am 14. Dez. 2026',sources='Quellen & Vertrauen',footer='Größen · Stoffe · Pflege · Änderungen',tools='Werkzeuge',tools_desc='Praktische Ratgeber und Werkzeuge zu Größen, Stoffen, Flecken und Änderungen.',nav='Hauptnavigation',language='Sprache wählen',menu='Navigationsmenü öffnen',home_title='Finde deine Größe. Behalte dein Kleid.',home_intro='Visuelle Ratgeber zu Kleidern, Hemden, Strick, Jeans und Schuhen: Größe umrechnen, Stoffe verstehen, richtig waschen und günstig reparieren lassen.',hub_intro={'sizes':'Damenkonfektionsgrößen US, UK, EU, FR und IT, Jeans, Schuhe, BHs, Ringe und Accessoires — mit Maßen und realistischen Spannen.','fabric-care':'Stoffe waschen, vergleichen und verstehen: Kaschmir, Seide, Leinen, Viskose, Grammatur, Momme und Pflegesymbole.','stains':'Fett, Wein, Tinte, Blut, Make-up, Gras und Sonnencreme: die passende Methode für Fleck und Stoff.','alteration-costs':'US- und UK-Preisbereiche für Säume, Reißverschlüsse, Taillenänderungen und Kleideränderungen, plus Hilfe zur DIY-Entscheidung.'},clusters={'Sizes':'Größen','Fabric care':'Stoffpflege','Stains':'Flecken','Alteration costs':'Änderungen'}),
}
TABLE_TERMS={
'Stage':('Étape','Schritt'),'Action':('Action','Maßnahme'),'Fresh marks':('Taches fraîches','Frische Flecken'),'Dry brush / nylon stocking':('Brosser à sec / bas en nylon','Trocken abbürsten / Nylonstrumpf'),'Build-up':('Dépôts','Ablagerungen'),'Vinegar soak, then wash':('Tremper dans le vinaigre, puis laver','In Essig einweichen, dann waschen'),'Yellow stains':('Taches jaunes','Gelbe Flecken'),'Enzyme/oxygen soak':('Trempage aux enzymes / à l’oxygène actif','Enzym-/Sauerstoffbad'),'Dark fabric':('Tissu foncé','Dunkler Stoff'),'Degrease, check before drying':('Dégraisser, vérifier avant séchage','Entfetten, vor dem Trocknen prüfen'),
'Property':('Propriété','Eigenschaft'),'Lyocell':('Lyocell','Lyocell'),'Origin':('Origine','Herkunft'),'Wood pulp, closed-loop process often':('Pâte de bois, souvent en circuit fermé','Holzzellstoff, oft im geschlossenen Kreislauf'),'Feel':('Toucher','Griff'),'Smooth, cool, fluid':('Lisse, frais et fluide','Glatt, kühl und fließend'),'Wet strength':('Résistance à l’état humide','Nassfestigkeit'),'Higher than viscose':('Supérieure à celle de la viscose','Höher als bei Viskose'),'Care':('Entretien','Pflege'),'Gentle wash, check label':('Lavage délicat, vérifier l’étiquette','Schonend waschen, Etikett beachten'),'Wrinkles':('Froissement','Knitterneigung'),'Less than linen, more than polyester':('Moins que le lin, plus que le polyester','Weniger als Leinen, mehr als Polyester'),
'Typical use':('Usage courant','Typische Verwendung'),'Scarves, linings':('Écharpes, doublures','Schals, Futter'),'Light blouses':('Chemisiers légers','Leichte Blusen'),'Blouses, dresses, pillowcases':('Chemisiers, robes, taies d’oreiller','Blusen, Kleider, Kissenbezüge'),'Premium pillowcases, dresses':('Taies d’oreiller haut de gamme, robes','Hochwertige Kissenbezüge, Kleider'),'Heavy silk, durability focus':('Soie épaisse, priorité à la résistance','Schwere Seide, auf Langlebigkeit ausgelegt'),'Summer tees, blouses':('T-shirts d’été, chemisiers','Sommer-T-Shirts, Blusen'),'Classic tee':('T-shirt classique','Klassisches T-Shirt'),'Everyday t-shirts':('T-shirts du quotidien','T-Shirts für jeden Tag'),'Premium tees, dresses':('T-shirts haut de gamme, robes','Hochwertige T-Shirts, Kleider'),'Hoodies, sweatshirts':('Sweat-shirts à capuche','Kapuzenpullover, Sweatshirts'),'Coats, canvas':('Manteaux, toile épaisse','Mäntel, Canvas'),'Light, summer':('Léger, été','Leicht, Sommer'),'Light-medium':('Léger à moyen','Leicht bis mittelschwer'),'Midweight':('Poids moyen','Mittelschwer'),'Very heavy':('Très lourd','Sehr schwer'),'Heavy':('Lourd','Schwer'),'Light':('Léger','Leicht'),
'Foot length':('Longueur du pied','Fußlänge'),'US women':('Pointure US femme','US-Damenschuhgröße'),'Momme':('Momme','Momme'),'GSM':('GSM','GSM'),'g/m²':('g/m²','g/m²'),'gsm':('g/m²','g/m²'),'System':('Système','System'),'Size':('Taille','Größe'),'Letter':('Lettre','Buchstabe'),'Diameter':('Diamètre','Durchmesser'),'Circumference':('Circonférence','Umfang'),
'Cold rinse':('Rinçage à froid','Kalt ausspülen'),'Pre-treat':('Prétraiter','Vorbehandeln'),'Wash per label':('Laver selon l’étiquette','Nach Pflegeetikett waschen'),'Air-dry inspect':('Sécher à l’air et vérifier','Lufttrocknen und prüfen'),'Blot excess':('Tamponner l’excédent','Überschuss abtupfen'),'Cold rinse from back':('Rincer à froid par l’envers','Von der Rückseite kalt ausspülen'),'Pre-treat / oxygen soak':('Prétraiter / tremper à l’oxygène actif','Vorbehandeln / Sauerstoffbad'),'Wash, air-dry check':('Laver, sécher à l’air et vérifier','Waschen, lufttrocknen, prüfen'),'Pre-treat / oxygen soak if safe':('Prétraiter / tremper à l’oxygène actif si le tissu le permet','Vorbehandeln / Sauerstoffbad, falls materialverträglich'),'Wash cold, air-dry check':('Laver à froid, sécher à l’air et vérifier','Kalt waschen, lufttrocknen, prüfen'),'Cold flush from back':('Rincer à froid par l’envers','Von der Rückseite kalt ausspülen'),'Cold flush':('Rinçage à froid','Kalt ausspülen'),'Cold wash':('Lavage à froid','Kaltwäsche'),'Cold / 30°C max':('Froid / 30 °C maximum','Kalt / maximal 30 °C'),'30°C max':('30 °C maximum','Maximal 30 °C'),'30°C wool cycle':('Cycle laine à 30 °C','Wollwaschgang bei 30 °C'),'30°C delicate':('Cycle délicat à 30 °C','Feinwäsche bei 30 °C'),'30°C inside out':('30 °C sur l’envers','Bei 30 °C auf links'),'30–40°C':('30–40 °C','30–40 °C'),'30-40°C':('30–40 °C','30–40 °C'),'30–40°C gentle':('30–40 °C, cycle délicat','30–40 °C Schonwaschgang'),'30–40°C':('30–40 °C','30–40 °C'),
'Setting':('Réglage','Einstellung'),'Recommendation':('Recommandation','Empfehlung'),'Temperature':('Température','Temperatur'),'Cycle':('Cycle','Waschgang'),'Hand wash preferred':('Lavage à la main conseillé','Handwäsche empfohlen'),'Shade, flat or padded hanger':('À l’ombre, à plat ou sur cintre rembourré','Im Schatten, liegend oder auf gepolstertem Bügel'),'Iron':('Repassage','Bügeln'),'Cool, inside out':('Fer doux, sur l’envers','Kühl, auf links'),'Detergent':('Lessive','Waschmittel'),'See method below':('Voir la méthode ci-dessous','Siehe Methode unten'),'Wool / delicate, low spin':('Laine / délicat, essorage lent','Wolle / Feinwäsche, niedrige Schleuderzahl'),'Flat on towel':('À plat sur une serviette','Flach auf einem Handtuch'),'Steam only':('Vapeur uniquement','Nur dämpfen'),'Enzyme pre-treat if safe':('Prétraiter aux enzymes si le tissu le permet','Enzymvorbehandlung, falls materialverträglich'),'Air-dry, repeat if needed':('Sécher à l’air, recommencer si nécessaire','Lufttrocknen, bei Bedarf wiederholen'),'Delicate, low spin':('Délicat, essorage lent','Schonwaschgang, niedrige Schleuderzahl'),'Flat, reshaped':('À plat après remise en forme','Flach trocknen, in Form ziehen'),'Low-medium, inside out':('Doux à moyen, sur l’envers','Niedrige bis mittlere Stufe, auf links'),'Line/tumble per label':('Sur fil ou au sèche-linge selon l’étiquette','Auf der Leine / im Trockner laut Etikett'),'Gentle / normal for sturdy linen':('Délicat / normal pour le lin résistant','Schon-/Normalwaschgang für robustes Leinen'),'Line dry':('Séchage sur fil','Auf der Leine trocknen'),'Hot, while damp':('Chaud, tant que le tissu est humide','Heiß bügeln, solange noch feucht'),'Medium–hot':('Moyen à chaud','Mittel bis heiß'),'Medium-hot':('Moyen à chaud','Mittel bis heiß'),'Hot damp':('Chaud et humide','Heiß und feucht'),'Steam / cool with cloth':('Vapeur / fer doux avec une pattemouille','Dämpfen / kühl mit Bügeltuch'),
'Job':('Prestation','Arbeit'),'US range':('Fourchette US','US-Preisspanne'),'UK range':('Fourchette UK','UK-Preisspanne'),'Plain pants hem':('Ourlet simple de pantalon','Einfacher Hosensaum'),'Dress hem':('Ourlet de robe','Kleidsaum'),'Take in waist':('Reprise de la taille','Taille enger machen'),'Zip replacement':('Remplacement de fermeture éclair','Reißverschluss ersetzen'),'Sleeve shorten':('Raccourcissement des manches','Ärmel kürzen'),'Feature':('Caractéristique','Merkmal'),'Petite':('Petite','Kurzgröße'),'Regular':('Standard','Normalgröße'),'Height':('Taille','Körpergröße'),'Under 5\'4" / 163 cm':('Moins de 1,63 m','Unter 1,63 m'),'5\'4"-5\'7" approx.':('Environ 1,63–1,70 m','Etwa 1,63–1,70 m'),'5\'4"-5\'7"':('1,63–1,70 m','1,63–1,70 m'),'Over 5\'9" / 175 cm':('Plus de 1,75 m','Über 1,75 m'),'Inseam':('Entrejambe','Innenbeinlänge'),'26-28 in typical':('26–28 pouces en général','Typisch 26–28 Zoll'),'30-32 in typical':('30–32 pouces en général','Typisch 30–32 Zoll'),'34-36 in typical':('34–36 pouces en général','Typisch 34–36 Zoll'),'Torso/rise':('Torse / hauteur de fourche','Rumpf / Leibhöhe'),'Sleeves':('Manches','Ärmel'),'Sleeves/torso':('Manches / torse','Ärmel / Rumpf'),'Shorter':('Plus court','Kürzer'),'Longer':('Plus long','Länger'),'Standard':('Standard','Standard'),'Tall':('Tall','Langgröße'),
'Label':('Étiquette','Etikett'),'Meaning':('Signification','Bedeutung'),'Detail':('Détail','Detail'),'Texture':('Texture','Textur'),'Looped':('Bouclé','Schlingenstruktur'),'Warmth':('Chaleur','Wärme'),'High':('Élevée','Hoch'),'Low':('Faible','Niedrig'),'Medium':('Moyen','Mittel'),'Moderate':('Modérée','Mittel'),'Gentle, snag care':('Lavage délicat, éviter les accrocs','Schonend waschen, Fädenziehen vermeiden'),'Waist/hip':('Taille / hanches','Taille / Hüfte'),'Belt size':('Taille de ceinture','Gürtelgröße'),'EU approx.':('EU environ','EU ungefähr'),'Rating':('Niveau','Stufe'),'Rain level':('Niveau de pluie','Regenstärke'),'Use':('Usage','Einsatz'),'Light rain':('Pluie légère','Leichter Regen'),'City drizzle':('Bruine en ville','Nieselregen in der Stadt'),'Moderate rain':('Pluie modérée','Mäßiger Regen'),'Commute':('Trajet quotidien','Arbeitsweg'),'Heavy rain':('Pluie forte','Starker Regen'),'Raincoat/trench':('Imperméable / trench','Regenmantel / Trenchcoat'),'Technical outerwear':('Vêtement technique','Technische Oberbekleidung'),
'Surface':('Surface','Oberfläche'),'Crinkled matte':('Mat froissé','Knitterig matt'),'Drape':('Tombé','Fall'),'Fluid':('Fluide','Fließend'),'Check fibre':('Vérifier la fibre','Faser prüfen'),'Fabric':('Tissu','Stoff'),'Wash':('Lavage','Waschen'),'Dry':('Séchage','Trocknen'),'Cashmere':('Cachemire','Kaschmir'),'Flat':('À plat','Flach'),'Steam':('Vapeur','Dämpfen'),'Silk':('Soie','Seide'),'Shade':('À l’ombre','Im Schatten'),'Viscose':('Viscose','Viskose'),'Line':('Séchage sur fil','Wäscheleine'),'Denim':('Denim','Denim'),'Numeric':('Numérique','Zahlengröße'),'Hand cm':('Tour de main en cm','Handumfang in cm'),'Letter range':('Fourchette en lettres','Buchstabengrößenbereich'),'Stain family':('Famille de tache','Fleckengruppe'),'First move':('Premier geste','Erster Schritt'),'Never':('À éviter','Niemals'),'Oil/grease':('Huile / graisse','Öl / Fett'),'Absorb + degrease':('Absorber et dégraisser','Aufsaugen und entfetten'),'Water first':('Eau d’abord','Zuerst Wasser'),'Protein':('Protéine','Protein'),'Cold + enzyme':('Froid + enzymes','Kalt + Enzym'),'Heat':('Chaleur','Hitze'),'Pigment':('Pigment','Pigment'),'Blot + flush':('Tamponner et rincer','Abtupfen und ausspülen'),'Rubbing':('Frotter','Reiben'),'Dye/ink':('Teinture / encre','Farbstoff / Tinte'),'Solvent transfer':('Transfert au solvant','Lösemittel-Übertrag'),'Scrubbing':('Récurer','Schrubben'),
'Absorb with talc/cornstarch':('Absorber avec du talc ou de la fécule','Mit Talkum oder Speisestärke aufsaugen'),'Brush off powder':('Brosser la poudre','Pulver abbürsten'),'Dish soap 10–15 min':('Liquide vaisselle, 10–15 min','Spülmittel, 10–15 Min.'),'Wash, air-dry, inspect':('Laver, sécher à l’air et vérifier','Waschen, lufttrocknen und prüfen'),'Pants/skirt zip':('Fermeture de pantalon / jupe','Reißverschluss an Hose / Rock'),'Dress zip':('Fermeture de robe','Reißverschluss am Kleid'),'Coat/jacket zip':('Fermeture de manteau / veste','Reißverschluss an Mantel / Jacke'),'Slider repair':('Réparation du curseur','Schieber reparieren'),'Measurement':('Mesure','Messung'),'Where':('Où','Wo'),'Tip':('Conseil','Tipp'),'Fullest point':('Point le plus fort','Stärkste Stelle'),'Keep tape level at back':('Garder le mètre horizontal dans le dos','Maßband am Rücken waagerecht halten'),'Waist':('Taille','Taille'),'Natural crease':('Creux naturel','Natürliche Taille'),'Bend sideways to find it':('Penchez-vous sur le côté pour le repérer','Seitlich beugen, um sie zu finden'),'Hips':('Hanches','Hüfte'),'Feet together':('Pieds joints','Füße zusammen'),'Crotch to ankle':('Entrejambe jusqu’à la cheville','Schritt bis Knöchel'),'Use trousers that fit':('Utiliser un pantalon bien ajusté','Gut sitzende Hose verwenden'),'Scrape solid':('Retirer les résidus solides','Feste Rückstände abheben'),'Dish soap / pre-treat':('Liquide vaisselle / prétraiter','Spülmittel / vorbehandeln'),'Option':('Option','Option'),'Cost':('Coût','Kosten'),'Time':('Durée','Zeit'),'Best for':('Idéal pour','Geeignet für'),'Hem tape':('Ruban thermocollant pour ourlet','Saumband'),'$5–10 kit':('Quelques euros','Wenige Euro'),'Straight trousers':('Pantalon droit','Gerade Hose'),'Hand stitch':('Couture à la main','Handstich'),'Needle/thread':('Aiguille / fil','Nadel / Faden'),'Invisible hem':('Ourlet invisible','Blindsaum'),'Machine':('Machine','Maschine'),'Own machine':('Machine personnelle','Eigene Maschine'),'Confident sewers':('Couture à l’aise','Für geübte Näherinnen'),'Tailor':('Tailleur / retoucheur','Schneiderei'),'Jeans, lined, formal':('Jeans, vêtements doublés, tenues habillées','Jeans, gefütterte und formelle Kleidung'),'Brush off dry grass':('Brosser l’herbe sèche','Trockenes Gras abbürsten'),'Enzyme pre-treat':('Prétraiter aux enzymes','Mit Enzymen vorbehandeln'),'Cold/gentle wash':('Lavage froid et délicat','Kalt und schonend waschen'),'Sun/air dry, inspect':('Sécher à l’air, au soleil, puis vérifier','An der Luft trocknen und prüfen'),'M (range)':('M (fourchette)','M (Bereich)'),'Lift excess gently':('Retirer délicatement l’excédent','Überschuss vorsichtig abheben'),'Degrease with dish soap':('Dégraisser au liquide vaisselle','Mit Spülmittel entfetten'),'Blot pigment':('Tamponner le pigment','Pigment abtupfen'),'Hem':('Ourlet','Saum'),'Take in':('Reprise','Enger nähen'),'Straps':('Bretelles','Träger'),'Full package':('Forfait complet','Komplettpaket'),'Band':('Bande','Band'),'Cup volume':('Volume du bonnet','Körbchenvolumen'),'Tighter':('Plus serré','Enger'),'Reference':('Référence','Referenz'),'Looser':('Plus ample','Weiter'),'Wool':('Laine','Wolle'),'Acrylic':('Acrylique','Acryl'),'High, breathable':('Élevée, respirante','Hoch, atmungsaktiv'),'Warm, less breathable':('Chaud, moins respirant','Warm, weniger atmungsaktiv'),'Odour':('Odeur','Geruch'),'Resistant':('Résistant','Beständig'),'Holds':('Retient','Hält fest'),'Easier':('Plus facile','Einfacher'),'Pilling':('Boulochage','Pilling'),'Less if quality':('Moins si la qualité est bonne','Weniger bei guter Qualität'),'More':('Plus','Mehr'),'Price':('Prix','Preis'),'Higher':('Plus élevé','Höher'),'Lower':('Plus bas','Niedriger'),'Wool / delicate':('Laine / délicat','Wolle / Feinwäsche'),'Centre-back take-in':('Reprise au milieu du dos','Mitte hinten enger nähen'),'Waistband rebuild':('Reconstruction de la ceinture','Bund erneuern'),'Elastic waistband':('Ceinture élastique','Elastischer Bund'),'Pattern':('Motif','Muster'),'Diagonal':('Diagonal','Diagonal'),'Strength':('Résistance','Festigkeit'),'Example':('Exemple','Beispiel'),'Denim, gabardine':('Denim, gabardine','Denim, Gabardine'),'Merino':('Mérinos','Merino'),'Exceptional':('Exceptionnelle','Außergewöhnlich'),'Warmth/weight':('Chaleur / poids','Wärme / Gewicht'),'Stronger':('Plus résistant','Robuster'),'Mid':('Moyen','Mittel'),'Degrease':('Dégraisser','Entfetten'),'Hem, simple':('Ourlet simple','Einfacher Saum'),'Hem, lined/layered':('Ourlet doublé / à plusieurs épaisseurs','Gefütterter / mehrlagiger Saum'),'Take in sides':('Reprendre les côtés','Seitennähte enger nähen'),'Straps shorten':('Raccourcir les bretelles','Träger kürzen'),'Smooth, fine rib':('Lisse, fines côtes','Glatt, feine Rippen'),'Crisp':('Net et ferme','Knackig'),'Easy cotton care':('Entretien facile du coton','Pflegeleichte Baumwolle'),'Plain':('Simple','Einfach'),'Cuff/buttons':('Revers / boutons','Manschetten / Knöpfe'),'Jacket lined':('Veste doublée','Gefütterte Jacke'),'Simple':('Simple','Einfach'),'Lined/layered':('Doublé / à plusieurs épaisseurs','Gefüttert / mehrlagig'),'Formal/beaded':('Habillé / orné de perles','Festlich / mit Perlen'),'Low-medium':('Faible à moyen','Niedrig bis mittel'),'Smooth cool':('Lisse et frais','Glatt und kühl'),'Scrape gently':('Gratter délicatement','Vorsichtig abkratzen'),'Alcohol/makeup remover dab':('Tamponner avec de l’alcool / un démaquillant','Mit Alkohol / Make-up-Entferner abtupfen'),'Transfer to cloth':('Transférer sur un chiffon','Auf ein Tuch übertragen'),'Fluid, heavier':('Fluide, plus lourd','Fließend, schwerer'),'Shrink risk':('Risque de rétrécissement','Einlaufrisiko'),'Silky':('Soyeux','Seidig'),'Smooth, cool':('Lisse et frais','Glatt und kühl'),'Polyester':('Polyester','Polyester'),'Breathability':('Respirabilité','Atmungsaktivität'),'Few':('Peu','Wenige'),'Odour/oils':('Odeurs / huiles','Gerüche / Öle'),'Releases':('Libère','Gibt ab'),'Easy':('Facile','Einfach'),'Easy, heat-sensitive':('Facile, sensible à la chaleur','Pflegeleicht, hitzeempfindlich'),
'Length':('Longueur','Länge'),'cm':('cm','cm'),'Typical position':('Position habituelle','Typische Position'),'Choker / high neck':('Ras-du-cou / haut sur le cou','Choker / hoch am Hals'),'Base of neck':('Base du cou','Halsansatz'),'Collarbones':('Clavicules','Schlüsselbein'),'Below collarbones':('Sous les clavicules','Unter dem Schlüsselbein'),'On the chest':('Sur la poitrine','Auf der Brust'),'Weight':('Poids','Gewicht'),'Light, summer':('Léger, été','Leicht, Sommer'),'Classic year-round':('Classique toute l’année','Klassisch für das ganze Jahr'),'Heavy, stiff':('Lourd et rigide','Schwer und steif'),'Very heavy, long break-in':('Très lourd, longue période d’assouplissement','Sehr schwer, lange Eintragezeit'),'Act while wet':('Agir tant que la tache est humide','Handeln, solange der Fleck feucht ist'),'Sheer':('Transparent','Durchscheinend'),'Yes':('Oui','Ja'),'Delicate, snag-prone':('Délicat, accroche facilement','Empfindlich, zieht leicht Fäden'),'Standard hem':('Ourlet standard','Standardsaum'),'Original hem':('Ourlet d’origine','Originalsaum'),'Rust-specific treatment':('Traitement spécial rouille','Rostbehandlung'),'Soak enzyme/oxygen':('Trempage aux enzymes / à l’oxygène actif','Enzym-/Sauerstoffbad'),'Brush gently':('Brosser délicatement','Vorsichtig bürsten'),'Wash warmest safe':('Laver à la température maximale autorisée','Bei höchster sicherer Temperatur waschen'),'Notes':('Remarques','Hinweise'),'Women\'s misses':('Tailles standard femme','Damen-Normalgrößen'),'AU 10 as well':('Également AU 10','Auch AU 10'),'DE/NL convention':('Convention DE / NL','DE-/NL-Konvention'),'As on most UK and US charts':('Comme sur la plupart des tableaux UK et US','Wie in den meisten UK- und US-Tabellen'),'Usually the same number; Nike lists FR 40':('Généralement le même chiffre ; Nike indique FR 40','Meist dieselbe Zahl; Nike führt FR 40'),'Some charts label it M':('Certains tableaux le classent en M','Manche Tabellen führen sie als M'),'French labels run +2':('Les étiquettes françaises indiquent +2','Französische Etiketten liegen +2'),'Italian labels run +4':('Les étiquettes italiennes indiquent +4','Italienische Etiketten liegen +4'),'Range, not exact':('Fourchette, pas une valeur exacte','Bereich, kein exakter Wert'),'Symbol family':('Famille de symboles','Symbolgruppe'),'Watch for':('À surveiller','Achten auf'),'Tub':('Cuve','Waschbottich'),'Machine/hand wash':('Lavage en machine / à la main','Maschinen-/Handwäsche'),'Number = max °C, bars = gentle':('Le chiffre indique la température max. ; les traits, un cycle doux','Zahl = Höchsttemperatur; Striche = Schonwaschgang'),'Triangle':('Triangle','Dreieck'),'Bleach':('Blanchiment','Bleichen'),'Cross = no bleach':('Croix = ne pas blanchir','Kreuz = nicht bleichen'),'Square':('Carré','Quadrat'),'Circle inside = tumble':('Cercle à l’intérieur = sèche-linge','Kreis innen = Trockner'),'Dots = temperature':('Points = température','Punkte = Temperatur'),'Circle':('Cercle','Kreis'),'Dry clean':('Nettoyage à sec','Chemische Reinigung'),'Letters = solvent type':('Lettres = type de solvant','Buchstaben = Lösemittelart'),'Knit':('Maille','Strick'),'Double':('Double','Doppelt'),'Stretch':('Extensibilité','Dehnbarkeit'),'Easy gentle':('Facile, cycle délicat','Einfach, Schonwaschgang'),'Question':('Question','Frage'),'Satin':('Satin','Satin'),'What is it?':('Qu’est-ce que c’est ?','Was ist das?'),'Natural fibre':('Fibre naturelle','Naturfaser'),'Weave structure':('Structure du tissage','Webstruktur'),'Shine':('Brillance','Glanz'),'Soft glow':('Éclat doux','Sanfter Glanz'),'High sheen face':('Face très brillante','Stark glänzende Vorderseite'),'Depends on fibre':('Dépend de la fibre','Hängt von der Faser ab'),'Varies widely':('Très variable','Stark unterschiedlich'),'Paper under stain':('Papier sous la tache','Papier unter den Fleck legen'),'Dab alcohol, don\'t rub':('Tamponner avec de l’alcool, ne pas frotter','Alkohol auftupfen, nicht reiben'),'Replace paper as ink transfers':('Remplacer le papier à mesure que l’encre se transfère','Papier wechseln, wenn Tinte übertragen wird'),'Pre-treat residue':('Prétraiter les résidus','Rückstände vorbehandeln'),'Oxygen soak if safe':('Tremper à l’oxygène actif si le tissu le permet','Sauerstoffbad, falls materialverträglich')
}
TABLE_TERMS.update({
'30.5–32.5 in (78–82 cm)':('78–82 cm (30,5–32,5 pouces)','78–82 cm (30,5–32,5 Zoll)'),'29–32.5 in (74–82 cm)':('74–82 cm (29–32,5 pouces)','74–82 cm (29–32,5 Zoll)'),'32.5–35.5 in (82–90 cm)':('82–90 cm (32,5–35,5 pouces)','82–90 cm (32,5–35,5 Zoll)'),'35.5–38.5 in (90–98 cm)':('90–98 cm (35,5–38,5 pouces)','90–98 cm (35,5–38,5 Zoll)'),'38.5–42 in (98–107 cm)':('98–107 cm (38,5–42 pouces)','98–107 cm (38,5–42 Zoll)'),'42–47 in (107–119 cm)':('107–119 cm (42–47 pouces)','107–119 cm (42–47 Zoll)'),
'31.5–34 in (80–86 cm)':('80–86 cm (31,5–34 pouces)','80–86 cm (31,5–34 Zoll)'),'34.5–36.5 in (88–93 cm)':('88–93 cm (34,5–36,5 pouces)','88–93 cm (34,5–36,5 Zoll)'),'37–39 in (94–99 cm)':('94–99 cm (37–39 pouces)','94–99 cm (37–39 Zoll)'),'39.5–42 in (100–107 cm)':('100–107 cm (39,5–42 pouces)','100–107 cm (39,5–42 Zoll)'),'42.5–45.5 in (108–116 cm)':('108–116 cm (42,5–45,5 pouces)','108–116 cm (42,5–45,5 Zoll)'),
'Drying':('Séchage','Trocknen'),'Cotton':('Coton','Baumwolle'),'Bust':('Poitrine','Brust'),'Gentle':('Délicat','Schonend'),'Very soft':('Très doux','Sehr weich'),'Linen':('Lin','Leinen'),'Less':('Moins','Weniger'),'Softness':('Douceur','Weichheit'),'Durability':('Durabilité','Haltbarkeit'),'Fast':('Rapide','Schnell'),'Slower':('Plus lent','Langsamer'),'Ironing':('Repassage','Bügeln'),'Surface':('Surface','Oberfläche'),'Foot':('Pied','Fuß'),'Wash, inspect':('Laver, vérifier','Waschen, prüfen'),'Same as 34C':('Identique au 34C','Wie 34C'),'Pilling':('Boulochage','Pilling'),'Cooling':('Effet rafraîchissant','Kühlend'),'Excellent':('Excellent','Ausgezeichnet'),'Good':('Bon','Gut'),'Creases easily':('Se froisse facilement','Knittert leicht'),'Crisp, softens':('Ferme, s’assouplit','Fest, wird weicher'),'Soft from start':('Doux dès le départ','Von Anfang an weich'),'Very strong':('Très résistant','Sehr robust'),'Strong':('Résistant','Robust'),'Hot, damp':('Chaud et humide','Heiß und feucht'),'Texture':('Texture','Textur'),'Cold hand wash':('Lavage à la main à froid','Kalte Handwäsche'),'Cool inside out':('Fer doux sur l’envers','Kühl auf links bügeln'),'30-40°C gentle':('30–40 °C, cycle délicat','30–40 °C Schonwaschgang'),'Flat reshaped':('À plat après remise en forme','Flach trocknen, in Form ziehen'),'30-32 in':('30–32 pouces','30–32 Zoll'),'34.5–36.5 in':('34,5–36,5 pouces','34,5–36,5 Zoll'),'37–39 in':('37–39 pouces','37–39 Zoll'),'39.5–42 in':('39,5–42 pouces','39,5–42 Zoll'),'31.5–34 in':('31,5–34 pouces','31,5–34 Zoll'),'42.5–45.5 in':('42,5–45,5 pouces','42,5–45,5 Zoll'),'32.5–34 in':('32,5–34 pouces','32,5–34 Zoll'),'26 in labelled waist':('Tour de taille indiqué : 26 pouces','Bundweite laut Etikett: 26 Zoll'),'28 in labelled waist':('Tour de taille indiqué : 28 pouces','Bundweite laut Etikett: 28 Zoll'),'30 in labelled waist':('Tour de taille indiqué : 30 pouces','Bundweite laut Etikett: 30 Zoll'),'30 in inseam':('Entrejambe de 30 pouces','Innenbeinlänge 30 Zoll'),'32 in inseam':('Entrejambe de 32 pouces','Innenbeinlänge 32 Zoll'),'Jeans, standard hem':('Jean, ourlet standard','Jeans mit Standardsaum'),'Jeans, original hem':('Jean, ourlet d’origine','Jeans mit Originalsaum'),'Lined/cuffed trousers':('Pantalon doublé / à revers','Gefütterte Hose / Umschlag'),'M-L':('M–L','M–L'),'W26':('W26','W26'),'L30':('Entrejambe L30','Innenbein L30'),'L32':('Entrejambe L32','Innenbein L32'),'XS':('XS','XS'),'S':('S','S'),'M':('M','M'),'L':('L','L'),'XL':('XL','XL'),'XS–S':('XS–S','XS–S'),'S–M':('S–M','S–M'),'XS-S':('XS–S','XS–S'),'1X':('1X','1X'),'2X':('2X','2X'),'3X':('3X','3X'),'L range':('Fourchette L','Größenbereich L'),'XL range':('Fourchette XL','Größenbereich XL'),'EU (cm)':('EU (cm)','EU (cm)'),'Low–medium, inside out':('Doux à moyen, sur l’envers','Niedrige bis mittlere Stufe, auf links'),'Option':('Option','Option'),'Machine':('Machine','Maschine'),'Band':('Bande','Band'),'Simple':('Simple','Einfach'),'Diagonal':('En diagonale','Diagonal'),'Denim, gabardine':('Denim, gabardine','Denim, Gabardine'),'24.0-24.5 cm':('24,0–24,5 cm','24,0–24,5 cm'),'25.0-25.7 cm':('25,0–25,7 cm','25,0–25,7 cm'),'2 approx.':('Environ 2','Etwa 2'),'6 approx.':('Environ 6','Etwa 6'),'10 approx.':('Environ 10','Etwa 10'),'14 approx.':('Environ 14','Etwa 14'),'38 approx.':('Environ 38','Etwa 38'),'2–7 days':('2–7 jours','2–7 Tage'),'20–40 min':('20–40 min','20–40 Min.'),'30–60 min':('30–60 min','30–60 Min.'),'45–90 min':('45–90 min','45–90 Min.'),'14 in':('14 pouces','14 Zoll'),'16 in':('16 pouces','16 Zoll'),'18 in':('18 pouces','18 Zoll'),'20 in':('20 pouces','20 Zoll'),'24 in':('24 pouces','24 Zoll'),
'Delicate':('Délicat','Feinwäsche'),'Soft':('Doux','Weich'),'Merino':('Mérinos','Merino'),'30 in':('30 pouces','30 Zoll'),'32 in':('32 pouces','32 Zoll'),'34 in':('34 pouces','34 Zoll'),'28 in':('28 pouces','28 Zoll'),'Protein':('Protéine','Protein'),'System':('Système','System'),'Detail':('Détail','Detail'),'Band':('Tour de dos','Unterbrustband'),'Diagonal':('En diagonale','Schräg'),'3,000mm':('3 000 mm','3.000 mm'),'5,000mm':('5 000 mm','5.000 mm'),'10,000mm':('10 000 mm','10.000 mm'),'20,000mm':('20 000 mm','20.000 mm')
})
# Table cells of the six stain guides whose steps are written per page in build.py (DETAIL overrides).
TABLE_TERMS.update({
'Cold flush from the back':('Rincer à froid par l’envers','Kalt von der Rückseite ausspülen'),
'Liquid detergent, 10 min':('Lessive liquide, 10 min','Flüssigwaschmittel, 10 Min.'),
'Oxygen soak if a ring remains':('Trempage à l’oxygène actif si une auréole persiste','Sauerstoffbad, falls ein Rand bleibt'),
'Wash, air-dry and inspect':('Laver, sécher à l’air et vérifier','Waschen, lufttrocknen und prüfen'),
'Scrape off the sauce':('Retirer la sauce en raclant','Soße abschaben'),
'Dish soap, outside in':('Liquide vaisselle, du bord vers le centre','Spülmittel, von außen nach innen'),
'Wash, then dry in sunlight':('Laver, puis sécher au soleil','Waschen, dann in der Sonne trocknen'),
'Scrape, then dish soap':('Racler, puis liquide vaisselle','Abschaben, dann Spülmittel'),
'Dab alcohol on the yellow':('Tamponner le jaune à l’alcool','Gelbe Stelle mit Alkohol betupfen'),
'Oxygen soak if colourfast':('Trempage à l’oxygène actif si le tissu est grand teint','Sauerstoffbad, wenn farbecht'),
'Wash, dry in direct sun':('Laver, sécher en plein soleil','Waschen, in direkter Sonne trocknen'),
'Cold rinse from the back':('Rincer à froid par l’envers','Kalt von der Rückseite spülen'),
'White vinegar or lemon juice':('Vinaigre blanc ou jus de citron','Weißer Essig oder Zitronensaft'),
'Lemon juice and salt, or rust remover':('Jus de citron et sel, ou antirouille','Zitronensaft und Salz oder Rostentferner'),
'Leave until the mark fades':('Laisser agir jusqu’à ce que la tache pâlisse','Einwirken lassen, bis der Fleck verblasst'),
'Rinse very thoroughly':('Rincer très soigneusement','Sehr gründlich ausspülen'),
'Scrape off the wet excess':('Retirer l’excédent encore frais en raclant','Nasse Farbreste abschaben'),
'Emulsion: rinse with warm water and dish soap':('Peinture à l’eau : rincer à l’eau tiède avec du liquide vaisselle','Dispersionsfarbe: mit warmem Wasser und Spülmittel ausspülen'),
'Oil-based: dab white spirit from the back':('Peinture à l’huile : tamponner au white-spirit par l’envers','Ölfarbe: von der Rückseite mit Terpentinersatz betupfen'),
})
TABLE_TERMS.update({'W label':('Étiquette W','W-Angabe'),'Inches':('Pouces','Zoll'),'26 in':('26 pouces','26 Zoll'),'66 cm':('66 cm','66 cm'),'71 cm':('71 cm','71 cm'),'76 cm':('76 cm','76 cm'),'34 approx.':('Environ 34','Etwa 34'),'42 approx.':('Environ 42','Etwa 42')})
def esc(s): return html.escape(str(s))
def _sentences(s):
    text=html.unescape(re.sub(r'<[^>]+>','',str(s)))
    return [x for x in re.split(r'(?<=[.!?])\s+(?=[A-ZÀ-ÝÄÖÜ„«])',re.sub(r'\s+',' ',text).strip()) if x]
def meta_description(s,limit=155,extra=''):
    """Whole sentences of the answer up to the limit; if that stays short, add sentences from the explanation."""
    parts=_sentences(s)
    if not parts:return ''
    out=parts[0]
    if len(out)>limit:return out[:limit].rsplit(' ',1)[0].rstrip(' ,;:-')+'…'
    for x in parts[1:]:
        if len(out)+1+len(x)>limit:break
        out+=' '+x
    if len(out)<110:
        for x in _sentences(extra):
            if len(out)+1+len(x)<=limit:out+=' '+x
            if len(out)>=110:break
    return out
NAV_PATHS={'sizes':'Sizes','fabric-care':'Fabric care','stains':'Stains','alteration-costs':'Alteration costs'}
ACTIVE_BY_CLUSTER={'Sizes':'sizes','Fabric care':'fabric-care','Stains':'stains','Alteration costs':'alteration-costs'}
def alternate_links(slug,lang):
    slug=slug.strip('/')
    paths={'en':'/'+(slug+'/' if slug else ''),'fr':'/fr/'+(slug+'/' if slug else ''),'de':'/de/'+(slug+'/' if slug else ''),'x-default':'/'+(slug+'/' if slug else '')}
    return ''.join(f'<link rel="alternate" hreflang="{locale}" href="https://tenuesalacarte.com{path}">' for locale,path in paths.items())
def local_numbers(value,lang):
    """French and German number formats in every text value: decimal comma, and a space (fr) or dot (de) for thousands."""
    if isinstance(value,list): return [local_numbers(v,lang) for v in value]
    if isinstance(value,dict): return {k:(v if k=='slug' else local_numbers(v,lang)) for k,v in value.items()}
    if not isinstance(value,str): return value
    value=re.sub(r'(?<![\d.,])(\d{1,3}),(\d{3})(?![\d,])',(lambda m:m.group(1)+('\u00a0' if lang=='fr' else '.')+m.group(2)),value)
    value=re.sub(r'(?<![\d.,])(\d+)\.(\d{1,2})(?!\d|\.\d)',r'\1,\2',value)
    return re.sub(r'(\d)mm\b',r'\1 mm',value)
# Tall-size guide table. setdefault keeps any earlier translation of a shared term.
for _k,_v in {'Height it is cut for': ('Stature visée', 'Körpergröße'), 'From 5\'8"–5\'10" (172–178 cm), by retailer': ('À partir de 172–178 cm, selon l’enseigne', 'Ab 172–178 cm, je nach Händler'), 'About 5\'3"–5\'8" (160–172 cm)': ('Environ 160–172 cm', 'Etwa 160–172 cm'), 'Inside leg': ('Entrejambe', 'Innenbeinlänge'), '34–36 in (86–91 cm)': ('86–91 cm (34–36 pouces)', '86–91 cm (34–36 Zoll)'), '29–32 in (74–81 cm)': ('74–81 cm (29–32 pouces)', '74–81 cm (29–32 Zoll)'), 'Sleeves': ('Manches', 'Ärmel'), '1.5–5 cm longer': ('1,5 à 5 cm de plus', '1,5–5 cm länger'), 'Dresses and skirts': ('Robes et jupes', 'Kleider und Röcke'), '3–17 cm longer': ('3 à 17 cm de plus', '3–17 cm länger'), 'Trouser rise': ('Fourche du pantalon', 'Leibhöhe der Hose'), 'About 2 cm longer': ('Environ 2 cm de plus', 'Etwa 2 cm länger'), 'Width (bust, waist, hips)': ('Largeur (poitrine, taille, hanches)', 'Weite (Brust, Taille, Hüfte)'), 'Same as regular': ('Comme en standard', 'Wie Normalgröße'), 'Standard': ('Standard', 'Normal'), 'Feature': ('Critère', 'Merkmal'), 'Tall': ('Tall', 'Tall'), 'Regular': ('Standard', 'Normal')}.items(): TABLE_TERMS.setdefault(_k,_v)
# 200 gsm guide table.
for _k,_v in {'Weight class': ('Catégorie', 'Gewichtsklasse'), 'Real example': ('Exemple réel', 'Echtes Beispiel'), 'Standard T-shirt': ('T-shirt standard', 'Normales T-Shirt'), 'Heavy T-shirt': ('T-shirt lourd', 'Schweres T-Shirt'), 'Sweatshirt or hoodie': ('Sweat ou hoodie', 'Sweatshirt oder Hoodie'), 'Asket linen shirt, 126 gsm': ('Chemise en lin Asket, 126 g/m²', 'Leinenhemd von Asket, 126 g/m²'), "Asket women's T-shirt, 180 gsm": ('T-shirt femme Asket, 180 g/m²', 'Damen-T-Shirt von Asket, 180 g/m²'), 'Asket long-sleeve T-shirt, 200 gsm': ('T-shirt manches longues Asket, 200 g/m²', 'Langarmshirt von Asket, 200 g/m²'), 'Trigema Heavy Oversized T-shirt, 230 g/m²': ('T-shirt Heavy Oversized Trigema, 230 g/m²', 'Heavy Oversized T-Shirt von Trigema, 230 g/m²'), 'Stanley/Stella Stella Ida zip hoodie, 300 gsm': ('Hoodie zippé Stella Ida de Stanley/Stella, 300 g/m²', 'Zip-Hoodie Stella Ida von Stanley/Stella, 300 g/m²'), 'GSM': ('g/m²', 'g/m²')}.items(): TABLE_TERMS.setdefault(_k,_v)
def translate_table(table,lang):
    def cell(match):
        value=html.unescape(match.group(2))
        translated=TABLE_TERMS.get(value,(None,None))[0 if lang=='fr' else 1]
        if translated is None:return match.group(0)
        return match.group(1)+esc(translated)+match.group(3)
    table=re.sub(r'(<t[hd]\b[^>]*>)(.*?)(</t[hd]>)',cell,table,flags=re.S)
    # European readers measure in centimetres: inch-only rows get cm first, with the inches kept in brackets.
    unit='pouces' if lang=='fr' else 'Zoll'
    table=re.sub(r'(>\d+(?:[.,]\d+)?) in(</td>)',r'\1 '+unit+r'\2',table)
    def to_cm(m):
        lo,hi=m.group(1),m.group(2)
        cm=lambda v: str(round(float(v.replace(',','.'))*2.54))
        return (cm(lo)+('–'+cm(hi) if hi else ''))+' cm ('+m.group(0)+')'
    def row(m):
        if ' cm' in m.group(0): return m.group(0)
        return re.sub(r'(\d+(?:,\d+)?)(?:–(\d+(?:,\d+)?))? (?:pouces|Zoll)',to_cm,m.group(0))
    return local_numbers(re.sub(r'<tr.*?</tr>',row,table,flags=re.S),lang)
def header_html(lang,slug='',active='',labels=None): return chrome.header(lang,slug,active)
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
HUB_CTA={'fabric-care':('laundry-care-symbols-chart',{'fr':'Lire une étiquette d’entretien','de':'Pflegeetikett lesen'}),
'stains':('stain-removal-chart',{'fr':'Trouver ma tache','de':'Meinen Fleck finden'}),
'alteration-costs':('clothing-alteration-price-list',{'fr':'Voir la grille de prix','de':'Preisliste ansehen'})}
EURO_HEAD={'fr':'Fourchette France','de':'Spanne Deutschland'}
# Published shop price lists shown as examples under the euro ranges; each was opened and read on 18 Dec 2026.
EURO_SOURCES={
'fr':[('Ministère de la Couture, Lyon — tarifs retouches et réparations','https://ministeredelacouture.com/fr/retouches-et-reparations/'),
('Tellement Couture, Isère — tarifs','https://www.tellementcouture.fr/tarifs'),
('Chakraa, Montigny-le-Bretonneux — tarifs','https://www.chakraa.fr/pages/tarif'),
('DafdePique, Clamart — tarifs retouches (en vigueur au 1er septembre 2026)','https://www.dafdepique.fr/pages/tarifs-retouches-et-confection'),
('La Retoucherie Chaumoise — nos tarifs','https://www.laretoucheriechaumoise.fr/nos-tarifs/')],
'de':[('wiederjut, Berlin und Brandenburg — Preisliste (Stand November 2026)','https://wiederjut.com/de/leistungen/preisliste'),
('KS Atelier, Oelsnitz/Vogtland — Preise','https://k-s-atelier.de/preise.html'),
('Änderungsschneiderei Bosporus — Preisliste 2026 (PDF)','https://www.schneiderei-bosporus.de/cache/assets/file-96813-20390b022f05463be372c6b4e876ce2a.pdf'),
('Änderungsschneiderei Brigitte — Preisliste (PDF)','https://www.aenderungsschneidereibrigitte.net/_downloads/c1b8e62f630a0409e4b4b0e1a0f013a2')],
}
EURO_NOTE={
'fr':'Prix en euros : relevés en décembre 2026 sur les grilles tarifaires publiques de 22 ateliers de retouche en France (moitié centrale des prix observés). Les fournitures, comme la fermeture éclair, sont souvent en supplément. * Moins de six ateliers : valeur indicative.',
'de':'Euro-Preise: Auswertung veröffentlichter Preislisten von 18 Änderungsschneidereien in Deutschland, Stand Dezember 2026 (mittlere Hälfte der beobachteten Preise). Material wie der Reißverschluss kommt oft hinzu. * Weniger als sechs Betriebe: Richtwert.',
}
EURO_NOTE_BRIDESMAID={
'fr':' Aucun atelier ne publie de tarif propre aux robes de demoiselle d’honneur : la ligne « ourlet » reprend la fourchette des robes de soirée, le reste se fait sur devis.',
'de':' Keine Schneiderei veröffentlicht eigene Preise für Brautjungfernkleider: Die Zeile „Saum“ zeigt die Spanne für Abendkleider, alles Weitere nach Angebot.',
}
EURO_NOTE_FORMAL={
'fr':' La ligne « habillé » correspond à l’ourlet simple d’une robe de soirée ; les robes perlées ou à plusieurs épaisseurs de tulle se font sur devis.',
'de':' Die Zeile „Festlich“ entspricht dem einfachen Saum eines Abendkleids; Kleider mit Perlen oder mehreren Tülllagen nach Angebot.',
}
def add_euro(table,slug,lang):
    """Insert the local euro column right after the job column; returns (table, note)."""
    prices=EURO_PRICES[lang]
    if slug=='hem-pants-at-home-vs-tailor':
        # Only the tailor row has local data: its cost cell is the plain trouser hem.
        rows=re.findall(r'<tr.*?</tr>',table,flags=re.S)
        last=re.sub(r'(<td>.*?</td>)<td>.*?</td>',lambda m:m.group(1)+'<td>'+prices[1]+'</td>',rows[-1],count=1,flags=re.S)
        return table.replace(rows[-1],last),EURO_NOTE[lang]
    keys=EURO_ROWS.get(slug)
    if not keys: return table,''
    rows=re.findall(r'<tr.*?</tr>',table,flags=re.S)
    if len(rows)!=len(keys)+1: raise SystemExit(f'Euro rows out of step with the table of {slug}')
    out=[re.sub(r'(</th>)',r'\1<th>'+EURO_HEAD[lang]+'</th>',rows[0],count=1)]
    for row,key in zip(rows[1:],keys):
        out.append(re.sub(r'(</td>)',lambda m:m.group(1)+'<td>'+prices[key]+'</td>',row,count=1))
    return '<table>'+''.join(out)+'</table>',EURO_NOTE[lang]+(EURO_NOTE_BRIDESMAID[lang] if slug.startswith('bridesmaid') else '')+(EURO_NOTE_FORMAL[lang] if slug=='cost-to-hem-a-dress' else '')
# Layout strings that mirror the English templates in build.py, so every language renders the same page structure.
UI['fr'].update(eyebrow='La mode pratique, montrée plutôt que racontée',cta='Convertir ma taille ↗',count='guides visuels',guides='Guides',start='Commencez par la pièce.',trust='Confiance',guide_label='Guide',e_table='Le tableau visuel',e_method='Méthode',e_deep='En détail',e_sources='Sources',e_faq='FAQ',e_next='À lire ensuite')
UI['de'].update(eyebrow='Praktische Mode, gezeigt statt nur erklärt',cta='Meine Größe umrechnen ↗',count='visuelle Ratgeber',guides='Ratgeber',start='Beginne mit dem Kleidungsstück.',trust='Vertrauen',guide_label='Ratgeber',e_table='Die Tabelle',e_method='Methode',e_deep='Im Detail',e_sources='Quellen',e_faq='FAQ',e_next='Weiterlesen')
GUIDES=json.loads((ROOT/'guides.json').read_text())
PAGE={p['slug']:p for p in pages}
UI['fr'].update(e_cross='À voir aussi',h_cross='Dans les autres rubriques')
UI['de'].update(e_cross='Auch interessant',h_cross='Aus anderen Rubriken')
UI['fr'].update(note_table='Les fourchettes sont de vraies fourchettes : marques, conventions et construction du vêtement varient. La ligne surlignée est le point de repère de ce guide.',e_decision='Règle de décision',h_decision='Vous hésitez entre deux options ?',h_mistakes='Les erreurs qui gâchent tout',e_diagram='Schéma',e_summary='Résumé visuel',h_summary='Tout le guide en une ligne',e_why='L’explication complète',h_why='Pourquoi ça marche',e_check='Avant de commencer',h_check='Liste de contrôle',method_note='Note de méthode : fourchettes et réglages vérifiés le 13 déc. 2026 d’après des tableaux publiés, des normes d’entretien et des grilles tarifaires de retoucheurs. L’étiquette et un devis détaillé priment sur les conseils généraux.',e_kit='Le kit',h_kit='Les outils utiles',affiliate='Transparence affiliation : les liens vers des catégories de produits peuvent nous rapporter une commission, sans coût supplémentaire pour vous. La réponse ci-dessus ne dépend jamais d’un achat.',kit_btn='Voir le kit ↗')
UI['de'].update(note_table='Die Spannen sind ehrliche Spannen: Marken, Konventionen und Verarbeitung variieren. Die hervorgehobene Zeile ist der Bezugspunkt dieses Ratgebers.',e_decision='Entscheidungsregel',h_decision='Zwischen zwei Möglichkeiten?',h_mistakes='Fehler, die alles verderben',e_diagram='Diagramm',e_summary='Visuelle Zusammenfassung',h_summary='Der ganze Ratgeber in einer Zeile',e_why='Die ausführliche Erklärung',h_why='Warum das funktioniert',e_check='Bevor du anfängst',h_check='Checkliste',method_note='Hinweis zur Methode: Spannen und Einstellungen wurden am 13. Dez. 2026 anhand veröffentlichter Tabellen, Pflegenormen und Preislisten von Änderungsschneidereien geprüft. Etikett und Einzelangebot gehen allgemeinen Ratschlägen vor.',e_kit='Die Ausstattung',h_kit='Hilfreiche Werkzeuge',affiliate='Affiliate-Offenlegung: Links zu Produktkategorien können uns eine Provision einbringen, ohne Mehrkosten für dich. Die Antwort oben hängt nie von einem Kauf ab.',kit_btn='Zur Ausstattung ↗')
# Kit sentence of each English guide -> (French, German)
KIT={
"Iron-on hem tape, fabric scissors, pins, tailor's chalk and a pressing cloth.":('Ruban thermocollant pour ourlets, ciseaux de couture, épingles, craie tailleur et pattemouille.','Saumband zum Aufbügeln, Stoffschere, Stecknadeln, Schneiderkreide und ein Bügeltuch.'),
"Mesh wash bag, enzyme-free delicates detergent, flat drying rack and a clothes steamer.":('Filet de lavage, lessive pour textiles délicats sans enzymes, séchoir à plat et défroisseur vapeur.','Wäschenetz, enzymfreies Feinwaschmittel, Liegetrockner und ein Dampfglätter.'),
"Oxygen bleach, enzyme pre-treater, soft brush, white cloths and mesh wash bags.":('Blanchissant à l’oxygène actif, détachant enzymatique, brosse douce, chiffons blancs et filets de lavage.','Sauerstoffbleiche, enzymhaltiger Vorbehandler, weiche Bürste, weiße Tücher und Wäschenetze.'),
"Soft tape measure, mesh wash bag and a basic repair kit cover most jobs in this guide.":('Un mètre ruban souple, un filet de lavage et un petit kit de couture suffisent pour la plupart des gestes de ce guide.','Ein flexibles Maßband, ein Wäschenetz und ein einfaches Nähset reichen für die meisten Schritte dieses Ratgebers.'),
"Soft tape measure, tailor's chalk, fabric scissors, seam ripper and iron-on hem tape for DIY jobs.":('Mètre ruban souple, craie tailleur, ciseaux de couture, découd-vite et ruban thermocollant pour les retouches maison.','Flexibles Maßband, Schneiderkreide, Stoffschere, Nahttrenner und Saumband zum Aufbügeln für Änderungen in Eigenregie.'),
}
# Visible strings of the interactive converters -> (French, German). Script logic and option values stay untouched.
CALC_TERMS={
'Enter bust, waist and hips in cm. We match the largest measurement, then translate it — measurement-first, like the best size finders, with honest ranges.':('Saisissez votre tour de poitrine, de taille et de hanches en cm. Nous partons de la mesure la plus grande, puis nous la convertissons : les mesures d’abord, avec des fourchettes réalistes.','Gib Brust-, Taillen- und Hüftumfang in cm ein. Wir gehen vom größten Maß aus und rechnen es um – Maße zuerst, mit ehrlichen Spannen.'),
'Slim fit: stay with this size for stretch, consider one down only in oversized cuts.':('Coupe ajustée : gardez cette taille pour les matières extensibles ; ne prenez la taille en dessous que pour les coupes oversize.','Schmale Passform: Bleib bei dehnbaren Stoffen bei dieser Größe; eine Nummer kleiner nur bei Oversize-Schnitten.'),
'Loose fit: consider the next size up in structured garments.':('Coupe ample : envisagez la taille au-dessus pour les vêtements structurés.','Lockere Passform: Bei strukturierten Kleidungsstücken die nächstgrößere Größe erwägen.'),
'Regular fit: start here; structured garments may need the next size up.':('Coupe classique : commencez ici ; les vêtements structurés peuvent demander la taille au-dessus.','Normale Passform: Beginne hier; strukturierte Kleidungsstücke brauchen eventuell die nächstgrößere Größe.'),
'EU clothing size to US/UK, using the table above. Measurements still decide fit.':('Taille de vêtement EU vers US/UK, d’après le tableau ci-dessus. Ce sont toujours les mesures qui décident.','EU-Konfektionsgröße in US/UK, nach der Tabelle oben. Über die Passform entscheiden weiterhin die Maße.'),
'Enter garment complexity in the price list; ranges, never single prices.':('Tenez compte de la complexité du vêtement dans la grille tarifaire : des fourchettes, jamais un prix unique.','Berücksichtige die Komplexität des Kleidungsstücks in der Preisliste: Spannen, nie Einzelpreise.'),
'Budget range: see table above':('Fourchette de budget : voir le tableau ci-dessus','Budgetspanne: siehe Tabelle oben'),
'Enter your bust, waist and hips. Each measurement lights up its cell in the chart; your size is the largest of the three.':('Saisissez votre tour de poitrine, de taille et de hanches. Chaque mesure éclaire sa case dans le tableau ; votre taille est la plus grande des trois.','Gib Brust-, Taillen- und Hüftumfang ein. Jedes Maß hebt sein Feld in der Tabelle hervor; deine Größe ist die größte der drei.'),
'Your measurements fall in different sizes: the largest one decides.':('Vos mesures tombent dans des tailles différentes : c’est la plus grande qui décide.','Deine Maße liegen in verschiedenen Größen: Die größte entscheidet.'),
"Above this chart: look for the brand's extended sizes.":('Au-delà de ce tableau : regardez les grandes tailles de la marque.','Oberhalb dieser Tabelle: Schau nach den erweiterten Größen der Marke.'),
'<th>Size</th>':('<th>Taille</th>','<th>Größe</th>'),'<th>Bust</th>':('<th>Poitrine</th>','<th>Brust</th>'),'<th>Waist</th>':('<th>Tour de taille</th>','<th>Taille</th>'),'<th>Hips</th>':('<th>Hanches</th>','<th>Hüfte</th>'),
'<span>Bust</span>':('<span>Poitrine</span>','<span>Brust</span>'),'<span>Waist</span>':('<span>Tour de taille</span>','<span>Taille</span>'),'<span>Hips</span>':('<span>Hanches</span>','<span>Hüfte</span>'),
'aria-pressed="false">in</button>':('aria-pressed="false">pouces</button>','aria-pressed="false">Zoll</button>'),
'<label class="sf-fit">Fit ':('<label class="sf-fit">Coupe ','<label class="sf-fit">Passform '),
'Find your size from measurements':('Trouvez votre taille à partir de vos mesures','Finde deine Größe anhand deiner Maße'),
'Find your shoe size from your foot length':('Trouvez votre pointure à partir de la longueur de votre pied','Finde deine Schuhgröße anhand deiner Fußlänge'),
'Enter your foot length, from the heel to the longest toe. The chart lights up the matching row.':('Saisissez la longueur de votre pied, du talon à l’orteil le plus long. Le tableau éclaire la ligne correspondante.','Gib deine Fußlänge ein, von der Ferse bis zur längsten Zehe. Die Tabelle hebt die passende Zeile hervor.'),
'Use the centimetre range first; a closed toe may need the larger size.':('Fiez-vous d’abord à la fourchette en centimètres ; un bout fermé peut demander la pointure au-dessus.','Richte dich zuerst nach der Zentimeterspanne; ein geschlossener Schuh kann die größere Größe erfordern.'),
'Wide foot: take the larger size or choose a wide fit.':('Pied large : prenez la pointure au-dessus ou choisissez une largeur confort.','Breiter Fuß: Nimm die größere Größe oder wähle eine weite Passform.'),
'<th>US women</th>':('<th>Pointure US femme</th>','<th>US-Damenschuhgröße</th>'),'<th>Foot length</th>':('<th>Longueur du pied</th>','<th>Fußlänge</th>'),'<span>Foot length</span>':('<span>Longueur du pied</span>','<span>Fußlänge</span>'),
'<label class="sf-fit">Foot width ':('<label class="sf-fit">Largeur du pied ','<label class="sf-fit">Fußbreite '),
'<option value="r" selected>Regular</option>':('<option value="r" selected>Normale</option>','<option value="r" selected>Normal</option>'),'<option value="w">Wide</option>':('<option value="w">Large</option>','<option value="w">Breit</option>'),
'This chart covers EU 35 to 42.':('Ce tableau couvre les pointures EU 35 à 42.','Diese Tabelle deckt EU 35 bis 42 ab.'),
'Foot centimetres decide half sizes.':('La longueur du pied en centimètres départage les demi-pointures.','Die Fußlänge in Zentimetern entscheidet über halbe Größen.'),
'EU/ISO size is circumference in mm.':('La taille EU/ISO correspond à la circonférence en mm.','Die EU/ISO-Größe ist der Umfang in mm.'),
'Compare within the same garment type.':('Comparez au sein d’un même type de vêtement.','Vergleiche innerhalb derselben Kleidungsart.'),
'Momme is weight, not quality grade.':('Le momme indique un poids, pas un niveau de qualité.','Momme ist ein Gewicht, keine Qualitätsstufe.'),
'12 oz is the classic year-round weight.':('12 oz est le poids classique, portable toute l’année.','12 oz ist das klassische Ganzjahresgewicht.'),
' mm diameter, ':(' mm de diamètre, ',' mm Durchmesser, '),
' mm around':(' mm de circonférence',' mm Umfang'),
' oz denim ':(' oz (denim) ',' oz Denim '),
'>Interactive tool<':('>Outil interactif<','>Interaktives Tool<'),
'>Size finder<':('>Trouver ma taille<','>Größenfinder<'),
'>Convert it<':('>Convertir<','>Umrechnen<'),
'>Try it<':('>Essayez<','>Ausprobieren<'),
'>Convert a bra size<':('>Convertir une taille de soutien-gorge<','>Eine BH-Größe umrechnen<'),'<label>Band ':('<label>Tour de dos ','<label>Unterbrustband '),'<label>Cup ':('<label>Bonnet ','<label>Cup '),'const T="Sister sizes"':('const T="Tailles équivalentes "','const T="Schwestergrößen"'),'UK and US bands share a number; EU bands are the underbust in cm and French bands are EU + 15. From D upward the cup letters differ by country.':('Les tours de dos UK et US portent le même chiffre ; le tour de dos EU est le dessous de poitrine en cm, et le français vaut EU + 15. À partir du D, les lettres de bonnet changent selon le pays.','UK- und US-Bänder tragen dieselbe Zahl; das EU-Band ist der Unterbrustumfang in cm, das französische EU + 15. Ab D unterscheiden sich die Cup-Buchstaben je nach Land.'),'>Convert a size<':('>Convertir une taille<','>Eine Größe umrechnen<'),
'UK is US + 4, EU and FR are US + 32, and IT is EU + 4. Measurements still decide fit.':('UK = US + 4, EU et FR = US + 32, IT = EU + 4. Ce sont toujours les mesures qui décident.','UK = US + 4, EU und FR = US + 32, IT = EU + 4. Über die Passform entscheiden weiterhin die Maße.'),
'>Which 38 is on your label?<':('>Quel 38 figure sur votre étiquette ?<','>Welche 38 steht auf deinem Etikett?<'),
'<label>Label country ':('<label>Pays de l’étiquette ','<label>Land des Etiketts '),
'<label>Size on the label ':('<label>Taille sur l’étiquette ','<label>Größe auf dem Etikett '),
'Italian labels run two sizes above EU. French labels usually carry the EU number. Measurements follow the EN 13402 dress sizes.':('Les étiquettes italiennes taillent deux crans au-dessus du EU. Les étiquettes françaises portent généralement le chiffre EU. Les mensurations suivent les tailles de robe de la norme EN 13402.','Italienische Etiketten liegen zwei Größen über EU. Französische Etiketten tragen meist die EU-Zahl. Die Maße folgen den Kleidergrößen der Norm EN 13402.'),
'T={b:"Bust",w:"waist",h:"hips"}':('T={b:"Poitrine",w:"taille",h:"hanches"}','T={b:"Brust",w:"Taille",h:"Hüfte"}'),
'>Which letter is your number?<':('>À quelle lettre correspond votre taille ?<','>Welcher Buchstabe passt zu deiner Zahl?<'),
'<label>Size system ':('<label>Système de tailles ','<label>Größensystem '),
'<label>Size number ':('<label>Taille en chiffres ','<label>Zahlengröße '),
"Based on the chart on this page. A brand's own chart can move a size by one letter.":('D’après le tableau de cette page. Le guide des tailles d’une marque peut décaler une taille d’une lettre.','Nach der Tabelle auf dieser Seite. Die Größentabelle einer Marke kann eine Größe um einen Buchstaben verschieben.'),
'<label>Value ':('<label>Valeur ','<label>Wert '),
'<label>Bust cm ':('<label>Poitrine (cm) ','<label>Brust (cm) '),
'<label>Waist cm ':('<label>Taille (cm) ','<label>Taille (cm) '),
'<label>Hips cm ':('<label>Hanches (cm) ','<label>Hüfte (cm) '),
'<label>Fit ':('<label>Coupe ','<label>Passform '),
'<option>Slim</option>':('<option value="Slim">Ajustée</option>','<option value="Slim">Schmal</option>'),
'<option selected>Regular</option>':('<option value="Regular" selected>Classique</option>','<option value="Regular" selected>Normal</option>'),
'<option>Loose</option>':('<option value="Loose">Ample</option>','<option value="Loose">Locker</option>'),
}
HUB_IMG={'':'dresses.webp','sizes':'measuring.webp','fabric-care':'knitwear.webp','stains':'laundry.webp','alteration-costs':'tailor.webp','tools':'tailor.webp'}
# Each guide keeps the image chosen for its English page.
IMG={p['slug']:re.search(r'heroimg"><img src="\.\./assets/([^"]+)"',(ROOT/p['slug']/'index.html').read_text()).group(1) for p in pages}
# The Tools page kit, grouped by job: (group, hub, link label, [(item, use)]). Mirrors KIT_GROUPS in build.py.
TOOLKIT={
'fr':dict(eyebrow='Le kit',heading='Ce qu’il faut pour chaque geste',note='Des catégories seulement, aucune marque. Chaque guide est complet sans rien acheter.',groups=[
('Mesurer','sizes','Guides des tailles',[('Mètre ruban souple','mesures du corps et du vêtement, en centimètres'),('Craie tailleur','marque la ligne d’ourlet ou de couture avant de couper')]),
('Laver','fabric-care','Guides d’entretien',[('Filet de lavage','protège les mailles et les textiles délicats en machine'),('Lessive pour délicats sans enzymes','pour la laine et la soie, que les enzymes abîment'),('Séchoir à plat','sèche les mailles sans les déformer'),('Défroisseur vapeur','efface les plis sans écraser le tissu')]),
('Détacher','stains','Guides de détachage',[('Blanchissant à l’oxygène actif','trempage contre les taches de tanin et de colorant sur tissu grand teint'),('Détachant enzymatique','pour les taches de protéines comme le sang et l’herbe ; jamais sur la laine ni la soie'),('Brosse douce','fait pénétrer le produit et décolle les résidus secs'),('Chiffons blancs','tamponnent sans transférer de couleur')]),
('Ourlets et réparations','alteration-costs','Guides des retouches',[('Ciseaux de couture','une coupe nette qui n’effiloche pas le bord'),('Découd-vite','défait un ourlet ou une couture sans couper le tissu'),('Épingles','tiennent l’ourlet à la bonne longueur le temps de vérifier'),('Ruban thermocollant pour ourlets','un ourlet sans couture pour les pantalons droits non doublés'),('Pattemouille','évite que le fer ne lustre le tissu')]),
]),
'de':dict(eyebrow='Die Ausstattung',heading='Was jede Aufgabe braucht',note='Nur Kategorien, keine Marken. Jeder Ratgeber ist vollständig, ohne dass du etwas kaufen musst.',groups=[
('Messen','sizes','Größen-Ratgeber',[('Flexibles Maßband','Körper- und Kleidungsmaße in Zentimetern'),('Schneiderkreide','markiert Saum- oder Nahtlinie vor dem Zuschneiden')]),
('Waschen','fabric-care','Pflege-Ratgeber',[('Wäschenetz','schützt Strick und Feines in der Maschine'),('Enzymfreies Feinwaschmittel','für Wolle und Seide, die von Enzymen angegriffen werden'),('Liegetrockner','trocknet Strick, ohne ihn zu verziehen'),('Dampfglätter','glättet Falten, ohne den Stoff zu pressen')]),
('Flecken','stains','Flecken-Ratgeber',[('Sauerstoffbleiche','Einweichen gegen Gerbstoff- und Farbflecken auf farbechtem Stoff'),('Enzymhaltiger Vorbehandler','für Eiweißflecken wie Blut und Gras; nie auf Wolle oder Seide'),('Weiche Bürste','arbeitet das Mittel ein und löst getrocknete Reste'),('Weiße Tücher','tupfen ab, ohne Farbe zu übertragen')]),
('Säume und Reparaturen','alteration-costs','Änderungs-Ratgeber',[('Stoffschere','ein sauberer Schnitt, der die Kante nicht ausfranst'),('Nahttrenner','öffnet Saum oder Naht, ohne den Stoff zu schneiden'),('Stecknadeln','halten den Saum auf der richtigen Länge, während du prüfst'),('Saumband zum Aufbügeln','ein Saum ohne Nähen für gerade, ungefütterte Hosen'),('Bügeltuch','verhindert Glanzstellen durch das Bügeleisen')]),
]),
}
def eyebrow(text): return f'<span class="mono" style="color:var(--accent)">{esc(text)}</span>'
STAIN_H={'fr':dict(steps_tail=', étape par étape ?',steps_chart='Comment traiter une tache, étape par étape ?',h_decision='Quels tissus demandent une autre méthode ?',h_mistakes='Quelles erreurs rendent la tache définitive ?',h_why='Pourquoi cette méthode fonctionne-t-elle ?',h_check='De quoi avez-vous besoin avant de commencer ?',mis_lead='Erreurs à éviter : '),
 'de':dict(steps_chart='Wie behandelt man einen Fleck, Schritt für Schritt?',h_decision='Welche Stoffe brauchen eine andere Methode?',h_mistakes='Welche Fehler machen den Fleck dauerhaft?',h_why='Warum funktioniert diese Methode?',h_check='Was brauchst du, bevor du anfängst?',mis_lead='Diese Fehler solltest du vermeiden: ')}
DE_ARTICLE={'how-to-remove-grease-stain':'einen ','how-to-remove-red-wine-stain':'einen '}
FABRIC_H={'fr':dict(wash_tail=', étape par étape ?',vs='Comment choisir ?',number='Comment utiliser ce chiffre au moment d’acheter ?',whatis='Comment reconnaître et entretenir ce tissu ?',
  symbols='Comment lire une étiquette d’entretien, étape par étape ?',chart='Comment laver ses vêtements sans risque, étape par étape ?',
  h_decision='Dans quels cas le conseil change-t-il ?',h_mistakes='Quelles erreurs éviter ?',h_why='Quelle est l’explication ?',h_check='Que vérifier d’abord ?',mis_lead='Erreurs à éviter : '),
 'de':dict(vs='Wie entscheidest du dich?',number='Wie nutzt du diese Zahl beim Kauf?',whatis='Wie erkennst und pflegst du diesen Stoff?',
  symbols='Wie liest man ein Pflegeetikett, Schritt für Schritt?',chart='Wie wäscht man Kleidung sicher, Schritt für Schritt?',
  h_decision='Wann gilt etwas anderes?',h_mistakes='Welche Fehler solltest du vermeiden?',h_why='Was ist die Erklärung?',h_check='Was solltest du zuerst prüfen?',mis_lead='Diese Fehler solltest du vermeiden: ')}
COST_H={'fr':{'tailor':'Que faire chez le retoucheur, étape par étape ?','hem-pants-at-home-vs-tailor':'Comment faire un ourlet de pantalon à la maison, étape par étape ?','clothing-alteration-price-list':'Comment estimer votre prix, étape par étape ?',
  'h_decision':'Dans quels cas le prix ou le conseil change-t-il ?','h_mistakes':'Quelles erreurs éviter ?','h_why':'Qu’est-ce qui explique le prix ?','h_check':'Que faut-il apporter ou décider avant ?','mis_lead':'Erreurs à éviter : '},
 'de':{'tailor':'Wie gehst du in der Änderungsschneiderei vor, Schritt für Schritt?','hem-pants-at-home-vs-tailor':'Wie säumt man eine Hose zu Hause, Schritt für Schritt?','clothing-alteration-price-list':'Wie schätzt du deinen Preis, Schritt für Schritt?',
  'h_decision':'Wann ändert sich der Preis oder der Rat?','h_mistakes':'Welche Fehler solltest du vermeiden?','h_why':'Was erklärt den Preis?','h_check':'Was solltest du vorher mitbringen oder entscheiden?','mis_lead':'Diese Fehler solltest du vermeiden: '}}
SIZE_H={'fr':{'find':'Comment trouver votre taille, étape par étape ?','how-to-measure-bust-waist-hips':'Comment mesurer la poitrine, la taille et les hanches, étape par étape ?','necklace-length-18-inches':'Comment choisir la bonne longueur, étape par étape ?',
  'h_decision':'Dans quels cas faut-il choisir autrement ?','h_mistakes':'Quelles erreurs éviter ?','h_why':'Quelle est l’explication ?','h_check':'Que vérifier avant d’acheter ?','mis_lead':'Erreurs à éviter : '},
 'de':{'find':'Wie findest du deine Größe, Schritt für Schritt?','how-to-measure-bust-waist-hips':'Wie misst du Brust, Taille und Hüfte, Schritt für Schritt?','necklace-length-18-inches':'Wie wählst du die richtige Länge, Schritt für Schritt?',
  'h_decision':'Wann solltest du anders wählen?','h_mistakes':'Welche Fehler solltest du vermeiden?','h_why':'Was ist die Erklärung?','h_check':'Was solltest du vor dem Kauf prüfen?','mis_lead':'Diese Fehler solltest du vermeiden: '}}
def stain_headings(lang,p,title,ui):
    """Question headings for stain and fabric care guides; other sections keep the shared labels."""
    h=dict(method=ui['method'],h_decision=ui['h_decision'],h_mistakes=ui['h_mistakes'],h_why=ui['h_why'],h_check=ui['h_check'],mis_lead='')
    if p['cluster']=='Stains':
        k=STAIN_H[lang]; h.update({x:k[x] for x in ('h_decision','h_mistakes','h_why','h_check','mis_lead')})
        if lang=='fr': h['method']=title+k['steps_tail'] if title.startswith('Comment ') else k['steps_chart']
        else: h['method']='Wie entfernt man '+DE_ARTICLE.get(p['slug'],'')+title[:-len(' entfernen')]+', Schritt für Schritt?' if title.endswith(' entfernen') else k['steps_chart']
    elif p['cluster']=='Fabric care':
        k=FABRIC_H[lang]; h.update({x:k[x] for x in ('h_decision','h_mistakes','h_why','h_check','mis_lead')}); s=p['slug']
        if s.startswith('how-to-wash-'): h['method']=(title+k['wash_tail']) if lang=='fr' else 'Wie wäscht man '+title[:-len(' waschen')]+', Schritt für Schritt?'
        elif '-vs-' in s: h['method']=k['vs']
        elif s=='laundry-care-symbols-chart': h['method']=k['symbols']
        elif s=='fabric-care-chart': h['method']=k['chart']
        else: h['method']=k['whatis'] if s.startswith('what-is-') else k['number']
    elif p['cluster']=='Alteration costs':
        k=COST_H[lang]; h.update({x:k[x] for x in ('h_decision','h_mistakes','h_why','h_check','mis_lead')})
        h['method']=k.get(p['slug'],k['tailor'])
    elif p['cluster']=='Sizes':
        k=SIZE_H[lang]; h.update({x:k[x] for x in ('h_decision','h_mistakes','h_why','h_check','mis_lead')})
        h['method']=k.get(p['slug'],k['find'])
    return h
def lead(lang,prefix,text):
    if not prefix:return text
    return prefix+(text if lang=='de' else text[0].lower()+text[1:])
for lang in ('fr','de'):
    trans={x['slug']:local_numbers(x,lang) for x in json.loads((ROOT/f'{lang}.json').read_text())}
    ui=UI[lang]
    # Guides carry a one-line trust note linking to the standards page, not the full paragraph on every page.
    ui['srcnote']={'fr':'Dernière vérification : 13 déc. 2026','de':'Zuletzt geprüft: 13. Dez. 2026'}[lang]+f' · <a href="../editorial-standards/" style="text-decoration:underline">{esc(dict((a,b) for a,b,_ in TRUST[lang])["editorial-standards"])}</a>'
    nav_labels={path:ui['clusters'][cluster] for path,cluster in NAV_PATHS.items()}
    def cluster_name(p): return ui['clusters'].get(p['cluster'],p['cluster'])
    counts={h:sum(p['cluster']==chrome.CLUSTER_OF[h] for p in pages) for h in chrome.HUBS}
    def footer_html(slug=''): return chrome.footer(lang,counts,slug)
    chrome.write_index(ROOT/f'search-{lang}.json',[[trans[p['slug']]['title'],f'/{lang}/{p["slug"]}/',chrome.S[lang]['nav'][chrome.HUBS.index(ACTIVE_BY_CLUSTER[p['cluster']])],p['slug'].replace('-',' ')+' '+re.sub('<[^>]+>','',trans[p['slug']]['quick'])] for p in pages])
    def card(p,prefix,assets,text=True):
        t=trans[p['slug']]
        body=f'<p>{esc(t["quick"])}</p>' if text else ''
        return f'<article class="card"><div class="ph"><img src="{assets}{IMG[p["slug"]]}" alt="{esc(t["title"])}"></div><div class="body"><span class="mono">{esc(cluster_name(p))}</span><h3><a href="{prefix}{p["slug"]}/">{esc(t["title"])}</a></h3>{body}</div></article>'
    # home + hubs + tools: same hero and image cards as the English listing pages
    hubs=[('',ui['home_title'],ui['home_intro'],pages[:12]),('tools',ui['tools'],ui['tools_desc'],pages[::7][:6])]
    hubs+=[(hub,ui['clusters'][cluster],ui['hub_intro'][hub],[p for p in pages if p['cluster']==cluster]) for hub,cluster in NAV_PATHS.items()]
    for hub,title,intro,items in hubs:
        prefix='../' if hub else ''
        assets=prefix+'../assets/'
        cards=''.join(card(p,prefix,assets) for p in items)
        home_body=chrome.home_sections(lang,counts,{h:''.join(card(p,prefix,assets) for p in [p for p in pages if p['cluster']==chrome.CLUSTER_OF[h]][:3]) for h in chrome.HUBS}) if hub=='' else ''
        # The cluster overview appears once, on its hub, instead of on every guide.
        kit=''
        if hub=='tools':
            tk=TOOLKIT[lang]
            kit_cards=''.join(f'<article class="card"><div class="body"><span class="mono">{esc(group)}</span><ul style="padding-left:18px;line-height:1.7">'+''.join(f'<li><b>{esc(a)}</b> — {esc(b)}</li>' for a,b in items)+f'</ul><p><a href="../{hub_t}/" style="text-decoration:underline">{esc(label)} ↗</a></p></div></article>' for group,hub_t,label,items in tk['groups'])
            kit=f'<section>{eyebrow(tk["eyebrow"])}<h2>{esc(tk["heading"])}</h2><div class="grid">{kit_cards}</div><p style="color:var(--grey)">{esc(tk["note"])}</p></section>'
        overview=''
        if hub in NAV_PATHS:
            deep_title,deep_text=DEEP[lang][NAV_PATHS[hub]]
            overview=f'<section>{eyebrow(ui["e_deep"])}<h2>{deep_title}</h2><p style="font-size:18px;max-width:880px">{deep_text}</p></section>'
        d=ROOT/lang/hub; d.mkdir(parents=True,exist_ok=True)
        canonical='https://tenuesalacarte.com/'+lang+'/'+(hub+'/' if hub else '')
        (d/'index.html').write_text(f'''<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(title)} | Tenues à la Carte</title><meta name="description" content="{esc(meta_description(intro))}"><link rel="canonical" href="{canonical}">{alternate_links(hub,lang)}<link rel="icon" href="/favicon.svg" type="image/svg+xml"><style>{CSS}</style></head><body>
{header_html(lang,hub,hub if hub in NAV_PATHS else '',nav_labels)}
<main><div class="hero"><div class="copy">{eyebrow(ui['eyebrow'])}<h1>{esc(title)}</h1><p style="font-size:20px">{esc(intro)}</p>{chrome.hero_search(lang) if hub=='' else ''}<p><a class="btn" href="{prefix}{HUB_CTA.get(hub,('womens-clothing-size-converter',))[0]}/">{HUB_CTA[hub][1][lang]+' ↗' if hub in HUB_CTA else ui['cta']}</a></p></div>
<div class="heroimg"><img src="{assets}{HUB_IMG[hub]}" alt="{esc(title)}"><label>{len(pages) if hub=='' else len(items)} {ui['count']}</label></div></div>
<div class="wrap">{home_body if hub=='' else kit+'<section>'+eyebrow(ui['guides'])+'<h2>'+ui['start']+'</h2><div class="grid">'+cards+'</div></section>'+overview}</div></main>
{footer_html(hub)}</body></html>''')
    detail={x['slug']:local_numbers(x,lang) for x in json.loads((ROOT/f'{lang}_detail.json').read_text())}
    missing=[g['slug'] for g in GUIDES if g['slug'] not in detail]
    if missing: raise SystemExit(f'{lang}_detail.json has no entry for: {missing}')
    for p in GUIDES:
        t=trans[p['slug']]; dt=detail[p['slug']]
        sh=stain_headings(lang,p,t['title'],ui)
        en=(ROOT/p['slug']/'index.html').read_text()
        img=IMG[p['slug']]
        source_match=re.search(r'<h2>Sources we relied on</h2>.*?(<ul[^>]*>.*?</ul>)',en,re.S)
        source_list=source_match.group(1) if source_match else ''
        if p['slug'] in EURO_ROWS and source_list:
            extra=''.join('<li><a href="{}" rel="noopener" style="text-decoration:underline">{}</a></li>'.format(u,esc(t)) for t,u in EURO_SOURCES[lang])
            source_list=source_list.replace('</ul>',extra+'</ul>')
        table=translate_table(re.search(r'<table>.*?</table>',en,re.S).group(0),lang)
        table,euro_note=add_euro(table,p['slug'],lang)
        euro_note=f'<p style="color:var(--grey)">{esc(euro_note)}</p>' if euro_note else ''
        # Interactive converters are taken from the English page and their visible strings translated.
        calc=re.search(r'guide</label></div></div>\n(.*?)\n<div class="wrap">\n<section>',en,re.S).group(1)
        for src,dst in sorted(CALC_TERMS.items(),key=lambda kv:-len(kv[0])):
            calc=calc.replace(src,dst[0 if lang=='fr' else 1])
        # Calculated results use the decimal comma, like the rest of the page.
        calc=calc.replace('v.oninput=f;f();','const g=()=>{f();o.textContent=o.textContent.replace(/(\\d)\\.(\\d)/g,"$1,$2")};v.oninput=g;g();')
        icons=re.findall(r'<div class="step">(<svg.*?</svg>)',(ROOT/p['slug']/'index.html').read_text(),re.S)
        steps=''.join(f'<div class="step">{icons[i] if icons else ""}<div class="n">0{i+1}</div><p>{esc(s)}</p></div>' for i,s in enumerate(dt.get('steps',t['steps'])))
        extra=dt.get('extra') if p.get('extra') else None
        faq_list=list(dt.get('faqs',t['faqs']))+(extra['faqs'] if extra else [])
        faqs=''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q,a in faq_list)
        faq_schema={"@context":"https://schema.org","@type":"FAQPage","inLanguage":lang,"mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq_list]}
        extra_html=''
        if p.get('extra'):
            if not extra: raise SystemExit(f"{lang}_detail.json has no 'extra' for {p['slug']}")
            hot=json.loads((ROOT/'extras.json').read_text())[p['slug']]['hot']
            head=''.join(f'<th>{esc(c)}</th>' for c in extra['cols'])
            body=''.join('<tr'+(' class="hot"' if i==hot else '')+'>'+''.join(f'<td>{esc(c)}</td>' for c in r)+'</tr>' for i,r in enumerate(extra['rows']))
            extra_html=(f'<section class="extra">{eyebrow(extra["label"])}<h2>{esc(extra["heading"])}</h2>'
                        f'<p style="font-size:18px;max-width:860px">{esc(extra["intro"])}</p><div class="table-wrap"><table><tr>{head}</tr>{body}</table></div>'
                        f'<p style="color:var(--grey)">{esc(extra["note"])}</p></section>')
        answer=esc(dt['answer']).replace('&lt;b&gt;','<b>').replace('&lt;/b&gt;','</b>')
        diagram=''
        if p['diagram']:
            bars=''.join(f'<div style="display:flex;align-items:center;gap:14px;margin:10px 0"><div style="width:clamp(76px,24vw,130px);flex:none;font-weight:700">{esc(a)}</div><div style="flex:1;min-width:0"><div style="height:22px;border-radius:999px;background:linear-gradient(90deg,var(--rose),var(--accent));width:{w}%"></div></div><div style="color:var(--grey);flex:none;width:clamp(84px,24vw,170px)">{esc(b)}</div></div>' for (a,b),(_,_,w) in zip(dt['diagram']['items'],p['diagram']['items']))
            diagram=f'<section>{eyebrow(ui["e_diagram"])}<h2>{esc(dt["diagram"]["title"])}</h2><div class="diagram">{bars}</div></section>'
        cells=''.join(f'<div style="flex:1;text-align:center;padding:18px 8px"><div style="width:64px;height:64px;margin:auto;border-radius:50%;background:var(--sand);display:grid;place-items:center;font-family:Georgia,serif;font-size:24px;color:var(--accent)">{i+1}</div><div style="font-weight:700;margin-top:10px">{esc(a)}</div><div style="color:var(--grey);font-size:14px">{esc(b)}</div></div>' for i,(a,b) in enumerate(dt['line']))
        checklist=''.join(f'<li>{esc(c)}</li>' for c in dt['check'])
        relcards=''.join(card(PAGE[x],'../','../../assets/',text=False) for x in p['related'])
        crosscards=''.join(card(PAGE[x],'../','../../assets/',text=False) for x in p['cross'])
        description=meta_description(dt['answer'],extra=dt.get('decision','')+' '+dt['why']+' '+dt.get('expect',''))
        _upd=chrome.updated(lang,p['slug'],[t,dt,table])
        article_schema={"@context":"https://schema.org","@type":"Article","headline":t['title'],"description":description,"dateModified":_upd,"inLanguage":lang,"mainEntityOfPage":{"@type":"WebPage","@id":f"https://tenuesalacarte.com/{lang}/{p['slug']}/"},"author":{"@type":"Organization","name":"Tenues à la Carte"}}
        d=ROOT/lang/p['slug']; d.mkdir(parents=True,exist_ok=True)
        (d/'index.html').write_text(f'''<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(t['title'])} | Tenues à la Carte</title><meta name="description" content="{esc(description)}">
<link rel="canonical" href="https://tenuesalacarte.com/{lang}/{p['slug']}/">{alternate_links(p['slug'],lang)}
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><style>{CSS}</style></head><body>
<script type="application/ld+json">{json.dumps(article_schema,ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(faq_schema,ensure_ascii=False).replace("</","<\\/")}</script>
{header_html(lang,p['slug'],ACTIVE_BY_CLUSTER.get(p['cluster'],''),nav_labels)}
<main><div class="hero"><div class="copy"><div class="crumb"><a href="../">{ui['home']}</a> / {esc(cluster_name(p))} / {esc(t['title'])}</div>
<span class="mono" style="color:var(--accent)">{esc(cluster_name(p))} · {chrome.updated_label(lang,_upd)}</span><h1>{esc(t['title'])}</h1>
<div class="answer"><span class="mono">{ui['quick']}</span>{answer}</div></div>
<div class="heroimg"><img src="../../assets/{img}"{chrome.focus(p['slug'])} alt="{esc(t['title'])}"><label>{ui['guide_label']} · {esc(cluster_name(p))}</label></div></div>
{calc}
<div class="wrap">
<section>{eyebrow(ui['e_table'])}<h2>{ui['table']}</h2><div class="table-wrap">{table}</div>
<p style="color:var(--grey)">{ui['note_table']}</p>{euro_note}</section>{extra_html}
<section>{eyebrow(ui['e_method'])}<h2>{esc(sh['method'])}</h2><div class="steps">{steps}</div></section>
<section>{eyebrow(ui['e_decision'])}<h2>{sh['h_decision']}</h2><p style="font-size:20px;max-width:820px">{esc(dt['decision'])}</p>
<h2 style="margin-top:44px">{sh['h_mistakes']}</h2><p style="font-size:18px;max-width:820px">{esc(lead(lang,sh['mis_lead'],dt['mistakes']))}</p></section>
{diagram}
<section>{eyebrow(ui['e_summary'])}<h2>{ui['h_summary']}</h2><div class="diagram"><div style="display:flex;flex-wrap:wrap;align-items:flex-start">{cells}</div></div></section>
<section>{eyebrow(ui['e_why'])}<h2>{sh['h_why']}</h2>
<p style="font-size:18px;max-width:860px">{esc(dt['why'])}</p>
<p style="font-size:18px;max-width:860px">{esc(dt['expect'])}</p></section>
<section>{eyebrow(ui['e_check'])}<h2>{sh['h_check']}</h2>
<ul style="font-size:18px;line-height:1.9">{checklist}</ul>
<p style="color:var(--grey)">{ui['method_note']}</p></section>
<section><div class="kit"><div><span class="mono">{ui['e_kit']}</span><h2 style="margin:6px 0">{ui['h_kit']}</h2><p>{esc(KIT[p['kit']][0 if lang=='fr' else 1])}</p><p style="color:var(--grey);font-size:13px">{ui['affiliate']}</p></div><a class="btn" href="../tools/">{ui['kit_btn']}</a></div></section>
<section>{eyebrow(ui['e_sources'])}<h2>{ui['sources']}</h2>{source_list}<p style="color:var(--grey);max-width:880px">{ui['srcnote']}</p></section>
<section>{eyebrow(ui['e_faq'])}<h2>{ui['faq']}</h2><div class="faq">{faqs}</div></section>
<section>{eyebrow(ui['e_next'])}<h2>{ui['next']}</h2><div class="grid">{relcards}</div></section>
<section>{eyebrow(ui['e_cross'])}<h2>{ui['h_cross']}</h2><div class="grid">{crosscards}</div></section>
</div></main>
{footer_html(p['slug'])}</body></html>''')
    print(lang,'done')

    # trust pages: same block as the English ones
    for slug_t,title_t,body_t in TRUST[lang]:
        d=ROOT/lang/slug_t;d.mkdir(parents=True,exist_ok=True)
        (d/'index.html').write_text(f'''<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(title_t)} | Tenues à la Carte</title><meta name="description" content="{esc(meta_description(body_t,150))}"><link rel="canonical" href="https://tenuesalacarte.com/{lang}/{slug_t}/">{alternate_links(slug_t,lang)}<link rel="icon" href="/favicon.svg" type="image/svg+xml"><style>{CSS}</style></head><body>
{header_html(lang,slug_t,labels=nav_labels)}
<main><div class="wrap"><section>{eyebrow(ui['trust'])}<h1 style="font-size:clamp(40px,6vw,72px)">{esc(title_t)}</h1><p style="font-size:18px;max-width:860px">{esc(body_t).replace("contact@tenuesalacarte.com",'<a href="mailto:contact@tenuesalacarte.com" style="text-decoration:underline">contact@tenuesalacarte.com</a>')}</p><p style="color:var(--grey)">{ui['updated']}.</p></section></div></main>
{footer_html(slug_t)}</body></html>''')
# Rebuild the sitemap from every generated page, with canonical URLs only.
urls=[]
for path in sorted(ROOT.rglob('index.html')):
    if '.git' in path.parts or '__pycache__' in path.parts:continue
    relative=path.parent.relative_to(ROOT).as_posix()
    urls.append('https://tenuesalacarte.com/'+(relative.strip('/')+'/' if relative!='.' else ''))
entries='\n'.join(f'<url><loc>{u}</loc>'+(f'<lastmod>{chrome.lastmod(u)}</lastmod>' if chrome.lastmod(u) else '')+'</url>' for u in urls)
(ROOT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+entries+'\n</urlset>\n')
print('sitemap urls',len(urls))
chrome.save_updated()
