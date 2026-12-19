#!/usr/bin/env python3
import html, json, pathlib, shutil
import pathlib as _pathlib
ROOT=pathlib.Path(__file__).parent
import sys; sys.dont_write_bytecode=True
import chrome
CSS="""
:root{--ink:#1d1430;--paper:#ffffff;--white:#fff;--accent:#6c3df5;--rose:#ffd166;--grey:#6f6880;--line:#eee7f5;--sand:#f4efff}
*{box-sizing:border-box}body{margin:0;background:#ffffff;color:var(--ink);font-family:Inter,Helvetica,Arial,sans-serif;-webkit-font-smoothing:antialiased;line-height:1.65}
a{color:inherit;text-decoration:none}img{display:block;width:100%;height:100%;object-fit:cover}
.mono{font-family:ui-monospace,Menlo,monospace;font-size:11px;letter-spacing:.16em;text-transform:uppercase}
.hero>*{min-width:0}h1{overflow-wrap:break-word;hyphens:auto}.hero{display:grid;grid-template-columns:1.02fr .98fr;gap:22px;padding:26px;max-width:1420px;margin:auto;align-items:stretch}@media(max-width:900px){.hero{grid-template-columns:1fr;padding:16px}}
.copy{padding:48px 44px;background:#6c3df5;color:#fff;border-radius:38px}.copy .crumb{color:#fff;font-size:13px;margin-bottom:24px}.copy .mono{color:#fff!important}
h1{font-family:Inter,Helvetica,Arial,sans-serif;font-weight:800;font-size:clamp(42px,5.6vw,78px);line-height:.98;letter-spacing:-.03em;margin:14px 0}
.answer{background:#ffd166;color:#1d1430;padding:26px 28px;border-radius:26px;margin:26px 0;font-size:20px}.answer b{color:#6c3df5;font-size:1.12em}.copy .answer .mono{display:block;margin-bottom:10px;color:#1d1430!important;opacity:.7}
.heroimg{min-height:440px;position:relative;border-radius:38px;overflow:hidden}.heroimg img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}@media(max-width:900px){.heroimg{min-height:0;aspect-ratio:4/3}}.heroimg label{position:absolute;left:18px;bottom:18px;background:rgba(255,255,255,.94);padding:10px 16px;border-radius:999px;font-size:14px}
.wrap{max-width:1120px;margin:auto;padding:0 28px}section{padding:54px 0}
h2{font-family:Inter,Helvetica,Arial,sans-serif;font-weight:800;font-size:clamp(34px,4.5vw,56px);line-height:1.02;letter-spacing:-.02em;margin:8px 0 22px}
.table-wrap{width:100%;overflow-x:auto;border-radius:22px;-webkit-overflow-scrolling:touch}table{width:100%;border-collapse:separate;border-spacing:0;background:#fff;border:1px solid var(--line);border-radius:22px;overflow:hidden}th,td{padding:15px;text-align:left;border-bottom:1px solid var(--line)}th{background:var(--sand)}tr.hot td{background:#ffe9f1;font-weight:700}
.steps{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}@media(max-width:900px){.steps{grid-template-columns:1fr 1fr}}@media(max-width:560px){.steps{grid-template-columns:1fr}}
.step{background:#fff;border:1px solid var(--line);border-radius:28px;padding:24px;min-height:215px;box-shadow:0 14px 34px rgba(80,40,160,.08)}.step .ico{display:block;margin:0 0 14px}.step:has(.ico){min-height:0}.step:has(.ico) .n{font-size:30px}.step .n{font-family:Georgia,serif;font-size:54px;color:var(--accent);line-height:1}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}@media(max-width:900px){.grid{grid-template-columns:1fr}}
.card{background:#fff;border:1px solid var(--line);border-radius:32px;overflow:hidden;box-shadow:0 18px 40px rgba(80,40,160,.10);transition:transform .2s}.card:hover{transform:translateY(-4px)}.card .ph{aspect-ratio:4/3}.card .body{padding:22px}.card h3{font-family:Georgia,serif;font-weight:400;font-size:27px;line-height:1.1;margin:6px 0}
.faq{background:#fff;border:1px solid var(--line);border-radius:28px;padding:8px 26px}.faq details{border-bottom:1px solid var(--line);padding:17px 0}.faq summary{font-weight:700;cursor:pointer}
.kit{background:linear-gradient(140deg,#f4efff,#ffe9f1);border-radius:32px;padding:32px;display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap;align-items:center}
.btn{display:inline-block;background:#ff5d8f;color:#1d1430;border-radius:999px;padding:13px 20px;font-weight:700}
.diagram{background:#fff;border:1px solid var(--line);border-radius:32px;padding:30px;box-shadow:0 14px 34px rgba(80,40,160,.08)}
select,input{padding:13px;border:1px solid var(--line);border-radius:999px;background:white;font-size:16px;margin:6px 8px 6px 0}
.calc{background:#fff;border:1px solid var(--line);border-radius:32px;padding:30px;box-shadow:0 14px 34px rgba(80,40,160,.08)}.calc-out{font-family:Georgia,serif;font-size:42px;margin-top:14px}
"""
CSS+=chrome.CSS
# slug,title,cluster,image,answer,table[(cols)],rows,steps,decision,mistakes,faqs,kit
P=[]
def add(slug,title,cluster,img,answer,cols,rows,steps,decision,mistakes,faqs,kit="Soft tape measure, mesh wash bag and a basic repair kit cover most jobs in this guide."):
    P.append(dict(slug=slug,title=title,cluster=cluster,img=img,answer=answer,cols=cols,rows=rows,steps=steps,decision=decision,mistakes=mistakes,faqs=faqs,kit=kit))

# SIZES
add("womens-clothing-size-converter","Women's Clothing Size Converter: UK to US, EU, FR & IT Chart","Sizes","dresses.webp","<b>US 6 = UK 10 = EU 38 = IT 42</b>, about a letter S. UK sizes run 4 above US and EU sizes 28 above UK; French labels usually carry the EU number. Use measurements, not labels alone, when you are between sizes.",["Letter","US","UK","EU / FR","IT","Bust"],["XS|0–2|4–6|32–34|36–38|29–32.5 in (74–82 cm)","S|4–6|8–10|36–38|40–42|32.5–35.5 in (82–90 cm)","M|8–10|12–14|40–42|44–46|35.5–38.5 in (90–98 cm)","L|12–14|16–18|44–46|48–50|38.5–42 in (98–107 cm)","XL|16–18|20–22|48–50|52–54|42–47 in (107–119 cm)"],["Find the size you know","Read across the row","Check bust, waist and hips","Size up for structure, down for stretch"],"If your measurements fall in two rows, choose by garment: dresses by bust/hips, trousers by waist/hips, stretch knits can go down.","Reading an Italian size as an EU number; trusting a letter size without measurements; ignoring vanity sizing.",[("Is EU 38 a US 6 or US 8?","For women's clothing, EU 38 is usually US 6 / UK 10. Some German charts label differently, so measurements decide."),("What is a medium in EU size?","Usually EU 40–42, US 8–10, UK 12–14.")])
add("eu-38-clothing-size-in-us","EU Size 38 in US & UK: Women's Clothing Conversion","Sizes","dresses.webp","<b>EU 38 clothing = US 6, UK 10, IT 42</b> — about a letter S. A French 38 is usually the same size. It fits a bust of about 86–90 cm (34–35.5 in), a waist of 70–74 cm and hips of 94–98 cm. This is dress and clothing sizing, not shoes.",["System","Size","Notes"],["US|6|Women's misses","UK|10|AU 10 as well","EU|38|As on most UK and US charts","FR|38|Usually the same number; Nike lists FR 40","IT|42|Italian labels run +4","Letter|S|Some charts label it M"],["Confirm it is clothing, not shoes","Compare bust 34–35.5 in (86–90 cm)","Check waist and hips","Between sizes? Choose by fabric"],"Structured dress: size up. Stretch knit: stay with EU 38.","Confusing EU 38 clothing with EU 38 shoes; assuming an Italian 38 is the same size.",[("Is EU 38 small or medium?","Usually small (S), sometimes S/M depending on brand."),("EU 38 shoes instead?","See the shoe guide — EU 39 shoes are about US 8–8.5.")])
add("uk-12-in-us-size","UK 12 in US Size","Sizes","shirt.webp","<b>UK 12 = US 8 = EU 40 = FR 42 = IT 44</b>, about a letter M.",["System","Size"],["UK|12","US|8","EU|40","FR|42","IT|44","Letter|M (range)"],["Start from UK 12","Subtract 4 for US","Add 28 for EU","Verify with measurements"],"UK sizes are even numbers; if a label says UK 11, it is probably a different system.","Adding 4 instead of subtracting; treating M as one exact size.",[("Is UK 12 a medium?","Usually yes, M range US 8–10."),("UK 12 in EU?","EU 40 in most charts.")])
add("what-size-is-a-medium","What Size Is a Medium? Women's M in US, UK & EU Numbers","Sizes","shirt.webp","<b>A women's medium is about US 8–10, UK 12–14 and EU 40–42.</b> In body measurements that is a bust of 90–98 cm (35.5–38.5 in). Letter sizes are ranges, which is why two mediums fit differently.",["Letter","US","UK","EU","Bust"],["XS|0–2|4–6|32–34|29–32.5 in (74–82 cm)","S|4–6|8–10|36–38|32.5–35.5 in (82–90 cm)","M|8–10|12–14|40–42|35.5–38.5 in (90–98 cm)","L|12–14|16–18|44–46|38.5–42 in (98–107 cm)","XL|16–18|20–22|48–50|42–47 in (107–119 cm)"],["Measure bust, waist, hips","Find your row","Check garment type","Read the brand chart last"],"If you are between S and M, fitted garments usually need M; oversized cuts may not.","Buying M by habit across countries; ignoring that M spans two numeric sizes.",[("Is medium EU 38 or 40?","Usually 40–42; EU 38 is normally S."),("Why do mediums differ?","No legal standard defines letter sizes.")])
add("jeans-size-28-waist","Jeans Waist Sizes W26–W30: US, UK, EU & cm","Sizes","jeans.webp","<b>W26 ≈ US 2 / UK 6 / EU 34; W28 ≈ US 6 / UK 10 / EU 38; W30 ≈ US 10 / UK 14 / EU 42.</b> These labels indicate 26, 28 and 30 inches (66, 71 and 76 cm); actual fit varies with rise, stretch and brand.",["W label","Inches","cm","US","UK","EU"],["W26|26 in|66 cm|2 approx.|6 approx.|34 approx.","W28|28 in|71 cm|6 approx.|10 approx.|38 approx.","W30|30 in|76 cm|10 approx.|14 approx.|42 approx."],["Read W as labelled waist inches","Measure a pair that fits","Check rise and stretch","Use the size chart for the garment"],"Rigid high-rise denim may need one size up when between sizes; stretch denim can relax with wear.","Confusing the label waist with body waist; ignoring rise and fabric stretch.",[("What do W26, W28 and W30 mean?","They refer to a labelled waist of 26, 28 and 30 inches (about 66, 71 and 76 cm)."),("Is W28 a US size 6?","Approximately, in women's sizing; compare body measurements with the garment chart.")])
add("eu-39-shoe-size-in-us","Women's EU Shoe Sizes 35–42: US, UK & cm Chart","Sizes","heels.webp","<b>EU 35–42 run from about US women's 4–11.5 and UK 2–8.5.</b> EU 39 is usually US 8–8.5 and UK 5.5–6. Brands differ by up to a full size at the ends of the scale, so use foot length in centimetres to choose.",["EU","US women","UK","Foot length"],["35|4–5|2–3|22.0–22.7 cm","36|5–6|3–4|22.7–23.3 cm","37|6–7|4–4.5|23.3–24.0 cm","38|7–7.5|4.5–5.5|24.0–24.5 cm","39|8–8.5|5.5–6|24.5–25.0 cm","40|8.5–9.5|6–7|25.0–25.7 cm","41|9.5–10.5|7–7.5|25.7–26.4 cm","42|10–11.5|7.5–8.5|26.4–27.1 cm"],["Measure foot heel to toe","Add 0.5 cm wearing room","Match cm, not label","Wide foot? Size up or wide fit"],"Use the centimetre range first; between sizes, a wider foot or closed toe may need the larger size.","Converting from another shoe label; measuring in the morning when feet are smallest.",[("What is EU 39 in US women's shoes?","Usually US 8–8.5; foot length around 24.5–25.0 cm decides."),("What EU shoe sizes are in this chart?","EU 38, 39, 40 and 41, with US, UK and foot-length ranges.")])
add("bra-size-34c-sister-sizes","Bra Size 34C: Sister Sizes & US, UK, EU, FR Converter","Sizes","shirt.webp","<b>34C sister sizes are 32D and 36B</b> — same cup volume, different band. 34C ≈ EU 75C, FR 90C.",["Size","Band","Cup volume"],["32D|Tighter|Same as 34C","34C|Reference|Reference","36B|Looser|Same as 34C"],["Check band snugness","Check cup spillage/gaping","Move one band, opposite cup","Retest on loosest hook"],"Band rides up: try 32D. Band digs in: try 36B.","Changing cup letter without band; using the old +4 method without noting it.",[("What is 34C in EU?","About EU 75C, FR 90C."),("Is 36B bigger than 34C?","Same cup volume, longer band.")])
add("ring-size-7-in-mm","Ring Size 7 in mm","Sizes","necklace.webp","<b>US ring size 7 = 17.3 mm inside diameter, 54.4 mm circumference</b>, about UK N½ and EU/ISO 54.",["US","Diameter","Circumference","UK","EU"],["6|16.5 mm|51.9 mm|L½|52","7|17.3 mm|54.4 mm|N½|54","8|18.1 mm|57.0 mm|P½|57"],["Measure an existing ring","Or wrap string at finger base","Measure over the knuckle","Wide band? Go up half a size"],"Measure at day's end, warm hands. Between sizes, choose larger for wide bands.","Measuring only the finger base and forgetting the knuckle; using a stretchy string.",[("What is EU ring size?","Inside circumference in mm."),("Average women's ring size?","Often around US 6–7, but measure — don't guess for gifts.")])
add("necklace-length-18-inches","Necklace Length 18 Inches: Where It Falls","Sizes","necklace.webp","<b>18 inches (45 cm) usually falls on the collarbones</b> on an average neck. 16 in sits at the base of the neck; 20 in just below the collarbones.",["Length","cm","Typical position"],["14 in|35 cm|Choker / high neck","16 in|40 cm|Base of neck","18 in|45 cm|Collarbones","20 in|50 cm|Below collarbones","24 in|60 cm|On the chest"],["Measure neck circumference","Add drop for pendant","Check against a chain you own","Longer neck? Add 2 inches"],"Every +2 in of neck circumference shifts the same chain about one position higher.","Forgetting pendant length; assuming one length looks identical on every neck.",[("Is 18 inches a standard necklace?","Yes, the most common women's length."),("18 inches in cm?","45.7 cm, usually sold as 45 cm.")])
add("how-to-measure-bust-waist-hips","How to Measure Bust, Waist & Hips","Sizes","measuring.webp","Use a <b>soft tape, level and snug but not tight</b>: bust at fullest point, waist at natural crease, hips at fullest point.",["Measurement","Where","Tip"],["Bust|Fullest point|Keep tape level at back","Waist|Natural crease|Bend sideways to find it","Hips|Fullest point|Feet together","Inseam|Crotch to ankle|Use trousers that fit"],["Wear thin clothing","Stand naturally, breathe out","Keep tape parallel to floor","Record cm and inches"],"Measure twice. If readings differ by more than 1 cm, take a third.","Measuring over bulky clothes; pulling tape tight; measuring waist at navel by default.",[("Where is natural waist?","The crease when you bend sideways, usually above the navel."),("Cm or inches?","Record both; cm is more precise for EU charts.")])

# FABRIC
def fabric(slug,title,img,answer,temp,cycle,dry,iron,steps,decision,mistakes,faqs):
    add(slug,title,"Fabric care",img,answer,["Setting","Recommendation"],[f"Temperature|{temp}",f"Cycle|{cycle}",f"Drying|{dry}",f"Iron|{iron}","Detergent|See method below"],steps,decision,mistakes,faqs,"Mesh wash bag, enzyme-free delicates detergent, flat drying rack and a clothes steamer.")
fabric("how-to-wash-cashmere","How to Wash Cashmere","knitwear.webp","<b>Cold hand wash or wool cycle at 30°C max</b>, enzyme-free detergent, dry flat on a towel. Never wring or hang wet.","30°C max","Wool / delicate, low spin","Flat on towel","Steam only",["Turn inside out, mesh bag","Cold water, wool detergent","Press water out, don't wring","Reshape and dry flat"],"Label says dry clean only? Respect it for structured pieces; simple knits usually wash well by hand.","Hot water, biological detergent, hanging wet, washing after every wear.",[("Can I machine wash cashmere?","Often yes on wool cycle 30°C in a mesh bag, if the label allows."),("How often?","Air between wears; wash every 3–5 wears or when soiled.")])
fabric("how-to-wash-silk","How to Wash Silk","dresses.webp","<b>Cold hand wash with silk/delicates detergent</b> if the label allows; otherwise dry clean. Dry in shade, cool iron inside out.","Cold / 30°C max","Hand wash preferred","Shade, flat or padded hanger","Cool, inside out",["Test colour in hidden seam","Cold water, gentle detergent","No soaking, no wringing","Roll in towel, dry in shade"],"Dry-clean-only silk, lined or embellished pieces go to a professional.","Bleach, enzymes, hot iron, sunlight drying, perfume directly on silk.",[("Can silk go in the machine?","Only washable silk on delicate cycle in a mesh bag."),("Why water spots?","Uneven drying; steam gently or rewash evenly.")])
fabric("how-to-wash-linen","How to Wash Linen","shirt.webp","<b>Gentle cycle at 30–40°C</b>, reshape while damp, iron hot while still slightly damp for a crisp finish.","30–40°C","Gentle / normal for sturdy linen","Line dry","Hot, while damp",["Turn inside out","Don't overload drum","Remove while damp","Iron damp or embrace creases"],"Fine/embroidered linen: delicate cycle. Sturdy shirts/trousers tolerate normal gentle washing.","Over-drying then fighting creases; expecting linen to stay crease-free.",[("Does linen shrink?","A little in first washes, especially hot."),("Why is linen stiff after washing?","It softens with wear and washing.")])
fabric("how-to-wash-viscose-rayon","How to Wash Viscose / Rayon","dresses.webp","<b>Cold gentle wash in a mesh bag</b>, low spin, reshape and dry flat. Viscose is weak when wet and can shrink or stretch.","30°C max","Delicate, low spin","Flat, reshaped","Low–medium, inside out",["Check label first","Mesh bag, cold water","Don't wring or twist","Reshape to original size"],"Dry-clean-only viscose is common; water can distort it. When in doubt, professional clean.","Hot wash, tumble dry, hanging heavy wet viscose.",[("Is rayon the same as viscose?","Viscose is a type of rayon; US labels often say rayon."),("Why did it shrink?","Heat/agitation while fibres were weak and wet.")])
add("cashmere-vs-merino-wool","Cashmere vs Merino Wool","Fabric care","knitwear.webp","<b>Cashmere is softer and warmer for its weight; merino is more durable and easier to care for.</b> Choose cashmere for luxury, merino for everyday wear.",["Property","Cashmere","Merino"],["Softness|Exceptional|Very soft","Warmth/weight|Higher|High","Durability|Delicate|Stronger","Pilling|More|Less","Care|Gentle|Easier","Price|High|Mid"],["Compare fibre fineness","Check ply and knit density","Decide wear frequency","Budget for care"],"Daily winter sweater: merino. Occasional luxury layer: cashmere.","Judging by softness alone; ignoring ply, knit density and fibre length.",[("Which is warmer?","Cashmere, weight for weight."),("Which lasts longer?","Usually merino with similar care.")])
add("silk-vs-satin","Silk vs Satin: Fibre vs Weave","Fabric care","dresses.webp","<b>Silk is a fibre; satin is a weave.</b> Satin can be silk, polyester or other fibres — check the composition label.",["Question","Silk","Satin"],["What is it?|Natural fibre|Weave structure","Shine|Soft glow|High sheen face","Breathability|High|Depends on fibre","Care|Delicate|Depends on fibre","Price|High|Varies widely"],["Read composition label","Feel drape and temperature","Check care symbols","Decide by use, not shine"],"Want breathability and natural fibre: silk. Want sheen on a budget: polyester satin, with heat/sweat trade-offs.","Assuming satin means silk; washing polyester satin like silk or vice versa.",[("Is satin a fabric?","It's a weave that can be made from many fibres."),("Silk satin vs polyester satin?","Same weave family, different fibre, care and price.")])
add("linen-vs-cotton","Linen vs Cotton","Fabric care","shirt.webp","<b>Linen is cooler and dries faster; cotton is softer, smoother and easier to iron.</b> Both breathe; linen creases more.",["Property","Linen","Cotton"],["Cooling|Excellent|Good","Wrinkles|Creases easily|Less","Softness|Crisp, softens|Soft from start","Durability|Very strong|Strong","Drying|Fast|Slower","Ironing|Hot, damp|Medium–hot"],["Consider climate","Decide crease tolerance","Check weave/weight","Choose blend for balance"],"Hot humid days: linen. Smooth everyday shirt: cotton poplin.","Expecting linen to behave like cotton; over-softening linen with fabric conditioner.",[("Which is better for summer?","Usually linen for airflow and moisture release."),("Linen-cotton blend?","A practical middle ground.")])
add("viscose-vs-modal-vs-lyocell","Viscose vs Modal vs Lyocell","Fabric care","dresses.webp","All three are regenerated cellulose. <b>Lyocell is strongest wet, modal is soft and stable, viscose is drapey but weakest wet.</b>",["Property","Viscose","Modal","Lyocell"],["Wet strength|Low|Medium|High","Drape|Fluid|Soft|Fluid, heavier","Shrink risk|Higher|Lower|Low","Care|Delicate|Easier|Easier","Feel|Silky|Very soft|Smooth, cool"],["Check exact fibre name","Consider wash frequency","Match drape to garment","Follow label over generic advice"],"Frequent washing: modal/lyocell. Maximum fluid drape: viscose, with gentle care.","Treating all three as identical; hot washing viscose.",[("Which is most sustainable?","Depends on producer/process; lyocell closed-loop is often favoured."),("Which shrinks least?","Usually lyocell/modal over viscose.")])
add("what-does-200-gsm-mean","What Does 200 GSM Mean? Fabric Weight Explained with Real Garments","Fabric care","shirt.webp","<b>200 gsm means one square metre of the fabric weighs 200 grams</b> (about 5.9 oz/yd²). That is a midweight: slightly heavier than a standard 180 gsm T-shirt and well below a 300 gsm sweatshirt.",["GSM","Weight class","Real example"],["126–140|Light|Asket linen shirt, 126 gsm","150–180|Standard T-shirt|Asket women's T-shirt, 180 gsm","200|Midweight|Asket long-sleeve T-shirt, 200 gsm","230–240|Heavy T-shirt|Trigema Heavy Oversized T-shirt, 230 g/m²","300–380|Sweatshirt or hoodie|Stanley/Stella Stella Ida zip hoodie, 300 gsm"],["Find the gsm in the product details","Compare within one garment type","Check the fibre and the knit or weave","Convert to oz/yd² if needed"],"At the same 200 gsm, a cotton jersey tee is structured and a lyocell top drapes. Choose by fibre first, then use gsm to compare two garments of the same kind.","Using gsm as a quality score; comparing a T-shirt's gsm with a sweatshirt's or a woven shirt's.",[("Is 200 gsm thick?","Midweight; heavy-ish for a tee."),("200 gsm in oz?","About 5.9 oz per square yard.")])
add("silk-19-momme-meaning","Silk 19 Momme Meaning","Fabric care","dresses.webp","<b>19 momme silk ≈ 82 g/m²</b> (1 momme ≈ 4.34 g/m²): a versatile midweight silk for blouses, dresses and pillowcases. Momme is weight, not quality grade.",["Momme","g/m²","Typical use"],["12|52|Scarves, linings","16|69|Light blouses","19|82|Blouses, dresses, pillowcases","22|95|Premium pillowcases, dresses","25|108|Heavy silk, durability focus"],["Convert momme to gsm","Match weight to garment","Check silk grade/weave","Don't pay for weight you don't need"],"Everyday blouse/dress: 19 momme is a sweet spot. Pillowcase durability: 22–25.","Confusing momme with millimetres; assuming heavier always means better.",[("19 vs 22 momme?","22 is denser/heavier and usually pricier."),("What does mm mean on silk?","Momme, not millimetres.")])

# STAINS
def stain(slug,title,answer,rows,steps,decision,mistakes,faqs):
    add(slug,title,"Stains","laundry.webp",answer,["Stage","Action"],rows,steps,decision,mistakes,faqs,"Oxygen bleach, enzyme pre-treater, soft brush, white cloths and mesh wash bags.")
stain("how-to-remove-grease-stain","How to Remove a Grease Stain from Clothes","<b>Absorb first, degrease second, wash last.</b> Water first spreads grease. Talc/cornstarch, then dish soap, then wash and air-dry check.",["1|Absorb with talc/cornstarch","2|Brush off powder","3|Dish soap 10–15 min","4|Wash, air-dry, inspect"],["Don't wet it","Absorb 30 min–overnight","Degrease with dish soap","Wash and check before heat"],"Silk/cashmere/dry-clean-only: stop and use a professional; powders and soap can mark delicates.","Wetting first, rubbing, tumble drying before checking, ironing over grease.",[("Old grease stain?","Repeat absorb + degrease; heat-set stains may need professional help."),("Grease on jeans?","Same method; denim tolerates warmer washing per label.")])
stain("how-to-remove-red-wine-stain","How to Remove a Red Wine Stain","<b>Blot, don't rub. Cold water from the back, then oxygen-based treatment on colourfast fabrics.</b> Act before it dries.",["1|Blot excess","2|Cold rinse from back","3|Pre-treat / oxygen soak if safe","4|Wash cold, air-dry check"],["Blot with white cloth","Flush cold from reverse","Treat pigment","Wash and inspect"],"White cotton/linen tolerates oxygen bleach; coloured/silk needs colourfast test or professional care.","Hot water, rubbing, salt myths that delay real treatment, bleach on colours.",[("Dried wine stain?","Rehydrate, soak with oxygen product if fabric allows, repeat."),("Wine on white shirt?","Best-case scenario; oxygen soak usually works.")])
stain("how-to-remove-deodorant-stains","How to Remove Deodorant Stains & White Marks","Fresh white marks brush off dry. <b>Build-up needs acid (white vinegar) or oxygen treatment; yellow sweat stains need enzyme/oxygen soaking.</b>",["Fresh marks|Dry brush / nylon stocking","Build-up|Vinegar soak, then wash","Yellow stains|Enzyme/oxygen soak","Dark fabric|Degrease, check before drying"],["Identify mark type","Treat before washing","Wash without softener","Air-dry and inspect"],"Silk/wool: no enzymes, no vinegar on printed silk; professional-first for valuable pieces.","Bleach on coloured underarms, tumble drying build-up, fabric softener locking residue.",[("White marks on black dress?","Dry removal first; no water on fresh powder."),("Yellow armpit stains?","Oxygen/enzyme soak on cotton; repeat before heat.")])
stain("how-to-remove-ink-from-clothes","How to Remove Ballpoint Ink from Clothes","<b>Alcohol-based solvent dabbed from the back</b> onto absorbent paper, then wash. Test colourfastness first; gel/permanent ink is harder.",["1|Paper under stain","2|Dab alcohol, don't rub","3|Replace paper as ink transfers","4|Wash, air-dry check"],["Test hidden seam","Dab from reverse","Blot, never scrub","Wash after ink lifts"],"Acetate, leather and some finishes can be damaged by alcohol — professional or leave it.","Rubbing ink wider, hot water, bleach as first move.",[("Permanent marker?","Often permanent; solvent may lighten, not erase."),("Ink on white cotton?","Alcohol then oxygen soak if needed.")])
stain("how-to-remove-blood-stain","How to Remove Blood from Clothes","<b>Cold water only.</b> Heat cooks protein into fabric. Rinse cold from the back, enzyme pre-treat (not on wool/silk), wash cold.",["1|Cold rinse from back","2|Enzyme pre-treat if safe","3|Cold wash","4|Air-dry, repeat if needed"],["Cold water immediately","Blot, don't rub","Enzyme treatment","Check before drying"],"Wool/silk: no enzyme detergent; cold gentle handling or professional clean.","Hot water, tumble drying, bleach first on colours.",[("Dried blood?","Cold soak with enzyme product, repeat; patience beats heat."),("Blood on sheets?","Cold soak, oxygen wash for whites.")])
stain("how-to-remove-foundation-makeup","How to Remove Foundation & Makeup from Clothes","Most foundation is oil-based: <b>degrease like a grease stain</b> — absorb, dish soap or makeup remover on a cloth, then wash.",["1|Lift excess gently","2|Degrease with dish soap","3|Blot pigment","4|Wash, air-dry check"],["Don't rub into fibres","Degrease first","Treat remaining pigment","Wash and inspect"],"White collar/cuffs: oxygen soak after degreasing if fabric allows.","Water first on oil-based makeup; bleach before degreasing.",[("Lipstick?","Scrape, solvent/degrease, then wash."),("Mascara?","Makeup remover on cloth, then gentle wash.")])
stain("how-to-remove-grass-stain","How to Remove Grass Stains from Clothes","<b>Cold enzyme pre-treat, then wash.</b> Grass is chlorophyll plus protein; hot water and rubbing make it worse.",["1|Brush off dry grass","2|Enzyme pre-treat","3|Cold/gentle wash","4|Sun/air dry, inspect"],["Pre-treat before washing","Keep water cool","Wash per label","Repeat before heat"],"Whites: oxygen soak helps. Wool/silk: no enzymes.","Hot wash first, bleach on colours, drying before checking.",[("Grass on white jeans?","Enzyme + oxygen soak is the strong combo."),("Old grass stain?","Longer soak, repeat; may fade rather than vanish.")])
stain("how-to-remove-sunscreen-stain","How to Remove Sunscreen Stains from Clothes","Sunscreen leaves <b>oily residue and sometimes orange/yellow discolouration</b>. Degrease first, then oxygen treatment on colourfast fabric.",["1|Degrease with dish soap","2|Pre-treat residue","3|Oxygen soak if safe","4|Wash, air-dry check"],["Treat before washing","Degrease oils","Address yellowing","Inspect before heat"],"White swimwear/linen: rinse after wear to prevent build-up; chlorine bleach can worsen some sunscreen yellowing.","Chlorine bleach first, hot drying oily residue.",[("Orange sunscreen stain?","Often a reaction with minerals/bleach; oxygen treatment and sun may help."),("Sunscreen on white dress?","Degrease, oxygen soak, air-dry in sun if fabric allows.")])

# COSTS
def cost(slug,title,answer,rows,steps,decision,mistakes,faqs):
    add(slug,title,"Alteration costs","tailor.webp",answer,["Job","US range","UK range"],rows,steps,decision,mistakes,faqs,"Soft tape measure, tailor's chalk, fabric scissors, seam ripper and iron-on hem tape for DIY jobs.")
cost("cost-to-hem-pants","How Much Does It Cost to Hem Pants?","<b>Plain pants hem: about $10–35 US / £10–20 UK.</b> Original-hem jeans and lined trousers cost more. Ranges checked Dec 2026; city and construction move the quote.",["Plain pants hem|$10–35|£10–20","Jeans, standard hem|$15–35|£12–25","Jeans, original hem|$25–45|£15–30","Lined/cuffed trousers|$30–60|£20–40"],["Pin with shoes on","Ask plain vs original hem","Confirm turnaround","Try on before paying"],"DIY hem tape suits straight, unlined trousers; jeans original hem is tailor territory for most people.","Pinning without shoes, washing after hemming first time, choosing cheapest for lined garments.",[("How long does hemming take?","Often 2–7 days; rush fees apply."),("Hem jeans keeping original hem?","Yes, costs more than a standard hem.")])
cost("cost-to-alter-a-dress","How Much Does It Cost to Alter a Dress?","<b>Simple dress hem: about $25–60 US / £15–35 UK.</b> Taking in, straps, zips, lining and layers each add cost — 'alter a dress' is several jobs, not one price.",["Hem, simple|$25–60|£15–35","Hem, lined/layered|$40–90|£30–60","Take in sides|$30–75|£20–45","Straps shorten|$15–40|£10–25","Zip replacement|$30–80|£18–35"],["Fit with correct shoes/underwear","List every job separately","Ask lining/layer charges","Final fitting before event"],"If alterations exceed ~50% of dress value and fit is fundamentally wrong, returning/reselling may beat altering.","One vague quote, no final fitting, leaving formal dresses to the last week.",[("Bridesmaid alterations?","Budget more for layers, boning and multiple fittings."),("Can any dress be taken in?","Usually 1–2 sizes; structure limits more.")])
cost("cost-to-replace-zipper","How Much Does It Cost to Replace a Zipper?","<b>Pants/skirt zip: about $15–45 US / £15–25 UK.</b> Dress and coat zips cost more; slider repair is cheaper than full replacement.",["Pants/skirt zip|$15–45|£15–25","Dress zip|$30–80|£18–35","Coat/jacket zip|$60–100|£25–50","Slider repair|$10–25|£8–18"],["Check slider vs teeth","Match zip type/length","Ask lining opening cost","Test zip at pickup"],"If teeth are intact and slider is loose, repair first. Broken teeth mean replacement.","Forcing a stuck zip, buying wrong zip type, ignoring lining labour.",[("Invisible zip cost more?","Usually yes, more precise work."),("Jeans zip?","Heavy-duty zip and denim labour; mid-range.")])
cost("cost-to-take-in-waist-pants","How Much Does It Cost to Take In the Waist of Pants?","<b>About $18–55 US / £15–35 UK</b>, depending on waistband rebuild vs centre-back seam and pockets/belt loops.",["Centre-back take-in|$18–40|£15–30","Waistband rebuild|$35–65|£25–45","Elastic waistband|$15–35|£12–25"],["Pin exact excess","Ask method used","Check pockets stay aligned","Sit/stand test at fitting"],"Taking in more than ~5 cm / 2 in can distort pockets and rise; consider other size or fuller alteration.","Only pinching back seam for large changes; ignoring hip fit.",[("Can waist be let out?","Only if seam allowance exists."),("Jeans waist gap?","Centre-back take-in or waistband work; belt is the cheap fix.")])
add("hem-pants-at-home-vs-tailor","Hem Pants at Home vs Tailor: Cost, Time & Result","Alteration costs","measuring.webp","<b>DIY hem tape: $5–10 upfront, 20–40 minutes. Tailor: $10–35, professional finish.</b> Choose DIY for straight unlined trousers, tailor for jeans/lined/formal.",["Option","Cost","Time","Best for"],["Hem tape|$5–10 kit|20–40 min|Straight trousers","Hand stitch|Needle/thread|45–90 min|Invisible hem","Machine|Own machine|30–60 min|Confident sewers","Tailor|$10–35|2–7 days|Jeans, lined, formal"],["Pin with shoes","Mark both legs","Press before fixing","Wash-test hem tape"],"Straight and unlined: DIY. Original-hem jeans, lining, cuffs or event wear: tailor.","Cutting before pinning both legs; hem tape on heavy denim; no pressing. Irreversible first cut, uneven legs, tape failing in wash.",[("Does hem tape survive washing?","Good tape on suitable fabric, several washes; stitching lasts longer."),("No-sew jeans hem?","Possible, but original-hem look needs sewing.")],"Iron-on hem tape, fabric scissors, pins, tailor's chalk and a pressing cloth.")
cost("clothing-alteration-price-list","Clothing Alteration Price List (US & UK) + Calculator","<b>A plain pants hem costs about $10–35 in the US or £10–20 in the UK.</b> A simple dress hem costs $25–60 or £15–35. Add several jobs below to estimate the total at December 2026 prices.",["Plain pants hem|$10–35|£10–20","Dress hem|$25–60|£15–35","Take in waist|$18–55|£15–35","Zip replacement|$15–80|£15–35","Sleeve shorten|$20–50|£15–35"],["Choose the country","Select each job and hem type","Enter quantities and check the total","Ask for an itemised quote"],"Calculator output is a range for budgeting, never a quote. Itemised tailor quote wins.","Treating 'from' prices as typical; converting US prices to UK by exchange rate.",[("Why do prices vary so much?","City, lining, layers, beading, rush and rent."),("Rush alterations?","Expect a surcharge; ask before committing.")])

# ACCESSORIES / LABEL
add("hat-size-7-1-4-in-cm","Hat Size 7 1/4 in cm","Sizes","shirt.webp","<b>US hat size 7¼ ≈ 58 cm head circumference</b>, about UK 7⅛ and letter L range. EU hat size is simply head cm.",["US","UK","EU (cm)","Letter"],["7|6⅞|56|L range","7¼|7⅛|58|L","7½|7⅜|60|XL range"],["Measure above ears/brow","Keep tape level","Match cm first","Between sizes? Size up with insert"],"Hair volume and hat style change fit; structured hats need exact cm.","Using clothing letter size for hats; measuring too low on forehead.",[("EU hat size meaning?","Head circumference in centimetres."),("US hat formula?","Head inches divided by pi.")])
add("womens-glove-size-chart","Women's Glove Size Chart","Sizes","knitwear.webp","<b>Glove numeric size = hand circumference in inches.</b> Women commonly wear 6–8.5; letter mappings vary, so measure first.",["Numeric","Hand cm","Letter range"],["6|15.2 cm|XS–S","7|17.8 cm|S–M","7.5|19.1 cm|M","8|20.3 cm|M–L","8.5|21.6 cm|L"],["Measure around knuckles","Exclude thumb","Dominant hand","Leather stretches slightly"],"Between sizes: leather can go snug; knit gloves are forgiving.","Trusting letter size alone; measuring palm width instead of circumference.",[("What is women's medium glove?","Often 7–7.5 numeric, but charts conflict."),("Glove size in cm?","Numeric × 2.54 ≈ hand circumference cm.")])
add("waterproof-10000mm-meaning","Waterproof 10,000mm Meaning","Fabric care","dresses.webp","<b>10,000mm means fabric resisted a 10-metre water column in lab testing</b> — solid rain protection for coats, if seams are taped and coating maintained.",["Rating","Rain level","Use"],["3,000mm|Light rain|City drizzle","5,000mm|Moderate rain|Commute","10,000mm|Heavy rain|Raincoat/trench","20,000mm|Very heavy|Technical outerwear"],["Check mm rating","Check taped seams","Check breathability","Maintain DWR coating"],"For city raincoats, 10,000mm + taped seams beats 20,000mm with open seams.","Reading mm as rainfall depth; ignoring seams, zips and DWR wear.",[("Is 10,000mm waterproof?","Yes for most rain, with sealed construction."),("Water-resistant vs waterproof?","Resistant sheds light rain; waterproof uses membrane/coating + seams.")])
add("denim-12-oz-meaning","Denim 12 oz Meaning","Fabric care","jeans.webp","<b>12 oz denim ≈ 407 gsm</b>: the classic year-round jeans weight — sturdy, moderate break-in, not summer-light or raw-heavy.",["Weight","gsm","Feel"],["8 oz|271|Light, summer","10 oz|339|Light-medium","12 oz|407|Classic year-round","14 oz|475|Heavy, stiff","16 oz|542|Very heavy, long break-in"],["Convert oz to gsm","Consider season","Check stretch content","Expect break-in by weight"],"Stretch 12 oz feels easier than rigid 12 oz. Summer: 8–10 oz. Durability focus: 12–14 oz.","Confusing denim oz with total garment weight; ignoring stretch.",[("Is 12 oz denim heavy?","Mid-heavy; standard for quality jeans."),("12 oz in gsm?","About 407 gsm.")])
add("laundry-care-symbols-chart","Laundry Care Symbols Chart","Fabric care","laundry.webp","Five symbol families: <b>tub = wash, triangle = bleach, square = dry, iron = iron, circle = dry clean</b>. Numbers/dots give temperature.",["Symbol family","Meaning","Watch for"],["Tub|Machine/hand wash|Number = max °C, bars = gentle","Triangle|Bleach|Cross = no bleach","Square|Drying|Circle inside = tumble","Iron|Ironing|Dots = temperature","Circle|Dry clean|Letters = solvent type"],["Find tub first","Check bleach triangle","Check drying square","Check iron dots"],"Most restrictive symbol wins. When symbols conflict with generic advice, label wins.","Guessing from one symbol; ignoring bars/dots; US dots vs EU numbers.",[("What does a cross mean?","Do not do that process."),("Hand wash symbol?","Hand in tub.")])
add("womens-belt-size-conversion","Women's Belt Size Conversion","Sizes","jeans.webp","<b>Belt size is measured to the middle hole.</b> As a rule, belt size ≈ waist/hip measurement where it sits + about 2 inches.",["Waist/hip","Belt size","EU approx."],["28 in|30 in|75 cm","30 in|32 in|80 cm","32 in|34 in|85 cm","34 in|36 in|90 cm"],["Measure where belt sits","Add ~2 inches","Check middle-hole position","Jeans belt sits lower than waist belt"],"Waist belt over dress: measure natural waist. Jeans belt: measure waistband, not body waist.","Using dress size alone; measuring belt tip to buckle end.",[("Belt size for 28 waist jeans?","Often 30 in belt, depending where it sits."),("EU belt size?","Centimetres to middle hole, in 5 cm steps.")])


# NEXT WAVE added 2026-12-13
add("petite-size-meaning","Petite Size Meaning: Height, Inseam & Proportions","Sizes","dresses.webp","<b>Petite is about proportion, not weight: usually for heights under 5'4\" / 163 cm</b>, with shorter inseam, sleeves, torso and rise.",["Feature","Petite","Regular"],["Height|Under 5'4\" / 163 cm|5'4\"-5'7\" approx.","Inseam|26-28 in typical|30-32 in typical","Torso/rise|Shorter|Standard","Sleeves|Shorter|Standard"],["Check height first","Compare inseam","Check rise and torso","Don't just size down regular"],"If regular trousers pool and waist sits wrong, petite proportions beat hemming alone.","Thinking petite means small/thin; hemming regular and expecting petite fit.",[("Petite vs short jeans?","Petite adjusts proportions; short mainly inseam."),("Can tall women wear petite?","Only cropped styles intentionally.")])
add("plus-size-meaning","Plus Size Meaning: US, UK & EU","Sizes","dresses.webp","<b>Plus size usually starts around US 14-16 / UK 18-20 / EU 46-48</b>, often labelled 1X, 2X, 3X with adjusted proportions.",["Label","US","UK","EU"],["1X|14-16|18-20|46-48","2X|18-20|22-24|50-52","3X|22-24|26-28|54-56"],["Use measurements","Check 1X/2X/3X mapping","Check proportions","Ignore label stigma, fit matters"],"Between XL and 1X, compare bust/hip measurements and cut, not label name.","Assuming XL equals 1X; vanity sizing confusion.",[("Is size 14 plus?","Often the start of plus ranges, brand dependent."),("1X vs XL?","1X usually larger and differently proportioned.")])
add("tall-size-meaning","Tall Size Meaning for Women: Height, Inseam & Extra Length","Sizes","jeans.webp","<b>Tall is a longer cut of the same size: it adds length to legs, sleeves and body without adding width.</b> Ranges start between 172 and 178 cm (about 5'8\" to 5'10\") depending on the retailer, and a tall inside leg is 34–36 in (86–91 cm).",["Feature","Tall","Regular"],["Height it is cut for|From 5'8\"–5'10\" (172–178 cm), by retailer|About 5'3\"–5'8\" (160–172 cm)","Inside leg|34–36 in (86–91 cm)|29–32 in (74–81 cm)","Sleeves|1.5–5 cm longer|Standard","Dresses and skirts|3–17 cm longer|Standard","Trouser rise|About 2 cm longer|Standard","Width (bust, waist, hips)|Same as regular|Standard"],["Measure your inside leg","Check sleeve length","Compare the brand's leg length","Keep your usual size number"],"If sleeves and hems are short but the waist fits, choose the tall cut in your usual size, not the next size up.","Sizing up for length and losing the fit at the waist; trusting the word Tall without checking the leg length in inches or centimetres.",[("What height is tall?","From 172–178 cm, by retailer."),("What inseam is tall?","34–36 in (86–91 cm).")])
fabric("how-to-wash-wool","How to Wash Wool","knitwear.webp","<b>Wool cycle or hand wash at 30°C max</b> with wool detergent, low spin, dry flat. Heat plus agitation felts wool.","30°C max","Wool / delicate","Flat","Steam / cool with cloth",["Turn inside out","Wool detergent only","Low spin","Reshape, dry flat"],"Machine-washable wool can use wool cycle; structured wool coats go professional.","Hot water, biological detergent, tumble drying.",[("Can I machine wash wool?","If label allows, wool cycle 30°C."),("Why did wool shrink?","Felting from heat and agitation.")])
add("what-is-lyocell","What Is Lyocell? Fabric, Care & Pros/Cons","Fabric care","linen.webp","<b>Lyocell is regenerated cellulose from wood pulp</b>, smooth and cool with better wet strength than viscose.",["Property","Lyocell"],["Origin|Wood pulp, closed-loop process often","Feel|Smooth, cool, fluid","Wet strength|Higher than viscose","Care|Gentle wash, check label","Wrinkles|Less than linen, more than polyester"],["Check fibre name","Wash gently","Dry shaped","Steam to finish"],"Choose lyocell for fluid dresses/shirts washed often; viscose for maximum drape with delicate care.","Confusing generic lyocell with trademark names; hot washing.",[("Lyocell vs viscose?","Lyocell stronger wet and more stable."),("Is lyocell breathable?","Yes, cellulose-based and moisture absorbent.")])
add("fabric-care-chart","Fabric Care Chart by Material","Fabric care","iron.webp","<b>Delicates cold and gentle, cotton/linen warmer, wool/silk enzyme-free.</b> Label always overrules this chart.",["Fabric","Wash","Dry","Iron"],["Cashmere|30°C wool cycle|Flat|Steam","Silk|Cold hand wash|Shade|Cool inside out","Linen|30-40°C gentle|Line|Hot damp","Viscose|30°C delicate|Flat reshaped|Low-medium","Cotton|30-40°C|Line/tumble per label|Medium-hot","Denim|30°C inside out|Line|Medium"],["Read label","Sort by fibre","Choose coldest safe","Air-dry delicates"],"Most restrictive garment in a load sets the cycle.","One cycle for everything; enzymes on protein fibres.",[("Safest universal wash?","30°C gentle for mixed delicates, label permitting."),("What ruins most clothes?","Heat, enzymes on wool/silk, tumble drying stains.")])
stain("how-to-remove-coffee-stain","How to Remove Coffee Stains from Clothes","<b>Cold rinse, pre-treat, wash with oxygen bleach if colourfast.</b> Coffee pigment sets with heat.",["1|Blot excess","2|Cold rinse from back","3|Pre-treat / oxygen soak","4|Wash, air-dry check"],["Blot","Cold flush","Pre-treat","Inspect before heat"],"White cotton: oxygen soak. Silk/wool: gentle, professional if valuable.","Hot water, rubbing, drying before checking.",[("Coffee with milk?","Treat pigment plus protein: cold enzyme if fabric allows."),("Old coffee stain?","Oxygen soak and repeat.")])
stain("how-to-remove-chocolate-stain","How to Remove Chocolate Stains","<b>Scrape, degrease the cocoa butter, then treat pigment.</b> Cold first, never hot.",["1|Scrape solid","2|Cold rinse","3|Dish soap / pre-treat","4|Wash, inspect"],["Remove excess","Degrease","Treat pigment","Air-dry check"],"Milk chocolate adds protein: enzyme pre-treat on cotton.","Hot water melting fat deeper.",[("Chocolate on white shirt?","Degrease then oxygen soak."),("Hot chocolate stain?","Cold rinse plus pre-treat.")])
stain("how-to-remove-lipstick-stain","How to Remove Lipstick from Clothes","<b>Scrape, solvent/degrease transfer onto cloth, then wash.</b> Don't rub pigment wider.",["1|Scrape gently","2|Alcohol/makeup remover dab","3|Transfer to cloth","4|Wash, inspect"],["Lift excess","Dab solvent","Blot transfer","Wash"],"Test colourfastness; acetate/leather professional.","Rubbing, water first on waxy pigment.",[("Lipstick on collar?","Makeup remover then gentle wash."),("Red lipstick on white?","Solvent transfer plus oxygen if safe.")])
stain("how-to-remove-sweat-yellow-stains","How to Remove Sweat & Yellow Armpit Stains","<b>Enzyme/oxygen soak before washing</b> breaks protein and deodorant build-up; repeat before heat.",["1|Soak enzyme/oxygen","2|Brush gently","3|Wash warmest safe","4|Sun/air dry, inspect"],["Soak","Treat build-up","Wash","Repeat if needed"],"Cotton whites respond best; silk/wool no enzymes.","Chlorine bleach yellowing, tumble drying build-up.",[("Why yellow?","Sweat proteins plus deodorant aluminium reactions."),("Prevent it?","Let deodorant dry, wash promptly, avoid softener build-up.")])

# WAVE 3 added 2026-12-13
for eu,us,uk,fr,letter in [(36,4,8,38,"XS-S"),(40,8,12,42,"M"),(42,10,14,44,"M-L")]:
    add(f"eu-{eu}-clothing-size-in-us",f"EU {eu} Clothing Size in US & UK","Sizes","dresses.webp",f"<b>EU {eu} clothing = US {us}, UK {uk}, FR {fr}</b>, about letter {letter}. Clothing sizing, not shoes.",["System","Size"],[f"EU|{eu}",f"US|{us}",f"UK|{uk}",f"FR|{fr}",f"Letter|{letter}"],["Confirm clothing not shoes","Check bust/waist/hips","Between sizes choose by fabric","Verify brand chart"],"Structured: size up. Stretch: stay.", "Confusing clothing with shoe size; FR/EU mix-up.",[(f"Is EU {eu} a medium?","See letter range above; measurements decide."),(f"EU {eu} in FR?","FR "+str(fr)+".")])
for uk,us,eu in [(10,6,38),(14,10,42)]:
    add(f"uk-{uk}-in-us-size",f"UK {uk} in US Size","Sizes","shirt.webp",f"<b>UK {uk} = US {us} = EU {eu} = FR {eu+2}</b>.",["System","Size"],[f"UK|{uk}",f"US|{us}",f"EU|{eu}",f"FR|{eu+2}"],["Subtract 4 for US","Add 28 for EU","Verify measurements","Check garment cut"],"Between sizes: structure up, stretch down.","Adding instead of subtracting.",[(f"UK {uk} in EU?",f"EU {eu}."),("Letter size?","See converter table.")])
for w,us,uk in [(26,2,6),(30,10,14)]:
    add(f"jeans-size-{w}-waist",f"Jeans Size {w} Waist: US, UK, EU & cm","Sizes","jeans.webp",f"<b>W{w} jeans \u2248 US {us}, UK {uk}, EU {uk+28}</b>, labelled {w} in / {round(w*2.54)} cm waist.",["Label","Meaning"],[f"W{w}|{w} in labelled waist","L30|30 in inseam","L32|32 in inseam",f"US|{us} approx.",f"UK|{uk} approx."],["Read W and L","Measure pair that fits","Adjust rise/stretch","Check hips"],"Rigid high-rise may need next W; stretch relaxes.","Label waist vs body waist confusion.",[(f"W{w} L30 meaning?",f"{w}-inch waist, 30-inch inseam."),(f"Is W{w} US {us}?","Approximately.")])
for eu,us,uk,cm in [(38,"7.5","5.5","24.0-24.5 cm"),(40,"9","6.5-7","25.0-25.7 cm")]:
    add(f"eu-{eu}-shoe-size-in-us",f"Women's EU {eu} Shoe Size in US & UK","Sizes","heels.webp",f"<b>EU {eu} \u2248 US {us}, UK {uk}</b>, foot about {cm}.",["EU","US women","UK","Foot"],[f"{eu}|{us}|{uk}|{cm}"],["Measure foot cm","Add wearing room","Match cm","Wide foot size up"],"Closed toe/wide: consider half up.","Converting label to label.",[(f"EU {eu} in UK?",f"UK {uk}."),("Foot length?",cm)])
add("cotton-vs-polyester","Cotton vs Polyester","Fabric care","shirt.webp","<b>Cotton breathes and feels natural; polyester dries fast, resists wrinkles and holds oils.</b>",["Property","Cotton","Polyester"],["Breathability|High|Lower","Drying|Slower|Fast","Wrinkles|More|Few","Odour/oils|Releases|Holds","Care|Easy|Easy, heat-sensitive"],["Consider climate","Consider wash frequency","Check blend ratio","Decide by use"],"Hot days cotton; travel/sport polyester or blend.","Judging blends by one fibre only.",[("Which lasts longer?","Polyester often, cotton ages gracefully."),("Blend benefits?","Balance of both.")])
add("wool-vs-acrylic","Wool vs Acrylic","Fabric care","knitwear.webp","<b>Wool regulates temperature and resists odour; acrylic is cheaper, lighter and easier wash but pills and traps heat.</b>",["Property","Wool","Acrylic"],["Warmth|High, breathable|Warm, less breathable","Odour|Resistant|Holds","Care|Gentle|Easier","Pilling|Less if quality|More","Price|Higher|Lower"],["Check fibre %","Check knit density","Decide wear frequency","Budget care"],"Daily winter: wool/merino. Budget occasional: acrylic blend.","Softness alone as quality.",[("Which is warmer?","Wool, especially breathable warmth."),("Acrylic moths?","Moths prefer wool; store clean.")])
add("modal-vs-lyocell","Modal vs Lyocell","Fabric care","linen.webp","<b>Both regenerated cellulose: modal softer, lyocell stronger wet and cooler.</b>",["Property","Modal","Lyocell"],["Feel|Very soft|Smooth cool","Wet strength|Medium|High","Drape|Soft|Fluid","Care|Gentle|Gentle"],["Check label","Match garment","Wash gently","Dry shaped"],"Frequent wash lyocell; softest drape modal.","Treating as identical.",[("Which shrinks less?","Lyocell usually."),("Which for dresses?","Both; lyocell fluid, modal soft.")])
add("stain-removal-chart","Stain Removal Chart by Stain & Fabric","Stains","laundry.webp","<b>Match stain family to first move: oil degrease, protein cold/enzyme, pigment blot/flush/oxidise, dye solvent.</b> Never dry until gone.",["Stain family","First move","Never"],["Oil/grease|Absorb + degrease|Water first","Protein|Cold + enzyme|Heat","Pigment|Blot + flush|Rubbing","Dye/ink|Solvent transfer|Scrubbing"],["Identify stain","Check fabric/label","Treat family correctly","Inspect before heat"],"Delicates/dry-clean-only: professional first.","One method for all stains; bleach mixing.",[("Universal first step?","Blot and identify; cold rinse if unsure."),("When professional?","Silk, cashmere, lace, valuable.")])
for slug,name,ans,first in [
("how-to-remove-tea-stain","Tea","<b>Cold rinse, pre-treat, oxygen soak if colourfast.</b> Tannin pigment sets with heat.","Cold flush"),
("how-to-remove-tomato-stain","Tomato Sauce","<b>Scrape, cold flush from back, detergent outside-in.</b> Pigment plus oil.","Cold flush from back"),
("how-to-remove-curry-stain","Curry / Turmeric","<b>Degrease first, then oxygen/sun on colourfast fabric.</b> Turmeric dye is stubborn.","Degrease"),
("how-to-remove-berry-stain","Berry","<b>Cold rinse, pre-treat, oxygen soak if safe.</b> Anthocyanin pigment.","Cold rinse"),
("how-to-remove-rust-stain","Rust","<b>Rust remover / oxalic treatment per label; never chlorine bleach.</b> Bleach can set rust.","Rust-specific treatment"),
("how-to-remove-paint-stain","Paint","<b>Water-based paint: rinse wet. Oil paint: solvent before drying.</b> Dried paint may be permanent.","Act while wet")]:
    stain(slug,f"How to Remove {name} Stains from Clothes",ans,["1|"+first,"2|Pre-treat","3|Wash per label","4|Air-dry inspect"],["Blot/scrape","Treat by family","Wash","Inspect before heat"],"Delicates professional; colourfast test first.","Heat, rubbing, wrong bleach.",[("Old stain?","Repeat gentle treatment; may fade."),("White fabric?","Oxygen soak if label allows.")])
cost("cost-to-hem-a-dress","How Much Does It Cost to Hem a Dress?","<b>Simple dress hem $25-60 US / \u00a315-35 UK; lined/layered more.</b>",["Simple|$25-60|\u00a315-35","Lined/layered|$40-90|\u00a330-60","Formal/beaded|$60-150|\u00a340-90"],["Pin with shoes","Count layers","Itemised quote","Final fitting"],"Layers/beading move price most.","Pinning without shoes.",[("Turnaround?","Days to weeks formal."),("Shorten lining too?","Usually yes, charged.")])
cost("cost-to-shorten-sleeves","How Much Does It Cost to Shorten Sleeves?","<b>About $20-50 US / \u00a315-35 UK</b>, more with cuffs, lining, buttons.",["Plain|$20-40|\u00a315-30","Cuff/buttons|$35-65|\u00a325-45","Jacket lined|$40-80|\u00a330-55"],["Pin both sleeves","Check cuff detail","Quote method","Try on"],"Moving cuff up costs more than simple hem.","Measuring only one sleeve.",[("Blazer sleeves?","Buttons/vents raise cost."),("DIY?","Plain sleeves possible.")])
cost("cost-jeans-original-hem","Jeans Original Hem Cost","<b>Original-hem jeans $25-45 US / \u00a315-30 UK</b> to keep factory hem look.",["Standard hem|$15-35|\u00a312-25","Original hem|$25-45|\u00a315-30"],["Pin with shoes","Ask original hem","Check fading match","Try on"],"Worth it for premium/raw denim look.","Cutting before deciding.",[("What is original hem?","Factory hem reattached."),("DIY?","Possible with machine/denim needle.")])
cost("bridesmaid-dress-alterations-cost","Bridesmaid Dress Alterations Cost","<b>Budget $50-150 US / \u00a335-100 UK</b> depending hem, sides, straps, layers.",["Hem|$30-70|\u00a320-45","Take in|$40-90|\u00a325-60","Straps|$20-50|\u00a315-35","Full package|$50-150|\u00a335-100"],["Book early","Correct shoes/underwear","Itemised jobs","Final fitting"],"Book 6-8 weeks before event.","Last-minute rush.",[("Who pays?","Agree with bride upfront."),("Multiple fittings?","Often 1-2.")])
for slug,name,ans,props in [
("what-is-chiffon","Chiffon","<b>Chiffon is a sheer, lightweight plain-weave fabric</b> with soft drape, made from silk or polyester.",["Sheer|Yes","Drape|Fluid","Care|Delicate, snag-prone"]),
("what-is-crepe","Crepe","<b>Crepe has a crinkled, matte surface</b> from twisted yarns; drapey and wrinkle-resistant.",["Surface|Crinkled matte","Drape|Fluid","Care|Check fibre"]),
("what-is-poplin","Poplin","<b>Poplin is a crisp plain weave with fine ribs</b>, classic for shirts.",["Surface|Smooth, fine rib","Feel|Crisp","Care|Easy cotton care"]),
("what-is-twill","Twill","<b>Twill weave makes diagonal ribs</b> — denim is twill — strong and drapey.",["Pattern|Diagonal","Strength|High","Example|Denim, gabardine"]),
("what-is-ponte","Ponte","<b>Ponte is a stable double-knit</b>, smooth, stretchy, structured for dresses/trousers.",["Knit|Double","Stretch|Moderate","Care|Easy gentle"]),
("what-is-boucle","Boucl\u00e9","<b>Boucl\u00e9 is a looped-yarn textured fabric</b>, often wool blends for jackets.",["Texture|Looped","Warmth|High","Care|Gentle, snag care"])]:
    add(slug,f"What Is {name}? Fabric Guide","Fabric care","silk.webp",ans,["Property","Detail"],[x.replace("|","|",1) for x in props],["Read composition","Feel drape/texture","Check care label","Match garment use"],"Fibre content decides care more than fabric name.","Confusing weave name with fibre.",[(f"Is {name.lower()} a fibre?","Usually weave/knit structure; check composition."),("How to wash?","Follow fibre and label.")])

CONSOLIDATED_REDIRECTS={
    "eu-36-clothing-size-in-us":"womens-clothing-size-converter",
    "eu-40-clothing-size-in-us":"womens-clothing-size-converter",
    "eu-42-clothing-size-in-us":"womens-clothing-size-converter",
    "uk-10-in-us-size":"womens-clothing-size-converter",
    "uk-12-in-us-size":"womens-clothing-size-converter",
    "uk-14-in-us-size":"womens-clothing-size-converter",
    "jeans-size-26-waist":"jeans-size-28-waist",
    "jeans-size-30-waist":"jeans-size-28-waist",
    "eu-38-shoe-size-in-us":"eu-39-shoe-size-in-us",
    "eu-40-shoe-size-in-us":"eu-39-shoe-size-in-us",
}
P[:]=[p for p in P if p['slug'] not in CONSOLIDATED_REDIRECTS]
for _prefix in ('','fr','de'):
    for _old in CONSOLIDATED_REDIRECTS:
        _retired=ROOT/_prefix/_old if _prefix else ROOT/_old
        if _retired.exists():shutil.rmtree(_retired)
_redirect_rules=[]
for _prefix in ('','fr/','de/'):
    for _old,_target in CONSOLIDATED_REDIRECTS.items():
        _source='/' + _prefix + _old
        _destination='/' + _prefix + _target + '/'
        _redirect_rules.extend((f'{_source} {_destination} 301',f'{_source}/ {_destination} 301'))
# The repo root is the site root, so the build scripts and data files would be downloadable.
# Pages follows a redirect even when a file matches, which keeps them off the public site.
_private=('build.py','build_i18n.py','chrome.py','updated.json','pages.json','guides.json','extras.json','related.json','fr.json','de.json','fr_detail.json','de_detail.json',
          'PAGE-INVENTORY-AND-VALIDATION.md')  # removed from the repo; Pages kept serving a cached copy
_redirect_rules.extend(f'/{_name} / 302' for _name in _private)
(ROOT/'_redirects').write_text('\n'.join(_redirect_rules)+'\n')

# PER-PAGE DETAIL: every guide carries its own explanation, expectations, checklist and
# one-line summary. Nothing here is shared between pages; the build stops if a guide has no entry.
# detail(slug, why, expect, "check|check|check|check", "Label:text|Label:text|Label:text|Label:text", **overrides)
# Overrides (rows, steps, decision, mistakes, faqs) replace the generic values of loop-generated guides.
DETAIL={}
def detail(slug,why,expect,check,line,**over):
    DETAIL[slug]=dict(why=why,expect=expect,check=check.split('|'),line=[tuple(x.split(':',1)) for x in line.split('|')],over=over)

# -- Sizes
detail("womens-clothing-size-converter",
 "The systems are offsets of one another, not different bodies: UK runs 4 above US, EU 28 above UK and IT 4 above EU, while French labels usually carry the same number as EU. The offsets hold down the whole chart, but each brand's cutting block does not, so the bust column is the tie-breaker.",
 "Expect the row to be right for most high-street brands and one size out for the occasional label that cuts generously. If a brand lists garment measurements, compare them with a piece you already own rather than with the label.",
 "Bust, waist and hips in cm|The system printed on the garment: EU/FR or IT?|Fabric: woven or stretch|The brand's own chart, if it publishes one",
 "Known size:find your row|Offsets:UK +4, EU +32 from US|Bust column:the tie-breaker|Fabric:structure up, stretch down")
detail("eu-38-clothing-size-in-us",
 "On most charts a French 38 and an EU 38 are the same size: Sézane, a French brand, puts its 38 at UK 10 / US 6, and John Lewis lists both under one number. Charts still disagree at the edges: Nike lists French sizes one step higher (EU 38 = FR 40), and Sézane lists its 38 as a German 36. That, and the shoe size with the same number, causes most wrong orders for this size, so check the measurements when the chart is not the brand's own.",
 "Expect an EU 38 to fit a bust of roughly 86–90 cm (34–35.5 in). If your bust is in that band but your hips sit in the next row, buy for the larger measurement in woven fabrics.",
 "Country on the label: EU/FR 38 or IT 38|Bust between 34 and 35.5 in (86–90 cm)|A clothing listing, not footwear|Stretch content on the composition tag",
 "EU 38:US 6 · UK 10|FR label:usually 38|IT label:reads 42|Letter:about S")
detail("what-size-is-a-medium",
 "A letter covers two numeric sizes, so a brand can cut its M at the US 8 end or the US 10 end and both are honest. Add ease, the room designed into an oversized or slim style, and two mediums can differ by several centimetres at the bust.",
 "Expect to be an M in some brands and an S or L in others without your body changing. A bust near 37 in (94 cm) is the centre of the range; at either edge, around 35.5 or 38.5 in, the cut of the garment decides.",
 "Bust measurement against the 35.5–38.5 in (90–98 cm) band|Whether the cut is slim, regular or oversized|The numeric size the brand maps to M|Country the brand sizes for",
 "M:US 8–10|UK:12–14|EU:40–42|Bust:35.5–38.5 in")
detail("jeans-size-28-waist",
 "A W number is the nominal waistband in inches, but women's jeans sit anywhere from the hip to the natural waist, so the same body needs a different W in low-rise and high-rise cuts. Denim with elastane also relaxes by a centimetre or two over a day's wear.",
 "Expect W26, W28 and W30 to track US 2, 6 and 10 only loosely. Measuring the waistband of a pair that fits, laid flat and doubled, gives a better number than any conversion.",
 "Waistband of your best-fitting jeans, laid flat and doubled|Rise: low, mid or high|Elastane percentage|Inseam (the L number), checked separately",
 "W26:66 cm · US 2|W28:71 cm · US 6|W30:76 cm · US 10|Rise:changes where it sits")
detail("eu-39-shoe-size-in-us",
 "EU shoe sizes count in Paris points of two-thirds of a centimetre, while US and UK sizes count in thirds of an inch from different starting points. The scales never line up exactly, which is why EU 39 maps to both US 8 and US 8.5.",
 "Expect half-size disagreement between brands, and up to a full size at EU 35 and EU 42. Foot length in centimetres, measured standing in the evening, settles it: about 24.5–25.0 cm is an EU 39.",
 "Length of the longer foot, standing|Measured late in the day|The sock or tights you will wear|Toe shape: pointed styles need more length",
 "EU 38:24.0–24.5 cm|EU 39:24.5–25.0 cm|EU 40:25.0–25.7 cm|EU 41:25.7–26.4 cm")
detail("bra-size-34c-sister-sizes",
 "Cup letters are not fixed volumes: a C cup on a 34 band holds the same volume as a D on a 32 and a B on a 36. Moving one band size down and one cup letter up therefore keeps the cup and changes only how firmly the band grips.",
 "Expect a sister size to fix a band problem, not a cup problem. If the cups gape or spill on a 34C, the sister sizes will do the same; change the cup letter on the same band instead.",
 "Does the band ride up at the back?|Do the cups gape or spill?|Fastened on the loosest hook when new|Underbust in cm for EU and FR labels",
 "32D:tighter band|34C:your reference|36B:looser band|EU 75C:same size, cm label")
detail("ring-size-7-in-mm",
 "Ring systems describe the same hole in different ways: US sizes step by about 0.8 mm of inside diameter, UK sizes use letters, and the ISO/EU number is simply the inside circumference in millimetres. Converting through millimetres avoids rounding twice.",
 "Expect your finger to vary by up to half a size between a cold morning and a warm evening. A size 7 should pass the knuckle with slight resistance and sit without spinning.",
 "Inside diameter of a ring that fits that finger|The knuckle as well as the finger base|Band width: 6 mm and wider fits tighter|Measured warm, at the end of the day",
 "US 7:17.3 mm across|Circumference:54.4 mm|UK:N½|EU / ISO:54")
detail("necklace-length-18-inches",
 "A chain's drop depends on how much of its length the neck uses up. On a slim neck an 18-inch chain hangs just below the collarbones; on a fuller neck the same chain sits above them, closer to the base of the throat.",
 "Expect a pendant to add its own height to the drop and a heavier chain to pull into a deeper V. If you layer, a 2-inch gap between chains keeps them from tangling.",
 "Neck circumference at the base|Pendant height, bail included|The neckline you will wear it with|An extender chain, if the clasp takes one",
 "16 in:base of neck|18 in:collarbones|20 in:just below|24 in:on the chest")
detail("how-to-measure-bust-waist-hips",
 "Size charts assume three horizontal circumferences taken at fixed landmarks. A tape that dips at the back adds centimetres to the bust; a waist taken at the navel instead of the narrowest point can be out by a full size. Consistency matters more than the tape.",
 "Expect the whole set to take about three minutes. Write the numbers down with the date: bust, waist and hips drift, and a chart is only as good as your last measurement.",
 "Soft tailor's tape, not a metal one|A mirror, to check the tape is level|Unpadded bra or a thin top|Somewhere to note cm and inches",
 "Bust:fullest point|Waist:narrowest point|Hips:fullest point|Inseam:crotch to ankle")
detail("hat-size-7-1-4-in-cm",
 "US hat sizes are the head's circumference in inches divided by pi, in other words its notional diameter, and UK sizes run one-eighth smaller for the same head. EU sizing skips the arithmetic and prints the circumference in centimetres.",
 "Expect 58 cm to be the upper middle of women's sizing, usually labelled L. A felt or straw hat has no give, so half a centimetre matters; knitted beanies ignore the chart.",
 "Head circumference 1 cm above the ears|The hairstyle you will wear under it|Whether the hat has an inner drawstring|Foam size-reducer tape for in-between heads",
 "US 7¼:58 cm|UK:7⅛|EU:58|Letter:L")
detail("womens-glove-size-chart",
 "The numeric glove size is the circumference of the hand around the knuckles in inches, a convention that dates from tailored leather gloves. It says nothing about finger length, which is why two size 7 hands can need different gloves.",
 "Expect leather to ease by a few millimetres with wear and lined winter gloves to feel half a size smaller than unlined ones. Long fingers may need the next size up even when the circumference matches.",
 "Circumference around the knuckles, thumb excluded|Your dominant hand, usually the larger|Middle-finger length if your fingers are long|Lined or unlined glove",
 "6:15.2 cm|7:17.8 cm|7.5:19.1 cm|8:20.3 cm")
detail("womens-belt-size-conversion",
 "A belt's stated size is the distance from the buckle's fold to the middle hole, not its total length. The extra two inches over your body measurement account for the thickness of the fabric and waistband it has to wrap around.",
 "Expect to need two belt sizes if you wear belts both at the natural waist and through jeans loops: the lower measurement is typically several inches larger.",
 "Measurement where the belt will sit, over clothing|An existing belt: buckle fold to the hole you use|Width of your belt loops|Five-hole belt: aim for the third hole",
 "Measure:where it sits|Add:about 2 in|Fasten:middle hole|Label:inches or cm")
detail("petite-size-meaning",
 "Petite patterns are redrafted, not just shortened: the knee, elbow, waistline and bust point all move up so the shaping lands where a shorter frame bends. Hemming a regular garment shortens the leg but leaves the knee and rise in the wrong place.",
 "Expect a petite 8 to have the same bust, waist and hip circumferences as a regular 8. Petite ranges exist in every size, including plus.",
 "Height without shoes|Inseam of trousers that fit|Where a regular waist seam lands on you|Sleeve length from shoulder to wrist",
 "Height:under 5'4\" / 163 cm|Inseam:26–28 in|Rise & torso:shorter|Width:same as regular")
detail("plus-size-meaning",
 "Plus sizes are graded from a different base pattern than straight sizes: room is added at the bust, upper arm, hip and thigh in proportions that scaling up a size 8 would not give. That is why XL and 1X overlap in number but fit differently.",
 "Expect the starting point to move by brand: some begin plus at US 14, others at 16 or 18, and UK and EU retailers usually label by number rather than 1X or 2X.",
 "Bust, waist and hips in cm|Upper arm and thigh if you fit between ranges|Whether the range is 'extended' sizing or true plus grading|Fabric stretch",
 "1X:US 14–16|2X:US 18–20|3X:US 22–24|Cut:regraded, not scaled")
detail("tall-size-meaning",
 "A tall range adds length where a taller body needs it: most in the leg, less in the sleeve, the body and the rise. The width stays that of the regular size. Sizing up instead adds width everywhere and still leaves the sleeves short. There is no shared standard, so each retailer picks its own starting height and its own leg length.",
 "Expect a tall inside leg of 34–36 in (86–91 cm) against 29–32 in for regular, and sleeves 1.5–5 cm longer. If only your legs are long, tall trousers with a regular top is a normal combination.",
 "Your inside leg, measured on trousers that fit|The retailer's tall leg length in inches or centimetres|Sleeve length from shoulder to wrist|Whether tops ride up when you raise your arms",
 "Starts at:172–178 cm|Inside leg:34–36 in (86–91 cm)|Sleeves:1.5–5 cm longer|Width:same as regular")

# -- Fabric care
detail("how-to-wash-cashmere",
 "Cashmere is a fine protein fibre covered in tiny scales. Warm water and agitation make the scales lock together, which is felting, and it cannot be reversed. Biological detergents contain protease enzymes that digest protein, so they slowly thin the fibre.",
 "Expect a correctly washed sweater to come out softer than before and to take about a day to dry flat. Light pilling in the first wears is short fibres working loose, not damage; lift it off with a cashmere comb.",
 "Wool or cashmere detergent, enzyme-free|Basin or wool programme at 30°C or below|Two clean towels for pressing and drying|Cashmere comb for pills",
 "Wash:30°C max|Detergent:enzyme-free|Water out:press, never wring|Dry:flat on a towel")
detail("how-to-wash-silk",
 "Silk loses a noticeable part of its strength when wet, and its dyes are often not fast to water, so soaking and rubbing cause both tears and colour bleed. Alkaline detergents and enzymes roughen the fibre and dull its sheen.",
 "Expect water spots to disappear only if the whole garment is wetted evenly. Washed silk dries in a couple of hours and may feel slightly crisp until it is pressed on the reverse.",
 "Hidden-seam colour test with a damp white cloth|Silk or delicates detergent|Clean towel to roll the water out|Padded hanger away from sunlight",
 "Test:colour on a seam|Wash:cold, a few minutes|Water out:roll in a towel|Press:cool, inside out")
detail("how-to-wash-linen",
 "Linen is flax cellulose: it is stronger wet than dry and tolerates heat, so washing rarely harms it. Its weakness is low elasticity. The fibre creases sharply, and repeated folding on the same line eventually cracks it.",
 "Expect a few per cent of shrinkage on the first wash of linen that was not pre-washed, and expect the cloth to soften with every wash after that.",
 "Half-full drum so the cloth can move|Liquid detergent, which leaves no powder marks on dark linen|Hanger or line ready when the cycle ends|Hot iron or steamer while it is still damp",
 "Wash:30–40°C|Load:half a drum|Dry:on a line, pulled flat|Iron:hot, still damp")
detail("how-to-wash-viscose-rayon",
 "Viscose can lose around half its strength when wet and swells as it absorbs water, so the yarns shift and the garment shrinks or grows as it dries. Most damage comes from twisting, spinning and hanging it while it is heavy with water.",
 "Expect the fabric to feel stiff and smaller when wet; that is normal and relaxes as it dries. Easing it gently back to its measurements and steaming restores the drape.",
 "Garment measurements noted before washing|Mesh bag|Lowest spin setting|Flat rack and a steamer",
 "Before:note the length|Wash:30°C, bagged|Spin:lowest|Dry:flat, eased to size")
detail("cashmere-vs-merino-wool",
 "Both are protein fibres, but cashmere comes from goat undercoat at roughly 14–19 microns while merino sheep's wool runs about 17–24. The finer, shorter cashmere fibre traps more air and feels softer, and for the same reason it abrades and pills sooner.",
 "Expect a merino sweater to tolerate weekly wear and a wool-cycle wash, and a cashmere one to need rest days, hand washing and combing. Two-ply yarn in either fibre lasts markedly longer than single-ply.",
 "Fibre percentage on the label|Ply: single or two-ply|Knit density, judged against the light|How often you will realistically wear it",
 "Softest:cashmere|Toughest:merino|Warmth per gram:cashmere|Easy care:merino")
detail("silk-vs-satin",
 "Satin describes how threads interlace: each warp thread floats over four or more weft threads, leaving long smooth floats that reflect light. Any filament fibre can be woven this way, so the word 'satin' on a label tells you about shine and nothing about fibre.",
 "Expect silk satin to feel cool and then warm quickly against the skin, and polyester satin to stay slick and build static. Silk woven as crepe or twill is still silk, with far less shine.",
 "Composition tag: silk, polyester, acetate or viscose|Care symbols|The reverse side, which is dull on a satin|Price against the claimed fibre",
 "Silk:a fibre|Satin:a weave|Shine:from long floats|Care:follows the fibre")
detail("linen-vs-cotton",
 "Flax fibres are longer, stiffer and conduct heat better than cotton, and linen releases absorbed moisture faster. That is the source of both its cool, dry hand and its creasing. Cotton fibres are finer and twisted, which gives softness and a smoother weave.",
 "Expect linen to feel crisp when new and soften over a season, and cotton to feel the same from the first wear. A cotton-linen blend creases noticeably less than pure linen.",
 "The climate you will wear it in|Your tolerance for visible creases|Fabric weight: shirting or trouser weight|Blend percentage",
 "Hot weather:linen|Smooth finish:cotton|Dries fastest:linen|Easiest ironing:cotton")
detail("viscose-vs-modal-vs-lyocell",
 "All three dissolve wood cellulose and re-spin it; the process differs. Viscose uses a chemical route that leaves a weaker fibre, modal is a modified viscose drawn for higher wet strength, and lyocell is spun directly from a solvent that is largely recovered and reused.",
 "Expect labels to mix them with cotton or elastane. In a blend the fibre that is weakest wet sets the washing rule, so a viscose-rich mix still needs the delicate cycle.",
 "Exact fibre names on the composition tag|Blend percentages|How often the piece will be washed|Garment weight: heavy viscose stretches when hung",
 "Viscose:most drape, weakest wet|Modal:softest|Lyocell:strongest wet|Care:the label decides")
detail("what-does-200-gsm-mean",
 "GSM is mass per unit area: weigh one square metre of the cloth and that is the figure. It rises with thicker yarn and tighter knitting or weaving, so it predicts opacity and warmth reasonably well, but not softness or durability, which depend on fibre and yarn quality. Mills measure it by cutting and weighing a sample of known area; EN 12127 and ISO 3801 describe the method.",
 "Expect the number to be useful only within one garment type. Among the garments checked for this guide, woven shirts are 126–130 gsm, T-shirts 180–240 gsm and hoodies 300 gsm and up, so 200 gsm is a fairly heavy tee and would be a light sweatshirt.",
 "The garment type you are comparing within|Fibre: cotton, lyocell, linen or polyester|Knit or woven|Whether the weight is given in gsm or in oz/yd²",
 "200 gsm:5.9 oz/yd²|Standard tee:150–180 gsm|Heavy tee:230–240 gsm|Hoodie:300–380 gsm")
detail("silk-19-momme-meaning",
 "Momme is a Japanese weight unit applied to silk: the weight in pounds of a piece 45 inches wide and 100 yards long. More momme means more silk per square metre, so the cloth is more opaque and wears longer, but it also drapes less freely.",
 "Expect 19 momme charmeuse to be opaque in dark colours and slightly sheer in white or ivory. The same momme feels thinner in a satin weave than in a crepe de chine.",
 "Weave: charmeuse, crepe de chine or habotai|Colour, since pale shades show through more|Use: garment or bedding|Momme stated for the fabric, not the finished item",
 "1 momme:4.34 g/m²|19 momme:82 g/m²|Blouses & dresses:16–19|Pillowcases:19–25")
detail("waterproof-10000mm-meaning",
 "The rating comes from a hydrostatic head test: water is pressed against the fabric and the height of the column is recorded when the third drop comes through. Rain itself exerts little pressure; kneeling, sitting and rucksack straps exert a lot, which is where low ratings fail.",
 "Expect a new 10,000 mm coat to bead water. When the face fabric starts to darken and soak, the membrane still holds but breathability drops; reproofing the water-repellent finish fixes it.",
 "Seams: fully taped, critically taped or untaped|Breathability rating (g/m²/24h) if you walk fast|Storm flap or waterproof zip|Wash-in or spray-on reproofer",
 "3,000 mm:drizzle|5,000 mm:the commute|10,000 mm:heavy rain|20,000 mm:all day, in the hills")
detail("denim-12-oz-meaning",
 "Denim weight is the weight in ounces of one square yard of the cloth before it is cut. Heavier denim uses thicker yarn, so it resists abrasion and holds creases and fades longer, at the cost of stiffness and warmth.",
 "Expect rigid 12 oz jeans to feel firm for the first ten or so wears and then mould to you. In the same weight with elastane, break-in is almost immediate but the fades are softer.",
 "Composition: 100% cotton or with elastane|The season you will wear them most|Sanforized (pre-shrunk) or unsanforized|Weight quoted per square yard, not per pair",
 "12 oz:407 gsm|Lighter:8–10 oz for summer|Heavier:14 oz+ for hard wear|Stretch:softens any weight")
detail("laundry-care-symbols-chart",
 "Care symbols are an international pictogram system (ISO 3758, managed by GINETEX) that always appears in the same order: wash, bleach, dry, iron, professional care. Each states the most severe treatment the garment tolerates, not the recommended one.",
 "Expect North American labels to use dots for water temperature where European labels print degrees Celsius. One bar under the tub means a gentler cycle; two bars mean very gentle.",
 "All five symbols, read left to right|Bars under the tub|Dots in the iron, one to three|A cross through any symbol",
 "Tub:wash, max °C|Triangle:bleach|Square:drying|Iron & circle:heat, pro care")
detail("how-to-wash-wool",
 "Wool fibres have overlapping scales that ratchet in one direction when the fibre is wet, warm and moved, pulling the fabric tighter with every turn of the drum. Machine-washable wool has had those scales smoothed or coated, which is why its label permits a wool cycle.",
 "Expect wool to need washing far less often than cotton: airing it overnight removes most odour. A wet wool sweater is heavy, so support its full weight when you lift it out.",
 "Label: hand wash, wool cycle or dry clean|Wool detergent with a neutral pH|The lowest spin your machine offers|Flat drying surface away from radiators",
 "Air first:often enough|Wash:30°C wool cycle|Spin:low|Dry:flat, reshaped")
detail("what-is-lyocell",
 "Lyocell is made by dissolving wood pulp in an organic solvent and extruding it into fibre. Because the solvent is recovered and reused in a closed loop, the process releases far fewer chemicals than viscose production. The fibre is smooth-surfaced and absorbs moisture well.",
 "Expect a cool, slightly weighty drape, and some surface fuzzing (fibrillation) if it is washed roughly. Trademarked names on swing tags are still lyocell; the composition label has to use the generic name.",
 "Generic fibre name on the composition label|Blend partners: cotton, elastane or linen|A gentle cycle on your machine|Steamer for finishing",
 "Source:wood pulp|Feel:smooth and cool|Wet strength:higher than viscose|Care:gentle wash, steam")
detail("fabric-care-chart",
 "A mixed load is washed at the conditions of its most fragile item, so sorting by fibre matters more than sorting by colour. Protein fibres (wool, silk, cashmere) set the detergent, regenerated cellulose (viscose) sets the spin, and cotton and linen tolerate almost anything.",
 "Expect three loads to cover most wardrobes: delicates cold, everyday cotton and synthetics at 30–40°C, and sturdy whites or linens warmer. Anything labelled dry clean only stays out of all three.",
 "Care labels of every item in the load|A separate pile for wool, silk and cashmere|Mesh bags for viscose and fine knits|Enzyme-free detergent to hand",
 "Protein fibres:cold, no enzymes|Viscose:low spin, dry flat|Cotton & linen:30–40°C|Denim:inside out, line dry")
detail("cotton-vs-polyester",
 "Cotton is hydrophilic: it absorbs sweat into the fibre, which feels comfortable until it is saturated and then dries slowly. Polyester is hydrophobic and attracts oil: it moves water along its surface and dries fast, but body oils cling to it and feed odour.",
 "Expect a 60/40 cotton-polyester blend to crease less and dry faster than pure cotton while keeping most of the feel. Polyester-rich items do better with a cooler wash and no fabric softener, which coats the fibre and reduces wicking.",
 "Blend ratio on the label|Activity: desk, travel or sport|How quickly it must dry|Iron setting, since polyester melts under a hot iron",
 "Breathes:cotton|Dries fast:polyester|Creases:cotton|Holds odour:polyester")
detail("wool-vs-acrylic",
 "Wool absorbs up to about a third of its weight in moisture vapour without feeling wet and releases it slowly, which is what regulates temperature. Acrylic is a plastic fibre crimped to imitate wool's loft; it insulates but cannot buffer moisture, so it feels clammy once you warm up.",
 "Expect acrylic to pill early, because its strong fibres hold the pills on the surface instead of letting them break off. A wool-rich blend, 70% or more, keeps most of wool's behaviour at a lower price.",
 "Fibre percentages, not the name on the front of the pack|Whether itch is a concern (try merino)|The washing routine you will actually follow|Knit tightness",
 "Breathes:wool|Budget:acrylic|Odour-resistant:wool|Machine wash:acrylic")
detail("modal-vs-lyocell",
 "Modal is made by the viscose route with a modified spinning step that aligns the cellulose, giving a very fine, soft fibre. Lyocell uses a direct solvent process that produces a stronger, more crystalline fibre. Both absorb more moisture than cotton.",
 "Expect modal in underwear, tees and jersey where softness matters, and lyocell in woven shirts, dresses and denim blends where strength matters. Either can pill if it is tumble dried hot.",
 "Knit (often modal) or woven (often lyocell)|Blend with cotton or elastane|Wash frequency|Tumble-dry symbol on the label",
 "Softer:modal|Stronger wet:lyocell|Jersey & underwear:modal|Shirts & dresses:lyocell")
detail("what-is-chiffon",
 "Chiffon is woven from tightly twisted yarns in a loose, balanced plain weave. The twist gives a faintly grainy hand and the open spacing makes it sheer. In silk it is matte and soft; in polyester it is more durable and springier.",
 "Expect chiffon to fray at cut edges and to snag on jewellery. Garments are usually lined or layered, and hems are narrow rolled hems that cost more to alter than a plain one.",
 "Fibre: silk, polyester or viscose|Lining or layering for opacity|Seam and hem finish: rolled or French|Jewellery and bag hardware that could snag",
 "Weave:open plain weave|Yarn:tightly twisted|Look:sheer, matte|Risk:snags and fraying",
 steps=["Read the fibre: silk or polyester","Hold it to the light to judge sheerness","Check the hem is rolled, not folded","Wash bagged, or dry clean silk"],
 decision="Polyester chiffon suits pieces you will wash often; silk chiffon drapes more softly but usually needs dry cleaning.",
 mistakes="Ironing hot directly on the face; washing it loose with zips and hooks; cutting a hem without sealing the edge.",
 faqs=[("Is chiffon a fibre?","No. It is a sheer plain weave made from twisted yarns; the fibre is usually silk or polyester."),("Can you iron chiffon?","On the lowest setting, inside out, through a pressing cloth. Steam held a few centimetres away is safer.")])
detail("what-is-crepe",
 "Crepe gets its pebbled surface from yarns twisted so hard that they kink when the cloth is finished, or from a weave or treatment that imitates the effect. The irregular surface scatters light, hides creases and gives a springy drape.",
 "Expect crepe made with high-twist yarns to shrink noticeably if it is washed when the label says dry clean: water lets the twist relax. Polyester crepe is stable and usually machine washable.",
 "Fibre: wool, silk, viscose or polyester|Dry-clean-only wording|Weight: crepe de chine (light) to wool crepe (suiting)|Whether the texture is woven in or embossed",
 "Surface:pebbled, matte|Cause:high-twist yarns|Drape:fluid, springy|Watch:shrinks if wetted",
 steps=["Identify the fibre on the label","Look for a dry-clean-only symbol","Steam rather than press flat","Hang it to let creases drop"],
 decision="Viscose and wool crepe go to the dry cleaner unless the label clearly allows washing; polyester crepe can take a cool machine wash.",
 mistakes="Washing viscose crepe in water and losing a size; pressing hard and flattening the texture.",
 faqs=[("Is crepe a fibre?","No. It is a texture produced by twisted yarns or a special weave, in silk, wool, viscose or polyester."),("Does crepe wrinkle?","Much less than plain weaves. The pebbled surface disguises creases, and most drop out with steam.")])
detail("what-is-poplin",
 "Poplin is a plain weave with many fine warp threads over fewer, slightly thicker weft threads. That imbalance creates a faint horizontal rib and a smooth, dense, crisp surface that takes a sharp press.",
 "Expect cotton poplin to crease during wear and iron back easily. It is lighter and cooler than oxford cloth and smoother than twill, which is why it is the default for dress shirts and shirt dresses.",
 "Fibre: cotton, or cotton with polyester or elastane|Thread count or 'two-ply' wording on shirts|Opacity in white|Iron setting on the label",
 "Weave:plain, fine rib|Feel:crisp and smooth|Classic use:shirts|Care:washes and irons easily",
 steps=["Check it is cotton or a cotton blend","Wash at 30–40°C","Hang it straight from the machine","Iron while slightly damp"],
 decision="Pure cotton poplin gives the crispest finish; a little polyester or elastane cuts ironing time at some cost in breathability.",
 mistakes="Tumble drying until bone dry and baking in the creases; confusing poplin with thicker oxford cloth.",
 faqs=[("Is poplin a fibre?","No. It is a plain weave with a fine rib, most often in cotton."),("Is poplin good for summer?","Yes. In cotton it is lightweight and breathable, though it shows creases.")])
detail("what-is-twill",
 "In a twill weave each weft thread passes over one warp thread and under two or more, and the pattern steps sideways on every row. The steps form the diagonal rib, and the longer floats let more yarn be packed in, making the cloth dense, strong and supple.",
 "Expect twill to hide soil and creases better than plain weaves and to have a distinct face and back. Denim, chino, gabardine and herringbone are all twills.",
 "Fibre: cotton, wool or a blend|Weight for the garment: chino or denim|Direction of the diagonal on the face|Shrinkage note on cotton twills",
 "Mark:diagonal rib|Strength:high|Family:denim, chino, gabardine|Drape:supple for its weight",
 steps=["Look for the diagonal line on the face","Read the fibre content","Wash dark twills inside out","Press along the diagonal"],
 decision="For hard-wearing trousers choose a mid- to heavyweight cotton twill; for tailoring, wool gabardine drapes better.",
 mistakes="Washing indigo twill with light colours; ironing the face until it turns shiny.",
 faqs=[("Is twill a fibre?","No. It is a weave recognisable by its diagonal rib, made in cotton, wool, silk or synthetics."),("Is denim a twill?","Yes. Denim is a cotton twill with a dyed warp and an undyed weft.")])
detail("what-is-ponte",
 "Ponte (ponte di Roma) is a double knit: two layers of jersey knitted together on two needle beds. The result is thicker and firmer than single jersey, looks the same on both sides, does not curl at cut edges and recovers its shape after stretching.",
 "Expect ponte to behave like a comfortable woven: it holds a trouser crease and skims rather than clings. Quality varies with fibre and weight; a heavier ponte with a little elastane keeps its shape longest.",
 "Fibre mix: viscose, polyester, nylon, elastane|Weight, since heavier holds its shape better|Recovery: stretch it and watch it return|Wash-cool symbol",
 "Structure:double knit|Stretch:moderate, good recovery|Look:smooth, same both sides|Use:trousers, dresses, blazers",
 steps=["Check the elastane percentage","Stretch and release to test recovery","Wash cool, inside out","Dry flat or on a hanger, without tumble heat"],
 decision="For trousers and blazers pick a heavier ponte; a lighter one suits dresses but shows more of what is underneath.",
 mistakes="Tumble drying hot and breaking down the elastane; hanging a heavy ponte dress wet so that it lengthens.",
 faqs=[("Is ponte a fibre?","No. It is a double-knit structure, usually in viscose, polyester and elastane blends."),("Does ponte stretch out?","Good ponte recovers well. Heat is what damages the elastane, so wash cool and avoid the dryer.")])
detail("what-is-boucle",
 "Bouclé yarn is made by plying a loose, overfed strand around a tight core so that it forms loops along its length; the word is French for curled. Woven or knitted, those loops give a nubby, textured surface that traps air.",
 "Expect the loops to catch on rings, bag clasps and hook-and-loop fastenings. A pulled loop can usually be eased through to the reverse with a blunt needle rather than cut.",
 "Fibre: wool, mohair, cotton or acrylic blends|Lining, which most bouclé jackets have|Loose loops at cuffs and pockets|Dry-clean-only wording",
 "Yarn:looped|Surface:nubby, textured|Warmth:high|Risk:snagged loops",
 steps=["Read the fibre mix on the label","Check cuffs and pocket edges for pulls","Brush lightly, never scrub","Dry clean structured jackets"],
 decision="A lined wool-blend bouclé jacket belongs at the dry cleaner; an unlined knit bouclé can often be hand washed cold and dried flat.",
 mistakes="Cutting a pulled loop; hanging knit bouclé so that it stretches; wearing it under rough bag straps.",
 faqs=[("Is bouclé a fibre?","No. It is a looped yarn and the fabric made from it, commonly in wool blends."),("How do you fix a snag in bouclé?","Push the pulled loop through to the wrong side with a blunt needle; do not cut it.")])

# -- Stains
detail("how-to-remove-grease-stain",
 "Cooking oil and butter are non-polar, so plain water cannot dissolve them and only spreads the mark through the weave. An absorbent powder draws liquid oil out by capillary action; a surfactant such as dish soap then surrounds what remains so the wash can carry it away.",
 "Expect a grease mark to look gone while the fabric is wet and to reappear as a darker patch when dry. That is why the air-dry check matters: a second round of dish soap usually finishes it.",
 "Cornflour, talc or baking soda|Clear dish soap, since coloured ones can tint pale fabric|Soft toothbrush|Somewhere to air-dry before you decide",
 "Absorb:powder, 30 min or more|Degrease:dish soap|Wash:warmest the label allows|Check:air-dry first")
detail("how-to-remove-red-wine-stain",
 "Red wine's colour comes from anthocyanins and tannins, plant pigments that bond to fibres as the stain dries and oxidises. Flushing from the back pushes them out the way they came in; oxygen bleach then breaks the remaining colour molecules without stripping most dyes.",
 "Expect a fresh spill on cotton to come out fully and a dried one to need a soak of several hours. A faint grey-blue shadow after washing is residual tannin and responds to a second oxygen soak.",
 "White cloths or kitchen paper|Cold running water|Oxygen bleach (sodium percarbonate)|Colourfast test on an inside seam",
 "Blot:lift, don't rub|Flush:cold, from the back|Soak:oxygen bleach|Check:before any heat")
detail("how-to-remove-deodorant-stains",
 "White marks are antiperspirant salts and waxes sitting on the surface. The stiff or yellow patch that builds up over months is aluminium salts combined with sweat proteins and skin oils, bonded into the fibre, which is why ordinary washing does not shift it.",
 "Expect several treatments for build-up that has been tumble dried many times. Letting antiperspirant dry before you dress, and washing shirts after each wear, stops it returning.",
 "Dry cloth or clean nylon stocking for fresh marks|White vinegar|Oxygen bleach or enzyme pre-treater|Soft brush",
 "White marks:rub off dry|Stiff build-up:vinegar soak|Yellowing:enzyme or oxygen soak|Then:wash, no softener")
detail("how-to-remove-ink-from-clothes",
 "Ballpoint ink is dye in an oily paste that water does not dissolve. Alcohol does, but it only makes the ink mobile: the stain leaves the garment when it wicks into something absorbent underneath, so the paper matters as much as the solvent.",
 "Expect to move to a clean patch of paper many times. Fountain-pen and washable inks respond to water and detergent instead; permanent marker rarely comes out completely.",
 "Rubbing alcohol (isopropyl) or alcohol hand gel|A stack of white kitchen paper|Cotton buds or a white cloth|Fibre check: no acetate or triacetate",
 "Paper:under the stain|Alcohol:dab from the back|Shift:to clean paper often|Wash:once the ink stops moving")
detail("how-to-remove-blood-stain",
 "Blood is mostly protein, with haemoglobin giving the colour. Warm or hot water makes the proteins coagulate and bind to the fibre, like egg white setting. Cold water keeps them soluble, and protease enzymes in biological detergent cut them into pieces that rinse away.",
 "Expect fresh blood to rinse out almost completely under a cold tap. Dried stains need a cold soak first; on washable whites, 3% hydrogen peroxide lifts what is left.",
 "Cold tap|Biological (enzyme) detergent for cotton and synthetics|3% hydrogen peroxide, for whites only|No enzymes on wool or silk",
 "Rinse:cold, from the back|Soak:cold, if dried|Treat:enzyme detergent|Wash:cold, check before heat")
detail("how-to-remove-foundation-makeup",
 "Liquid foundation is pigment suspended in oils or silicones, designed to resist water and stay on skin. On fabric the oil carries the pigment into the weave, so the oil has to be broken down first; once it has gone, the pigment has nothing holding it.",
 "Expect powder products to need no liquid at first: shake or blow them off, then treat any trace. Long-wear and waterproof formulas often need micellar water or an oil-free makeup remover before dish soap.",
 "Blunt knife or spoon to lift the excess|Clear dish soap or micellar water|White cloth for blotting|Oxygen bleach for white collars",
 "Lift:don't smear|Degrease:dish soap|Blot:pigment onto a cloth|Wash:air-dry and check")
detail("how-to-remove-grass-stain",
 "A grass stain is chlorophyll and other plant pigments mixed with proteins from the crushed leaf, ground into the fabric under pressure. The pigments behave like a dye, so the stain needs enzymes for the protein part and time for the detergent to loosen the colour.",
 "Expect the knees of cotton trousers to need a 15–30 minute pre-treat and sometimes a second wash. Sunlight helps fade a faint green trace on whites.",
 "Biological liquid detergent or enzyme stain remover|Old toothbrush|Cool water|Oxygen bleach for whites",
 "Brush:off dry debris|Pre-treat:enzyme, 15–30 min|Wash:cool|Dry:in daylight, then check")
detail("how-to-remove-sunscreen-stain",
 "Two things stain: the oily base, and avobenzone, a common UVA filter that reacts with iron in hard water to form rust-coloured marks. Chlorine bleach intensifies that reaction, which is why bleached whites sometimes come out with orange collars and straps.",
 "Expect yellow-orange marks to appear after washing rather than before. A rust-stain remover or an acid such as lemon juice shifts them where ordinary detergent does not.",
 "Dish soap for the oily part|Oxygen bleach, never chlorine|Rust remover or lemon juice for orange marks|A mineral (zinc or titanium) sunscreen if it keeps happening",
 "Degrease:dish soap|Orange marks:treat as rust|Soak:oxygen bleach|Never:chlorine bleach")
detail("how-to-remove-coffee-stain",
 "Coffee stains with tannins and the brown compounds formed during roasting, which are water-soluble when fresh and bind as they dry. Milk adds protein and fat, so a latte stain is a combination stain and needs detergent as well as flushing.",
 "Expect black coffee to rinse out of cotton almost entirely if it is flushed within minutes. Old stains on pale fabric usually leave a tan ring that an overnight oxygen soak removes.",
 "Cold running water|Liquid detergent for milky coffee|Oxygen bleach for the tan ring|White cloth for blotting",
 "Blot:straight away|Flush:cold, from the back|Milk in it?:add detergent|Tan ring:oxygen soak")
detail("how-to-remove-chocolate-stain",
 "Chocolate is three stains in one: cocoa butter (fat), cocoa solids (tannin pigment) and, in milk chocolate, dairy protein. Heat melts the fat deeper and sets the protein, so the order is scrape, cold, degrease, then deal with the brown.",
 "Expect to harden soft chocolate first: a few minutes in the freezer lets it flake off cleanly. The brown shadow that survives washing is cocoa pigment and yields to an oxygen soak.",
 "Blunt knife|Freezer or an ice cube to harden it|Dish soap or biological detergent|Oxygen bleach for the remaining shadow",
 "Harden:chill, then scrape|Rinse:cold, from the back|Degrease:dish soap|Shadow:oxygen soak")
detail("how-to-remove-lipstick-stain",
 "Lipstick is pigment and dye bound in waxes and oils so that it stays put and repels water. On fabric the wax has to be dissolved before the colour can move, which is why a solvent or an oily makeup remover works and water alone smears it.",
 "Expect long-wear and liquid matte lipsticks to be the hardest: their film-forming ingredients resist both water and oil and may need several rounds of alcohol.",
 "Blunt knife to lift the surface layer|Rubbing alcohol or oil-based makeup remover|Several white cloths|Dish soap for the oily ring left behind",
 "Scrape:lift the wax|Dab:solvent, from the back|Blot:onto a clean cloth|Finish:dish soap, then wash")
detail("how-to-remove-sweat-yellow-stains",
 "Sweat itself is nearly colourless. The yellow comes from proteins and skin oils in sweat reacting with the aluminium compounds in antiperspirant, then being baked in by the dryer. Chlorine bleach reacts with those proteins and turns the patch a darker yellow.",
 "Expect to soak for at least an hour, and overnight for old stains. Collars and underarms on white cotton recover best; the same stain on elastane-rich fabric may only lighten.",
 "Oxygen bleach or an enzyme pre-soak|A bowl large enough to submerge the area|Soft brush|No chlorine bleach on these items",
 "Soak:enzyme or oxygen, 1 h or more|Brush:work it in gently|Wash:warmest the label allows|Dry:sun or air, check first")
detail("stain-removal-chart",
 "Stain removers work by one of four mechanisms: surfactants lift oil, enzymes digest protein and starch, oxidisers break colour molecules, and solvents dissolve dyes and waxes. Matching the mechanism to the stain is the whole method; the wrong one often fixes the stain in place.",
 "Expect combination stains such as chocolate, tomato sauce and makeup to need two steps: remove the oily part first, then treat the colour. An unknown stain is safest treated cold with detergent before anything stronger.",
 "Dish soap, for oil|Biological detergent, for protein|Oxygen bleach, for colour|Rubbing alcohol, for ink and dye",
 "Oil:absorb, degrease|Protein:cold, enzymes|Pigment:flush, oxidise|Dye & ink:solvent transfer")
detail("how-to-remove-tea-stain",
 "Tea is rich in tannins, the same family of compounds used to tan leather and dye cloth, so it behaves like a weak dye. Black tea stains more than green, and tea with milk adds protein that hot water will set.",
 "Expect a fresh spill to fade to nothing with a cold flush and a normal wash. The brown ring in an old stain is oxidised tannin; it needs an oxygen soak of a few hours, not harder scrubbing.",
 "Cold running water|Liquid detergent|Oxygen bleach for set-in rings|White vinegar for delicate fabrics",
 "Flush:cold, from the back|Detergent:work in, 10 min|Old ring:oxygen soak|Check:before the dryer",
 rows=["1|Cold flush from the back","2|Liquid detergent, 10 min","3|Oxygen soak if a ring remains","4|Wash, air-dry and inspect"],
 steps=["Blot up the excess","Flush with cold water","Work in liquid detergent","Soak old stains in oxygen bleach"],
 decision="Milk in the tea? Keep everything cold and use detergent before any soak. Silk or wool: dab with diluted white vinegar and take valuable pieces to a cleaner.",
 mistakes="Pouring boiling water through milky tea; using bar soap, which can set tannin; tumble drying a faint ring.",
 faqs=[("Does tea stain permanently?","Rarely on washable fabric. Even old tannin rings usually lift with a long oxygen-bleach soak."),("Is green tea easier to remove than black?","Yes. It contains less of the dark oxidised tannin, so a cold flush and a wash are normally enough.")])
detail("how-to-remove-tomato-stain",
 "Tomato sauce stains with lycopene, a red pigment that dissolves in oil rather than water, carried by the cooking oil in the sauce. That is why a washed tomato stain often leaves an orange shadow: the oil went, some lycopene stayed.",
 "Expect the orange shadow to fade in direct sunlight, because lycopene breaks down under UV. A few hours on a windowsill or washing line often finishes a stain the wash could not.",
 "Spoon or blunt knife|Dish soap|Cold running water|A sunny spot for drying",
 "Scrape:lift, don't spread|Flush:cold, from the back|Degrease:dish soap|Fade:dry in sunlight",
 rows=["1|Scrape off the sauce","2|Cold flush from the back","3|Dish soap, outside in","4|Wash, then dry in sunlight"],
 steps=["Lift solids with a spoon","Flush cold from the reverse","Work dish soap from the edge inward","Sun-dry to fade the orange"],
 decision="Synthetics hold lycopene more than cotton, so expect to repeat. Dry-clean-only pieces: blot, then take them in and name the stain.",
 mistakes="Rubbing sauce into the weave; hot water before the oil is out; giving up before trying sunlight.",
 faqs=[("Why is the stain still orange after washing?","The oil-soluble pigment lycopene remains. Dish soap and drying in direct sun usually clear it."),("Does ketchup come out the same way?","Yes. It has less oil than cooked sauce, so a cold flush and detergent often work first time.")])
detail("how-to-remove-curry-stain",
 "The yellow in curry is curcumin from turmeric, a strong natural dye that dissolves in oil and alcohol but barely in water. It also changes colour with pH: alkaline detergent turns the stain red-brown, which looks alarming but is the same stain.",
 "Expect the mark to turn reddish when detergent touches it and back to yellow when rinsed. Sunlight is the most effective finisher, since curcumin fades quickly under UV.",
 "Dish soap for the oil|Rubbing alcohol or glycerine for the dye|Oxygen bleach for whites|Direct sunlight",
 "Scrape:no rubbing|Degrease:dish soap|Dye:alcohol dab or oxygen soak|Fade:sunlight",
 rows=["1|Scrape, then dish soap","2|Dab alcohol on the yellow","3|Oxygen soak if colourfast","4|Wash, dry in direct sun"],
 steps=["Lift residue without spreading it","Degrease with dish soap","Dab the yellow with alcohol","Sun-dry, and repeat if needed"],
 decision="Whites and colourfast cottons can take an oxygen soak; on silk, wool or anything dry-clean-only, blot and go to a professional the same day.",
 mistakes="Panicking when detergent turns it red; chlorine bleach; tumble drying before the yellow has gone.",
 faqs=[("Why did the curry stain turn red?","Curcumin is a pH indicator and reddens in alkaline detergent. It returns to yellow when rinsed."),("Does sunlight really remove turmeric?","Yes. Curcumin is not light-fast, so a day in direct sun fades most of the remaining colour.")])
detail("how-to-remove-berry-stain",
 "Berries are coloured by anthocyanins, water-soluble pigments that shift from red towards blue-purple as conditions turn alkaline. Soap and alkaline detergents can therefore turn a red berry mark blue and help it grip; a mild acid keeps it soluble.",
 "Expect fresh juice to flush out of sturdy cotton under cold water. A blue-grey trace after washing means pigment is still there; lemon juice or white vinegar followed by an oxygen soak clears it.",
 "Cold running water|White vinegar or lemon juice|Oxygen bleach for the last trace|No bar soap",
 "Flush:cold, from the back|Acid:vinegar or lemon, 5 min|Soak:oxygen bleach|Check:blue trace means repeat",
 rows=["1|Cold rinse from the back","2|White vinegar or lemon juice","3|Oxygen soak if colourfast","4|Wash, air-dry and inspect"],
 steps=["Remove any fruit pulp","Flush cold from the reverse","Apply a mild acid briefly","Oxygen-soak what remains"],
 decision="Colours: test vinegar on a seam first. Silk and wool: cold water and blotting only, then a cleaner.",
 mistakes="Bar soap, which can turn the stain blue and set it; hot water; ironing over a faint mark.",
 faqs=[("Why did the berry stain turn blue?","Anthocyanin pigments turn blue in alkaline conditions such as soap. An acid rinse reverses it."),("Do blueberry and raspberry need different treatment?","No. Both are anthocyanin stains; darker berries simply need a longer soak.")])
detail("how-to-remove-rust-stain",
 "Rust is iron oxide, a mineral deposit rather than an organic stain, so detergents, enzymes and oxygen bleach have nothing to act on. It has to be dissolved by an acid, oxalic or citric, that converts the iron into a soluble salt you can rinse away.",
 "Expect the orange to fade within minutes of applying an acid treatment. Rinse thoroughly afterwards: acid left in the cloth weakens cotton and linen over time.",
 "Commercial rust remover, or lemon juice and salt|Gloves for oxalic-acid products|Plenty of rinse water|The source: a rusty hanger, zip or machine drum",
 "Acid:lemon or rust remover|Wait:until the orange fades|Rinse:thoroughly|Never:chlorine bleach",
 rows=["1|Lemon juice and salt, or rust remover","2|Leave until the mark fades","3|Rinse very thoroughly","4|Wash, air-dry and inspect"],
 steps=["Find and remove the rust source","Apply the acid treatment","Rinse until no product remains","Wash as the label allows"],
 decision="Washable whites and colourfast fabrics: treat at home. Silk, wool, acetate and anything dry-clean-only: leave it to a professional, because the acid can damage them.",
 mistakes="Chlorine bleach, which turns rust darker and permanent; leaving acid to dry in the fabric; ignoring the rusty object that caused it.",
 faqs=[("Why does bleach make rust stains worse?","Chlorine oxidises the iron further and fixes a darker brown mark in the fibre."),("Does lemon juice work on rust?","Yes, on light marks. Citric acid dissolves iron oxide; salt and sunlight speed it up.")])
detail("how-to-remove-paint-stain",
 "Paint is pigment held in a binder designed to form a permanent film as it dries. Emulsion (latex, acrylic) binders stay water-soluble only while wet; oil-based and gloss paints need white spirit or turpentine. Once the film has cured, removal means softening and scraping it.",
 "Expect wet water-based paint to rinse out fully and dried paint to leave at least a stiff shadow. Check the tin: its clean-up instructions name the right solvent for that paint.",
 "The paint tin, for its clean-up instructions|Warm water and dish soap for emulsion|White spirit for oil-based paint|Blunt knife and an old toothbrush",
 "Identify:water- or oil-based|Wet emulsion:rinse and soap|Oil paint:white spirit, from the back|Dried:soften, scrape, repeat",
 rows=["1|Scrape off the wet excess","2|Emulsion: rinse with warm water and dish soap","3|Oil-based: dab white spirit from the back","4|Wash, air-dry and inspect"],
 steps=["Read the tin to identify the paint","Scrape, don't wipe","Match water or solvent to the paint","Wash only once the colour is out"],
 decision="Never use solvent on acetate or triacetate, and test it on a seam elsewhere. Dried paint on a garment you value is a job for a dry cleaner.",
 mistakes="Letting it dry to deal with later; wiping and spreading it; putting solvent-treated clothes in the dryer.",
 faqs=[("Can dried paint be removed from clothes?","Sometimes. Dried emulsion may soften with rubbing alcohol and scraping; cured oil paint is usually permanent."),("Is acrylic craft paint the same as wall emulsion?","It behaves the same way: water-soluble while wet, a plastic film once dry.")])

# -- Alteration costs
detail("cost-to-hem-pants",
 "A plain hem is unpicking, marking, cutting, pressing and one line of stitching: fifteen to twenty minutes of bench time. The price climbs when the tailor must also handle a lining, rebuild a cuff or reattach a factory jeans hem.",
 "Expect a two-to-seven-day turnaround, with same-day service at a surcharge in many shops. Wash new trousers once before hemming so that any shrinkage happens first.",
 "The shoes you will wear with them|Trousers already washed once|Your choice of break: none, slight or full|Whether you want the spare fabric kept inside",
 "Plain hem:$10–35 / £10–20|Jeans:$15–35 / £12–25|Original hem:$25–45 / £15–30|Lined or cuffed:$30–60 / £20–40")
detail("cost-to-alter-a-dress",
 "Dress alterations are priced per operation, and each one is multiplied by the dress's construction: a lined dress means every seam is opened and closed twice, and each extra skirt layer is a separate hem. A quote that gives one figure hides which jobs are in it.",
 "Expect two fittings for anything beyond a hem: one to pin, one to check. Formal dresses commonly take two to three weeks in wedding season.",
 "Shoes and underwear for the event|A list of what bothers you: length, bust, waist, straps|Number of skirt layers, and whether it is lined|The event date, less a week's margin",
 "Hem:$25–60 / £15–35|Take in sides:$30–75 / £20–45|Straps:$15–40 / £10–25|Zip:$30–80 / £18–35")
detail("cost-to-replace-zipper",
 "The zip itself costs very little; you are paying for unpicking the old one, opening any lining or facing, setting the new zip straight and closing everything again. Invisible zips and coat zips take longest, which is why they sit at the top of the range.",
 "Expect the tailor to supply the zip and match its colour and length. A coat zip can take a week because heavy two-way zips are often ordered in.",
 "Is it the slider or the teeth that failed?|Zip type: invisible, metal jeans, plastic coil or two-way|Lined or unlined garment|A photo of the zip pull if you want it matched",
 "Slider repair:$10–25 / £8–18|Pants or skirt:$15–45 / £15–25|Dress:$30–80 / £18–35|Coat:$60–100 / £25–50")
detail("cost-to-take-in-waist-pants",
 "Most trousers carry spare seam allowance at the centre back for exactly this job, so a small reduction is one seam and a waistband join. Jeans and trousers with a continuous waistband need the band cut and rebuilt, and that extra labour is the upper price band.",
 "Expect a limit of about 5 cm (2 in) before the back pockets visibly move towards each other. Above that, a tailor may suggest taking in the side seams as well, at added cost.",
 "How much excess, pinned while you wear them|Centre-back seam allowance, visible inside|Belt loop at the centre back|How the seat and hips fit, not just the waist",
 "Centre-back seam:$18–40 / £15–30|Waistband rebuild:$35–65 / £25–45|Elastic waist:$15–35 / £12–25|Limit:about 5 cm / 2 in")
detail("hem-pants-at-home-vs-tailor",
 "The saving from doing it yourself is the tailor's fee minus your materials and time. It is real on a straight, unlined trouser and disappears once the job needs skills or machinery you do not have, such as chain-stitching denim or re-lining a cuff.",
 "Expect iron-on hem tape to be a semi-permanent fix: it holds well on light woven fabrics and tends to peel on heavy or stretchy cloth after repeated washing. A hand-sewn blind hem is permanent.",
 "Iron and pressing cloth|Hem tape, or a needle and matching thread|Pins and a ruler or hem gauge|The shoes you will wear",
 "Hem tape:$5–10, 20–40 min|Hand stitch:45–90 min|Machine:30–60 min|Tailor:$10–35, 2–7 days")
detail("clothing-alteration-price-list",
 "Tailors rarely publish a single price because the same job name covers different amounts of work. A range captures the spread between an unlined high-street garment in a small town and a lined piece in a big city; the US and UK ranges were compiled separately, not converted.",
 "Expect the lower figure for simple construction outside major cities and the upper figure for lined garments in the largest ones. Rush service typically adds a surcharge.",
 "Garment type, and whether it is lined|Each job named separately|Your city tier: major, mid-size or small|Your deadline, to see whether a rush fee applies",
 "Pants hem:$10–35 / £10–20|Dress hem:$25–60 / £15–35|Waist:$18–55 / £15–35|Sleeves:$20–50 / £15–35")
detail("cost-to-hem-a-dress",
 "A dress hem is priced by its circumference and its layers. A straight shift has about a metre and a half of hem; a full circle skirt has several times that, and a lined or tulle-layered dress repeats it for each layer. Beaded hems are unpicked and re-sewn by hand.",
 "Expect the tailor to mark the hem while you stand in your shoes and turn slowly. Bias-cut and circle skirts are often hung for a day before cutting, because they drop unevenly.",
 "Event shoes|Number of layers, counted at the hem|Hem type: plain, rolled, horsehair or beaded|Time to let a bias skirt hang",
 "Simple:$25–60 / £15–35|Lined or layered:$40–90 / £30–60|Formal or beaded:$60–150 / £40–90|Driver:layers and sweep")
detail("cost-to-shorten-sleeves",
 "A plain sleeve is shortened at the hem like a trouser leg. A shirt cuff has to be removed and reset with its placket, and a jacket sleeve with working buttonholes cannot be shortened from the cuff at all: it is taken up from the shoulder, a far bigger job.",
 "Expect a tailor to check both arms, since they often differ by up to a centimetre. For jackets, about a centimetre of shirt cuff showing is the usual target.",
 "The shirt you will wear under a jacket|Cuff type: plain hem, buttoned cuff, or vent with buttons|Working or decorative buttonholes|Lining",
 "Plain:$20–40 / £15–30|Cuffs & buttons:$35–65 / £25–45|Lined jacket:$40–80 / £30–55|Working buttonholes:shoulder job")
detail("cost-jeans-original-hem",
 "For an original hem the tailor cuts off the factory hem, shortens the leg and sews the old hem back on just above its stitching, hiding the join in the fold. You keep the factory thread colour and the worn, roped fading that a new hem takes months to develop.",
 "Expect a faint ridge on the inside where the hem is rejoined. On a strongly tapered leg the removed hem may be narrower than the new leg opening, which limits how much can be taken up.",
 "The shoes you wear with these jeans|Length pinned on both legs|How distinctive the existing hem fading is|Leg taper at the new length",
 "Standard hem:$15–35 / £12–25|Original hem:$25–45 / £15–30|Keeps:factory stitch and fade|Leaves:a small inside ridge")
detail("bridesmaid-dress-alterations-cost",
 "Bridesmaid dresses are ordered from a size chart, usually by the largest measurement, so most need at least a hem and often the bodice taken in. A chiffon skirt with a lining means two or three hems, which is why even a simple length change reaches the middle of the range.",
 "Expect the first fitting about six to eight weeks before the wedding and a final one a week or two before. Ask whether steaming or pressing is included in the price.",
 "The exact shoes and bra|The dress in hand before you book|Wedding date and any travel dates|Who pays: confirm with the bride early",
 "Hem:$30–70 / £20–45|Take in:$40–90 / £25–60|Straps:$20–50 / £15–35|Book:6–8 weeks ahead")

# Optional second table and extra FAQs (extras.json) for guides whose topic is one value on a scale:
# the table shows the rest of the scale. FR/DE text lives in fr_detail.json / de_detail.json under "extra".
EXTRA=json.loads((ROOT/'extras.json').read_text())
_p_by_slug={p['slug']:p for p in P}
for _slug,_x in EXTRA.items():
    _p_by_slug[_slug]['faqs']=list(_p_by_slug[_slug]['faqs'])+[tuple(f) for f in _x['faqs']]
def extra_table(p):
    x=EXTRA.get(p['slug'])
    if not x: return ''
    head=''.join(f'<th>{esc(c)}</th>' for c in x['cols'])
    body=''.join('<tr'+(' class="hot"' if i==x['hot'] else '')+'>'+''.join(f'<td>{esc(c)}</td>' for c in r)+'</tr>' for i,r in enumerate(x['rows']))
    return (f'<section class="extra"><span class="mono" style="color:var(--accent)">{esc(x["label"])}</span><h2>{esc(x["heading"])}</h2>'
            f'<p style="font-size:18px;max-width:860px">{esc(x["intro"])}</p><div class="table-wrap"><table><tr>{head}</tr>{body}</table></div>'
            f'<p style="color:var(--grey)">{esc(x["note"])}</p></section>')
_missing=[p['slug'] for p in P if p['slug'] not in DETAIL]
_unknown=[s for s in DETAIL if s not in {p['slug'] for p in P}]
if _missing or _unknown:
    raise SystemExit(f"DETAIL out of step with the guide list. Missing: {_missing}. Unknown: {_unknown}.")
for _p in P:
    _p.update(DETAIL[_p['slug']]['over'])

IMG_OVERRIDE={
"how-to-remove-red-wine-stain":"wine.webp","how-to-remove-foundation-makeup":"makeup.webp",
"how-to-remove-grass-stain":"grass.webp","how-to-remove-sunscreen-stain":"sunscreen.webp",
"how-to-remove-deodorant-stains":"shirt.webp","how-to-remove-ink-from-clothes":"measuring.webp",
"how-to-remove-blood-stain":"knitwear.webp","how-to-wash-silk":"silk.webp","silk-vs-satin":"silk.webp",
"silk-19-momme-meaning":"silk.webp","how-to-wash-linen":"linen.webp","linen-vs-cotton":"linen.webp",
"laundry-care-symbols-chart":"iron.webp","cost-to-replace-zipper":"sewing.webp",
"cost-to-take-in-waist-pants":"jeans.webp","cost-to-alter-a-dress":"dresses.webp",
"clothing-alteration-price-list":"sewing.webp","waterproof-10000mm-meaning":"sunscreen.webp",
"how-to-wash-viscose-rayon":"dresses.webp","viscose-vs-modal-vs-lyocell":"linen.webp",
}
for _p in P:
    if _p['slug'] in IMG_OVERRIDE: _p['img']=IMG_OVERRIDE[_p['slug']]

# UNIQUE THUMBNAIL RULE: every guide gets its own image, never reused across topics
import glob as _glob
_pool=sorted([_pathlib.Path(x).name for x in _glob.glob(str(ROOT/"assets"/"img-*.webp"))])
_used=set(); _pi=0
for _p in P:
    if _p['img'] in _used:
        while _pi < len(_pool) and _pool[_pi] in _used: _pi+=1
        if _pi < len(_pool): _p['img']=_pool[_pi]; _pi+=1
    _used.add(_p['img'])

# Hand-picked covers: assets/cover-<slug>.webp, when present, is that guide's own photo (checked for subject, Dec 2026).
for _p in P:
    if (ROOT/"assets"/("cover-"+_p['slug']+".webp")).exists(): _p['img']="cover-"+_p['slug']+".webp"

CLUSTERS=["Sizes","Fabric care","Stains","Alteration costs"]
def esc(s): return html.escape(str(s))
def clabel(c): return {"Alteration costs":"Alterations & repair"}.get(c,c)  # displayed section name; the data key stays
# Full-question FAQs for stain guides (same facts as before, written as complete questions and sentences).
FAQ_FULL={'how-to-remove-grease-stain': [('How do you get an old grease stain out of clothes?',
                                 'Repeat the same two steps: absorb with powder, then degrease with dish soap. A stain that has been set by heat may need professional cleaning.'),
                                ('How do you remove grease from jeans?', 'Use the same method: absorb, degrease, then wash. Denim tolerates a warmer wash if the care label allows it.')],
 'how-to-remove-red-wine-stain': [('How do you remove a dried red wine stain?', 'Wet the stain again, then soak it with an oxygen-based product if the fabric allows. Repeat the soak until the mark is gone.'),
                                  ('How do you get red wine out of a white shirt?', 'A white shirt is the best case for a wine stain. An oxygen soak usually works.')],
 'how-to-remove-deodorant-stains': [('How do you remove white deodorant marks from a black dress?', 'Remove them dry first, with a dry brush or a nylon stocking. Do not put water on fresh powder marks.'),
                                    ('How do you remove yellow armpit stains?', 'Soak cotton in an oxygen or enzyme product. Repeat the soak before the garment meets any heat.')],
 'how-to-remove-ink-from-clothes': [('Can you remove permanent marker from clothes?', 'Often not: permanent marker usually stays. A solvent may lighten the mark, but it rarely erases it.'),
                                    ('How do you get ink out of white cotton?', 'Treat the ink with alcohol first. Follow with an oxygen soak if a mark remains.')],
 'how-to-remove-blood-stain': [('How do you remove dried blood from clothes?', 'Soak the stain in cold water with an enzyme product and repeat. Patience works better than heat.'),
                               ('How do you get blood out of sheets?', 'Soak the sheets in cold water. Wash white sheets with an oxygen product afterwards.')],
 'how-to-remove-foundation-makeup': [('How do you remove lipstick from clothes?', 'Scrape off the excess, then use a solvent or degreaser on the mark. Wash the garment afterwards.'),
                                     ('How do you remove mascara from clothes?', 'Put makeup remover on a cloth and dab the mark. Then wash the garment gently.')],
 'how-to-remove-grass-stain': [('How do you get grass stains out of white jeans?', 'Use an enzyme product together with an oxygen soak. That is the strongest combination for grass.'),
                               ('Can you remove an old grass stain?', 'Soak it for longer and repeat. An old grass stain may fade rather than vanish.')],
 'how-to-remove-sunscreen-stain': [('Why does sunscreen leave an orange stain?', 'It is often a reaction with minerals in the water or with bleach. An oxygen treatment and sunlight may help.'),
                                   ('How do you remove sunscreen from a white dress?', 'Degrease the mark, then give it an oxygen soak. Air-dry the dress in the sun if the fabric allows.')],
 'how-to-remove-coffee-stain': [('How do you remove a coffee stain with milk in it?', 'Treat both the pigment and the milk protein. Use a cold enzyme product if the fabric allows.'),
                                ('How do you remove an old coffee stain?', 'Soak it in an oxygen product. Repeat the soak if a mark remains.')],
 'how-to-remove-chocolate-stain': [('How do you get chocolate out of a white shirt?', 'Degrease the mark first. Then give the shirt an oxygen soak.'),
                                   ('How do you remove a hot chocolate stain?', 'Rinse it with cold water. Then pre-treat the mark before washing.')],
 'how-to-remove-lipstick-stain': [('How do you get lipstick off a collar?', 'Dab the mark with makeup remover. Then wash the garment gently.'),
                                  ('How do you remove red lipstick from white fabric?', 'Lift the colour with a solvent onto a clean cloth. Follow with an oxygen product if it is safe for the fabric.')],
 'how-to-remove-sweat-yellow-stains': [('Why do sweat stains turn yellow?', 'Proteins in sweat react with the aluminium in deodorant. That reaction leaves the yellow mark.'),
                                       ('How do you prevent yellow armpit stains?', 'Let deodorant dry before dressing and wash garments promptly. Avoid fabric-softener build-up.')],
 'stain-removal-chart': [('What is the first step for any stain?', 'Blot the stain and identify what it is. Rinse with cold water if you are unsure.'),
                         ('When should a stain go to a professional cleaner?', 'Take silk, cashmere and lace to a professional. Do the same for any piece that is valuable.')]}
FAQ_FULL.update({'how-to-wash-cashmere': [('Can you machine wash cashmere?', 'Often yes, if the care label allows it. Use the wool cycle at 30°C and put the garment in a mesh bag.'),
                          ('How often should you wash cashmere?', 'Air it between wears. Wash it every three to five wears, or when it is soiled.')],
 'how-to-wash-silk': [('Can you wash silk in a washing machine?', 'Only if the silk is labelled washable. Use the delicate cycle and put the garment in a mesh bag.'),
                      ('Why does silk get water spots?', 'Water spots come from uneven drying. Steam the area gently, or rewash the whole garment evenly.')],
 'how-to-wash-linen': [('Does linen shrink when you wash it?', 'Linen shrinks a little in its first washes. It shrinks more in hot water.'),
                       ('Why is linen stiff after washing?', 'The stiffness is temporary. Linen softens with wear and with each wash.')],
 'how-to-wash-viscose-rayon': [('Is rayon the same as viscose?', 'Viscose is a type of rayon. US labels often say rayon for the same fabric.'),
                               ('Why did my viscose shrink?', 'Viscose fibres are weak when wet. Heat and agitation at that stage make the garment shrink.')],
 'cashmere-vs-merino-wool': [('Which is warmer, cashmere or merino?', 'Cashmere is warmer, weight for weight.'), ('Which lasts longer, cashmere or merino?', 'Merino usually lasts longer when both get similar care.')],
 'silk-vs-satin': [('Is satin a fabric or a weave?', 'Satin is a weave, not a fibre. It can be made from many fibres, including silk and polyester.'),
                   ('What is the difference between silk satin and polyester satin?', 'They belong to the same weave family. The fibre, the care and the price are different.')],
 'linen-vs-cotton': [('Is linen or cotton better for summer?', 'Linen is usually better for summer. It lets more air through and releases moisture faster.'),
                     ('Is a linen-cotton blend a good choice?', 'Yes. A linen-cotton blend is a practical middle ground between the two.')],
 'viscose-vs-modal-vs-lyocell': [('Which is most sustainable: viscose, modal or lyocell?', 'It depends on the producer and the process. Lyocell made in a closed loop is often favoured.'),
                                 ('Which shrinks least: viscose, modal or lyocell?', 'Lyocell and modal usually shrink less than viscose.')],
 'what-does-200-gsm-mean': [('Is 200 gsm fabric thick?', "For a T-shirt it is on the heavy side of normal: Stanley/Stella calls 180 gsm its midweight and 240 gsm its heavyweight, and Asket's standard women's tee is 180 gsm. For a sweatshirt it would be light; the hoodie and sweatshirt fabrics checked are 300 to 380 gsm."), ('What is 200 gsm in ounces?', 'About 5.9 oz per square yard. Divide gsm by 33.9 to convert.')],
 'silk-19-momme-meaning': [('What is the difference between 19 and 22 momme silk?', '22 momme silk is denser and heavier than 19 momme. It is usually more expensive.'),
                           ('What does mm mean on a silk label?', 'On silk, mm stands for momme, a unit of weight. It does not mean millimetres.')],
 'waterproof-10000mm-meaning': [('Is a 10,000 mm rating waterproof?', 'Yes, for most rain. The garment also needs sealed construction, such as taped seams.'),
                                ('What is the difference between water-resistant and waterproof?',
                                 'A water-resistant fabric sheds light rain. A waterproof garment uses a membrane or coating together with sealed seams.')],
 'denim-12-oz-meaning': [('Is 12 oz denim heavy?', 'It is mid-heavy. 12 oz is the standard weight for quality jeans.'), ('What is 12 oz denim in gsm?', '12 oz denim is about 407 gsm.')],
 'laundry-care-symbols-chart': [('What does a cross on a care symbol mean?', 'A cross means do not use that process. A crossed-out iron, for example, means do not iron.'),
                                ('What is the hand wash symbol?', 'The hand wash symbol is a hand in a wash tub.')],
 'how-to-wash-wool': [('Can you machine wash wool?', 'Yes, if the care label allows it. Use the wool cycle at 30°C.'),
                      ('Why did my wool jumper shrink?', 'Wool shrinks by felting. Heat and agitation make the fibres lock together.')],
 'what-is-lyocell': [('What is the difference between lyocell and viscose?', 'Lyocell is stronger when wet than viscose. It also keeps its shape better.'),
                     ('Is lyocell breathable?', 'Yes. Lyocell is made from cellulose and absorbs moisture.')],
 'fabric-care-chart': [('What is the safest wash setting for mixed fabrics?', 'A gentle cycle at 30°C is the safest choice for mixed delicates. Check that every label allows it.'),
                       ('What ruins most clothes in the wash?', 'Heat does the most damage. Enzyme detergents on wool or silk, and tumble drying a stain, come next.')],
 'cotton-vs-polyester': [('Which lasts longer, cotton or polyester?', 'Polyester often lasts longer. Cotton ages more gracefully.'),
                         ('What are the benefits of a cotton-polyester blend?', 'A blend gives a balance of both fibres’ qualities.')],
 'wool-vs-acrylic': [('Which is warmer, wool or acrylic?', 'Wool is warmer. Its warmth is also breathable.'), ('Do moths eat acrylic?', 'Moths prefer wool. Store all knitwear clean to keep them away.')],
 'modal-vs-lyocell': [('Which shrinks less, modal or lyocell?', 'Lyocell usually shrinks less than modal.'),
                      ('Is modal or lyocell better for dresses?', 'Both work for dresses. Lyocell is more fluid and modal is softer.')]})
FAQ_FULL.update({'cost-to-hem-pants': [('How long does it take to get pants hemmed?', 'Hemming often takes two to seven days. Faster service usually carries a rush fee.'),
                       ('Can you hem jeans and keep the original hem?', 'Yes. It costs more than a standard hem.')],
 'cost-to-alter-a-dress': [('How much should you budget for bridesmaid dress alterations?', 'Budget more than for an everyday dress. Layers, boning and multiple fittings all add to the price.'),
                           ('Can any dress be taken in?', 'Most dresses can be taken in by one to two sizes. The structure of the dress limits anything beyond that.')],
 'cost-to-replace-zipper': [('Does an invisible zip cost more to replace?', 'Usually yes. An invisible zip needs more precise work.'),
                            ('How much does it cost to replace a jeans zip?', 'A jeans zip sits in the middle of the price range. It needs a heavy-duty zip and the labour of working on denim.')],
 'cost-to-take-in-waist-pants': [('Can the waist of pants be let out?', 'Only if there is seam allowance inside the waistband. Without spare fabric, the waist cannot be let out.'),
                                 ('How do you fix a gap at the back of a jeans waist?', 'A tailor takes in the centre-back seam or reworks the waistband. A belt is the cheap fix.')],
 'hem-pants-at-home-vs-tailor': [('Does hem tape survive washing?', 'Good tape on a suitable fabric lasts several washes. A stitched hem lasts longer.'),
                                 ('Can you hem jeans without sewing?', 'It is possible. The original-hem look, however, needs sewing.')],
 'clothing-alteration-price-list': [('Why do alteration prices vary so much?', 'Prices change with the city and the shop’s rent. Lining, layers, beading and rush orders also add to the bill.'),
                                    ('Do rush alterations cost more?', 'Expect a surcharge for rush work. Ask what it is before you commit.')],
 'cost-to-hem-a-dress': [('How long does it take to hem a dress?', 'It takes a few days for a simple dress. A formal dress can take weeks.'),
                         ('Does the lining have to be shortened too?', 'Usually yes. Shortening the lining is charged as well.')],
 'cost-to-shorten-sleeves': [('Does it cost more to shorten blazer sleeves?', 'Yes. Buttons and vents at the cuff raise the cost.'),
                             ('Can you shorten sleeves yourself?', 'It is possible on plain sleeves. Sleeves with cuff details are better left to a tailor.')],
 'cost-jeans-original-hem': [('What is an original hem on jeans?', 'It is the factory hem, cut off and reattached after the leg is shortened. The jeans keep their original stitching and fading.'),
                             ('Can you do an original hem yourself?', 'It is possible with a sewing machine and a denim needle.')],
 'bridesmaid-dress-alterations-cost': [('Who pays for bridesmaid dress alterations?', 'There is no fixed rule. Agree it with the bride upfront.'),
                                       ('How many fittings does a bridesmaid dress need?', 'A bridesmaid dress often needs one or two fittings.')]})
FAQ_FULL.update({'womens-clothing-size-converter': [('Is EU 38 a US 6 or a US 8?', "For women's clothing, EU 38 is usually US 6 / UK 10. Older German conversion tables put US 6 / UK 10 at a German 36, while Otto and bonprix measure their 38 at the EU 38 bust, so your measurements decide."),
                                    ('What is a medium in EU sizes?', 'A medium is usually EU 40–42. That matches US 8–10 and UK 12–14.')],
 'eu-38-clothing-size-in-us': [('Is EU 38 a small or a medium?', "EU 38 is usually a small (S). Some charts, John Lewis's among them, label it M."),
                               ('What is EU 38 in shoes?', 'Shoe sizes use a different scale from clothing. See the shoe guide: EU 39 shoes are about US 8–8.5.')],
 'what-size-is-a-medium': [('Is a medium EU 38 or EU 40?', "A medium is usually EU 40–42, and EU 38 is normally a small. Some charts start M one size lower: John Lewis's conversion guide labels EU 38 as M."), ('Why do mediums differ from brand to brand?', 'No legal standard defines letter sizes.')],
 'jeans-size-28-waist': [('What do W26, W28 and W30 mean?', 'They refer to a labelled waist of 26, 28 and 30 inches. That is about 66, 71 and 76 cm.'),
                         ('Is W28 a US size 6?', "Approximately, in women's sizing. Compare your body measurements with the garment's size chart.")],
 'eu-39-shoe-size-in-us': [("What is EU 39 in US women's shoes?", 'EU 39 is usually US 8–8.5. Your foot length, around 24.5–25.0 cm, decides between the two.'),
                           ('Which EU shoe sizes does this chart cover?', 'It covers EU 35 to 42. Each comes with its US and UK size and a foot-length range.')],
 'bra-size-34c-sister-sizes': [('What is a 34C in EU and French sizes?', 'A 34C is about EU 75C. In French sizing it is 90C.'),
                               ('Is a 36B bigger than a 34C?', 'The cup volume is the same. The band of a 36B is longer.')],
 'ring-size-7-in-mm': [('What does an EU ring size mean?', 'It is the inside circumference of the ring in millimetres.'),
                       ("What is the average women's ring size?", 'It is often around US 6–7. Measure rather than guess, especially for a gift.')],
 'necklace-length-18-inches': [('Is 18 inches a standard necklace length?', 'Yes. It is the most common length for women.'), ('How long is 18 inches in centimetres?', 'It is 45.7 cm. It is usually sold as 45 cm.')],
 'how-to-measure-bust-waist-hips': [('Where is your natural waist?', 'It is the crease that forms when you bend sideways. It usually sits above the navel.'),
                                    ('Should you measure in centimetres or inches?', 'Record both. Centimetres are more precise for EU charts.')],
 'hat-size-7-1-4-in-cm': [('What does an EU hat size mean?', 'It is your head circumference in centimetres.'), ('How is a US hat size calculated?', 'It is your head circumference in inches divided by pi.')],
 'womens-glove-size-chart': [("What is a women's medium in glove sizes?", 'It is often a numeric 7–7.5. Charts conflict, however.'),
                             ('How do you convert a glove size to centimetres?', 'Multiply the numeric size by 2.54. The result is roughly your hand circumference in centimetres.')],
 'womens-belt-size-conversion': [('Which belt size goes with 28-inch waist jeans?', 'Often a 30-inch belt. It depends on where the belt sits.'),
                                 ('What does an EU belt size mean?', 'It is the length in centimetres to the middle hole. Sizes go up in 5 cm steps.')],
 'petite-size-meaning': [('What is the difference between petite and short jeans?', 'Petite adjusts the proportions of the garment. Short mainly changes the inseam.'),
                         ('Can tall women wear petite sizes?', 'Only when a cropped look is intentional.')],
 'plus-size-meaning': [('Is a size 14 a plus size?', 'It is often where plus ranges start. That depends on the brand.'),
                       ('What is the difference between 1X and XL?', 'A 1X is usually larger. It is also proportioned differently.')],
 'tall-size-meaning': [('What height is tall in women\'s clothing?', 'It depends on the retailer. New Look cuts its Tall range for 5\'9" (175 cm) and over, Next for 5\'10" and over, and German long sizes at Otto and Baur start above 172 cm.'),
                       ('What inseam is a tall size?', '34 to 36 in (86–91 cm) at the UK retailers checked: 34 in at Gap, 35 in at Next and 36 in at New Look. Their regular legs are 29 to 32 in.')]})
for _p in P:
    if _p['slug'] in FAQ_FULL: _p['faqs'][:2]=FAQ_FULL[_p['slug']]  # extra FAQs after the first two are kept
def fabric_kind(slug):
    if slug.startswith('how-to-wash-'): return 'wash'
    if '-vs-' in slug: return 'vs'
    if slug in ('laundry-care-symbols-chart','fabric-care-chart'): return slug
    return 'whatis' if slug.startswith('what-is-') else 'number'
def headings(p):
    """Section headings. Stain and fabric care guides use question headings; other sections keep the labels until they are rewritten."""
    h=dict(steps="Do it in four moves",decision="Between two choices?",mistakes="Mistakes that ruin it",why="Why this works",check="Checklist",mis_lead="")
    t=p['title']
    if p['cluster']=="Stains":
        h.update(steps=("How do you "+t[7:].lower()+", step by step?") if t.startswith("How to ") else "How do you treat a stain, step by step?",
                 decision="Which fabrics need a different method?",mistakes="Which mistakes make the stain permanent?",
                 why="Why does this method work?",check="What do you need before you start?",mis_lead="Avoid these mistakes: ")
    elif p['cluster']=="Fabric care":
        k=fabric_kind(p['slug'])
        steps={'wash':"How do you "+t[7:].lower()+", step by step?",'vs':"How do you choose between them?",'number':"How do you use this number when you shop?",
               'whatis':"How do you recognise and care for this fabric?",'laundry-care-symbols-chart':"How do you read a care label, step by step?",
               'fabric-care-chart':"How do you wash clothes safely, step by step?"}[k]
        h.update(steps=steps,decision="When does the advice change?",mistakes="Which mistakes should you avoid?",
                 why="What is the explanation?",check="What should you check first?",mis_lead="Avoid these mistakes: ")
    elif p['cluster']=="Alteration costs":
        steps={'hem-pants-at-home-vs-tailor':"How do you hem pants at home, step by step?",'clothing-alteration-price-list':"How do you estimate your price, step by step?"}.get(p['slug'],"What should you do at the tailor's, step by step?")
        h.update(steps=steps,decision="When does the price or the advice change?",mistakes="Which mistakes should you avoid?",
                 why="What explains the price?",check="What should you bring or decide beforehand?",mis_lead="Avoid these mistakes: ")
    elif p['cluster']=="Sizes":
        steps={'how-to-measure-bust-waist-hips':"How do you measure bust, waist and hips, step by step?",'necklace-length-18-inches':"How do you choose the right length, step by step?"}.get(p['slug'],"How do you find your size, step by step?")
        h.update(steps=steps,decision="When should you choose differently?",mistakes="Which mistakes should you avoid?",
                 why="What is the explanation?",check="What should you check before you buy?",mis_lead="Avoid these mistakes: ")
    return h
def lead(prefix,text): return (prefix+text[0].lower()+text[1:]) if prefix else text
# Step icons for stain guides, 24x24 line icons.
# 13 are from Tabler Icons (https://github.com/tabler/tabler-icons), MIT License, Copyright (c) 2020-2026 Paweł Kuna;
# the full licence text ships in assets/TABLER-ICONS-LICENSE.txt. Tabler names: nowater=droplet-off, powder=salt, inspect=zoom-check, tap=faucet, spray=spray, wash=wash-machine, hanger=hanger, label=tag, dropper=color-picker, repeat=refresh, soak=bucket-droplet, sun=sun, lemon=lemon.
# Icons listed under their own Tabler name further down (fabric care guides) are also from Tabler Icons.
# blot, spoon and soap are our own drawings in the same grid and line weight (Tabler has no close match).
STEP_ICONS={
 "blot":'<path d="M7 3h7l4 4v8h-11z"/><path d="M14 3v4h4"/><path d="M8 19.5a4 1.5 0 1 0 8 0a4 1.5 0 1 0 -8 0"/><path d="M3.5 13v-4"/><path d="M20.5 13v-4"/>',
 "nowater":'<path d="M18.963 14.938a6.54 6.54 0 0 0 -.899 -4.06l-4.89 -7.26c-.42 -.626 -1.287 -.804 -1.936 -.398a1.376 1.376 0 0 0 -.41 .397l-1.282 1.9m-1.625 2.415l-1.986 2.946c-1.695 2.837 -1.035 6.44 1.567 8.545c2.602 2.105 6.395 2.105 8.996 0a6.83 6.83 0 0 0 1.376 -1.499" /><path d="M3 3l18 18" />',
 "powder":'<path d="M12 13v.01" /><path d="M10 16v.01" /><path d="M14 16v.01" /><path d="M7.5 8h9l-.281 -2.248a2 2 0 0 0 -1.985 -1.752h-4.468a2 2 0 0 0 -1.986 1.752l-.28 2.248" /><path d="M7.5 8l-1.612 9.671a2 2 0 0 0 1.973 2.329h8.278a2 2 0 0 0 1.973 -2.329l-1.612 -9.671" />',
 "soap":'<path d="M8 10h8v9a2 2 0 0 1 -2 2h-4a2 2 0 0 1 -2 -2z"/><path d="M10 10v-3h4v3"/><path d="M12 7v-3h4"/><path d="M11 15h2"/>',
 "inspect":'<path d="M3 10a7 7 0 1 0 14 0a7 7 0 1 0 -14 0" /><path d="M21 21l-6 -6" /><path d="M7 10l2 2l4 -4" />',
 "tap":'<path d="M4 9h11a5 5 0 0 1 5 5v2h-4v-2a1 1 0 0 0 -1 -1h-11" /><path d="M4 7v8" /><path d="M10 9v-4" /><path d="M7 5h6" /><path d="M18 20v.01" />',
 "spray":'<path d="M4 12a2 2 0 0 1 2 -2h4a2 2 0 0 1 2 2v7a2 2 0 0 1 -2 2h-4a2 2 0 0 1 -2 -2l0 -7" /><path d="M6 10v-4a1 1 0 0 1 1 -1h2a1 1 0 0 1 1 1v4" /><path d="M15 7h.01" /><path d="M18 9h.01" /><path d="M18 5h.01" /><path d="M21 3h.01" /><path d="M21 7h.01" /><path d="M21 11h.01" /><path d="M10 7h1" />',
 "wash":'<path d="M5 5a2 2 0 0 1 2 -2h10a2 2 0 0 1 2 2v14a2 2 0 0 1 -2 2h-10a2 2 0 0 1 -2 -2l0 -14" /><path d="M8 14a4 4 0 1 0 8 0a4 4 0 1 0 -8 0" /><path d="M8 6h.01" /><path d="M11 6h.01" /><path d="M14 6h2" /><path d="M8 14c1.333 -.667 2.667 -.667 4 0c1.333 .667 2.667 .667 4 0" />',
 "hanger":'<path d="M14 6a2 2 0 1 0 -4 0c0 1.667 .67 3 2 4h-.008l7.971 4.428a2 2 0 0 1 1.029 1.749v.823a2 2 0 0 1 -2 2h-14a2 2 0 0 1 -2 -2v-.823a2 2 0 0 1 1.029 -1.749l7.971 -4.428" />',
 "label":'<path d="M6.5 7.5a1 1 0 1 0 2 0a1 1 0 1 0 -2 0" /><path d="M3 6v5.172a2 2 0 0 0 .586 1.414l7.71 7.71a2.41 2.41 0 0 0 3.408 0l5.592 -5.592a2.41 2.41 0 0 0 0 -3.408l-7.71 -7.71a2 2 0 0 0 -1.414 -.586h-5.172a3 3 0 0 0 -3 3" />',
 "dropper":'<path d="M11 7l6 6" /><path d="M4 16l11.7 -11.7a1 1 0 0 1 1.4 0l2.6 2.6a1 1 0 0 1 0 1.4l-11.7 11.7h-4v-4" />',
 "repeat":'<path d="M20 11a8.1 8.1 0 0 0 -15.5 -2m-.5 -4v4h4" /><path d="M4 13a8.1 8.1 0 0 0 15.5 2m.5 4v-4h-4" />',
 "soak":'<path d="M5 16l1.465 1.638a2 2 0 1 1 -3.015 .099l1.55 -1.737" /><path d="M13.737 9.737c2.299 -2.3 3.23 -5.095 2.081 -6.245c-1.15 -1.15 -3.945 -.217 -6.244 2.082c-2.3 2.299 -3.231 5.095 -2.082 6.244c1.15 1.15 3.946 .218 6.245 -2.081" /><path d="M7.492 11.818c.362 .362 .768 .676 1.208 .934l6.895 4.047c1.078 .557 2.255 -.075 3.692 -1.512c1.437 -1.437 2.07 -2.614 1.512 -3.692c-.372 -.718 -1.72 -3.017 -4.047 -6.895a6.015 6.015 0 0 0 -.934 -1.208" />',
 "spoon":'<path d="M3 12c0 3.5 2.5 6 6 6s6 -2.5 6 -6z"/><path d="M15 13l6 -5"/><path d="M6 9h.01"/><path d="M9 7h.01"/><path d="M11 9.5h.01"/>',
 "sun":'<path d="M8 12a4 4 0 1 0 8 0a4 4 0 1 0 -8 0" /><path d="M3 12h1m8 -9v1m8 8h1m-9 8v1m-6.4 -15.4l.7 .7m12.1 -.7l-.7 .7m0 11.4l.7 .7m-12.1 -.7l-.7 .7" />',
 "lemon":'<path d="M17.536 3.393c3.905 3.906 3.905 10.237 0 14.143c-3.906 3.905 -10.237 3.905 -14.143 0l14.143 -14.143" /><path d="M5.868 15.06a6.5 6.5 0 0 0 9.193 -9.192" /><path d="M10.464 10.464l4.597 4.597" /><path d="M10.464 10.464v6.364" /><path d="M10.464 10.464h6.364" />',
 # Tabler icons used on fabric care guides, under their Tabler names.
 "arrows-horizontal":'<path d="M7 8l-4 4l4 4" /><path d="M17 8l4 4l-4 4" /><path d="M3 12l18 0" />',
 "basket":'<path d="M10 14a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M5.001 8h13.999a2 2 0 0 1 1.977 2.304l-1.255 7.152a3 3 0 0 1 -2.966 2.544h-9.512a3 3 0 0 1 -2.965 -2.544l-1.255 -7.152a2 2 0 0 1 1.977 -2.304" /><path d="M17 10l-2 -6" /><path d="M7 10l2 -6" />',
 "bleach":'<path d="M5 19h14a2 2 0 0 0 1.84 -2.75l-7.1 -12.25a2 2 0 0 0 -3.5 0l-7.1 12.25a2 2 0 0 0 1.75 2.75" />',
 "bottle":'<path d="M10 5h4v-2a1 1 0 0 0 -1 -1h-2a1 1 0 0 0 -1 1v2" /><path d="M14 3.5c0 1.626 .507 3.212 1.45 4.537l.05 .07a8.093 8.093 0 0 1 1.5 4.694v6.199a2 2 0 0 1 -2 2h-6a2 2 0 0 1 -2 -2v-6.2c0 -1.682 .524 -3.322 1.5 -4.693l.05 -.07a7.823 7.823 0 0 0 1.45 -4.537" /><path d="M7 14.803a2.4 2.4 0 0 0 1 -.803a2.4 2.4 0 0 1 2 -1a2.4 2.4 0 0 1 2 1a2.4 2.4 0 0 0 2 1a2.4 2.4 0 0 0 2 -1a2.4 2.4 0 0 1 1 -.805" />',
 "brush":'<path d="M3 21v-4a4 4 0 1 1 4 4h-4" /><path d="M21 3a16 16 0 0 0 -12.8 10.2" /><path d="M21 3a16 16 0 0 1 -10.2 12.8" /><path d="M10.6 9a9 9 0 0 1 4.4 4.4" />',
 "bulb":'<path d="M3 12h1m8 -9v1m8 8h1m-15.4 -6.4l.7 .7m12.1 -.7l-.7 .7" /><path d="M9 16a5 5 0 1 1 6 0a3.5 3.5 0 0 0 -1 3a2 2 0 0 1 -4 0a3.5 3.5 0 0 0 -1 -3" /><path d="M9.7 17l4.6 0" />',
 "calculator":'<path d="M4 5a2 2 0 0 1 2 -2h12a2 2 0 0 1 2 2v14a2 2 0 0 1 -2 2h-12a2 2 0 0 1 -2 -2l0 -14" /><path d="M8 8a1 1 0 0 1 1 -1h6a1 1 0 0 1 1 1v1a1 1 0 0 1 -1 1h-6a1 1 0 0 1 -1 -1l0 -1" /><path d="M8 14l0 .01" /><path d="M12 14l0 .01" /><path d="M16 14l0 .01" /><path d="M8 17l0 .01" /><path d="M12 17l0 .01" /><path d="M16 17l0 .01" />',
 "calendar-repeat":'<path d="M12.5 21h-6.5a2 2 0 0 1 -2 -2v-12a2 2 0 0 1 2 -2h12a2 2 0 0 1 2 2v3" /><path d="M16 3v4" /><path d="M8 3v4" /><path d="M4 11h12" /><path d="M20 14l2 2h-3" /><path d="M20 18l2 -2" /><path d="M19 16a3 3 0 1 0 2 5.236" />',
 "dimensions":'<path d="M3 5h11" /><path d="M12 7l2 -2l-2 -2" /><path d="M5 3l-2 2l2 2" /><path d="M19 10v11" /><path d="M17 19l2 2l2 -2" /><path d="M21 12l-2 -2l-2 2" /><path d="M3 12a2 2 0 0 1 2 -2h7a2 2 0 0 1 2 2v7a2 2 0 0 1 -2 2h-7a2 2 0 0 1 -2 -2l0 -7" />',
 "droplets":'<path d="M4.072 20.3a2.999 2.999 0 0 0 3.856 0a3.002 3.002 0 0 0 .67 -3.798l-2.095 -3.227a.6 .6 0 0 0 -1.005 0l-2.098 3.227a3.003 3.003 0 0 0 .671 3.798" /><path d="M16.072 20.3a2.999 2.999 0 0 0 3.856 0a3.002 3.002 0 0 0 .67 -3.798l-2.095 -3.227a.6 .6 0 0 0 -1.005 0l-2.098 3.227a3.003 3.003 0 0 0 .671 3.798" /><path d="M10.072 10.3a2.999 2.999 0 0 0 3.856 0a3.002 3.002 0 0 0 .67 -3.798l-2.095 -3.227a.6 .6 0 0 0 -1.005 0l-2.098 3.227a3.003 3.003 0 0 0 .671 3.798l.001 0" />',
 "eye-search":'<path d="M10 12a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M12 18c-.328 0 -.652 -.017 -.97 -.05c-3.172 -.332 -5.85 -2.315 -8.03 -5.95c2.4 -4 5.4 -6 9 -6c3.465 0 6.374 1.853 8.727 5.558" /><path d="M15 18a3 3 0 1 0 6 0a3 3 0 1 0 -6 0" /><path d="M20.2 20.2l1.8 1.8" />',
 "feather":'<path d="M4 20l10 -10m0 -5v5h5m-9 -1v5h5m-9 -1v5h5m-5 -5l4 -4l4 -4" /><path d="M19 10c.638 -.636 1 -1.515 1 -2.486a3.515 3.515 0 0 0 -3.517 -3.514c-.97 0 -1.847 .367 -2.483 1m-3 13l4 -4l4 -4" />',
 "gauge":'<path d="M3 12a9 9 0 1 0 18 0a9 9 0 1 0 -18 0" /><path d="M11 12a1 1 0 1 0 2 0a1 1 0 1 0 -2 0" /><path d="M13.41 10.59l2.59 -2.59" /><path d="M7 12a5 5 0 0 1 5 -5" />',
 "hand-stop":'<path d="M8 13v-7.5a1.5 1.5 0 0 1 3 0v6.5" /><path d="M11 5.5v-2a1.5 1.5 0 1 1 3 0v8.5" /><path d="M14 5.5a1.5 1.5 0 0 1 3 0v6.5" /><path d="M17 7.5a1.5 1.5 0 0 1 3 0v8.5a6 6 0 0 1 -6 6h-2h.208a6 6 0 0 1 -5.012 -2.7a69.74 69.74 0 0 1 -.196 -.3c-.312 -.479 -1.407 -2.388 -3.286 -5.728a1.5 1.5 0 0 1 .536 -2.022a1.867 1.867 0 0 1 2.28 .28l1.47 1.47" />',
 "ironing-1":'<path d="M9 6h7.459a3 3 0 0 1 2.959 2.507l.577 3.464l.81 4.865a1 1 0 0 1 -.985 1.164h-16.82a7 7 0 0 1 7 -7h9.8" /><path d="M12 15h.01" />',
 "ironing-steam":'<path d="M12 19v2" /><path d="M9 4h7.459a3 3 0 0 1 2.959 2.507l.577 3.464l.81 4.865a1 1 0 0 1 -.985 1.164h-16.82a7 7 0 0 1 7 -7h9.8" /><path d="M8 19l-1 2" /><path d="M16 19l1 2" />',
 "list-check":'<path d="M3.5 5.5l1.5 1.5l2.5 -2.5" /><path d="M3.5 11.5l1.5 1.5l2.5 -2.5" /><path d="M3.5 17.5l1.5 1.5l2.5 -2.5" /><path d="M11 6l9 0" /><path d="M11 12l9 0" /><path d="M11 18l9 0" />',
 "needle-thread":'<path d="M3 21c-.667 -.667 3.262 -6.236 11.785 -16.709a3.5 3.5 0 1 1 5.078 4.791c-10.575 8.612 -16.196 12.585 -16.863 11.918" /><path d="M17.5 6.5l-1 1" /><path d="M17 7c-2.333 -2.667 -3.5 -4 -5 -4s-2 1 -2 2c0 4 8.161 8.406 6 11c-1.056 1.268 -3.363 1.285 -5.75 .808" /><path d="M5.739 15.425c-1.393 -.565 -3.739 -1.925 -3.739 -3.425" /><path d="M19.5 9.5l1.5 1.5" />',
 "percentage":'<path d="M16 17a1 1 0 1 0 2 0a1 1 0 1 0 -2 0" /><path d="M6 7a1 1 0 1 0 2 0a1 1 0 1 0 -2 0" /><path d="M6 18l12 -12" />',
 "refresh":'<path d="M20 11a8.1 8.1 0 0 0 -15.5 -2m-.5 -4v4h4" /><path d="M4 13a8.1 8.1 0 0 0 15.5 2m.5 4v-4h-4" />',
 "scale":'<path d="M7 20l10 0" /><path d="M6 6l6 -1l6 1" /><path d="M12 3l0 17" /><path d="M9 12l-3 -6l-3 6a3 3 0 0 0 6 0" /><path d="M21 12l-3 -6l-3 6a3 3 0 0 0 6 0" />',
 "shield-check":'<path d="M11.46 20.846a12 12 0 0 1 -7.96 -14.846a12 12 0 0 0 8.5 -3a12 12 0 0 0 8.5 3a12 12 0 0 1 -.09 7.06" /><path d="M15 19l2 2l4 -4" />',
 "shirt":'<path d="M15 4l6 2v5h-3v8a1 1 0 0 1 -1 1h-10a1 1 0 0 1 -1 -1v-8h-3v-5l6 -2a3 3 0 0 0 6 0" />',
 "snowflake":'<path d="M10 4l2 1l2 -1" /><path d="M12 2v6.5l3 1.72" /><path d="M17.928 6.268l.134 2.232l1.866 1.232" /><path d="M20.66 7l-5.629 3.25l.01 3.458" /><path d="M19.928 14.268l-1.866 1.232l-.134 2.232" /><path d="M20.66 17l-5.629 -3.25l-2.99 1.738" /><path d="M14 20l-2 -1l-2 1" /><path d="M12 22v-6.5l-3 -1.72" /><path d="M6.072 17.732l-.134 -2.232l-1.866 -1.232" /><path d="M3.34 17l5.629 -3.25l-.01 -3.458" /><path d="M4.072 9.732l1.866 -1.232l.134 -2.232" /><path d="M3.34 7l5.629 3.25l2.99 -1.738" />',
 "tag":'<path d="M6.5 7.5a1 1 0 1 0 2 0a1 1 0 1 0 -2 0" /><path d="M3 6v5.172a2 2 0 0 0 .586 1.414l7.71 7.71a2.41 2.41 0 0 0 3.408 0l5.592 -5.592a2.41 2.41 0 0 0 0 -3.408l-7.71 -7.71a2 2 0 0 0 -1.414 -.586h-5.172a3 3 0 0 0 -3 3" />',
 "temperature":'<path d="M10 13.5a4 4 0 1 0 4 0v-8.5a2 2 0 0 0 -4 0v8.5" /><path d="M10 9l4 0" />',
 "texture":'<path d="M6 3l-3 3" /><path d="M21 18l-3 3" /><path d="M11 3l-8 8" /><path d="M16 3l-13 13" /><path d="M21 3l-18 18" /><path d="M21 8l-13 13" /><path d="M21 13l-8 8" />',
 "wallet":'<path d="M17 8v-3a1 1 0 0 0 -1 -1h-10a2 2 0 0 0 0 4h12a1 1 0 0 1 1 1v3m0 4v3a1 1 0 0 1 -1 1h-12a2 2 0 0 1 -2 -2v-12" /><path d="M20 12v4h-4a2 2 0 0 1 0 -4h4" />',
 "wash-dry-flat":'<path d="M3 6a3 3 0 0 1 3 -3h12a3 3 0 0 1 3 3v12a3 3 0 0 1 -3 3h-12a3 3 0 0 1 -3 -3v-12" /><path d="M7 12h10" />',
 "wash-dry-hang":'<path d="M3 6a3 3 0 0 1 3 -3h12a3 3 0 0 1 3 3v12a3 3 0 0 1 -3 3h-12a3 3 0 0 1 -3 -3v-12" /><path d="M4 4.01c5.333 5.323 10.667 5.32 16 -.01" />',
 "wash-dry-shade":'<path d="M3 6a3 3 0 0 1 3 -3h12a3 3 0 0 1 3 3v12a3 3 0 0 1 -3 3h-12a3 3 0 0 1 -3 -3v-12" /><path d="M3 11l8 -8" /><path d="M3 17l14 -14" />',
 "wash-dryclean":'<path d="M3 12a9 9 0 1 0 18 0a9 9 0 1 0 -18 0" />',
 "wash-gentle":'<path d="M3.486 5.965c.168 .02 .34 .033 .514 .035c.79 .009 1.539 -.178 2 -.5c.461 -.32 1.21 -.507 2 -.5c.79 -.007 1.539 .18 2 .5c.461 .322 1.21 .509 2 .5c.79 .009 1.539 -.178 2 -.5c.461 -.32 1.21 -.507 2 -.5c.79 -.007 1.539 .18 2 .5c.461 .322 1.21 .509 2 .5c.17 0 .339 -.014 .503 -.034" /><path d="M3 3l1.721 10.329a2 2 0 0 0 1.973 1.671h10.612a2 2 0 0 0 1.973 -1.671l1.721 -10.329" /><path d="M5 18h14" /><path d="M5 21h14" />',
 "wash-machine":'<path d="M5 5a2 2 0 0 1 2 -2h10a2 2 0 0 1 2 2v14a2 2 0 0 1 -2 2h-10a2 2 0 0 1 -2 -2l0 -14" /><path d="M8 14a4 4 0 1 0 8 0a4 4 0 1 0 -8 0" /><path d="M8 6h.01" /><path d="M11 6h.01" /><path d="M14 6h2" /><path d="M8 14c1.333 -.667 2.667 -.667 4 0c1.333 .667 2.667 .667 4 0" />',
 "wash-tumble-dry":'<path d="M3 6a3 3 0 0 1 3 -3h12a3 3 0 0 1 3 3v12a3 3 0 0 1 -3 3h-12a3 3 0 0 1 -3 -3v-12" /><path d="M6 12a6 6 0 1 0 12 0a6 6 0 1 0 -12 0" />',
 "wind":'<path d="M5 8h8.5a2.5 2.5 0 1 0 -2.34 -3.24" /><path d="M3 12h15.5a2.5 2.5 0 1 1 -2.34 3.24" /><path d="M4 16h5.5a2.5 2.5 0 1 1 -2.34 3.24" />',
 "wash-tub":'<path d="M3.486 8.965c.168 .02 .34 .033 .514 .035c.79 .009 1.539 -.178 2 -.5c.461 -.32 1.21 -.507 2 -.5c.79 -.007 1.539 .18 2 .5c.461 .322 1.21 .509 2 .5c.79 .009 1.539 -.178 2 -.5c.461 -.32 1.21 -.507 2 -.5c.79 -.007 1.539 .18 2 .5c.461 .322 1.21 .509 2 .5c.17 0 .339 -.014 .503 -.034" /><path d="M3 6l1.721 10.329a2 2 0 0 0 1.973 1.671h10.612a2 2 0 0 0 1.973 -1.671l1.721 -10.329" />',  # Tabler name: wash
 # Tabler icons used on alteration cost guides.
 "armchair":'<path d="M5 11a2 2 0 0 1 2 2v2h10v-2a2 2 0 1 1 4 0v4a2 2 0 0 1 -2 2h-14a2 2 0 0 1 -2 -2v-4a2 2 0 0 1 2 -2" /><path d="M5 11v-5a3 3 0 0 1 3 -3h8a3 3 0 0 1 3 3v5" /><path d="M6 19v2" /><path d="M18 19v2" />',
 "building-skyscraper":'<path d="M3 21l18 0" /><path d="M5 21v-14l8 -4v18" /><path d="M19 21v-10l-6 -4" /><path d="M9 9l0 .01" /><path d="M9 12l0 .01" /><path d="M9 15l0 .01" /><path d="M9 18l0 .01" />',
 "calendar-event":'<path d="M4 7a2 2 0 0 1 2 -2h12a2 2 0 0 1 2 2v12a2 2 0 0 1 -2 2h-12a2 2 0 0 1 -2 -2l0 -12" /><path d="M16 3l0 4" /><path d="M8 3l0 4" /><path d="M4 11l16 0" /><path d="M8 15h2v2h-2l0 -2" />',
 "clock":'<path d="M3 12a9 9 0 1 0 18 0a9 9 0 0 0 -18 0" /><path d="M12 7v5l3 3" />',
 "message-question":'<path d="M8 9h8" /><path d="M8 13h6" /><path d="M14 18h-1l-5 3v-3h-2a3 3 0 0 1 -3 -3v-8a3 3 0 0 1 3 -3h12a3 3 0 0 1 3 3v4.5" /><path d="M19 22v.01" /><path d="M19 19a2.003 2.003 0 0 0 .914 -3.782a1.98 1.98 0 0 0 -2.414 .483" />',
 "pencil":'<path d="M4 20h4l10.5 -10.5a2.828 2.828 0 1 0 -4 -4l-10.5 10.5v4" /><path d="M13.5 6.5l4 4" />',
 "pin":'<path d="M15 4.5l-4 4l-4 1.5l-1.5 1.5l7 7l1.5 -1.5l1.5 -4l4 -4" /><path d="M9 15l-4.5 4.5" /><path d="M14.5 4l5.5 5.5" />',
 "receipt":'<path d="M5 21v-16a2 2 0 0 1 2 -2h10a2 2 0 0 1 2 2v16l-3 -2l-2 2l-2 -2l-2 2l-2 -2l-3 2m4 -14h6m-6 4h6m-2 4h2" />',
 "ruler-measure":'<path d="M19.875 12c.621 0 1.125 .512 1.125 1.143v5.714c0 .631 -.504 1.143 -1.125 1.143h-15.875a1 1 0 0 1 -1 -1v-5.857c0 -.631 .504 -1.143 1.125 -1.143h15.75" /><path d="M9 12v2" /><path d="M6 12v3" /><path d="M12 12v3" /><path d="M18 12v3" /><path d="M15 12v2" /><path d="M3 3v4" /><path d="M3 5h18" /><path d="M21 3v4" />',
 "shoe":'<path d="M4 6h5.426a1 1 0 0 1 .863 .496l1.064 1.823a3 3 0 0 0 1.896 1.407l4.677 1.114a4 4 0 0 1 3.074 3.89v2.27a1 1 0 0 1 -1 1h-16a1 1 0 0 1 -1 -1v-10a1 1 0 0 1 1 -1" /><path d="M14 13l1 -2" /><path d="M8 18v-1a4 4 0 0 0 -4 -4h-1" /><path d="M10 12l1.5 -3" />',
 "stack-2":'<path d="M12 4l-8 4l8 4l8 -4l-8 -4" /><path d="M4 12l8 4l8 -4" /><path d="M4 16l8 4l8 -4" />',
 # Tabler icons used on sizes guides.
 "arrows-exchange":'<path d="M7 10h14l-4 -4" /><path d="M17 14h-14l4 4" />',
 "arrows-vertical":'<path d="M8 7l4 -4l4 4" /><path d="M8 17l4 4l4 -4" /><path d="M12 3l0 18" />',
 "circle":'<path d="M3 12a9 9 0 1 0 18 0a9 9 0 1 0 -18 0" />',
 "circle-dot":'<path d="M11 12a1 1 0 1 0 2 0a1 1 0 1 0 -2 0" /><path d="M3 12a9 9 0 1 0 18 0a9 9 0 1 0 -18 0" />',
 "hand-finger":'<path d="M8 13v-8.5a1.5 1.5 0 0 1 3 0v7.5" /><path d="M11 11.5v-2a1.5 1.5 0 1 1 3 0v2.5" /><path d="M14 10.5a1.5 1.5 0 0 1 3 0v1.5" /><path d="M17 11.5a1.5 1.5 0 0 1 3 0v4.5a6 6 0 0 1 -6 6h-2h.208a6 6 0 0 1 -5.012 -2.7a69.74 69.74 0 0 1 -.196 -.3c-.312 -.479 -1.407 -2.388 -3.286 -5.728a1.5 1.5 0 0 1 .536 -2.022a1.867 1.867 0 0 1 2.28 .28l1.47 1.47" />',
 "link":'<path d="M9 15l6 -6" /><path d="M11 6l.463 -.536a5 5 0 0 1 7.071 7.072l-.534 .464" /><path d="M13 18l-.397 .534a5.068 5.068 0 0 1 -7.127 0a4.972 4.972 0 0 1 0 -7.071l.524 -.463" />',
 "plus":'<path d="M12 5l0 14" /><path d="M5 12l14 0" />',
}
STAIN_STEPS={"how-to-remove-grease-stain":"nowater powder soap inspect","how-to-remove-red-wine-stain":"blot tap spray inspect","how-to-remove-deodorant-stains":"inspect spray wash hanger",
 "how-to-remove-ink-from-clothes":"label dropper blot wash","how-to-remove-blood-stain":"tap blot spray inspect","how-to-remove-foundation-makeup":"blot soap spray inspect",
 "how-to-remove-grass-stain":"spray tap wash repeat","how-to-remove-sunscreen-stain":"spray soap soak inspect","how-to-remove-coffee-stain":"blot tap spray inspect",
 "how-to-remove-chocolate-stain":"spoon soap spray hanger","how-to-remove-lipstick-stain":"spoon dropper blot wash","how-to-remove-sweat-yellow-stains":"soak spray wash repeat",
 "stain-removal-chart":"inspect label spray hanger","how-to-remove-tea-stain":"blot tap soap soak","how-to-remove-tomato-stain":"spoon tap soap sun",
 "how-to-remove-curry-stain":"spoon soap dropper sun","how-to-remove-berry-stain":"spoon tap lemon soak","how-to-remove-rust-stain":"inspect lemon tap wash","how-to-remove-paint-stain":"label spoon dropper wash"}
STAIN_STEPS.update({'how-to-wash-cashmere': 'refresh snowflake hand-stop wash-dry-flat',
 'how-to-wash-silk': 'eye-search snowflake hand-stop wash-dry-shade',
 'how-to-wash-linen': 'refresh wash-machine droplets ironing-1',
 'how-to-wash-viscose-rayon': 'tag basket hand-stop dimensions',
 'cashmere-vs-merino-wool': 'feather texture calendar-repeat wallet',
 'silk-vs-satin': 'tag feather wash-tub list-check',
 'linen-vs-cotton': 'sun ironing-1 texture percentage',
 'viscose-vs-modal-vs-lyocell': 'tag calendar-repeat shirt list-check',
 'what-does-200-gsm-mean': 'calculator shirt texture sun',
 'silk-19-momme-meaning': 'calculator shirt texture wallet',
 'waterproof-10000mm-meaning': 'gauge needle-thread wind shield-check',
 'denim-12-oz-meaning': 'calculator sun arrows-horizontal scale',
 'laundry-care-symbols-chart': 'wash-tub bleach wash-tumble-dry ironing-1',
 'how-to-wash-wool': 'refresh bottle gauge wash-dry-flat',
 'what-is-lyocell': 'tag wash-gentle wash-dry-hang ironing-steam',
 'fabric-care-chart': 'tag list-check snowflake wash-dry-hang',
 'cotton-vs-polyester': 'sun calendar-repeat percentage list-check',
 'wool-vs-acrylic': 'percentage texture calendar-repeat wallet',
 'modal-vs-lyocell': 'tag shirt wash-gentle wash-dry-hang',
 'what-is-chiffon': 'tag bulb needle-thread basket',
 'what-is-crepe': 'tag wash-dryclean ironing-steam hanger',
 'what-is-poplin': 'tag temperature hanger ironing-1',
 'what-is-twill': 'eye-search tag refresh ironing-1',
 'what-is-ponte': 'percentage arrows-horizontal snowflake wash-dry-flat',
 'what-is-boucle': 'tag eye-search brush wash-dryclean'})
STAIN_STEPS.update({'cost-to-hem-pants': 'shoe message-question clock hanger',
 'cost-to-alter-a-dress': 'shoe list-check stack-2 calendar-event',
 'cost-to-replace-zipper': 'eye-search ruler-measure message-question inspect',
 'cost-to-take-in-waist-pants': 'pin message-question eye-search armchair',
 'hem-pants-at-home-vs-tailor': 'pin pencil ironing-1 wash',
 'clothing-alteration-price-list': 'building-skyscraper shirt calculator receipt',
 'cost-to-hem-a-dress': 'shoe stack-2 receipt hanger',
 'cost-to-shorten-sleeves': 'pin eye-search receipt hanger',
 'cost-jeans-original-hem': 'shoe message-question eye-search hanger',
 'bridesmaid-dress-alterations-cost': 'calendar-event shoe list-check hanger'})
STAIN_STEPS.update({'womens-clothing-size-converter': 'label arrows-horizontal ruler-measure texture',
 'eu-38-clothing-size-in-us': 'shirt ruler-measure dimensions texture',
 'what-size-is-a-medium': 'ruler-measure list-check shirt label',
 'jeans-size-28-waist': 'label ruler-measure arrows-vertical list-check',
 'eu-39-shoe-size-in-us': 'ruler-measure plus dimensions arrows-horizontal',
 'bra-size-34c-sister-sizes': 'ruler-measure eye-search arrows-exchange repeat',
 'ring-size-7-in-mm': 'circle ruler-measure hand-finger plus',
 'necklace-length-18-inches': 'ruler-measure plus link arrows-vertical',
 'how-to-measure-bust-waist-hips': 'shirt wind arrows-horizontal pencil',
 'hat-size-7-1-4-in-cm': 'ruler-measure arrows-horizontal dimensions plus',
 'womens-glove-size-chart': 'ruler-measure hand-stop hand-finger arrows-horizontal',
 'womens-belt-size-conversion': 'ruler-measure plus circle-dot arrows-vertical',
 'petite-size-meaning': 'arrows-vertical ruler-measure shirt label',
 'plus-size-meaning': 'ruler-measure list-check dimensions shirt',
 'tall-size-meaning': 'ruler-measure shirt arrows-vertical label'})
def step_icon(p,i):
    keys=STAIN_STEPS.get(p['slug'])
    if not keys: return ''
    return f'<svg class="ico" viewBox="0 0 24 24" width="56" height="56" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{STEP_ICONS[keys.split()[i]]}</svg>'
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
NAV_LABELS={"sizes":"Sizes","fabric-care":"Fabric care","stains":"Stains","alteration-costs":"Alteration costs"}
def alternate_links(slug=""):
    slug=slug.strip("/")
    paths={"en":"/"+(slug+"/" if slug else ""),"fr":"/fr/"+(slug+"/" if slug else ""),"de":"/de/"+(slug+"/" if slug else ""),"x-default":"/"+(slug+"/" if slug else "")}
    return "".join(f'<link rel="alternate" hreflang="{locale}" href="https://tenuesalacarte.com{path}">' for locale,path in paths.items())
def header_html(slug="",active="",lang="en",labels=None): return chrome.header(lang,slug,active)
def hub_counts(): return {h:sum(p["cluster"]==chrome.CLUSTER_OF[h] for p in P) for h in chrome.HUBS}
# Same-section links rotate through the section (the next three guides), so every guide is linked from
# its neighbours instead of all guides pointing at the same three. related.json adds three hand-picked
# guides from other sections.
CROSS=json.loads((ROOT/'related.json').read_text())
_slugs={p['slug']:p for p in P}
_bad=[s for s in _slugs if s not in CROSS]+[f"{s}->{t}" for s,ts in CROSS.items() for t in ts if s not in _slugs or t not in _slugs or _slugs[t]['cluster']==_slugs[s]['cluster'] or len(ts)!=3]
if _bad: raise SystemExit(f"related.json out of step with the guide list: {_bad}")
def same_section(p):
    sec=[x for x in P if x['cluster']==p['cluster']]
    i=[x['slug'] for x in sec].index(p['slug'])
    return [sec[(i+k)%len(sec)] for k in (1,2,3)]
def cross_section(p): return [_slugs[s] for s in CROSS[p['slug']]]
def _cards(items):
    return "".join(f'<article class="card"><div class="ph"><img src="../assets/{x["img"]}" {chrome.image_size(x["img"])} loading="lazy" decoding="async" alt=""></div><div class="body"><span class="mono">{esc(clabel(x["cluster"]))}</span><h3><a href="../{x["slug"]}/">{esc(x["title"])}</a></h3></div></article>' for x in items)
def related(p): return _cards(same_section(p))
def related_cross(p): return _cards(cross_section(p))

def extra_sections(p):
    d=DETAIL[p['slug']]; why=d['why']; expect=d['expect']; check=d['check']
    items="".join(f"<li>{esc(c)}</li>" for c in check)
    return f"""<section><span class="mono" style="color:var(--accent)">The full explanation</span><h2>{headings(p)['why']}</h2>
<p style="font-size:18px;max-width:860px">{esc(why)}</p>
<p style="font-size:18px;max-width:860px">{esc(expect)}</p></section>
<section><span class="mono" style="color:var(--accent)">Before you start</span><h2>{headings(p)['check']}</h2>
<ul style="font-size:18px;line-height:1.9">{items}</ul>
</section>"""


def diagram_section(p):
    items=[(esc(a),esc(b)) for a,b in DETAIL[p['slug']]['line']]
    cells="".join(f'<div style="flex:1;text-align:center;padding:18px 8px"><div style="width:64px;height:64px;margin:auto;border-radius:50%;background:var(--sand);display:grid;place-items:center;font-family:Georgia,serif;font-size:24px;color:var(--accent)">{i+1}</div><div style="font-weight:700;margin-top:10px">{a}</div><div style="color:var(--grey);font-size:14px">{b}</div></div>' for i,(a,b) in enumerate(items))
    return f'<section><span class="mono" style="color:var(--accent)">Visual summary</span><h2>The whole guide in one line</h2><div class="diagram"><div style="display:flex;flex-wrap:wrap;align-items:flex-start">{cells}</div></div></section>'


def cluster_info(c):
    if c=="Sizes":
        src=[("ISO 8653:2016 — ring-size measurement and designation","https://www.iso.org/standard/65408.html"),
             ("ISO 9407:2019 — Mondopoint footwear sizing","https://www.iso.org/standard/71594.html"),
             ("Size conversion methodology — measured base, rounding and brand variance","https://mysizecharts.com/methodology")]
        deep="Clothing has no single enforced international size standard, which is why EU, FR, IT, UK and US labels for the same body differ and why brands using the same label fit differently. Shoes and rings are better anchored: Mondopoint labels foot length directly, and ISO ring size is inner circumference in millimetres. Our method is therefore measurement-first: centimetres and millimetres are the source of truth, labels are translations, and ranges are shown wherever conventions disagree. Vanity sizing, stretch, rise, width and garment cut can each move the right choice by a full size, so the decision rule on this page matters as much as the conversion itself."
    elif c=="Fabric care":
        src=[("GINETEX — care symbols under ISO 3758:2023","https://www.ginetex.net/share/article/4201/care-symbols"),
             ("US FTC Care Labeling Rule, 16 CFR Part 423 (official text)","https://www.govinfo.gov/content/pkg/CFR-2023-title16-vol1/pdf/CFR-2023-title16-vol1-part423.pdf"),
             ("American Cleaning Institute — laundry basics","https://www.cleaninginstitute.org/cleaning-tips/clothes/laundry-basics")]
        deep="Fibre chemistry explains most care rules. Wool and silk are protein fibres: alkali, enzymes, heat and agitation can damage them, felt them or strip their surface. Cotton and linen are cellulose: stronger wet, tolerant of higher temperatures, but prone to creasing and gradual colour loss. Viscose is regenerated cellulose that loses strength when wet, so handling matters more than detergent choice. Synthetic fibres tolerate washing but attract oils and can be damaged by high heat. Temperature, cycle, detergent and drying in this guide are set for the fibre first and the garment construction second; lining, embellishment, prints and dry-clean-only labels always overrule generic settings."
    elif c=="Stains":
        src=[("American Cleaning Institute — stain removal guide","https://www.cleaninginstitute.org/cleaning-tips/clothes/stain-removal-guide"),
             ("American Cleaning Institute — laundry basics and pre-treatment","https://www.cleaninginstitute.org/cleaning-tips/clothes/laundry-basics"),
             ("US FTC Care Labeling Rule, 16 CFR Part 423 (official text)","https://www.govinfo.gov/content/pkg/CFR-2023-title16-vol1/pdf/CFR-2023-title16-vol1-part423.pdf")]
        deep="Stain removal works when treatment matches stain chemistry. Oils need absorption and degreasing before water spreads them; protein stains such as blood and grass respond to cold water and enzymes and are set by heat; tannin and pigment stains such as wine need blotting, flushing and oxidation on colourfast fabrics; dye and ink often need solvent transfer rather than washing. Fabric changes the safe version of every step: cotton tolerates oxygen bleach and warmer water, polyester holds oils tightly, wool and silk forbid enzyme detergents, and dry-clean-only construction can be ruined by water alone. Safety rules are absolute: never mix chlorine bleach with vinegar, ammonia or alcohol, ventilate solvents, and never tumble-dry a garment until the stain is fully gone."
    else:
        src=[("US FTC Care Labeling Rule, 16 CFR Part 423 — care and construction context","https://www.govinfo.gov/content/pkg/CFR-2023-title16-vol1/pdf/CFR-2023-title16-vol1-part423.pdf"),
             ("GINETEX — care symbols under ISO 3758:2023","https://www.ginetex.net/share/article/4201/care-symbols")]
        deep="Alteration pricing is skilled labour plus construction complexity. A plain hem is measuring, cutting, pressing and stitching; a lined or layered garment adds opening and reclosing lining, matching layers, handling beading or boning, and a second fitting. City rent and wages move the same job between price bands, and rush work adds a surcharge. Our ranges were compiled from published US and UK tailor price lists and national cost guides checked in December 2026, presented as ranges with the variables that move a quote. They are budgeting guidance, never a quote: an itemised in-person quote after pinning is the only price that counts."
    return src,deep

# Sources that differ from the cluster default. Every one was opened and checked on 16 Dec 2026
# (ISO catalogue entries by title; price pages read for the figures they publish).
_ISO_BODY=("ISO 8559-1:2017 — Size designation of clothes: anthropometric definitions for body measurement","https://www.iso.org/standard/61686.html")
_ISO_MONDO=("ISO 9407:2019 — Mondopoint footwear sizing","https://www.iso.org/standard/71594.html")
_ISO_SHOE=("ISO 19407:2023 — Footwear sizing: conversion of sizing systems","https://www.iso.org/standard/83106.html")
_ISO_RING=("ISO 8653:2016 — ring-size measurement and designation","https://www.iso.org/standard/65408.html")
_METHOD=("Size conversion methodology — measured base, rounding and brand variance","https://mysizecharts.com/methodology")
_PRICER=("ThePricer — pants alteration cost guide, US (updated 21 Sep 2026)","https://www.thepricer.org/how-much-do-pants-alterations-cost/")
_HUMES=("Humes Outfitters — in-house alterations price list, UK","https://www.ahume.co.uk/alterations-i118")
_SPENCER=("Oliver Spencer — tailoring, alterations and repairs: indicative prices, UK","https://oliverspencer.co.uk/pages/tailoring-alterations-repairs")
_IRONING=("ihateironing — alterations and repairs prices per item, UK","https://ihateironing.com/services/alterations")
_AIRTASKER=("Airtasker UK — clothing alterations cost guide (updated 24 Nov 2025)","https://www.airtasker.com/uk/costs/alteration/alterations-cost")
_TROUSERS=[_PRICER,_HUMES,_SPENCER,_IRONING]
_DRESSES=[_IRONING,_HUMES,_AIRTASKER]
_EN13402=("EN 13402 — European size designation of clothes: letter codes and dress-size steps (Wikipedia summary of the standard)","https://en.wikipedia.org/wiki/EN_13402")
_NIKE_W=("Nike — women's tops size chart: letter sizes with US, UK and EU numbers and body measurements","https://www.nike.com/gb/size-fit/womens-tops-alpha")
_JLEWIS=("John Lewis — international size conversion guide for women's clothing","https://www.johnlewis.com/buying-guides/intenational-size-conversion")
_OTTO_SZ=("Otto — Größentabellen Damen: German women's sizes with bust, waist and hip in cm","https://www.otto.de/shoppages/groessentabellen_damen")
_BONPRIX_SZ=("bonprix — Größentabellen Damen: German women's sizes with letter size, bust, waist and hip","https://www.bonprix.de/service/beratung/groessentabellen/damen/")
_EUROPA_SZ=("Europa-Lehrmittel — DOB size table (1994 survey) with international comparison of women's sizes","https://www.europa-lehrmittel.de/media/dc/ce/g0/1756301265/DOB%20Groentabelle%201994%20+%20Internationale.pdf")
_WIKI_SZ=("Wikipedia — Clothing sizes: comparison table of women's dress sizes by country","https://en.wikipedia.org/wiki/Clothing_sizes")
_SEZANE=("Sézane — size guide 34/46: French sizes with US, UK, Italian and German equivalents","https://media.sezane.com/image/upload/v1639130197/website/guide_des_tailles/guides_des_tailles_EN.pdf")
_NIKE_SHOE=("Nike — women's footwear size chart: US, UK, EU sizes and foot length","https://www.nike.com/size-fit/womens-footwear")
_BIRK=("Birkenstock — size conversion chart: US women's sizes for each EU size","https://www.birkenstock.com/us/us-service-fittingguide.html")
_BRASTOP=("Brastop — bra size charts: cup and band conversion for UK, US, EU, FR, IT and AUS","https://us.brastop.com/pages/bra-fitting-size-charts")
_TALL=[("Next — women's sizing guides: Tall range height, leg lengths and extra lengths (read Dec 2026)","https://zendesk.next.co.uk/hc/en-gb/articles/28403405069073-Women-s-Sizing-Guides"),
("New Look — Tall women's sizes: height and extra lengths versus the core range","https://help-uk.newlook.com/hc/en-gb/articles/360015271152-Tall-Women-s-sizes"),
("New Look — women's leg lengths by height","https://help-uk.newlook.com/hc/en-gb/articles/4407686298513-Women-s-leg-lengths"),
("Gap UK — size guide: women's inside leg for Regular, Long and Tall","https://www.gap.co.uk/size-guide"),
("Marks & Spencer — women's bottoms size guide: trouser leg lengths","https://www.marksandspencer.com/us/sizeguides/?cid=sizeguidewomens-bottoms"),
("bonprix — Größentabellen Damen: Kurz, Regulär and Lang by body height","https://www.bonprix.de/service/beratung/groessentabellen/damen/"),
("Otto — Größentabellen Damen: Normal-, Kurz- and Langgrößen","https://www.otto.de/shoppages/groessentabellen_damen"),
("Baur — Größentabelle Langgrößen: how German long sizes are numbered","https://www.baur.de/magazin/groessentabelle-langgroessen"),
("C&A — Tall Jeans für Damen: height and extra length","https://www.c-and-a.com/de/de/shop/damen-bekleidung-jeans-tall-jeans")]
_AK="https://www.asket.com/en-us/"
_GSM=[("Asket — women's T-shirt: fabric weight 180gsm, organic cotton (read Dec 2026)","https://www.asket.com/us/womens/t-shirts/t-shirt-white"),
("Asket — women's long-sleeve T-shirt: 200gsm organic cotton",_AK+"womens-long-sleeve-t-shirt-white"),
("Asket — women's scoop-neck top: 200gsm Tencel lyocell",_AK+"womens-scoop-neck-top-black"),
("Asket — women's tank top: 230gsm cotton with elastane",_AK+"womens-tank-top-white"),
("Asket — women's poplin shirt: 130gsm organic cotton",_AK+"womens-poplin-shirt-white"),
("Asket — women's linen shirt: 126gsm linen",_AK+"womens-linen-shirt-black"),
("Asket — women's regular jeans: 13.5oz denim",_AK+"womens-regular-jeans-grey-wash"),
("Stanley/Stella — T-shirts: why weight matters (155, 180 and 240 GSM styles)","https://stanleystella.com/en-us/blog/post/t-shirts-why-weight-matters"),
("Stanley/Stella — Stella Ella women's fitted T-shirt: 180 GSM","https://www.stanleystella.com/en-gb/stella-ella-sttw174"),
("Stanley/Stella — Stella Ida women's zip hoodie: 300 GSM","https://stanleystella.com/en-de/stella-ida-stsw214"),
("Trigema — Heavy Oversized T-Shirt, Damen: 230 g/m²","https://www.trigema.de/damen/t-shirts/Heavy-Oversized-T-Shirt.html"),
("Trigema — Materialien: Flächengewicht of each fabric quality","https://www.trigema.de/unternehmen/produktion/materialien/"),
("Trigema Magazin — Grundbegriffe der Stoffe: Grammatur of T-shirts, polos and sweatshirts (2017)","https://www.trigema.de/magazin/grundbegriffe-der-stoffe/"),
("EN 12127:1997 — Textiles, fabrics: determination of mass per unit area using small samples (DIN catalogue)","https://www.din.de/en/wdc-beuth:din21:3569979"),
("ISO 3801:1977 — Textiles, woven fabrics: determination of mass per unit length and mass per unit area","https://committee.iso.org/standard/9335.html?browse=ics"),
("ASTM D3776/D3776M — Standard test methods for mass per unit area (weight) of fabric","https://store.astm.org/d3776_d3776m-20r25.html")]
PAGE_SOURCES={
"what-does-200-gsm-mean":_GSM+[_METHOD],
"tall-size-meaning":_TALL+[_METHOD],
"bra-size-34c-sister-sizes":[_BRASTOP,_ISO_BODY,_METHOD],
"eu-39-shoe-size-in-us":[_ISO_MONDO,_ISO_SHOE,_NIKE_SHOE,_BIRK,_METHOD],
"ring-size-7-in-mm":[_ISO_RING,_METHOD],
"womens-clothing-size-converter":[_EN13402,_NIKE_W,_JLEWIS,_SEZANE,_OTTO_SZ,_BONPRIX_SZ,_EUROPA_SZ,_WIKI_SZ,_ISO_BODY,_METHOD],"eu-38-clothing-size-in-us":[_EN13402,_NIKE_W,_JLEWIS,_SEZANE,_OTTO_SZ,_BONPRIX_SZ,_EUROPA_SZ,_WIKI_SZ,_ISO_BODY,_METHOD],
"what-size-is-a-medium":[_EN13402,_NIKE_W,_JLEWIS,_OTTO_SZ,_BONPRIX_SZ,_EUROPA_SZ,_WIKI_SZ,_ISO_BODY,_METHOD],
"cost-to-hem-pants":_TROUSERS,"cost-jeans-original-hem":_TROUSERS,"cost-to-take-in-waist-pants":_TROUSERS,"hem-pants-at-home-vs-tailor":_TROUSERS,
"cost-to-replace-zipper":[_PRICER,_HUMES,_IRONING],
"cost-to-alter-a-dress":_DRESSES,"cost-to-hem-a-dress":_DRESSES,"bridesmaid-dress-alterations-cost":_DRESSES,
"cost-to-shorten-sleeves":[_SPENCER,_HUMES,_AIRTASKER],
"clothing-alteration-price-list":[_PRICER,_HUMES,_SPENCER,_IRONING,_AIRTASKER],
}
def page_sources(p):
    if p['slug'] in PAGE_SOURCES: return PAGE_SOURCES[p['slug']]
    if p['cluster']=="Sizes": return [_ISO_BODY,_METHOD]   # body-measurement guides: no shoe or ring standard
    if p['cluster']=="Alteration costs": raise SystemExit(f"No price sources listed for {p['slug']}")
    return cluster_info(p['cluster'])[0]

def sources_section(p):
    # Guides list their sources only. The cluster overview paragraph lives once, on the cluster hub
    # (see listing), so it is not repeated word for word on every guide.
    src=page_sources(p)
    lis="".join(f'<li><a href="{u}" rel="noopener" style="text-decoration:underline">{esc(t)}</a></li>' for t,u in src)
    return f"""<section><span class="mono" style="color:var(--accent)">Sources & trust</span><h2>Sources we relied on</h2>
<ul style="font-size:17px;line-height:1.9">{lis}</ul>
<p style="color:var(--grey);max-width:880px"><a href="../editorial-standards/" style="text-decoration:underline">Editorial standards</a></p></section>"""


def svg_diagram(p):
    slug=p['slug']
    def bars(title,items):
        p['diagram']=dict(title=title,items=[list(i) for i in items])
    
        rows="".join(f'<div style="display:flex;align-items:center;gap:14px;margin:10px 0"><div style="width:clamp(76px,24vw,130px);flex:none;font-weight:700">{a}</div><div style="flex:1;min-width:0"><div style="height:22px;border-radius:999px;background:linear-gradient(90deg,var(--rose),var(--accent));width:{w}%"></div></div><div style="color:var(--grey);flex:none;width:clamp(84px,24vw,170px)">{b}</div></div>' for a,b,w in items)
        return f'<section><span class="mono" style="color:var(--accent)">Diagram</span><h2>{title}</h2><div class="diagram">{rows}</div></section>'
    if slug=="necklace-length-18-inches":
        return bars("Where each length falls",[("14 in","choker",35),("16 in","base of neck",45),("18 in","collarbones",58),("20 in","below collarbones",70),("24 in","on the chest",88)])
    if slug in ("how-to-measure-bust-waist-hips","womens-clothing-size-converter","eu-38-clothing-size-in-us"):
        return bars("Measure in this order",[("Bust","fullest point",80),("Waist","natural crease",55),("Hips","fullest point",85),("Inseam","crotch to ankle",95)])
    if slug=="laundry-care-symbols-chart":
        return bars("Five symbol families",[("Tub","wash",90),("Triangle","bleach",70),("Square","dry",80),("Iron","iron",60),("Circle","professional care",75)])
    if slug=="jeans-size-28-waist":
        return bars("Inseam by height (approx.)",[("L28","petite / cropped",55),("L30","average",70),("L32","tall / full length",85),("L34","extra tall",100)])
    if slug=="what-does-200-gsm-mean":
        return bars("Fabric weight scale",[("126 gsm","linen shirt",27),("180 gsm","standard tee",38),("200 gsm","midweight",42),("240 gsm","heavy tee",51),("300 gsm","hoodie",63),("380 gsm","brushed sweat",80)])
    if slug=="silk-19-momme-meaning":
        return bars("Silk weight scale",[("12 momme","scarf",35),("16 momme","light blouse",50),("19 momme","dress / blouse",65),("22 momme","premium",80),("25 momme","heavy silk",95)])
    if slug=="denim-12-oz-meaning":
        return bars("Denim weight scale",[("8 oz","summer",35),("10 oz","light-medium",50),("12 oz","classic",68),("14 oz","heavy",85),("16 oz","very heavy",100)])
    if slug=="waterproof-10000mm-meaning":
        return bars("Waterproof rating scale",[("3,000 mm","light rain",30),("5,000 mm","moderate",50),("10,000 mm","heavy rain",72),("20,000 mm","technical",100)])
    if slug=="ring-size-7-in-mm":
        return bars("Ring diameter scale",[("US 6","16.5 mm",55),("US 7","17.3 mm",68),("US 8","18.1 mm",82),("US 9","18.9 mm",96)])
    if slug=="eu-39-shoe-size-in-us":
        return bars("Foot length scale",[("EU 38","24.0–24.5 cm",55),("EU 39","24.5–25.0 cm",68),("EU 40","25.0–25.7 cm",82),("EU 41","25.7–26.4 cm",96)])
    if slug.startswith("what-is-"):
        return bars("Fabric profile",[("Drape","how it falls",75),("Texture","surface feel",70),("Care","label first",60),("Use","garment match",85)])
    return ""

def page(p):
    rows=""
    for r in p['rows']:
        cells=r.split('|'); hot=' class="hot"' if r==p['rows'][min(2 if p['slug'] in ('what-size-is-a-medium','eu-38-clothing-size-in-us','what-does-200-gsm-mean') else 1,len(p['rows'])-1)] else ''
        rows+=f"<tr{hot}>"+"".join(f"<td>{esc(c)}</td>" for c in cells)+"</tr>"
    steps="".join(f'<div class="step">{step_icon(p,i)}<div class="n">0{i+1}</div><p>{esc(s)}</p></div>' for i,s in enumerate(p['steps']))
    faqs="".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q,a in p['faqs'])
    calc=""
    if p['slug']=="womens-clothing-size-converter":
        # Any-to-any converter: every system is a fixed offset from US. Strings are translated through CALC_TERMS in build_i18n.py.
        calc='''<section class="wrap"><div class="calc"><span class="mono">Interactive tool</span><h2>Convert a size</h2>
<div style="display:flex;gap:14px;flex-wrap:wrap"><label>Size system <select id="cs"><option>US</option><option selected>UK</option><option>EU</option><option>FR</option><option>IT</option></select></label>
<label>Size number <select id="cn"></select></label></div>
<div class="calc-out" id="co" aria-live="polite"></div><p style="color:var(--grey)">UK is US + 4, EU and FR are US + 32, and IT is EU + 4. Measurements still decide fit.</p></div></section>
<script>(()=>{const S=["US","UK","EU","FR","IT"],O=[0,4,32,32,36],L=u=>u<=2?"XS":u<=6?"S":u<=10?"M":u<=14?"L":"XL",$=id=>document.getElementById(id),cs=$("cs"),cn=$("cn");
function fill(){const k=cs.selectedIndex,keep=cn.selectedIndex;cn.innerHTML="";for(let u=0;u<=18;u+=2){const o=document.createElement("option");o.textContent=u+O[k];if(u===(keep<0?6:keep*2))o.selected=true;cn.appendChild(o)}show()}
function show(){const k=cs.selectedIndex,u=+cn.value-O[k];$("co").textContent=S[k]+" "+cn.value+" → "+S.map((s,i)=>i===k?"":s+" "+(u+O[i])).filter(Boolean).join(" · ")+" · "+L(u)}
cs.onchange=fill;cn.onchange=show;fill()})();</script>'''

    if p['slug']=="bra-size-34c-sister-sizes":
        # Bra converter: band and cup are looked up by position in each system's own sequence (Brastop's chart from D upward).
        # Visible strings are translated for FR/DE through CALC_TERMS in build_i18n.py.
        calc='''<section class="wrap"><div class="calc"><span class="mono">Interactive tool</span><h2>Convert a bra size</h2>
<div style="display:flex;gap:14px;flex-wrap:wrap"><label>Size system <select id="bs"><option>UK</option><option>US</option><option>EU</option><option>FR</option></select></label>
<label>Band <select id="bb"></select></label><label>Cup <select id="bc"></select></label></div>
<div class="calc-out" id="bo" aria-live="polite"></div><p id="bx"></p><p style="color:var(--grey)">UK and US bands share a number; EU bands are the underbust in cm and French bands are EU + 15. From D upward the cup letters differ by country.</p></div></section>
<script>(()=>{const T="Sister sizes",U=["A","B","C","D","DD","E","F","FF","G","GG","H","HH","J","JJ","K"],A=["A","B","C","D","DD/E","DDD/F","G","H","I","J","K","L","M","N","O"],E=["A","B","C","D","E","F","G","H","I","J","K","L","M","N","O"],
S=["UK","US","EU","FR"],C=[U,A,E,E],B=i=>[28+2*i,28+2*i,60+5*i,75+5*i],$=id=>document.getElementById(id),bs=$("bs"),bb=$("bb"),bc=$("bc");
function fill(){const k=bs.selectedIndex,i=bb.selectedIndex,j=bc.selectedIndex,f=bb.options.length;bb.innerHTML="";bc.innerHTML="";
for(let n=0;n<10;n++){const o=document.createElement("option");o.textContent=B(n)[k];bb.appendChild(o)}
C[k].forEach(c=>{const o=document.createElement("option");o.textContent=c;bc.appendChild(o)});bb.selectedIndex=f?i:3;bc.selectedIndex=f?j:2;show()}
function show(){const k=bs.selectedIndex,i=bb.selectedIndex,j=bc.selectedIndex,n=(s,x,y)=>B(x)[s]+C[s][y];
$("bo").textContent=S[k]+" "+n(k,i,j)+" → "+S.map((s,q)=>q===k?"":s+" "+n(q,i,j)).filter(Boolean).join(" · ");
const z=[];if(i>0&&j<14)z.push(n(k,i-1,j+1));if(i<9&&j>0)z.push(n(k,i+1,j-1));$("bx").textContent=z.length?T+": "+z.join(" · "):""}
bs.onchange=fill;bb.onchange=show;bc.onchange=show;fill()})();</script>'''

    if p['slug']=="eu-38-clothing-size-in-us":
        # Label tool: the same number means a different garment on EU, French and Italian labels.
        # Visible strings are translated for FR/DE through CALC_TERMS in build_i18n.py.
        calc="""<section class="wrap"><div class="calc"><span class="mono">Interactive tool</span><h2>Which 38 is on your label?</h2>
<div style="display:flex;gap:14px;flex-wrap:wrap"><label>Label country <select id="lc"><option value="0">EU / FR</option><option value="4">IT</option></select></label>
<label>Size on the label <select id="ln"></select></label></div>
<div class="calc-out" id="lo" aria-live="polite"></div><p id="lx"></p><p style="color:var(--grey)">Italian labels run two sizes above EU. French labels usually carry the EU number. Measurements follow the EN 13402 dress sizes.</p></div></section>
<script>(()=>{const R={34:["2","6","XS",78,82,62,66,86,90],36:["4","8","S",82,86,66,70,90,94],38:["6","10","S",86,90,70,74,94,98],40:["8","12","M",90,94,74,78,98,102],42:["10","14","M",94,98,78,82,102,106],44:["12","16","L",98,102,82,86,106,110]};
const T={b:"Bust",w:"waist",h:"hips"},N=["EU / FR","IT"],$=id=>document.getElementById(id),lc=$("lc"),ln=$("ln");
function fill(){const d=+lc.value;ln.innerHTML="";for(let e=34;e<=44;e+=2){const o=document.createElement("option");o.textContent=e+d;if(e+d===38)o.selected=true;ln.appendChild(o)}show()}
function show(){const d=+lc.value,n=+ln.value,e=n-d,r=R[e],k=lc.selectedIndex;$("lo").textContent=N[k]+" "+n+" → US "+r[0]+" · UK "+r[1]+(k?" · EU "+e:"")+" · "+r[2];$("lx").textContent=T.b+" "+r[3]+"–"+r[4]+" cm · "+T.w+" "+r[5]+"–"+r[6]+" cm · "+T.h+" "+r[7]+"–"+r[8]+" cm"}
lc.onchange=fill;ln.onchange=show;fill()})();</script>"""

    if p['slug']=="what-size-is-a-medium":
        # Number-to-letter tool: pick a system and a numeric size, get the letter. Ranges come from the guide's own table.
        # Visible strings are translated for FR/DE through CALC_TERMS in build_i18n.py.
        _lt=[]
        for r in p['rows']:
            c=r.split('|'); _lt.append([c[0]]+[[int(x) for x in c[k].split('–')] for k in (1,2,3)])
        calc="""<section class="wrap"><div class="calc"><span class="mono">Interactive tool</span><h2>Which letter is your number?</h2>
<div style="display:flex;gap:14px;flex-wrap:wrap"><label>Size system <select id="ms"><option>US</option><option>UK</option><option>EU</option></select></label>
<label>Size number <select id="mn"></select></label></div>
<div class="calc-out" id="mo" aria-live="polite"></div><p id="mx"></p><p style="color:var(--grey)">Based on the chart on this page. A brand's own chart can move a size by one letter.</p></div></section>
<script>(()=>{const R=ROWS,S=["US","UK","EU"],$=id=>document.getElementById(id),ms=$("ms"),mn=$("mn");
function fill(){const k=S.indexOf(ms.value)+1,a=R[0][k][0],b=R[R.length-1][k][1],keep=a+2*(mn.selectedIndex<0?4:mn.selectedIndex);mn.innerHTML="";for(let n=a;n<=b;n+=2){const o=document.createElement("option");o.textContent=n;if(n===keep)o.selected=true;mn.appendChild(o)}show()}
function show(){const k=S.indexOf(ms.value)+1,n=+mn.value,r=R.find(r=>n>=r[k][0]&&n<=r[k][1]);$("mo").textContent=ms.value+" "+n+" → "+r[0];$("mx").textContent=r[0]+" = "+S.map((s,i)=>s+" "+r[i+1][0]+"–"+r[i+1][1]).join(" · ")}
ms.onchange=fill;mn.onchange=show;fill()})();</script>""".replace("ROWS",json.dumps(_lt))

    if p['slug']=="womens-clothing-size-converter":
        # Interactive size chart: each measurement lights up its own cell, the largest one picks the row.
        # Visible strings are translated for FR/DE through CALC_TERMS in build_i18n.py.
        calc += """<section class="wrap" id="measurements"><div class="calc sf"><style>
.sf-head{display:flex;justify-content:space-between;align-items:flex-start;gap:16px;flex-wrap:wrap}
.sf-unit{display:inline-flex;border:1px solid var(--line);border-radius:999px;padding:3px;background:#fff}
.sf-unit button{border:0;background:none;font:inherit;font-size:13px;font-weight:700;min-width:52px;min-height:38px;border-radius:999px;color:var(--grey);cursor:pointer}
.sf-unit button[aria-pressed="true"]{background:var(--accent);color:#fff}
.sf-grid{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:24px;align-items:start;margin-top:14px}
.sf td,.sf th{text-align:center;transition:background .15s,color .15s}
.sf td.m{background:var(--sand);color:#4d27c5;font-weight:700}
.sf tr.hot td{background:#ffe9f1}.sf tr.hot td.m{background:#ffd0e0;color:var(--ink)}
.sf-in{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}
.sf-f{display:flex;flex-direction:column;align-items:center;gap:6px;border:1px solid var(--line);border-radius:22px;padding:14px 8px;background:#fff}
.sf-f span{font-family:ui-monospace,Menlo,monospace;font-size:11px;letter-spacing:.14em;text-transform:uppercase}
.sf-f div{display:flex;align-items:baseline;gap:4px}
.sf-f input{width:74px;padding:10px 6px;border:1px solid var(--line);border-radius:12px;font:inherit;font-size:17px;text-align:center}
.sf-f em{font-style:normal;color:var(--grey);font-size:13px}
.sf-fit{grid-column:1/-1}
.sf-f{min-width:0;text-align:center}
@media(max-width:820px){.sf-grid{grid-template-columns:1fr}}
@media(max-width:560px){.calc.sf{padding:22px 16px}.sf table{min-width:0}.sf td,.sf th{padding:10px 4px;font-size:14px}.sf-in{gap:6px}.sf-f{padding:12px 4px}.sf-f span{font-size:10px;letter-spacing:.06em}.sf-f div{flex-direction:column;align-items:center;gap:2px}.sf-f input{width:100%;max-width:74px}.sf .calc-out{font-size:26px;line-height:1.25}}
</style>
<div class="sf-head"><div><span class="mono">Size finder</span><h2 style="margin:6px 0">Find your size from measurements</h2></div>
<div class="sf-unit" role="group"><button type="button" id="ucm" aria-pressed="true">cm</button><button type="button" id="uin" aria-pressed="false">in</button></div></div>
<p>Enter your bust, waist and hips. Each measurement lights up its cell in the chart; your size is the largest of the three.</p>
<div class="sf-grid"><div class="table-wrap"><table id="sft"><tr><th>Size</th><th>Bust</th><th>Waist</th><th>Hips</th></tr></table></div>
<div class="sf-in">
<label class="sf-f">ICON_BUST<span>Bust</span><div><input id="fb" type="number" inputmode="decimal" min="0" step="any" required value="94"><em>cm</em></div></label>
<label class="sf-f">ICON_WAIST<span>Waist</span><div><input id="fw" type="number" inputmode="decimal" min="0" step="any" required value="78"><em>cm</em></div></label>
<label class="sf-f">ICON_HIPS<span>Hips</span><div><input id="fh" type="number" inputmode="decimal" min="0" step="any" required value="102"><em>cm</em></div></label>
<label class="sf-fit">Fit <select id="ff"><option>Slim</option><option selected>Regular</option><option>Loose</option></select></label>
</div></div>
<div class="calc-out" id="fo" aria-live="polite"></div><p id="fn"></p><p id="fx" role="status" style="color:var(--grey)"></p></div></section>
<script>(()=>{const R=[["XS",82,66,90,"US 0-2 · UK 4-6 · EU/FR 32-34"],["S",90,74,98,"US 4-6 · UK 8-10 · EU/FR 36-38"],["M",98,82,106,"US 8-10 · UK 12-14 · EU/FR 40-42"],["L",107,91,115,"US 12-14 · UK 16-18 · EU/FR 44-46"],["XL",119,103,125,"US 16-18 · UK 20-22 · EU/FR 48-50"]];
const T={invalid:"Enter three positive measurements.",slim:"Slim fit: stay with this size for stretch, consider one down only in oversized cuts.",loose:"Loose fit: consider the next size up in structured garments.",regular:"Regular fit: start here; structured garments may need the next size up.",mixed:"Your measurements fall in different sizes: the largest one decides.",above:"Above this chart: look for the brand's extended sizes."};
const $=id=>document.getElementById(id),t=$("sft"),ids=["fb","fw","fh"],dec=document.documentElement.lang==="en"?".":",";let unit="cm";
// Keep each original measurement in cm. A unit change only formats the display.
const read=id=>$(id).valueAsNumber*(unit==="cm"?1:2.54);
const cm=ids.map(read);
const display=c=>Number((unit==="cm"?c:c/2.54).toFixed(2));
const show=c=>String(display(c)).replace(".",dec);
function draw(){
  t.querySelectorAll("tr.r").forEach(e=>e.remove());
  R.forEach((r,i)=>{
    const tr=document.createElement("tr");tr.className="r";
    tr.innerHTML="<td><b>"+r[0]+"</b></td>"+[1,2,3].map(k=>"<td>"+(i?"&gt; "+show(R[i-1][k])+"–":"≤ ")+show(r[k])+"</td>").join("");
    t.appendChild(tr);
  });
}
function find(){
  const valid=cm.every(v=>Number.isFinite(v)&&v>0);
  const ix=cm.map((v,k)=>v>0?R.findIndex(r=>v<=r[k+1]):-1);
  const sel=valid&&!ix.includes(-1)?Math.max(...ix):-1;
  t.querySelectorAll("tr.r").forEach((tr,i)=>{
    tr.classList.toggle("hot",i===sel);
    [...tr.children].forEach((td,k)=>td.classList.toggle("m",k>0&&ix[k-1]===i));
  });
  $("fo").textContent=sel<0?"":R[sel][0]+" — "+R[sel][4];
  const fit=$("ff").value;
  $("fn").textContent=sel<0?"":fit==="Slim"?T.slim:fit==="Loose"?T.loose:T.regular;
  $("fx").textContent=!valid?T.invalid:sel<0?T.above:new Set(ix).size>1?T.mixed:"";
}
function setUnit(u){
  if(u===unit)return;
  unit=u;
  ids.forEach((id,k)=>$(id).value=Number.isFinite(cm[k])?display(cm[k]):"");
  $("ucm").setAttribute("aria-pressed",u==="cm");$("uin").setAttribute("aria-pressed",u==="in");
  document.querySelectorAll(".sf-f em").forEach(e=>e.textContent=$(u==="cm"?"ucm":"uin").textContent);
  draw();find();
}
$("ucm").onclick=()=>setUnit("cm");$("uin").onclick=()=>setUnit("in");
ids.forEach((id,k)=>$(id).oninput=()=>{cm[k]=read(id);find()});
$("ff").oninput=find;draw();find()})();</script>""".replace("ICON_BUST",'<svg viewBox="0 0 48 64" width="44" height="58" aria-hidden="true"><path d="M13 5c3 3 7 5 11 5s8-2 11-5l5 13c-4 5-6 9-6 14 0 7 6 12 6 27H8c0-15 6-20 6-27 0-5-2-9-6-14z" fill="var(--sand)" stroke="var(--ink)" stroke-width="1.6" stroke-linejoin="round"/><ellipse cx="24" cy="21" rx="13" ry="3.4" fill="none" stroke="var(--accent)" stroke-width="2.4"/></svg>').replace("ICON_WAIST",'<svg viewBox="0 0 48 64" width="44" height="58" aria-hidden="true"><path d="M13 5c3 3 7 5 11 5s8-2 11-5l5 13c-4 5-6 9-6 14 0 7 6 12 6 27H8c0-15 6-20 6-27 0-5-2-9-6-14z" fill="var(--sand)" stroke="var(--ink)" stroke-width="1.6" stroke-linejoin="round"/><ellipse cx="24" cy="32" rx="10" ry="3.4" fill="none" stroke="var(--accent)" stroke-width="2.4"/></svg>').replace("ICON_HIPS",'<svg viewBox="0 0 48 64" width="44" height="58" aria-hidden="true"><path d="M13 5c3 3 7 5 11 5s8-2 11-5l5 13c-4 5-6 9-6 14 0 7 6 12 6 27H8c0-15 6-20 6-27 0-5-2-9-6-14z" fill="var(--sand)" stroke="var(--ink)" stroke-width="1.6" stroke-linejoin="round"/><ellipse cx="24" cy="46" rx="14" ry="3.4" fill="none" stroke="var(--accent)" stroke-width="2.4"/></svg>')

    elif p['slug']=="eu-39-shoe-size-in-us":
        # Interactive shoe chart: foot length lights up its row. Rows come from the guide's own table.
        # Visible strings are translated for FR/DE through CALC_TERMS in build_i18n.py.
        _rows=[]
        for r in p['rows']:
            eu,us,uk,rng=r.split('|'); lo,hi=rng.replace(' cm','').split('–'); _rows.append([eu,us,uk,float(lo),float(hi)])
        calc="""<section class="wrap"><div class="calc sf"><style>
.sf-head{display:flex;justify-content:space-between;align-items:flex-start;gap:16px;flex-wrap:wrap}
.sf-unit{display:inline-flex;border:1px solid var(--line);border-radius:999px;padding:3px;background:#fff}
.sf-unit button{border:0;background:none;font:inherit;font-size:13px;font-weight:700;min-width:52px;min-height:38px;border-radius:999px;color:var(--grey);cursor:pointer}
.sf-unit button[aria-pressed="true"]{background:var(--accent);color:#fff}
.sf-grid{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:24px;align-items:start;margin-top:14px}
.sf td,.sf th{text-align:center;transition:background .15s,color .15s}
.sf tr.hot td{background:#ffd0e0;color:var(--ink);font-weight:700}
.sf td:not(:last-child){white-space:nowrap}
.sf-in{display:grid;gap:10px}
.sf-f{display:flex;flex-direction:column;align-items:center;gap:6px;border:1px solid var(--line);border-radius:22px;padding:16px 8px;background:#fff;min-width:0;text-align:center}
.sf-f svg{color:var(--accent)}
.sf-f span{font-family:ui-monospace,Menlo,monospace;font-size:11px;letter-spacing:.14em;text-transform:uppercase}
.sf-f div{display:flex;align-items:baseline;gap:4px}
.sf-f input{width:96px;padding:10px 6px;border:1px solid var(--line);border-radius:12px;font:inherit;font-size:17px;text-align:center}
.sf-f em{font-style:normal;color:var(--grey);font-size:13px}
@media(max-width:820px){.sf-grid{grid-template-columns:1fr}}
@media(max-width:560px){.calc.sf{padding:22px 16px}.sf table{min-width:0}.sf td,.sf th{padding:10px 4px;font-size:14px}.sf .calc-out{font-size:26px;line-height:1.25}}
</style>
<div class="sf-head"><div><span class="mono">Size finder</span><h2 style="margin:6px 0">Find your shoe size from your foot length</h2></div>
<div class="sf-unit" role="group"><button type="button" id="ucm" aria-pressed="true">cm</button><button type="button" id="uin" aria-pressed="false">in</button></div></div>
<p>Enter your foot length, from the heel to the longest toe. The chart lights up the matching row.</p>
<div class="sf-grid"><div class="table-wrap"><table id="sht"><tr><th>EU</th><th>US women</th><th>UK</th><th>Foot length</th></tr></table></div>
<div class="sf-in">
<label class="sf-f">ICON_SHOE<span>Foot length</span><div><input id="sl" type="number" inputmode="decimal" step="0.1" value="24.8"><em>cm</em></div></label>
<label class="sf-fit">Foot width <select id="sw"><option value="r" selected>Regular</option><option value="w">Wide</option></select></label>
</div></div>
<div class="calc-out" id="so" aria-live="polite"></div><p id="sn"></p></div></section>
<script>(()=>{const R=ROWS;
const T={r:"Use the centimetre range first; a closed toe may need the larger size.",w:"Wide foot: take the larger size or choose a wide fit.",out:"This chart covers EU 35 to 42."};
const $=id=>document.getElementById(id),t=$("sht"),dec=document.documentElement.lang==="en"?".":",",loc=s=>String(s).replace(/(\\d)\\.(\\d)/g,"$1"+dec+"$2");let unit="cm";
const show=c=>loc(unit==="cm"?c.toFixed(1):(c/2.54).toFixed(2));
function draw(){t.querySelectorAll("tr.r").forEach(e=>e.remove());R.forEach(r=>{const tr=document.createElement("tr");tr.className="r";tr.innerHTML="<td><b>"+r[0]+"</b></td><td>"+loc(r[1])+"</td><td>"+loc(r[2])+"</td><td>"+show(r[3])+"–"+show(r[4])+" "+$(unit==="cm"?"ucm":"uin").textContent+"</td>";t.appendChild(tr)})}
function find(){const v=parseFloat(String($("sl").value).replace(",","."))||0,lim=c=>unit==="cm"?c:+(c/2.54).toFixed(2);const i=v<lim(R[0][3])||v>lim(R[R.length-1][4])?-1:R.findIndex(r=>v<=lim(r[4]));
t.querySelectorAll("tr.r").forEach((tr,k)=>tr.classList.toggle("hot",k===i));
if(i<0){$("so").textContent="—";$("sn").textContent=T.out}else{$("so").textContent=loc("EU "+R[i][0]+" — US "+R[i][1]+" · UK "+R[i][2]);$("sn").textContent=T[$("sw").value]}}
function setUnit(u){if(u===unit)return;const v=$("sl").valueAsNumber;if(Number.isFinite(v))$("sl").value=u==="in"?(v/2.54).toFixed(2):(v*2.54).toFixed(1);$("sl").step=u==="in"?"0.01":"0.1";unit=u;$("ucm").setAttribute("aria-pressed",u==="cm");$("uin").setAttribute("aria-pressed",u==="in");document.querySelector(".sf-f em").textContent=$(u==="cm"?"ucm":"uin").textContent;draw();find()}
$("ucm").onclick=()=>setUnit("cm");$("uin").onclick=()=>setUnit("in");["sl","sw"].forEach(id=>$(id).oninput=find);draw();find()})();</script>""".replace("ROWS",json.dumps(_rows,ensure_ascii=False)).replace("ICON_SHOE",'<svg viewBox="0 0 24 24" width="52" height="52" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 6h5.426a1 1 0 0 1 .863 .496l1.064 1.823a3 3 0 0 0 1.896 1.407l4.677 1.114a4 4 0 0 1 3.074 3.89v2.27a1 1 0 0 1 -1 1h-16a1 1 0 0 1 -1 -1v-10a1 1 0 0 1 1 -1" /><path d="M14 13l1 -2" /><path d="M8 18v-1a4 4 0 0 0 -4 -4h-1" /><path d="M10 12l1.5 -3" /></svg>')
    elif p['slug'] in ("ring-size-7-in-mm","what-does-200-gsm-mean","silk-19-momme-meaning","denim-12-oz-meaning"):
        calc='<section class="wrap"><div class="calc"><span class="mono">Interactive tool</span><h2>Convert it</h2><label>Value <input id="v" type="number" step="any" min="0" value="'+{"ring-size-7-in-mm":"7","what-does-200-gsm-mean":"200","silk-19-momme-meaning":"19","denim-12-oz-meaning":"12"}.get(p['slug'],"39")+'" style="padding:13px;border:1px solid var(--line);border-radius:999px;font-size:16px;width:130px"></label><div class="calc-out" id="o"></div><p id="note"></p></div></section><script>const slug="'+p['slug']+'";const SHOE='+(json.dumps({r.split('|')[0]:r.split('|')[1:3] for r in p['rows']},ensure_ascii=False) if 'shoe' in p['slug'] else '{}')+';const v=document.getElementById("v"),o=document.getElementById("o"),n=document.getElementById("note");function f(){const x=v.valueAsNumber;if(!Number.isFinite(x)||x<0||(x===0&&!slug.includes("ring"))){o.textContent="—";n.textContent="";return}if(slug.includes("shoe")){const r=SHOE[Math.round(x)];if(r){o.textContent="EU "+Math.round(x)+" \u2248 US "+r[0]+", UK "+r[1];n.textContent="Foot centimetres decide half sizes."}else{o.textContent="\u2014";n.textContent="This chart covers EU 35 to 42."}}else if(slug.includes("ring")){o.textContent="US "+x+" = "+(11.63+0.8128*x).toFixed(1)+" mm diameter, "+(Math.PI*(11.63+0.8128*x)).toFixed(1)+" mm around";n.textContent="EU/ISO size is circumference in mm."}else if(slug.includes("gsm")){o.textContent=x+" gsm = "+(x/33.906).toFixed(1)+" oz/yd\u00b2";n.textContent="Compare within the same garment type."}else if(slug.includes("momme")){o.textContent=x+" momme \u2248 "+Math.round(x*4.34)+" g/m\u00b2";n.textContent="Momme is weight, not quality grade."}else if(slug.includes("denim")){o.textContent=x+" oz denim \u2248 "+Math.round(x*33.906)+" gsm";n.textContent="12 oz is the classic year-round weight."}}v.oninput=f;f();</script>'
    if p['slug']==chrome.PRICE_GUIDE:
        p['rates']=chrome.price_ranges(_slugs)
        calc=chrome.price_calculator('en',p['rates'])
    description=meta_description(p['answer'],extra=p['decision']+' '+DETAIL[p['slug']]['why']+' '+DETAIL[p['slug']]['expect'])
    _upd=chrome.updated('en',p['slug'],[{k:p[k] for k in ('title','answer','cols','rows','steps','decision','mistakes','faqs')},DETAIL[p['slug']],EXTRA.get(p['slug']),page_sources(p)]+([p['rates']] if 'rates' in p else []))
    article_schema={"@context":"https://schema.org","@type":"Article","headline":p['title'],"description":description,"dateModified":_upd,"inLanguage":"en","mainEntityOfPage":{"@type":"WebPage","@id":f"https://tenuesalacarte.com/{p['slug']}/"},"author":{"@type":"Organization","name":"Tenues à la Carte"}}
    faq_schema={"@context":"https://schema.org","@type":"FAQPage","inLanguage":"en","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in p['faqs']]}
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(p['title'])} | Tenues à la Carte</title><meta name="description" content="{esc(description)}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="canonical" href="https://tenuesalacarte.com/{p['slug']}/">
<link rel="alternate" hreflang="en" href="https://tenuesalacarte.com/{p['slug']}/">
<link rel="alternate" hreflang="fr" href="https://tenuesalacarte.com/fr/{p['slug']}/">
<link rel="alternate" hreflang="de" href="https://tenuesalacarte.com/de/{p['slug']}/">
<link rel="alternate" hreflang="x-default" href="https://tenuesalacarte.com/{p['slug']}/"><style>{CSS}</style>
<script type="application/ld+json">{json.dumps(article_schema,ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(faq_schema,ensure_ascii=False).replace("</","<\\/")}</script></head><body>
{header_html(p['slug'],{'Sizes':'sizes','Fabric care':'fabric-care','Stains':'stains','Alteration costs':'alteration-costs'}.get(p['cluster'],''))}
<main><div class="guide-intro"><div class="hero"><div class="copy"><div class="crumb"><a href="../">Home</a> / {esc(clabel(p['cluster']))} / {esc(p['title'])}</div>
<span class="mono" style="color:var(--accent)">{esc(clabel(p['cluster']))} · {chrome.updated_label('en',_upd)}</span><h1>{esc(p['title'])}</h1>
<div class="answer"><span class="mono">Quick answer</span>{p['answer']}</div></div>
<div class="heroimg"><img src="../assets/{p['img']}" {chrome.image_size(p['img'])}{chrome.focus(p['slug'])} alt="{esc(p['title'])}"><label>{esc(clabel(p['cluster']))} guide</label></div></div>
{calc}
</div><div class="wrap">
<section><span class="mono" style="color:var(--accent)">The visual table</span><h2>At a glance</h2>
<div class="table-wrap"><table><tr>{''.join(f'<th>{esc(c)}</th>' for c in p['cols'])}</tr>{rows}</table></div>
{chrome.next_tool('en',p)}</section>{extra_table(p)}
<section><span class="mono" style="color:var(--accent)">Method</span><h2>{headings(p)['steps']}</h2><div class="steps">{steps}</div></section>
<section><span class="mono" style="color:var(--accent)">Decision rule</span><h2>{headings(p)['decision']}</h2><p style="font-size:20px;max-width:820px">{esc(p['decision'])}</p>
<h2 style="margin-top:44px">{headings(p)['mistakes']}</h2><p style="font-size:18px;max-width:820px">{esc(lead(headings(p)['mis_lead'],p['mistakes']))}</p></section>
{svg_diagram(p)}
{diagram_section(p)}
{extra_sections(p)}
<section><div class="kit"><div><span class="mono">The kit</span><h2 style="margin:6px 0">Tools that help</h2><p>{esc(p['kit'])}</p><p style="color:var(--grey);font-size:13px">Affiliate disclosure: product-category links may earn a commission at no extra cost to you. The answer above never depends on buying anything.</p></div><a class="btn" href="../tools/">See the kit ↗</a></div></section>
{sources_section(p)}
<section><span class="mono" style="color:var(--accent)">FAQ</span><h2>Quick answers</h2><div class="faq">{faqs}</div></section>
<section><span class="mono" style="color:var(--accent)">Next guides</span><h2>Keep going</h2><div class="grid">{related(p)}</div></section>
<section><span class="mono" style="color:var(--accent)">Related</span><h2>From other sections</h2><div class="grid">{related_cross(p)}</div></section>
</div></main>{chrome.footer('en',hub_counts(),p['slug'])}</body></html>"""
import re
for p in P:
    d=ROOT/p['slug']; d.mkdir(exist_ok=True); (d/'index.html').write_text(page(p))
# hubs + home + tools
# The kit named in the guides, grouped by job. No brands and no product links: categories only.
KIT_GROUPS=[
("Measuring","sizes","Size guides",[("Soft tape measure","body and garment measurements, in centimetres"),("Tailor's chalk","marks a hem or seam line before anything is cut")]),
("Washing","fabric-care","Fabric care guides",[("Mesh wash bag","protects knits and delicates in the machine"),("Enzyme-free delicates detergent","for wool and silk, which enzymes damage"),("Flat drying rack","dries knitwear without stretching it"),("Clothes steamer","takes out creases without pressing the fabric")]),
("Stains","stains","Stain guides",[("Oxygen bleach","soaks out tannin and dye stains on colourfast fabric"),("Enzyme pre-treater","for protein stains such as blood and grass; never on wool or silk"),("Soft brush","works a product in and lifts dried residue"),("White cloths","blot without transferring colour")]),
("Hems and repairs","alteration-costs","Alteration guides",[("Fabric scissors","a clean cut that does not fray the edge"),("Seam ripper","unpicks a hem or seam without cutting the cloth"),("Pins","hold a hem at the right length while you check it"),("Iron-on hem tape","a no-sew hem for straight, unlined trousers"),("Pressing cloth","keeps the iron from leaving a shine")]),
]
def kit_section():
    cards="".join(f'<article class="card"><div class="body"><span class="mono">{esc(group)}</span><ul style="padding-left:18px;line-height:1.7">'+"".join(f"<li><b>{esc(a)}</b> — {esc(b)}</li>" for a,b in items)+f'</ul><p><a href="../{hub}/" style="text-decoration:underline">{esc(label)} ↗</a></p></div></article>' for group,hub,label,items in KIT_GROUPS)
    return f'<section><span class="mono" style="color:var(--accent)">The kit</span><h2>What each job needs</h2><div class="grid">{cards}</div><p style="color:var(--grey)">Categories only, no brands. Every guide is complete without buying anything.</p></section>'

# Each hub's button leads to that section's main guide; the home and Tools pages keep the size converter.
HUB_CTA={'':('womens-clothing-size-converter','Convert my size'),'fabric-care':('laundry-care-symbols-chart','Read a care label'),
'stains':('stain-removal-chart','Find my stain'),'alteration-costs':('clothing-alteration-price-list','See the price list')}
def listing(slug,title,cluster,img,intro,items):
    card=lambda x:f'<article class="card"><div class="ph"><img src="{"../" if slug else ""}assets/{x["img"]}" {chrome.image_size(x["img"])} loading="lazy" decoding="async" alt=""></div><div class="body"><span class="mono">{esc(clabel(x["cluster"]))}</span><h3><a href="{"../" if slug else ""}{x["slug"]}/">{esc(x["title"])}</a></h3><p>{esc(re.sub("<[^>]+>","",x["answer"]))[:130]}…</p></div></article>'
    cards="".join(card(x) for x in items)
    home=slug==""
    if home: body=chrome.home_sections('en',hub_counts(),{h:"".join(card(x) for x in [p for p in P if p['cluster']==chrome.CLUSTER_OF[h]][:3]) for h in chrome.HUBS})
    prefix="../" if slug else ""
    overview=f'<section><span class="mono" style="color:var(--accent)">Deep dive</span><h2>The complete picture</h2><p style="font-size:18px;max-width:880px">{esc(cluster_info(cluster)[1])}</p></section>' if slug in ("sizes","fabric-care","stains","alteration-costs") else ""
    canonical=f"https://tenuesalacarte.com/{slug+'/' if slug else ''}"
    html_doc=f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(title)} | Tenues à la Carte</title><meta name="description" content="{esc(meta_description(intro))}"><link rel="canonical" href="{canonical}">{alternate_links(slug)}<link rel="icon" href="/favicon.svg" type="image/svg+xml"><style>{CSS}</style></head><body>
{header_html(slug,{'sizes':'sizes','fabric-care':'fabric-care','stains':'stains','alteration-costs':'alteration-costs'}.get(slug,''))}
<main><div class="hero"><div class="copy"><span class="mono" style="color:var(--accent)">Practical fashion, shown not just told</span><h1>{esc(title)}</h1><p style="font-size:20px">{esc(intro)}</p>{chrome.hero_search('en') if home else ''}<p><a class="btn" href="{prefix}{HUB_CTA.get(slug,HUB_CTA[''])[0]}/">{HUB_CTA.get(slug,HUB_CTA[''])[1]} ↗</a></p></div>
<div class="heroimg"><img src="{prefix}assets/{img}" {chrome.image_size(img)} fetchpriority="high" alt="{esc(title)}"><label>{len(P) if home else len(items)} visual guides</label></div></div>
<div class="wrap">{body if home else (kit_section() if slug=="tools" else "")+'<section><span class="mono" style="color:var(--accent)">Guides</span><h2>Start with the piece.</h2><div class="grid">'+cards+'</div></section>'+overview}</div></main>
{chrome.footer('en',hub_counts(),slug)}</body></html>"""
    d=ROOT/slug if slug else ROOT; d.mkdir(exist_ok=True); (d/'index.html').write_text(html_doc)
listing("","Find your size. Keep the dress.","Home","dresses.webp","Visual guides for dresses, shirts, knitwear, jeans and shoes — convert the size, decode the fabric, wash it correctly, repair it for less.",P[:12])
listing("sizes","Sizes & Converters","Sizes","measuring.webp","US, UK, EU, FR and IT clothing, jeans, shoes, bras, rings and accessories — with measurements and honest ranges.",[p for p in P if p['cluster']=="Sizes"])
listing("fabric-care","Fabric Care & Comparisons","Fabric care","knitwear.webp","How to wash, compare and decode fabrics: cashmere, silk, linen, viscose, gsm, momme and care symbols.",[p for p in P if p['cluster']=="Fabric care"])
listing("stains","Stain Removal","Stains","laundry.webp","Grease, wine, ink, blood, makeup, grass and sunscreen — method by stain family and fabric.",[p for p in P if p['cluster']=="Stains"])
listing("alteration-costs","Alteration & Repair Costs","Alteration costs","tailor.webp","US and UK price ranges for hems, zips, waist alterations and dress alterations, plus DIY decisions.",[p for p in P if p['cluster']=="Alteration costs"])
listing("tools","Tools & Products","Tools","tailor.webp","The kit that does the job: tape measures, wash bags, stain basics and repair tools. Affiliate categories, disclosed.",P[::7][:6])

TRUST=[
("about","About","Practical fashion answers, shown not just told.","We publish visual guides for the questions women actually ask before buying, washing, fixing or altering clothes: What size is this in my system? How do I wash this fabric? How do I remove this stain? What should this alteration cost? Every guide opens with a one-sentence answer, then gives the table, method, decision rule and sources behind it. No outfit inspiration, no fake reviews, no brand hype in informational content."),
("editorial-standards","Editorial Standards","How we research, verify and correct.","Measurement-first: centimetres and millimetres are the source of truth, labels are translations. Honest ranges wherever conventions disagree. Trusted sources first: ISO/GINETEX care standards, the US FTC Care Labeling Rule, the American Cleaning Institute, published tailor price lists. Prices are dated ranges, never single figures. Pages show a last-verified date and are rechecked when standards or price lists change. Corrections are welcomed via the contact page and applied with a date update."),
("affiliate-disclosure","Affiliate Disclosure","How we may earn money, transparently.","Some tools and product-category pages may contain affiliate links. If you buy through them, we may earn a commission at no extra cost to you. Affiliate relationships never change an answer, a table or a recommendation: informational guides are brand-free, we do not publish fake reviews or invented testing, and the answer on every page is complete without buying anything."),
("privacy","Privacy","What we collect and why.","We collect only what is needed to run the site: basic analytics about pages visited, and information you send us through the contact page. We do not sell personal data. Cookies, if used for analytics or advertising, will be disclosed here with consent controls before advertising is enabled. You may request deletion of personal information you have sent us via the contact page."),
("contact","Contact","Corrections, questions, suggestions.","Write to <a href='mailto:contact@tenuesalacarte.com' style='text-decoration:underline'>contact@tenuesalacarte.com</a>. Found an error in a size table, care setting or price range? Tell us the page and the evidence and we will recheck it. Suggest a guide you wish existed. For privacy requests, use the same address and mark the message clearly. We read everything; corrections that change a page get a dated update note."),
]
for slug,title,sub,body in TRUST:
    d=ROOT/slug; d.mkdir(exist_ok=True)
    (d/'index.html').write_text(f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} | Tenues à la Carte</title><meta name="description" content="{sub}"><link rel="canonical" href="https://tenuesalacarte.com/{slug}/">{alternate_links(slug)}<link rel="icon" href="/favicon.svg" type="image/svg+xml"><style>{CSS}</style></head><body>
{header_html(slug,{'sizes':'sizes','fabric-care':'fabric-care','stains':'stains','alteration-costs':'alteration-costs'}.get(slug,''))}
<main><div class="wrap"><section><span class="mono" style="color:var(--accent)">Trust</span><h1 style="font-size:clamp(40px,6vw,72px)">{title}</h1><p style="font-size:21px">{sub}</p><p style="font-size:18px;max-width:860px">{body}</p><p style="color:var(--grey)">Last updated 13 Dec 2026.</p></section></div></main>
{chrome.footer('en',hub_counts(),slug)}</body></html>""")

urls=["https://tenuesalacarte.com/"]+[f"https://tenuesalacarte.com/{s}/" for s in ["sizes","fabric-care","stains","alteration-costs","tools","about","editorial-standards","affiliate-disclosure","privacy","contact"]]+[f"https://tenuesalacarte.com/{p['slug']}/" for p in P]
(ROOT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+'\n'.join(f'<url><loc>{u}</loc></url>' for u in urls)+'\n</urlset>\n')
(ROOT/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: https://tenuesalacarte.com/sitemap.xml\n')
# Full English guide data: the source for the FR/DE translations and for build_i18n.py, which mirrors this layout.
(ROOT/'guides.json').write_text(json.dumps([dict(slug=p['slug'],title=p['title'],cluster=p['cluster'],answer=p['answer'],decision=p['decision'],mistakes=p['mistakes'],kit=p['kit'],steps=p['steps'],faqs=[list(f) for f in p['faqs']],why=DETAIL[p['slug']]['why'],expect=DETAIL[p['slug']]['expect'],check=DETAIL[p['slug']]['check'],line=[list(x) for x in DETAIL[p['slug']]['line']],diagram=p.get('diagram'),custom=sorted(DETAIL[p['slug']]['over']),extra=p['slug'] in EXTRA,related=[x['slug'] for x in same_section(p)],cross=CROSS[p['slug']],**({'rates':p['rates']} if 'rates' in p else {})) for p in P],ensure_ascii=False,indent=1))
_hub_of={v:k for k,v in chrome.CLUSTER_OF.items()}
chrome.write_index(ROOT/'search-en.json',[[p['title'],'/'+p['slug']+'/',chrome.S['en']['nav'][chrome.HUBS.index(_hub_of[p['cluster']])],p['slug'].replace('-',' ')+' '+re.sub('<[^>]+>','',p['answer'])] for p in P])
(ROOT/'pages.json').write_text(json.dumps([{"slug":p['slug'],"title":p['title'],"cluster":p['cluster']} for p in P],indent=2))
print(len(P),'guide pages + home + 5 hubs')
chrome.save_updated()
