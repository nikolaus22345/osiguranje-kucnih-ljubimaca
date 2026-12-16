# -*- coding: utf-8 -*-
"""Nišne stranice v2: svaka ima vlastitu publiku, ton, paletu, font, hero i 'potpisnu' sekciju."""
import json, os, shutil
import v2
from v2 import B, ui, e, CFG, HERE, OUT, faq_html, footer2, head2, phone_link, has_contact, form_card, make_og, write_assets, write_sitemap

def _or_phone():
    if not has_contact(): return ""
    return f' ili nazovi <a href="tel:{CFG["phone_tel"]}"><strong>{e(CFG["phone_display"])}</strong></a>'
from v2css import BASE_CSS, font_faces
from wizard2 import gen_js2, WIZ2_CSS
import infomode
import legalpages as LP
import niche_art as A

Q, C, M, T, N = B.Q, B.C, B.M, B.T, B.N

# dodatne ikone
v2.UI.update({
 "lock": '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
 "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/>',
 "bolt": '<path d="M13 3L5 14h6l-1 7 8-11h-6z"/>',
 "receipt": '<path d="M6 3h12v18l-3-2-3 2-3-2-3 2z"/><path d="M9 8h6M9 12h6"/>',
 "wrench": '<path d="M14.700 6.300a1 1 0 0 0 0 1.400l1.600 1.600a1 1 0 0 0 1.400 0l3.770-3.770a6 6 0 0 1-7.940 7.940l-6.910 6.910a2.120 2.120 0 0 1-3-3l6.910-6.910a6 6 0 0 1 7.940-7.940l-3.760 3.760z"/>',
 "paw": '<circle cx="7" cy="10" r="2"/><circle cx="12" cy="7" r="2"/><circle cx="17" cy="10" r="2"/><path d="M12 12c-3 0-5 3-5 5 0 2 2 2 5 1 3 1 5 1 5-1 0-2-2-5-5-5z"/>',
 "pill": '<path d="M10.500 20.500a5 5 0 0 1-7-7l10-10a5 5 0 0 1 7 7z"/><path d="M8.500 8.500l7 7"/>',
 "pulse": '<path d="M3 12h4l2-6 4 12 2-6h6"/>',
 "key": '<circle cx="8" cy="15" r="4"/><path d="M11 12l9-9M16 7l3 3"/>',
 "users": '<circle cx="9" cy="8" r="3.500"/><path d="M2 20c0-4 3-6 7-6s7 2 7 6"/><circle cx="17" cy="9" r="2.500"/><path d="M17 14c3 0 5 2 5 5"/>',
 "battery": '<rect x="3" y="7" width="16" height="10" rx="2"/><path d="M21 11v2M7 10v4M11 10v4"/>',
 "bed": '<path d="M3 18V6M3 14h18v4M21 14V9a2 2 0 0 0-2-2h-8v7"/><circle cx="7" cy="10" r="2"/>',
 "home": '<path d="M3 11l9-8 9 8"/><path d="M5 10v10h14V10"/>',
 "calendar": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
 "camera": '<path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.500"/>',
 "x": '<path d="M6 6l12 12M18 6L6 18"/>',
 "gem": '<path d="M6 4h12l4 6-10 11L2 10z"/><path d="M2 10h20M9 4l-2 6 5 11 5-11-2-6"/>',
 "list": '<rect x="5" y="4" width="14" height="17" rx="2"/><path d="M9 4h6v3H9zM9 12h6M9 16h4"/>',
 "umbrella": '<path d="M3 12a9 9 0 0 1 18 0z"/><path d="M12 12v6a2 2 0 0 0 4 0"/>',
 "wallet": '<path d="M3 7h16a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><path d="M3 7l12-3v3M16 13h3"/>',
 "heart": '<path d="M12 20s-7-4.500-9-9.500A5 5 0 0 1 12 7a5 5 0 0 1 9 3.500C19 15.500 12 20 12 20z"/>',
 "search": '<circle cx="11" cy="11" r="7"/><path d="M16.500 16.500L21 21"/>',
 "star": '<path d="M12 3l2.800 5.800 6.200.9-4.500 4.400 1.100 6.200L12 17.300 6.400 20.300l1.100-6.200L3 9.700l6.200-.9z"/>',
})

def pre(q, a, k):
    return "data-pre='" + json.dumps({"q": q, "a": a, "k": k}, ensure_ascii=False) + "'"

def qbtns(setkey, q, k, opts, cls="qc"):
    return "".join(f'<button type="button" class="{cls}" data-open="{setkey}" {pre(q, o, k)}>{e(o)}</button>' for o in opts)

# ------------------------------------------------------------------ UPITNICI
B.SETS["dronovi"] = dict(label="Osiguranje drona", icon="🛸", qs=[
 Q(T, "model", "Koji je model tvog drona?", ph="npr. DJI Mavic 3"),
 Q(C, "masa", "Koliko je težak?", opts=["Do 250 g", "250 g – 900 g", "900 g – 4 kg", "Preko 4 kg"]),
 Q(C, "namjena", "Za što ga koristiš?", opts=["Hobi i rekreacija", "Snimanje uz naplatu", "Inspekcije i geodezija", "Poljoprivreda ili drugo"]),
 Q(C, "operator", "Jesi li registriran kao operator?", opts=["Da", "Ne", "U postupku", "Ne znam treba li mi"]),
 Q(M, "osigurati", "Što želiš osigurati?", hint="Možeš odabrati više.", opts=["Odgovornost prema trećima", "Sam dron (kasko)", "Opremu (kamere, baterije)", "Krađu"]),
 Q(C, "vrijednost", "Vrijednost drona s opremom", opts=["Do 1.000 €", "1.000 – 3.000 €", "3.000 – 10.000 €", "Preko 10.000 €"]),
 Q(C, "inozemstvo", "Letiš li i u inozemstvu?", opts=["Ne, samo u Hrvatskoj", "Povremeno", "Redovito"]),
 Q(C, "broj", "Koliko dronova osiguravaš?", opts=["1", "2 do 3", "Više od 3 (flota)"]),
])
B.SETS["ljubimci"] = dict(label="Osiguranje ljubimca", icon="🐕", qs=[
 Q(C, "vrsta", "Koga osiguravaš?", opts=["Psa", "Mačku", "Drugog ljubimca"]),
 Q(T, "pasmina", "Koje je pasmine (ili mješanac)?", ph="npr. labrador"),
 Q(C, "dob", "Koliko je star?", opts=["Do 1 godine", "1 do 5 godina", "5 do 9 godina", "Stariji od 9 godina"]),
 Q(C, "cip", "Ima li mikročip i važeća cijepljenja?", opts=["Da, oboje", "Samo mikročip", "Ne još"]),
 Q(M, "osigurati", "Što želiš pokriti?", hint="Možeš odabrati više.", opts=["Odgovornost vlasnika (šteta drugima)", "Liječenje nakon nezgode", "Liječenje bolesti", "Uginuće ili eutanaziju"]),
 Q(C, "zdravlje", "Je li imao veće zdravstvene probleme?", opts=["Ne", "Da", "Radije ne bih rekao/la"], opt=True),
 Q(C, "putuje", "Putuješ li s njim u inozemstvo?", opts=["Ne", "Povremeno", "Često"]),
 Q(C, "polica", "Imaš li već neku policu?", opts=["Ne", "Da, želim promijeniti"]),
])
B.SETS["romobili"] = dict(label="Osiguranje e-romobila", icon="🛴", qs=[
 Q(C, "vozilo", "Što voziš?", opts=["Električni romobil", "E-bicikl", "Klasični bicikl", "Vozilo za dostavu"]),
 Q(T, "model", "Marka i model", ph="npr. Xiaomi Pro 4"),
 Q(C, "vrijednost", "Koliko vrijedi?", opts=["Do 500 €", "500 – 1.500 €", "1.500 – 4.000 €", "Preko 4.000 €"]),
 Q(C, "brzina", "Maksimalna brzina", opts=["Do 25 km/h", "25 – 45 km/h", "Preko 45 km/h", "Ne znam"]),
 Q(C, "koristenje", "Kako ga koristiš?", opts=["Rekreacija", "Na posao ili faks", "Dostava ili posao", "Iznajmljujem ga drugima"]),
 Q(C, "cuvanje", "Gdje ga držiš?", opts=["U stanu ili garaži", "Na stubištu zgrade", "Vani, zaključan lokotom"]),
 Q(M, "pokriti", "Što želiš pokriti?", hint="Možeš odabrati više.", opts=["Odgovornost za štetu drugima", "Krađu", "Oštećenje", "Nezgodu vozača"]),
 Q(C, "kradja", "Je li ti već bio ukraden?", opts=["Ne", "Da"], opt=True),
])

# ------------------------------------------------------------------ SADRŽAJ
NI = {}

# =============================== DRONOVI ===============================
NI["dronovi"] = dict(
 name="Osiguranje dronova", tone="ti", setkey="dronovi", fonts=[("Chakra Petch", "chakra-petch", "500,600,700"), ("Figtree", "figtree", "var")],
 preload=["chakra-petch-latin-700-normal.woff2", "figtree-latin-wght-normal.woff2"], logo=A.drone_logo, wm='<span class="wm">Osiguranje <em>dronova</em></span>',
 theme="#FF7A1A", foot="Savjetovanje i ponuda za osiguranje dronova – hobi i profesionalni operateri.",
 title="Osiguranje drona i bespilotnih letjelica – ponuda online",
 desc="Osiguranje drona u Hrvatskoj: odgovornost prema trećima, kasko letjelice i opreme. Za hobiste i profesionalne operatere. Zatraži ponudu u dvije minute.",
 kw="osiguranje dronova, osiguranje drona, osiguranje bespilotnih letjelica, dron osiguranje, kasko drona, odgovornost operatora drona, registracija operatora drona, osiguranje drona cijena, osiguranje DJI drona, osiguranje UAS operatera",
 h1="Osiguranje drona – pokrij štetu prije nego što se dogodi.",
 og="Osiguranje drona za hobiste i profesionalce", ogsub="Odgovornost · kasko · oprema",
 css=""":root{--ink:#0B1426;--ink2:#4A5873;--soft:#EDF1F8;--line:#D9E0EE;--brand:#E8590C;--brand-d:#B8430A;--brand-l:#FFE9DC;--cta:#FF7A1A;--cta-d:#F0660A;--on-cta:#0B1426;--dark:#0A1224;--r:18px;--ro:12px;--rq:20px;--fd:'Chakra Petch',system-ui,sans-serif;--fb:'Figtree',system-ui,sans-serif;--hw:700;--hls:-.01em;--rbtn:10px}
.hdr{background:#0A1224;border-color:rgba(255,255,255,.1)}.hdr .logo,.hdr .menu>a{color:#fff}.hdr .menu>a:hover{background:rgba(255,255,255,.1)}.hdr .wm em{color:#FF9A52}.mnav summary{background:rgba(255,255,255,.12)}.mnav summary:before{background:#fff;box-shadow:0 -7px 0 #fff,0 7px 0 #fff}
.nh-d{background:radial-gradient(900px 520px at 76% 42%,#1B3568 0,#0A1224 64%);color:#fff;position:relative}
.nh-d:before{content:"";position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.045) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.045) 1px,transparent 1px);background-size:44px 44px;-webkit-mask-image:radial-gradient(70% 90% at 72% 42%,#000,transparent);mask-image:radial-gradient(70% 90% at 72% 42%,#000,transparent)}
.nh-d .wrap{position:relative}.nh-d h1{color:#fff;font-size:clamp(2.2rem,4.6vw,3.7rem)}.nh-d .lead{color:rgba(255,255,255,.78)}.nh-d .kick{color:#FFA463;font-family:var(--fd);letter-spacing:.04em}
.nh-d .qh{color:#fff;font-family:var(--fd)}.nh-d .qc{background:rgba(255,255,255,.07);color:#fff;border:2px solid rgba(255,255,255,.3)}.nh-d .qc:hover{background:#FF7A1A;border-color:#FF7A1A;color:#0B1426}
.nh-d .btn.o{color:#fff}.nh-d .btn.o:hover{background:#fff;color:#0A1224;border-color:#fff}
.trust{background:#0F1B36;border-color:rgba(255,255,255,.08);color:#fff}.trust .ico{color:#FF9A52}
.pfk{background:#0A1224;color:#fff}.pfk h2{color:#fff}.pfk .sec-head p{color:rgba(255,255,255,.72)}
.pfl{display:grid;gap:12px;max-width:940px;margin:0 auto}.pfr{display:grid;grid-template-columns:56px 1fr auto;gap:18px;align-items:center;background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.14);border-radius:14px;padding:18px 22px}
.pfr .no{width:46px;height:46px;border-radius:10px;border:2px solid #FF7A1A;color:#FF7A1A;display:grid;place-items:center;font:700 1.15rem var(--fd)}.pfr h3{color:#fff;margin:0 0 4px;font-size:1.14rem}.pfr p{margin:0;color:rgba(255,255,255,.74);font-size:.96rem}
.pfr .st{font:700 .8rem var(--fd);letter-spacing:.06em;color:#0A1224;background:#FF7A1A;padding:7px 12px;border-radius:8px;white-space:nowrap}.pfn{max-width:940px;margin:18px auto 0;color:rgba(255,255,255,.62);font-size:.9rem}.pfn a{color:#FFA463}
@media(max-width:640px){.pfr{grid-template-columns:44px 1fr}.pfr .st{grid-column:2;justify-self:start}}""",
 hero=lambda n: f'''<section class="nh nh-d"><div class="wrap nh-g"><div><span class="kick">Za hobiste i profesionalne operatere</span><h1>{e(n["h1"])}</h1>
<p class="lead">Odgovornost prema trećima, kasko za letjelicu i opremu. Za snimanje iz hobija i za rad s klijentima. Odaberi masu svog drona i kreni.</p>
<div class="qp"><span class="qh">Koliko je težak tvoj dron?</span><div class="qb">{qbtns("dronovi", "Masa drona", "masa", ["Do 250 g", "250 g – 900 g", "900 g – 4 kg", "Preko 4 kg"])}</div></div>
<div class="acts"><button type="button" class="btn" data-open="dronovi">Zatraži ponudu</button>{phone_link("btn o")}</div></div><div class="nh-a">{A.drone_scene()}</div></div></section>''',
 trust=[("shield", "Odgovornost prema trećima"), ("wrench", "Kasko letjelice i opreme"), ("camera", "Hobi i komercijalni rad"), ("clock", "Ponuda bez obveze")],
 sig=lambda: f'''<section class="pfk" id="polijetanje"><div class="wrap"><div class="sec-head"><h2>Prije polijetanja: 5 provjera uz koje je osiguranje lakše odabrati</h2><p>Pravila ovise o kategoriji, masi i namjeni leta. Ovo je podsjetnik, a ne pravni savjet.</p></div>
<div class="pfl">
<div class="pfr"><span class="no">1</span><div><h3>Registracija operatora</h3><p>Za većinu dronova s kamerom ili senzorom koji bilježi osobne podatke, kao i za teže od 250 g, operator se registrira kod HACZ-a. Provjeri za svoj model na gov.hr.</p></div><span class="st">PROVJERI</span></div>
<div class="pfr"><span class="no">2</span><div><h3>Kategorija i osposobljenost</h3><p>Otvorena kategorija (A1/A3) traži online obuku i ispit. Težim dronovima i složenijim operacijama pripadaju stroža pravila (posebna kategorija).</p></div><span class="st">PROVJERI</span></div>
<div class="pfr"><span class="no">3</span><div><h3>Ograničenja leta</h3><p>U otvorenoj kategoriji letiš do 120 m iznad tla, u vidnom polju, bez prijevoza opasnih tvari. Zone oko zračnih luka i naselja imaju dodatna pravila.</p></div><span class="st">ZNAJ</span></div>
<div class="pfr"><span class="no">4</span><div><h3>Odgovornost prema trećima</h3><p>Pad drona na auto, osobu ili tuđi objekt tvoja je odgovornost. HACZ upućuje na obvezu osiguranja po Uredbi (EZ) 785/2004 – provjeri vrijedi li za tvoj let.</p></div><span class="st">OSIGURAJ</span></div>
<div class="pfr"><span class="no">5</span><div><h3>Letjelica i oprema</h3><p>Dron, gimbal, kamera i baterije skupi su u jednom kovčegu. Kasko pokriva pad, udar, vodu ili krađu ovisno o uvjetima – pročitaj isključenja za baterije i habanje.</p></div><span class="st">OSIGURAJ</span></div>
</div><p class="pfn">Službene informacije: <a href="https://gov.hr/hr/zelim-letjeti-dronom-sto-moram-napraviti/1548" rel="noopener">gov.hr – letenje dronom</a> i Hrvatska agencija za civilno zrakoplovstvo (HACZ).</p></div></section>''',
 cardsH="Što osiguranje drona može pokrivati", cardsP="Točan opseg ovisi o polici i društvu. Ovo su stvari koje piloti najčešće provjere.",
 cards=[("shield", "Odgovornost prema trećima", "Šteta koju dron nanese osobi, vozilu ili imovini – obično najvažniji dio zaštite."), ("wrench", "Pad i udar letjelice", "Oštećenje drona uslijed pada, sudara, vode ili vandalizma, prema uvjetima."), ("camera", "Kamera, gimbal, baterije", "Dodatna oprema može biti u polici uz popis i vrijednosti. Provjeri limit po predmetu."), ("lock", "Krađa i gubitak", "Krađa iz vozila ili prostora uz uvjete čuvanja; gubitak drona izvan vidnog polja posebno provjeri."), ("bolt", "Rad za klijente", "Police prilagođene snimanju uz naplatu, inspekcijama i geodeziji – klijenti često traže potvrdu."), ("globe", "Letenje u inozemstvu", "Provjeri teritorijalno važenje police i pravila zemlje u kojoj letiš.")],
 guideH="Koje pokriće za koju situaciju", tbl=("Tvoja situacija", "Što razmotriti"),
 table=[("Hobi, dron do 250 g", "Provjeri je li odgovornost iz uporabe drona uključena ili isključena u tvojoj polici doma"), ("Snimanje uz naplatu", "Odgovornost operatora + kasko; klijenti često traže potvrdu o osiguranju"), ("Inspekcije, geodezija, poljoprivreda", "Odgovornost iz djelatnosti + oprema; ponekad ugovorom propisani minimalni iznos"), ("Više dronova ili tim pilota", "Zajednička polica ili paket – lakše upravljanje vrijednostima"), ("Putuješ s dronom", "Teritorijalno važenje, pravila odredišta i prijevoz baterija")],
 prose=[("Treba li osiguranje drona u Hrvatskoj?", "Prema HACZ-u obveza osiguranja od odgovornosti prema trećima proizlazi iz Uredbe (EZ) 785/2004 i odnosi se na operatore u otvorenoj kategoriji (A1–A3) i specifičnoj kategoriji; najmanje pokriće za treće osobe je 750.000 SDR. Iznimka su modeli zrakoplova mase manje od 20 kg koji se koriste isključivo za rekreaciju i sport. Pravila se mijenjaju, zato aktualno stanje provjeri na ccaa.hr. Za komercijalni rad osiguranje često traže i naručitelji."),
        ("Što pokriva osiguranje odgovornosti za dron?", "Štetu koju dron nanese drugoj osobi ili njezinoj imovini: ozljedu pješaka, oštećen automobil, krov ili fasadu. Ne pokriva tvoj dron – za to služi kasko. Pročitaj limit po šteti i isključenja, poput leta u zabranjenim zonama."),
        ("Kasko za dron: kad se isplati?", "Što su dron i oprema skuplji, to se kasko više isplati. Provjeri franšizu, tretman baterija i habanja, pokriće vodene štete te vrijedi li polica i kad dron izgubiš iz vidnog polja.")],
 faqs=[("Koliko košta osiguranje drona?", "Cijena ovisi o vrsti police, vrijednosti drona i opreme, masi te o tome letiš li iz hobija ili za klijente. Nakon kratkog upita pripremamo ponude s jasnom razlikom u pokriću."), ("Je li osiguranje drona obvezno?", "Prema tumačenju HACZ-a, za većinu letova da: obveza osiguranja od odgovornosti (Uredba (EZ) 785/2004) odnosi se na operatore u otvorenoj i specifičnoj kategoriji, a iznimka su modeli zrakoplova do 20 kg za rekreaciju i sport. Provjeri aktualne zahtjeve na ccaa.hr."), ("Pokriva li kućno osiguranje štetu koju napravi dron?", "Često ne ili samo uz uvjete. Provjeri jesu li letjelice izričito isključene u uvjetima tvoje police doma."), ("Pokriva li polica pad drona u vodu?", "Neke police pokrivaju vodenu štetu, neke ne. To je jedna od stvari koje provjeravamo u ponudi."), ("Mogu li osigurati i kameru i baterije?", "Da, uz popis opreme i vrijednosti. Baterije se često tretiraju kao potrošni dio pa pitaj za limit."), ("Vrijedi li osiguranje i izvan Hrvatske?", "Ovisi o teritorijalnom važenju police. Ako letiš u EU ili šire, tražimo pokriće koje to uključuje.")],
 steps=[("Odaberi dron", "Klikni na masu drona i odgovori na nekoliko pitanja o modelu i namjeni."), ("Pripremimo ponudu", "Pregledamo uvjete dostupnih društava i objasnimo razlike u pokriću."), ("Ti odlučiš", "Javimo ti se mailom ili telefonom. Polica se sklapa tek kad ti to želiš.")],
 ask=("Zatraži ponudu za dron", "Nekoliko pitanja o dronu i namjeni leta. Na kraju ostaviš e-poštu ili telefon i javimo ti se s ponudom.", ["Pitanja prilagođena operaterima dronova", "Bez OIB-a i bez obveze", "Odgovor najkasnije sljedeći radni dan"]),
 final=("Spreman za sljedeći let?", "Reći ćemo ti što ti stvarno treba, a što ne. Bez obveze."),
)

# =============================== LJUBIMCI ===============================
NI["ljubimci"] = dict(
 name="Osiguranje kućnih ljubimaca", tone="ti", setkey="ljubimci", fonts=[("Fredoka", "fredoka", "var"), ("Nunito", "nunito", "var")],
 preload=["fredoka-latin-wght-normal.woff2", "nunito-latin-wght-normal.woff2"], logo=A.pets_logo, wm='<span class="wm">Osiguranje <em>ljubimaca</em></span>',
 theme="#E8573B", foot="Savjetovanje i ponuda za osiguranje pasa, mačaka i drugih kućnih ljubimaca.",
 title="Osiguranje kućnih ljubimaca: psi i mačke | Odgovornost i liječenje",
 desc="Osiguranje kućnih ljubimaca u Hrvatskoj: odgovornost vlasnika psa, nezgode i veterinarski troškovi. Objasnimo što polica pokriva i što ne. Zatraži ponudu.",
 kw="osiguranje kućnih ljubimaca, osiguranje pasa, osiguranje mačaka, osiguranje psa Hrvatska, odgovornost vlasnika psa, veterinarski troškovi osiguranje, osiguranje ljubimca cijena",
 h1="Osiguranje kućnih ljubimaca bez stresa kod veterinara.",
 og="Osiguranje za pse i mačke", ogsub="Odgovornost · nezgode · liječenje",
 css=""":root{--ink:#3A2418;--ink2:#7A5F50;--bg:#FFFBF6;--soft:#FFF1E4;--line:#F1DCC8;--brand:#E8573B;--brand-d:#C23F26;--brand-l:#FFE3DA;--cta:#D9482C;--cta-d:#BF3A21;--on-cta:#fff;--dark:#3A2418;--r:34px;--ro:22px;--rq:36px;--fd:'Fredoka',system-ui,sans-serif;--fb:'Nunito',system-ui,sans-serif;--hw:600;--hls:-.01em}
body{background:var(--bg);font-size:17.5px}.wm{font-weight:600}
.nh-l{background:var(--soft)}.nh-l h1{font-size:clamp(2.3rem,4.8vw,3.8rem);max-width:11.5em}.nh-l .qh{font:600 1.1rem var(--fd)}
.spw{display:grid;grid-template-columns:1fr 1fr;gap:14px;max-width:540px;margin-bottom:18px}
.sp{display:flex;align-items:center;gap:14px;background:#fff;border:3px solid var(--line);border-radius:30px;padding:10px 18px 10px 10px;cursor:pointer;font:600 1.45rem var(--fd);color:var(--ink);text-align:left;transition:transform .15s,border-color .15s}
.sp:hover{border-color:var(--brand);transform:translateY(-3px) rotate(-1deg)}.sp .face{width:74px;flex:none}.sp small{display:block;font:700 .84rem var(--fb);color:var(--ink2)}
.or{font-weight:700;color:var(--ink2)}.or button{background:none;border:0;color:var(--brand-d);font:inherit;font-weight:800;text-decoration:underline;cursor:pointer}
.pets{position:relative;aspect-ratio:1/1;max-width:520px;margin:0 auto}.pets:before{content:"";position:absolute;inset:6%;background:#FFD2C4;border-radius:48% 52% 56% 44%/50% 46% 54% 50%}
.pf{position:absolute}.pf1{left:0;top:8%;width:60%;transform:rotate(-5deg)}.pf2{right:0;bottom:3%;width:55%;transform:rotate(5deg)}.pf .face{width:100%;display:block;filter:drop-shadow(0 20px 22px rgba(58,36,24,.22))}
.paw{position:absolute;width:11%}.p1{right:10%;top:10%;transform:rotate(18deg)}.p2{left:6%;bottom:12%;transform:rotate(-14deg)}
.sg{background:#fff}.yn{display:grid;grid-template-columns:1fr 1fr;gap:22px}.yn>div{border-radius:var(--r);padding:30px}.yn .yes{background:#E8F6F1;border:3px solid #BFE5DA}.yn .no{background:#FFF1E4;border:3px solid #F1DCC8}
.yn h3{font-size:1.5rem;margin-bottom:14px}.yn ul{list-style:none;margin:0;padding:0;display:grid;gap:11px}.yn li{display:flex;gap:12px;align-items:flex-start;font-weight:700;line-height:1.4}
.yn li:before{content:"";flex:none;width:24px;height:24px;border-radius:50%;margin-top:0;background:#1F8F82 __CHECK__ center/14px no-repeat}.yn .no li:before{background:#C23F26 url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 20 20'%3E%3Cpath d='M6 6l8 8M14 6l-8 8' stroke='white' stroke-width='2.600' stroke-linecap='round'/%3E%3C/svg%3E") center/13px no-repeat}
.kar{margin-top:22px;background:var(--soft);border-radius:var(--r);padding:26px 30px;display:grid;grid-template-columns:auto 1fr;gap:22px;align-items:center}.kar .ci{width:60px;height:60px;border-radius:50%;background:var(--brand);color:#fff;display:grid;place-items:center}.kar .ci .ico{width:30px;height:30px}.kar h3{margin-bottom:4px}.kar p{margin:0;color:var(--ink2)}
.trust{background:#fff}.trust .ico{color:var(--brand)}
@media(max-width:700px){.yn,.kar{grid-template-columns:1fr}.spw{grid-template-columns:1fr}}""",
 hero=lambda n: f'''<section class="nh nh-l"><div class="wrap nh-g"><div><span class="kick">Za pse, mačke i sve koji ih vole</span><h1>{e(n["h1"])}</h1>
<p class="lead">Nezgode i bolesti ne najavljuju se, a račun dolazi odmah. Odaberi koga osiguravaš pa ćemo ti objasniti što polica pokriva, a što ne.</p>
<div class="qp"><span class="qh">Koga želiš zaštititi?</span></div><div class="spw"><button type="button" class="sp" data-open="ljubimci" {pre("Vrsta ljubimca", "Pas", "vrsta")}>{A.dog_face("#FFE8C7")}<span>Pas<small>odgovornost i liječenje</small></span></button>
<button type="button" class="sp" data-open="ljubimci" {pre("Vrsta ljubimca", "Mačka", "vrsta")}>{A.cat_face("#D7F1EA")}<span>Mačka<small>nezgode i bolesti</small></span></button></div>
<p class="or">Imaš drugog ljubimca? <button type="button" data-open="ljubimci" {pre("Vrsta ljubimca", "Drugi ljubimac", "vrsta")}>Klikni ovdje</button>{_or_phone()}.</p></div><div class="nh-a">{A.pets_scene()}</div></div></section>''',
 trust=[("doc", "Objašnjeno bez sitnih slova"), ("calendar", "Čekanja (karence) jasno navedena"), ("paw", "Odgovornost vlasnika i liječenje"), ("clock", "Ponuda bez obveze")],
 sig=lambda: f'''<section class="sg" id="pokriva"><div class="wrap"><div class="sec-head"><h2>Što polica obično pokriva, a što ne</h2><p>Svaka polica je drugačija, zato ovdje pišemo što provjeravamo prije nego išta ponudimo.</p></div>
<div class="yn"><div class="yes"><h3>Obično je pokriveno</h3><ul><li>Liječenje nakon nezgode: lomovi, ozljede, trovanja</li><li>Operacije i hospitalizacija nakon pokrivenog događaja</li><li>Lijekovi i kontrole vezane uz pokriveni događaj</li><li>Odgovornost vlasnika za štetu koju ljubimac nanese drugima</li><li>Kod nekih polica: bolesti, uginuće i eutanazija</li></ul></div>
<div class="no"><h3>Obično nije pokriveno</h3><ul><li>Bolesti i stanja koja postoje prije ugovaranja</li><li>Kozmetički zahvati, npr. kupiranje ušiju ili repa</li><li>Rutinska cijepljenja i čipiranje, osim ako polica nudi paket prevencije</li><li>Trudnoća, porod i uzgoj</li><li>Događaji u razdoblju čekanja (karence)</li></ul></div></div>
<div class="kar"><span class="ci">{ui("calendar")}</span><div><h3>Što je karenca?</h3><p>Razdoblje nakon ugovaranja u kojem određeni događaji, najčešće bolesti, još nisu pokriveni. Duljina ovisi o polici – pitaj prije potpisa, osobito za stariju ili već liječenu životinju.</p></div></div></div></section>''',
 cardsH="Što možeš osigurati kod ljubimca", cardsP="Odaberi samo ono što ti treba – nemaš razloga plaćati pokriće koje nećeš koristiti.",
 cards=[("shield", "Odgovornost vlasnika", "Šteta koju pas ili mačka nanese drugoj osobi ili imovini. Osobito važno za pse."), ("pulse", "Nezgoda", "Liječenje nakon ozljede, lomova, trovanja ili udarca automobila, do limita iz police."), ("pill", "Bolest", "Neke police nude pokriće bolesti uz karencu i isključenja postojećih stanja."), ("wallet", "Veterinarski troškovi", "Pregledi, dijagnostika, operacije i lijekovi – provjeri postotak povrata i godišnji limit."), ("globe", "Putovanje s ljubimcem", "Veterinarska pomoć u inozemstvu i odgovornost tijekom puta, ako je u polici."), ("heart", "Uginuće i eutanazija", "Pokriće ovisi o proizvodu. Pitaj što točno plaća polica i do kojeg iznosa.")],
 guideH="Tvoja situacija, naš prijedlog", tbl=("Situacija", "Što razmotriti"),
 table=[("Štene ili mladi pas", "Odgovornost + nezgoda; prije prvih bolesti čekanja su kraća, a pokriće šire"), ("Aktivan pas, česti izleti", "Širi limit za liječenje nakon nezgode"), ("Mačka koja izlazi van", "Nezgoda i odgovornost; provjeri uvjete cijepljenja"), ("Stariji ljubimac", "Dobne granice i isključenja – provjeri prije ugovaranja"), ("Putuješ s ljubimcem", "Pokriće u inozemstvu i dokumenti za putovanje")],
 prose=[("Treba li osigurati psa ili mačku?", "Zakonska obveza osiguranja ljubimaca općenito ne postoji, ali jedna veterinarska operacija može biti velik trošak koji nitko ne planira. Osiguranje ti daje slobodu da odlučuješ o liječenju prema potrebi ljubimca, a ne prema stanju računa."),
        ("Što je odgovornost vlasnika psa?", "Vlasnik odgovara za štetu koju pas prouzroči: ugriz, razbijen automobil, pad biciklista. Osiguranje odgovornosti pokriva takvu štetu do ugovorenog limita. Neki stambeni i gradski propisi mogu postaviti dodatne zahtjeve pa provjeri svoje okruženje."),
        ("Kako usporediti police za ljubimce?", "Gledaj godišnji limit, postotak povrata troškova, franšizu, karencu, dobne granice i popis isključenja. Najjeftinija polica rijetko je najbolja ako izostavi ono što ti stvarno treba.")],
 faqs=[("Koliko košta osiguranje psa?", "Cijena ovisi o pasmini, dobi, opsegu pokrića i limitima. Pripremamo nekoliko ponuda s jasnim razlikama u pokriću, bez obveze."), ("Što je osiguranje odgovornosti vlasnika psa?", "Pokriva štetu koju tvoj pas nanese drugoj osobi ili njezinoj imovini, prema uvjetima police."), ("Pokriva li polica postojeće bolesti?", "Najčešće ne. Stanja koja postoje prije ugovaranja obično su isključena, zato je mlađe ljubimce lakše pokriti šire."), ("Mogu li osigurati mačku?", "Da. Mačke se osiguravaju za nezgode i bolesti, a odgovornost vlasnika manje je presudna nego kod pasa."), ("Plaća li polica cijepljenja i sterilizaciju?", "Rutinska skrb najčešće nije pokrivena osim kod paketa prevencije. Provjerit ćemo što točno uključuje svaka ponuda."), ("Što ako već imam neku policu?", "Možemo usporediti uvjete i objasniti isplati li se promjena, uključujući čekanja kod nove police.")],
 steps=[("Odaberi ljubimca", "Klikni na psa ili mačku i odgovori na nekoliko kratkih pitanja."), ("Pripremimo ponudu", "Pregledamo uvjete dostupnih društava i objasnimo što pokrivaju i što ne."), ("Ti odlučiš", "Javimo ti se mailom ili telefonom. Polica se sklapa tek kad ti to želiš.")],
 ask=("Zatraži ponudu za ljubimca", "Nekoliko pitanja o tvom ljubimcu. Na kraju ostaviš e-poštu ili telefon i javimo ti se s ponudom.", ["Pitanja prilagođena psima i mačkama", "Bez OIB-a i bez obveze", "Odgovor najkasnije sljedeći radni dan"]),
 final=("Neka ti ljubimac bude pokriven.", "Objasnimo ti sve bez sitnih slova. Bez obveze."),
)

# =============================== SATOVI ===============================
NI["satovi"] = dict(
 name="Osiguranje satova", tone="vi", setkey="satovi", fonts=[("Bodoni Moda", "bodoni-moda", "var"), ("Figtree", "figtree", "var")],
 preload=["bodoni-moda-latin-wght-normal.woff2", "figtree-latin-wght-normal.woff2"], logo=A.watch_logo, wm='<span class="wm">Osiguranje <em>satova</em></span>',
 theme="#0F3D2E", foot="Savjetovanje i ponuda za osiguranje vrijednih satova i nakita.",
 title="Osiguranje satova: krađa, gubitak i oštećenje | Zatražite ponudu",
 desc="Osiguranje skupocjenih satova i kolekcija u Hrvatskoj: zaštita od krađe, gubitka i oštećenja. Dokumentacija, procjena vrijednosti i diskretna ponuda.",
 kw="osiguranje satova, osiguranje sata, osiguranje skupocjenog sata, osiguranje kolekcije satova, osiguranje Rolex sata, osiguranje vrijednih predmeta, osiguranje od krađe sata, osiguranje nakita",
 h1="Osiguranje satova koje čuva vrijednost vaše kolekcije.",
 og="Osiguranje satova i kolekcija", ogsub="Krađa · gubitak · oštećenje",
 css=""":root{--ink:#10201A;--ink2:#4C5B53;--bg:#FAF7F1;--soft:#F1ECE0;--line:#E2DACB;--brand:#0F3D2E;--brand-d:#0A2B20;--brand-l:#E7EFE9;--cta:#D9B56B;--cta-d:#C9A24F;--on-cta:#0A1F17;--dark:#0A1F17;--r:6px;--ro:4px;--rq:8px;--fd:'Bodoni Moda',Georgia,serif;--fb:'Figtree',system-ui,sans-serif;--hw:500;--hls:-.012em;--rbtn:3px}
body{background:var(--bg)}.hdr{background:var(--bg)}.wm{font-weight:500;letter-spacing:-.01em}.wm em{color:#8A6A2A;font-style:italic}.logo svg{border-radius:3px}.menu>a{font-weight:600}
h1,h2{font-weight:500}h3{font-weight:600;font-family:var(--fb)}.tel{background:#0F3D2E;color:#F6F0E0}.tel:hover{background:#0A2B20}
.nh-s{background:#0A1F17;color:#F6F0E0;position:relative}.nh-s:before{content:"";position:absolute;inset:0;background:radial-gradient(520px 520px at 76% 50%,rgba(217,181,107,.18),transparent 70%)}.nh-s .wrap{position:relative}
.nh-s h1{color:#F6F0E0;font-size:clamp(2.3rem,4.4vw,3.7rem);max-width:12em;font-weight:500}.nh-s .lead{color:rgba(246,240,224,.78)}.nh-s .kick{color:#D9B56B;font-style:italic;font-family:var(--fd);font-size:1.08rem}
.nh-s .nh-a{max-width:360px;margin:0 auto}.qh{font:600 .95rem var(--fb)}.nh-s .qh{color:#D9B56B}
.seg{display:flex;flex-wrap:wrap;border:1px solid rgba(217,181,107,.55);border-radius:3px;overflow:hidden;width:fit-content;max-width:100%}.seg button{background:none;border:0;border-right:1px solid rgba(217,181,107,.35);color:#F6F0E0;padding:14px 14px;font:600 .92rem var(--fb);cursor:pointer;transition:background .15s}.seg button:last-child{border-right:0}.seg button:hover{background:#D9B56B;color:#0A1F17}
.nh-s .btn.o{color:#F6F0E0}.nh-s .btn.o:hover{background:#F6F0E0;color:#0A1F17;border-color:#F6F0E0}
.trust{background:var(--soft);border-color:var(--line)}.trust .ico{color:#8A6A2A}.pc,.cvc{border-radius:6px}
.dos{display:grid;grid-template-columns:1fr 1fr;gap:56px;align-items:start}.dl{list-style:none;margin:0;padding:0;border-top:1px solid var(--line)}.dl li{display:grid;grid-template-columns:44px 1fr;gap:16px;padding:20px 0;border-bottom:1px solid var(--line)}.dl .ic2{width:44px;height:44px;border:1px solid #C9A24F;border-radius:50%;display:grid;place-items:center;color:#8A6A2A}.dl .ic2 .ico{width:22px;height:22px}
.dl h3{font-size:1.08rem;margin:0 0 3px}.dl p{margin:0;color:var(--ink2);font-size:.96rem}
.wh{background:#0F3D2E;color:#F6F0E0;border-radius:6px;padding:38px}.wh h3{font:italic 500 1.7rem var(--fd);color:#F6F0E0;margin-bottom:18px}.wh dl{margin:0;display:grid;gap:0}.wh dt{font:italic 500 1.2rem var(--fd);color:#D9B56B;margin-top:22px}.wh dt:first-child{margin-top:0}.wh dd{margin:6px 0 0;color:rgba(246,240,224,.84);font-size:.98rem}
.nh-s,.final{--brand:#0F3D2E}.final{background:#0F3D2E}.final .btn{background:#D9B56B;border-color:#D9B56B;color:#0A1F17}.step{}
@media(max-width:940px){.dos{grid-template-columns:1fr}.nh-s .nh-a{max-width:280px}}""",
 hero=lambda n: f'''<section class="nh nh-s"><div class="wrap nh-g"><div><span class="kick">Za vlasnike i kolekcionare</span><h1>{e(n["h1"])}</h1>
<p class="lead">Sat je više od predmeta – često je ulaganje i uspomena. Pomažemo odabrati zaštitu od krađe, gubitka i oštećenja, za jedan komad ili cijelu kolekciju.</p>
<div class="qp"><span class="qh">Okvirna vrijednost sata</span><div class="seg">{qbtns("satovi", "Okvirna vrijednost sata", "vrijednost", ["Do 2.000 €", "2.000 – 5.000 €", "5.000 – 15.000 €", "Preko 15.000 €"], cls="")}</div></div>
<div class="acts"><button type="button" class="btn" data-open="satovi">Zatražite ponudu</button>{phone_link("btn o")}</div></div><div class="nh-a">{A.watch_art()}</div></div></section>''',
 trust=[("lock", "Krađa i provala"), ("gem", "Kolekcije i pojedinačni komadi"), ("doc", "Procjena i dokumentacija"), ("shield", "Diskretno, bez obveze")],
 sig=lambda: f'''<section id="dosje"><div class="wrap"><div class="sec-head l"><h2>Dosje sata: što osiguravatelj želi vidjeti</h2><p>Dobro vođena dokumentacija ubrzava ponudu, a u slučaju štete i isplatu.</p></div>
<div class="dos"><ul class="dl">
<li><span class="ic2">{ui("receipt")}</span><div><h3>Račun o kupnji ili izvadak aukcije</h3><p>Dokaz vlasništva i vrijednosti. Za naslijeđeni sat dovoljna je procjena ovlaštenog procjenitelja.</p></div></li>
<li><span class="ic2">{ui("list")}</span><div><h3>Serijski broj i referenca</h3><p>Zapišite ih i čuvajte odvojeno od sata. Bez njih je identifikacija nakon krađe znatno teža.</p></div></li>
<li><span class="ic2">{ui("doc")}</span><div><h3>Certifikat i servisna knjiga</h3><p>Izvorni dokumenti i servisna povijest podižu vrijednost i olakšavaju utvrđivanje stanja.</p></div></li>
<li><span class="ic2">{ui("camera")}</span><div><h3>Fotografije iz više kutova</h3><p>Jasne fotografije kućišta, brojčanika i remena prije svake štete, ne nakon nje.</p></div></li>
<li><span class="ic2">{ui("star")}</span><div><h3>Redovita procjena vrijednosti</h3><p>Tržišne cijene se mijenjaju. Povremeno ažurirana procjena sprječava podosiguranje.</p></div></li></ul>
<div class="wh"><h3>Gdje je sat pokriven?</h3><dl>
<dt>Na ruci</dt><dd>Gubitak i krađa u svakodnevnom nošenju često su zasebno pokriće ili dopuna. Provjerite uvjet nasilnog oduzimanja i razliku od običnog gubitka.</dd>
<dt>U kući</dt><dd>Provala uz tragove nasilnog ulaska uobičajen je uvjet. Za skuplje komade polica može tražiti sef ili određeni stupanj zaštite.</dd>
<dt>Na putovanju</dt><dd>Provjerite teritorijalno važenje i pokriva li polica sat izvan Hrvatske, u hotelskom sefu ili u prtljagi.</dd>
<dt>Kod servisa</dt><dd>Servis i restauracija često se uređuju zasebno. Pitajte vrijedi li pokriće dok je sat kod urara.</dd></dl></div></div></div></section>''',
 cardsH="Što osiguranje satova može pokrivati", cardsP="Opseg ovisi o polici i društvu. Ovo su stvari koje kolekcionari najčešće provjere.",
 cards=[("lock", "Provala i krađa", "Zaštita kad je sat kod kuće, u sefu ili ukraden izvan kuće – prema uvjetima police."), ("users", "Pljačka i nasilno oduzimanje", "Osobito važno za sat koji nosite svaki dan. Provjerite uvjete pokrića."), ("search", "Gubitak", "Pokriće gubitka nije uvijek uključeno. Pitajte izričito i pročitajte isključenja."), ("bolt", "Slučajno oštećenje", "Pad, udarac ili oštećenje stakla i kućišta – ovisno o polici i franšizi."), ("wrench", "Servis i restauracija", "Troškovi popravka ovlaštenog servisa mogu biti značajni; neki proizvodi ih pokrivaju."), ("globe", "Pokriće u inozemstvu", "Vrijedi li polica diljem svijeta ili samo u Hrvatskoj – ključno ako putujete sa satom.")],
 guideH="Što vam treba u kojoj situaciji", tbl=("Situacija", "Što razmotriti"),
 table=[("Jedan sat, svakodnevno nošenje", "Krađa, pljačka, gubitak i oštećenje; provjerite franšizu"), ("Kolekcija u sefu", "Provala uz uvjete čuvanja; popis i vrijednosti po komadu"), ("Putujete sa satom", "Svjetsko važenje police i uvjeti čuvanja u hotelu"), ("Naslijeđeni ili rabljeni sat", "Procjena vrijednosti prije osiguranja"), ("Sat i nakit zajedno", "Zajednička polica vrijednih predmeta s popisom")],
 prose=[("Treba li osigurati skupocjeni sat?", "Kućno osiguranje često pokriva vrijedne predmete samo do niskog limita po predmetu ili uz stroge uvjete. Ako je vrijednost sata značajna, zasebno pokriće ili polica s dopunom za vrijedne predmete može biti sigurniji put. Provjerite limit po komadu u polici doma."),
        ("Što se događa u slučaju štete?", "Osiguravatelj traži dokaz vlasništva i vrijednosti, prijavu policiji kod krađe i opis okolnosti. Zato je dosje sata važniji nego što se čini. Pomažemo vam složiti ga i pripremiti prijavu."),
        ("Kolekcija: jedna polica ili više?", "Za više komada razmislite o zajedničkoj polici s popisom i vrijednostima. Lakše je za upravljanje, a pri promjeni vrijednosti dovoljno je ažurirati popis.")],
 faqs=[("Koliko košta osiguranje sata?", "Cijena se obično računa kao postotak vrijednosti sata i ovisi o pokriću, načinu čuvanja i uvjetima. Izradit ćemo ponude bez obveze."), ("Pokriva li kućno osiguranje moj sat?", "Često samo do određenog limita po predmetu i uz uvjete. Za skuplje satove provjerite uvjete ili razmotrite zasebno pokriće."), ("Trebam li procjenu vrijednosti?", "Za veće vrijednosti i naslijeđene ili rabljene satove gotovo uvijek. Pomažemo vam odrediti što i kome predočiti."), ("Vrijedi li pokriće kad sat nosim?", "Ovisi o polici. Gubitak i pljačka na ulici često su zaseban dio pokrića; pitajte izričito."), ("Mogu li osigurati i nakit?", "Da, mnoge police pokrivaju sat i nakit zajedno, uz popis predmeta i vrijednosti."), ("Što ako sat šaljem na servis?", "Provjerite pokriva li polica sat dok je kod urara ili u transportu; to nije uvijek uključeno.")],
 steps=[("Recite nam o satu", "Odgovorite na nekoliko pitanja o vrijednosti, dokumentima i čuvanju."), ("Pripremimo ponudu", "Pregledamo uvjete dostupnih društava i objasnimo razlike."), ("Vi odlučujete", "Javimo vam se e-poštom ili telefonom. Polica se sklapa tek kad vi to želite.")],
 ask=("Zatražite ponudu za sat", "Nekoliko diskretnih pitanja o satu i čuvanju. Za ponudu ne tražimo OIB niti serijski broj.", ["Pitanja prilagođena vlasnicima satova", "Bez OIB-a i bez obveze", "Odgovor najkasnije sljedeći radni dan"]),
 final=("Neka vrijednost ostane vaša.", "Reći ćemo vam što vam stvarno treba, a što ne. Bez obveze."),
)

# =============================== ROMOBILI ===============================
NI["romobili"] = dict(
 name="Osiguranje e-romobila", tone="ti", setkey="romobili", fonts=[("Bricolage Grotesque", "bricolage-grotesque", "var"), ("Figtree", "figtree", "var")],
 preload=["bricolage-grotesque-latin-wght-normal.woff2", "figtree-latin-wght-normal.woff2"], logo=A.scooter_logo, wm='<span class="wm">Osiguranje <em>e-romobila</em></span>',
 theme="#C8FF3D", foot="Savjetovanje i ponuda za osiguranje e-romobila, e-bicikla i bicikla.",
 title="Osiguranje e-romobila i bicikla: odgovornost i krađa | Ponuda",
 desc="Osiguranje električnog romobila i e-bicikla u Hrvatskoj: odgovornost za štetu, krađa, oštećenje i nezgoda. Provjeri tko plaća štetu i zatraži ponudu.",
 kw="osiguranje e-romobila, osiguranje električnog romobila, osiguranje e-bicikla, osiguranje bicikla, osiguranje romobila od krađe, odgovornost e-romobil, obvezno osiguranje e-romobil",
 h1="Osiguranje e-romobila: vozi, ali znaj tko plaća štetu.",
 og="Osiguranje e-romobila i bicikla", ogsub="Odgovornost · krađa · nezgoda",
 css=""":root{--ink:#14101F;--ink2:#4F4766;--bg:#fff;--soft:#F4F0FF;--line:#DCD2F5;--brand:#6C3BFF;--brand-d:#5326E0;--brand-l:#EDE6FF;--cta:#6C3BFF;--cta-d:#5326E0;--on-cta:#fff;--dark:#14101F;--r:22px;--ro:16px;--rq:26px;--fd:'Bricolage Grotesque',system-ui,sans-serif;--fb:'Figtree',system-ui,sans-serif;--hw:800;--hls:-.035em}
.wm{letter-spacing:-.04em}.wm em{color:var(--brand)}.hdr{border-bottom:3px solid var(--ink)}.tel{background:#C8FF3D;border:3px solid var(--ink);box-shadow:3px 3px 0 var(--ink);color:var(--ink)}.tel:hover{background:#B6F020}
.btn{border:3px solid var(--ink);box-shadow:4px 4px 0 var(--ink);color:#fff}.btn:hover{transform:translate(2px,2px);box-shadow:2px 2px 0 var(--ink);background:var(--cta-d);border-color:var(--ink)}.btn.o{background:#fff;color:var(--ink)}.btn.w{background:#fff;color:var(--ink)}
.nh-r{background:#C8FF3D;border-bottom:3px solid var(--ink)}.nh-r h1{font-size:clamp(2.6rem,6vw,5rem);line-height:.98;max-width:10.5em;color:var(--ink)}.nh-r .lead{color:#2C2540;font-weight:600}.nh-r .kick{display:inline-block;background:var(--ink);color:#C8FF3D;padding:6px 14px;border-radius:999px;transform:rotate(-2deg)}
.nh-r .qh{font:800 1rem var(--fb)}.nh-r .qc{background:#fff;border:3px solid var(--ink);box-shadow:4px 4px 0 var(--ink);color:var(--ink)}.nh-r .qc:hover{transform:translate(2px,2px);box-shadow:2px 2px 0 var(--ink);background:#fff;color:var(--brand-d);border-color:var(--ink)}
.nh-r .nh-a{transform:rotate(2deg)}.trust{background:var(--ink);color:#fff;border:0}.trust .ico{color:#C8FF3D}
.sgv{background:var(--brand);color:#fff;border-block:3px solid var(--ink)}.sgv h2{color:#fff}.sgv .sec-head p{color:rgba(255,255,255,.9)}
.sc4{display:grid;grid-template-columns:repeat(4,1fr);gap:22px}.sc{background:#fff;color:var(--ink);border:3px solid var(--ink);box-shadow:6px 6px 0 var(--ink);border-radius:22px;padding:24px}.sc:nth-child(odd){transform:rotate(-1.2deg)}.sc:nth-child(even){transform:rotate(1.2deg)}
.sc .ev{display:inline-block;background:#C8FF3D;border:2px solid var(--ink);border-radius:999px;padding:3px 12px;font:800 .78rem var(--fb);margin-bottom:12px}.sc h3{font-size:1.3rem;margin-bottom:8px}.sc p{margin:0 0 14px;color:var(--ink2);font-size:.96rem;font-weight:600}
.sc .who{border-top:2px dashed var(--line);padding-top:12px;font-size:.92rem;font-weight:700}.sc .who b{color:var(--brand-d)}.sc .who span{color:#B42318}
.sg2{padding-top:0}.law{margin-top:34px;background:#fff;border:3px solid var(--ink);border-radius:22px;padding:22px 26px;color:var(--ink);font-weight:600;box-shadow:6px 6px 0 var(--ink)}.law b{background:#C8FF3D;padding:2px 8px;border-radius:6px}
.cvc,.pc,.stat,.sd,.mc,details,.cmp,.quote{border:3px solid var(--ink)}.cvc{box-shadow:5px 5px 0 var(--ink)}.quote{box-shadow:8px 8px 0 var(--ink)}.cmp th{background:#C8FF3D}.ask,.soft{background:var(--soft)}.s3 .b{background:var(--soft);border:3px solid var(--ink)}.s3 .n{border:3px solid var(--ink)}
.final{background:var(--brand);border:3px solid var(--ink);box-shadow:8px 8px 0 var(--ink)}.final .btn{background:#C8FF3D;color:var(--ink)}footer{border-top:3px solid var(--ink)}
@media(max-width:1000px){.sc4{grid-template-columns:1fr 1fr}}@media(max-width:620px){.sc4{grid-template-columns:1fr}.sc:nth-child(n){transform:none}}""",
 hero=lambda n: f'''<section class="nh nh-r"><div class="wrap nh-g"><div><span class="kick">Romobili, e-bicikli i bicikli</span><h1>{e(n["h1"]).replace("e-romobila", "<span class=nw>e-romobila</span>")}</h1>
<p class="lead">Pješak, tuđi auto ili ukradeni romobil – ako nisi pokriven, račun je tvoj. Odaberi što voziš pa vidi što te štiti.</p>
<div class="qp"><span class="qh">Što voziš?</span><div class="qb">{qbtns("romobili", "Što osiguravaš", "vozilo", ["Električni romobil", "E-bicikl", "Klasični bicikl", "Vozilo za dostavu"])}</div></div>
<div class="acts"><button type="button" class="btn" data-open="romobili">Zatraži ponudu</button>{phone_link("btn o")}</div></div><div class="nh-a">{A.scooter_art()}</div></div></section>''',
 trust=[("shield", "Odgovornost za štetu drugima"), ("lock", "Krađa i oštećenje"), ("bolt", "E-romobil, e-bicikl, bicikl"), ("clock", "Ponuda bez obveze")],
 sig=lambda: f'''<section class="sgv" id="tko-placa"><div class="wrap"><div class="sec-head"><h2>Tko plaća štetu?</h2><p>Četiri situacije iz svakodnevne vožnje i što ih obično pokriva.</p></div>
<div class="sc4">
<div class="sc"><span class="ev">Pješak</span><h3>Udariš pješaka na pločniku</h3><p>Ozljede i liječenje, a moguće i odštetni zahtjev za nematerijalnu štetu.</p><div class="who"><b>Osiguranje odgovornosti</b> ili <span>ti osobno</span></div></div>
<div class="sc"><span class="ev">Parkirani auto</span><h3>Zakačiš tuđi automobil</h3><p>Ogrebotina, razbijeno ogledalo ili bočna šteta na tuđem vozilu.</p><div class="who"><b>Osiguranje odgovornosti</b> ili <span>ti osobno</span></div></div>
<div class="sc"><span class="ev">Krađa</span><h3>Ukradu ti romobil</h3><p>Ispred zgrade, faksa ili kafića – najčešće tek ako je bio zaključan.</p><div class="who"><b>Pokriće krađe</b> (uz uvjete) ili <span>ti osobno</span></div></div>
<div class="sc"><span class="ev">Pad</span><h3>Pao si i ozlijedio se</h3><p>Lomovi, liječenje i izgubljeni dani. Odgovornost ne pokriva tvoje ozljede.</p><div class="who"><b>Osiguranje od nezgode</b> ili <span>ti osobno</span></div></div></div>
<div class="law"><b>Stanje propisa:</b> koliko nam je poznato, za osobne e-romobile zasad nema općeg zakonskog zahtjeva za osiguranjem odgovornosti, a MUP je najavio izmjene Zakona o sigurnosti prometa na cestama (evidentiranje i označavanje romobila, strože kazne). Za štetu koju prouzročiš drugome odgovaraš ti osobno, i to je razlog zašto se osiguranje odgovornosti isplati. Prije ponude provjerimo aktualno stanje.</div></div></section>''',
 cardsH="Što možeš pokriti", cardsP="Složi zaštitu po svojoj vožnji – bez plaćanja onoga što ti ne treba.",
 cards=[("shield", "Odgovornost u prometu", "Šteta koju prouzročiš pješaku, biciklistu, vozilu ili imovini."), ("lock", "Krađa", "Pokriće obično traži zaključavanje kvalitetnim lokotom i prijavu policiji."), ("bolt", "Oštećenje i pad", "Slučajno oštećenje vozila, ovisno o polici i franšizi."), ("battery", "Baterija i oprema", "Baterija je najskuplji dio. Provjeri pokriva li je polica i kako tretira habanje."), ("pulse", "Nezgoda vozača", "Naknada za ozljede koje ti zadobiješ u vožnji, zasebno od odgovornosti."), ("wallet", "Dostava i posao", "Poslovna uporaba traži posebne uvjete; ne pretpostavljaj da je pokrivena običnom policom.")],
 guideH="Što ti treba, ovisno o vožnji", tbl=("Voziš", "Što razmotriti"),
 table=[("Osobni e-romobil", "Odgovornost + krađa"), ("E-bicikl visoke vrijednosti", "Krađa, oštećenje, baterija"), ("Dostava ili posao", "Poslovna uporaba i nezgoda – običan paket često ne vrijedi"), ("Klinci ili tinejdžeri", "Odgovornost za maloljetnike i nezgoda"), ("Više vozila u obitelji", "Zajednička polica ili paket")],
 prose=[("Je li osiguranje e-romobila obvezno?", "Pravila za električne romobile i slična sredstva mijenjaju se i ovise o brzini, snazi i klasifikaciji vozila. Prije kupnje police provjeri aktualne propise, a mi ti pomažemo prevesti to u odgovarajuće pokriće. Bez obzira na obvezu, za tuđu štetu odgovaraš ti."),
        ("Pokriva li kućno osiguranje moj romobil?", "Često ne, ili samo uz stroge uvjete. Provjeri je li odgovornost iz vožnje e-romobila izričito uključena u tvojoj polici doma ili obiteljskoj polici odgovornosti."),
        ("Krađa: što polica traži od tebe?", "Najčešće zaključavanje kvalitetnim lokotom za fiksni objekt, dokaz kupnje i serijski broj te prijavu policiji. Sačuvaj račun i fotografiju vozila.")],
 faqs=[("Koliko košta osiguranje e-romobila?", "Ovisi o vrijednosti vozila, opsegu pokrića i namjeni korištenja. Pripremamo ponudu bez obveze."), ("Je li e-romobil obvezno osigurati?", "Obveza ovisi o važećim propisima i vrsti vozila. Provjerit ćemo za tvoju situaciju i objasniti što ti treba."), ("Pokriva li polica krađu ako ga ostavim vani?", "Obično samo ako je zaključan prema uvjetima police. Provjeri uvjete čuvanja prije ugovaranja."), ("Pokriva li odgovornost moje ozljede?", "Ne. Odgovornost pokriva štetu drugima. Tvoje ozljede pokriva osiguranje od nezgode."), ("Vrijedi li polica ako vozim za dostavu?", "Ne nužno. Poslovna uporaba često traži posebnu policu ili dopunu."), ("Mogu li osigurati klasični bicikl?", "Da, najčešće za krađu i odgovornost. Skuplji bicikli imaju smisla s krađom i oštećenjem.")],
 steps=[("Odaberi vozilo", "Klikni što voziš i odgovori na nekoliko kratkih pitanja."), ("Pripremimo ponudu", "Pregledamo uvjete dostupnih društava i objasnimo razlike."), ("Ti odlučiš", "Javimo ti se mailom ili telefonom. Polica se sklapa tek kad ti to želiš.")],
 ask=("Zatraži ponudu za romobil", "Kratka pitanja o vozilu i vožnji. Na kraju ostaviš e-poštu ili telefon i javimo ti se s ponudom.", ["Pitanja prilagođena romobilima i biciklima", "Bez OIB-a i bez obveze", "Odgovor najkasnije sljedeći radni dan"]),
 final=("Vozi mirno. Ostalo riješimo.", "Reći ćemo ti što ti stvarno treba, a što ne. Bez obveze."),
)

# =============================== APARTMANI ===============================
NI["apartmani"] = dict(
 name="Osiguranje apartmana", tone="vi", setkey="apartmani", fonts=[("Fraunces", "fraunces", "var"), ("Figtree", "figtree", "var")],
 preload=["fraunces-latin-wght-normal.woff2", "figtree-latin-wght-normal.woff2"], logo=A.coast_logo, wm='<span class="wm">Osiguranje <em>apartmana</em></span>',
 theme="#0F6B80", foot="Savjetovanje i ponuda za osiguranje apartmana, kuća za odmor i odgovornosti iznajmljivača.",
 title="Osiguranje apartmana za iznajmljivače: imovina i odgovornost | Ponuda",
 desc="Osiguranje apartmana i kuća za odmor u Hrvatskoj: zgrada, inventar, odgovornost prema gostima i šteta koju prouzroče gosti. Besplatna ponuda za iznajmljivače.",
 kw="osiguranje apartmana, osiguranje apartmana za iznajmljivanje, osiguranje iznajmljivača, osiguranje kuće za odmor, osiguranje turističkog smještaja, odgovornost iznajmljivača, osiguranje inventara apartmana",
 h1="Osiguranje apartmana za mirnu sezonu iznajmljivanja.",
 og="Osiguranje apartmana za iznajmljivače", ogsub="Imovina · inventar · gosti",
 css=""":root{--ink:#0B2F3A;--ink2:#4A6670;--bg:#FFFDF8;--soft:#F6EEE0;--line:#E8DCC6;--brand:#0F6B80;--brand-d:#0B4F5F;--brand-l:#DDF0F3;--cta:#F2A93B;--cta-d:#E39A28;--on-cta:#0B2F3A;--dark:#0B2F3A;--r:26px;--ro:16px;--rq:30px;--fd:'Fraunces',Georgia,serif;--fb:'Figtree',system-ui,sans-serif;--hw:600;--hls:-.02em}
body{background:var(--bg)}.hdr{background:var(--bg)}.wm{font-weight:600}.wm em{color:var(--brand)}.tel{background:#F2A93B}
.nh-a2{background:var(--soft);padding-top:48px}.nh-a2 h1{font-size:clamp(2.2rem,4.6vw,3.7rem);max-width:12.5em}.nh-a2 .kick{color:var(--brand-d)}.nh-a2 .qh{font:700 1rem var(--fb)}
.nh-a2 .qc{background:#fff;border:2px solid var(--line);color:var(--ink)}.nh-a2 .qc:hover{background:var(--brand);border-color:var(--brand);color:#fff}.nh-a2 .nh-a{filter:drop-shadow(0 28px 30px rgba(11,47,58,.18))}
.trust{background:#fff}.trust .ico{color:var(--brand)}
.cal{background:#fff;border:2px solid var(--line);border-radius:30px;padding:34px;box-shadow:0 30px 60px -40px rgba(11,47,58,.4)}
.mo12{display:grid;grid-template-columns:repeat(12,1fr);gap:6px;font:700 .82rem var(--fb);color:var(--ink2);text-align:center;margin-bottom:10px}
.lane{display:grid;grid-template-columns:repeat(12,1fr);gap:6px;margin-bottom:8px}.bar{border-radius:12px;padding:12px 14px;font-weight:800;font-size:.92rem;line-height:1.25;min-height:50px;display:flex;align-items:center}
.b-g{background:var(--brand);color:#fff}.b-s{background:#F6EEE0;color:var(--ink);border:2px dashed #D8C7A6}.b-a{background:#FBD992;color:var(--ink)}
.c3{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-top:28px}.c3>div{background:var(--soft);border-radius:22px;padding:22px}.c3 h3{font-size:1.1rem;margin-bottom:6px}.c3 p{margin:0;color:var(--ink2);font-size:.95rem}
.cal-n{margin:18px 0 0;font-size:.88rem;color:var(--ink2)}
@media(max-width:860px){.cal{padding:20px}.mo12{font-size:.7rem}.bar{font-size:.78rem;padding:8px;min-height:44px}.c3{grid-template-columns:1fr}}""",
 hero=lambda n: f'''<section class="nh nh-a2"><div class="wrap nh-g"><div><span class="kick">Za privatne iznajmljivače i obrte</span><h1>{e(n["h1"])}</h1>
<p class="lead">Gost poplavi kupaonicu, netko padne na stepenicama, dođe nevrijeme. Pomažemo složiti zaštitu imovine, inventara i odgovornosti za cijelu godinu, ne samo za sezonu.</p>
<div class="qp"><span class="qh">Što iznajmljujete?</span><div class="qb">{qbtns("apartmani", "Što iznajmljujete", "vrsta", ["Apartman ili stan", "Kuću za odmor", "Sobe u kući", "Više objekata"])}</div></div>
<div class="acts"><button type="button" class="btn" data-open="apartmani">Zatražite ponudu</button>{phone_link("btn o")}</div></div><div class="nh-a">{A.coast_art()}</div></div></section>''',
 trust=[("home", "Zgrada i inventar"), ("users", "Odgovornost prema gostima"), ("key", "Šteta koju prouzroče gosti"), ("clock", "Ponuda bez obveze")],
 sig=lambda: f'''<section id="sezona"><div class="wrap"><div class="sec-head"><h2>Kalendar sezone: što vas štiti kad su gosti, a što kad nisu</h2><p>Primjer jedne godine. Vaš raspored može biti drugačiji, a uvjeti polica razlikuju se po društvima.</p></div>
<div class="cal"><div class="mo12" aria-hidden="true"><span>Sij</span><span>Velj</span><span>Ožu</span><span>Tra</span><span>Svi</span><span>Lip</span><span>Srp</span><span>Kol</span><span>Ruj</span><span>Lis</span><span>Stu</span><span>Pro</span></div>
<div class="lane"><span class="bar b-g" style="grid-column:5/10">Gosti u objektu</span></div>
<div class="lane"><span class="bar b-s" style="grid-column:1/5">Objekt prazan</span><span class="bar b-s" style="grid-column:10/13">Objekt prazan</span></div>
<div class="lane"><span class="bar b-a" style="grid-column:1/13">Zgrada i inventar: cijele godine</span></div>
<div class="c3"><div><h3>Dok su gosti u objektu</h3><p>Odgovornost prema gostima (pad, ozljeda, trovanje CO) i šteta koju gosti prouzroče inventaru. Provjerite da komercijalno iznajmljivanje piše u polici.</p></div>
<div><h3>Kad je objekt prazan</h3><p>Provala, poplava zbog puknute cijevi, požar. Mnoge police imaju uvjete za nenastanjene objekte, na primjer provjeru ili zatvaranje vode.</p></div>
<div><h3>Cijele godine</h3><p>Zgrada, namještaj, bijela tehnika i klime. Popis opreme s vrijednostima olakšava ponudu i isplatu.</p></div></div>
<p class="cal-n">Ilustrativni prikaz. Stvarni opseg pokrića, uvjeti i isključenja određuju se ugovorom o osiguranju s odabranim društvom.</p></div></div></section>''',
 cardsH="Što osiguranje apartmana može pokrivati", cardsP="Točan opseg ovisi o polici i društvu. Ovo je pregled stvari koje iznajmljivači najčešće provjere.",
 cards=[("home", "Zgrada i konstrukcija", "Požar, olujno nevrijeme, poplava, potres – opseg ovisi o polici i odabranim dopunama."), ("bed", "Inventar i oprema", "Namještaj, klime, TV i bijela tehnika – s popisom vrijednosti."), ("users", "Odgovornost prema gostima", "Ozljede gostiju i šteta na njihovim stvarima, prema uvjetima i limitu."), ("key", "Šteta koju prouzroče gosti", "Vandalizam i oštećenja inventara; provjerite limit i uvjete dokazivanja."), ("lock", "Provala", "Zaštita od provale uz uvjete zaključavanja i, ponekad, sigurnosne opreme."), ("wallet", "Gubitak zarade", "Neke police nude naknadu kad objekt zbog štete ne možete iznajmljivati.")],
 guideH="Što vam treba, ovisno o objektu", tbl=("Situacija", "Što razmotriti"),
 table=[("Mali apartman, 1 objekt", "Imovina + odgovornost iznajmljivača"), ("Kuća s bazenom", "Povećana odgovornost i sigurnosni uvjeti"), ("Više objekata", "Zajednička polica ili popust na paket"), ("Sezonsko iznajmljivanje", "Uvjeti za nenastanjeni objekt izvan sezone"), ("Iznajmljujete preko obrta ili d.o.o.", "Polica na pravnu osobu; provjerite nositelja osiguranja")],
 prose=[("Zašto obična polica doma nije dovoljna?", "Standardna polica stana ili kuće često ne pokriva štetu koja nastane kad objekt komercijalno iznajmljujete ili kad su u njemu gosti. Provjerite je li iznajmljivanje navedeno u polici – inače šteta može biti odbijena."),
        ("Što osigurati kod iznajmljivanja?", "Objekt i inventar (požar, poplava, provala), odgovornost prema gostima i trećima te, po potrebi, gubitak zarade. Što je više objekata i veći promet, to više vrijedi dobro posložena zajednička polica."),
        ("Kako se pripremiti za štetu?", "Napravite popis i fotografije inventara, čuvajte račune i zapisujte stanje objekta prije i poslije gostiju. U slučaju štete to znatno ubrzava postupak.")],
 faqs=[("Koliko košta osiguranje apartmana?", "Ovisi o veličini, lokaciji, vrijednosti inventara i opsegu pokrića. Pripremamo ponudu bez obveze."), ("Pokriva li kućno osiguranje i kad iznajmljujem gostima?", "Ne nužno. Provjerite izričito je li komercijalno iznajmljivanje uključeno u polici."), ("Pokriva li polica štetu koju prouzroče gosti?", "Neke police pokrivaju vandalizam i oštećenja uz uvjete. Pitajte i za limit te dokazivanje štete."), ("Vrijedi li polica kad je objekt prazan izvan sezone?", "Često uz uvjete za nenastanjene objekte. To provjeravamo za svaku ponudu."), ("Mogu li osigurati više objekata jednom policom?", "Da, mnoga društva nude paket ili zajedničku policu za više objekata."), ("Tko je odgovoran ako se gost ozlijedi?", "Odgovornost iznajmljivača ovisi o okolnostima. Zato se preporuča osiguranje odgovornosti iznajmljivača, uz uredno održavanje objekta.")],
 steps=[("Opišite objekt", "Odgovorite na nekoliko pitanja o objektu, sezoni i inventaru."), ("Pripremimo ponudu", "Pregledamo uvjete dostupnih društava i objasnimo razlike."), ("Vi odlučujete", "Javimo vam se e-poštom ili telefonom. Polica se sklapa tek kad vi to želite.")],
 ask=("Zatražite ponudu za apartman", "Nekoliko pitanja o objektu i iznajmljivanju. Na kraju ostavite e-poštu ili telefon i javit ćemo vam se s ponudom.", ["Pitanja prilagođena iznajmljivačima", "Bez OIB-a i bez obveze", "Odgovor najkasnije sljedeći radni dan"]),
 final=("Neka vam sezona prođe mirno.", "Reći ćemo vam što vam stvarno treba, a što ne. Bez obveze."),
)

# ------------------------------------------------------------------ IZGRADNJA
NHERO_CLASS = {}

def steps3(steps):
    return '<div class="steps3">' + "".join(f'<div class="s3"><div class="n">{i+1}</div><div class="b"><h3>{e(t)}</h3><p>{e(p)}</p></div></div>' for i, (t, p) in enumerate(steps)) + '</div>'

NICHE_CSS = """
.nh{position:relative;overflow:hidden;padding:56px 0 76px}.nh-g{display:grid;grid-template-columns:1.04fr .96fr;gap:48px;align-items:center}
.nh h1{margin-bottom:.4em}.nh .lead{margin-bottom:26px;max-width:32em}.kick{display:inline-block;font:800 .95rem var(--fb);color:var(--brand-d);margin-bottom:16px}
.qp{margin:0 0 28px}.qp .qh{display:block;margin-bottom:12px}.qb{display:flex;flex-wrap:wrap;gap:10px}
.qc{font:800 1rem var(--fb);padding:12px 20px;border-radius:var(--rbtn,999px);border:2px solid var(--line);background:#fff;color:var(--ink);cursor:pointer;transition:background .15s,color .15s,border-color .15s,transform .15s}
.qc:hover{background:var(--brand);border-color:var(--brand);color:#fff}
.acts{display:flex;gap:12px;flex-wrap:wrap}.nh-a{position:relative}.nh-a .art{width:100%;height:auto;display:block}
.cv{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}.cvc{background:#fff;border:2px solid var(--line);border-radius:var(--r);padding:26px}
.cvc .ci{width:54px;height:54px;border-radius:50%;background:var(--brand-l);color:var(--brand-d);display:grid;place-items:center;margin-bottom:16px}.cvc .ci .ico{width:26px;height:26px}
.cvc h3{margin-bottom:6px}.cvc p{margin:0;color:var(--ink2);font-size:.97rem}
.hdr .menu{margin-left:auto}.nw{white-space:nowrap}
@media(max-width:940px){.nh-g{grid-template-columns:1fr}.cv{grid-template-columns:1fr 1fr}.nh{padding:36px 0 52px}}@media(max-width:640px){.cv{grid-template-columns:1fr}}
"""

def niche_header(n, pref=""):
    nav = ('<nav class="menu" aria-label="Glavna navigacija"><a href="#pokrica">Pokrića</a><a href="#vodic">Vodič</a><a href="#kako">Kako radimo</a><a href="#faq">Pitanja</a></nav>')
    mn = ('<details class="mnav"><summary>Izbornik</summary><div><a href="#pokrica">Pokrića</a><a href="#vodic">Vodič</a><a href="#kako">Kako radimo</a><a href="#faq">Pitanja</a><a href="#ponuda" data-open="%s">Zatraži ponudu</a></div></details>' % n["setkey"])
    return (f'<body>\n<a class="skip" href="#main">Preskoči na sadržaj</a>\n<header class="hdr"><div class="wrap nav"><a class="logo" href="./" aria-label="{e(n["name"])} – početna">{n["logo"](44)}{n["wm"]}</a>{nav}{phone_link()}{mn}</div></header>\n<main id="main">\n')

def build_niche(key):
    n = NI[key]; d = os.path.join(OUT, key)
    if os.path.exists(d): shutil.rmtree(d)
    os.makedirs(d)
    tone = n["tone"]; canon = CFG["domains"][key]
    js = gen_js2({n["setkey"]: dict(B.SETS[n["setkey"]], icon=B.ICO(B.SETS[n["setkey"]]["icon"], 22))}, [n["setkey"]], n["name"], tone, CFG)
    logo_svg = n["logo"](96)
    fav = logo_svg.replace('width="96" height="96" ', '')
    write_assets(key, d, None, None, None, None, "", "", logo_svg=logo_svg, fav_svg=fav, wizard_js=js)
    css = BASE_CSS + WIZ2_CSS + NICHE_CSS + n["css"].replace("__CHECK__", __import__("v2css").CHECK)
    ff = font_faces("", n["fonts"])
    site = dict(key=key, name=n["name"], foot=n["foot"], preload=n["preload"])
    page = head2(site, n["title"], n["desc"], canon + "/", n["kw"], n["og"], "", css, ff, n["theme"])
    page += B.schema({"name": n["name"]}, canon, n["title"], n["desc"], n["faqs"], [("Početna", "/")])
    ti = tone == "ti"
    body = niche_header(n) + n["hero"](n)
    body += '<div class="trust"><div class="wrap">' + "".join(f"<span>{ui(ic)}{e(t)}</span>" for ic, t in n["trust"]) + '</div></div>'
    body += n["sig"]()
    body += (f'<section class="soft" id="pokrica"><div class="wrap"><div class="sec-head"><h2>{e(n["cardsH"])}</h2><p>{e(n["cardsP"])}</p></div><div class="cv">'
             + "".join(f'<article class="cvc"><div class="ci">{ui(ic)}</div><h3>{e(t)}</h3><p>{e(dd)}</p></article>' for ic, t, dd in n["cards"]) + '</div></div></section>')
    body += (f'<section id="kako"><div class="wrap"><div class="sec-head"><h2>{"Do ponude u tri koraka"}</h2><p>{"Bez čekaonica, bez papirologije na početku."}</p></div>{steps3(n["steps"])}</div></section>')
    a_h, a_p, a_t = n["ask"]
    body += (f'<section class="ask"><div class="wrap"><div><h2>{e(a_h)}</h2><p class="lead" style="margin-bottom:0">{e(a_p)}</p><ul class="ticks" style="margin-top:22px">'
             + "".join(f"<li>{e(x)}</li>" for x in a_t) + f'</ul>' + (f'<div class="after">{"Radije telefonom? Nazovi" if ti else "Radije telefonom? Nazovite"} <a href="tel:{CFG["phone_tel"]}"><strong>{e(CFG["phone_display"])}</strong></a>, pon–pet 9–17 h.</div>' if has_contact() else '') + f'</div>{form_card(n["setkey"])}</div></section>')
    body += (f'<section id="vodic"><div class="wrap two"><div class="prose">' + "".join(f"<h2>{e(h)}</h2><p>{e(p)}</p>" for h, p in n["prose"]) + '</div>'
             f'<div><h3 style="margin-bottom:14px">{e(n["guideH"])}</h3><div class="tbl-wrap"><table class="cmp"><thead><tr><th>{e(n["tbl"][0])}</th><th>{e(n["tbl"][1])}</th></tr></thead><tbody>'
             + "".join(f"<tr><td>{e(a)}</td><td>{e(b)}</td></tr>" for a, b in n["table"]) + f'</tbody></table></div><p class="note" style="margin-top:18px">Opći pregled, ne ponuda. Konkretna pokrića, isključenja i cijene određuju se ugovorom o osiguranju s odabranim društvom.</p></div></div></section>')
    body += f'<section class="soft" id="faq"><div class="wrap" style="max-width:860px"><div class="sec-head"><h2>Česta pitanja</h2></div>{faq_html(n["faqs"])}</div></section>'
    f_h, f_p = n["final"]
    body += f'<section><div class="wrap"><div class="final"><h2>{e(f_h)}</h2><p>{e(f_p)}</p><button type="button" class="btn" data-open="{n["setkey"]}">{"Zatraži ponudu" if ti else "Zatražite ponudu"}</button></div></div></section>\n'
    foot_links = ('<h3>Na stranici</h3><a href="#pokrica">Pokrića</a><a href="#vodic">Vodič</a><a href="#faq">Česta pitanja</a><a href="#privatnost">Pravne informacije</a>'
                  '<a href="politika-privatnosti/">Politika privatnosti</a><a href="kolacici/">Kolačići</a>'
                  + ('<button type="button" class="cc-set">Postavke kolačića</button>' if LP.has_analytics(CFG) else ''))
    js_extra = LP.adapt(LP.consent_js(CFG["analytics_ga4"], "politika-privatnosti/", "kolacici/"), tone) if LP.has_analytics(CFG) else ""
    body += footer2(site, foot_links, tone, "", js_extra)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(infomode.finalize(page + body))
    write_sitemap(key, d)
    build_legal_pages(key, n, d, site, css, tone)
    # OG
    og_fd = n["fonts"][0][0]
    og = (f'<div style="width:1200px;height:630px;position:relative;font-family:\'{og_fd}\',sans-serif;color:#fff;background:{ {"dronovi":"#0A1224","ljubimci":"#E8573B","satovi":"#0A1F17","romobili":"#C8FF3D","apartmani":"#0F6B80"}[key] }">'
          f'<div style="position:absolute;right:-110px;top:-130px;width:540px;height:540px;border-radius:50%;background:{ {"dronovi":"#FF7A1A","ljubimci":"#FFD2C4","satovi":"#D9B56B","romobili":"#6C3BFF","apartmani":"#F2A93B"}[key] }"></div>'
          f'<div style="position:absolute;left:70px;top:70px;display:flex;align-items:center;gap:18px">{n["logo"](78)}<div style="font-size:42px;font-weight:700;color:{"#14101F" if key=="romobili" else "#fff"}">{e(n["name"])}</div></div>'
          f'<div style="position:absolute;left:70px;top:235px;width:920px;font-size:86px;line-height:1.02;font-weight:700;letter-spacing:-2px;color:{"#14101F" if key=="romobili" else "#fff"}">{e(n["og"])}</div>'
          f'<div style="position:absolute;left:70px;bottom:60px;font-size:34px;font-weight:600;opacity:.9;color:{"#14101F" if key=="romobili" else "#fff"}">{e(n["ogsub"])}</div></div>')
    make_og(d, og, font_faces("file://" + HERE + "/assets/", n["fonts"]))


def build_legal_pages(key, n, d, site, css, tone):
    """Politika privatnosti i politika kolačića (isti dizajn i fontovi kao glavna stranica)."""
    canon = CFG["domains"][key]
    pages = [("politika-privatnosti", "Politika privatnosti", "Koje osobne podatke obrađuje stranica, zašto i koja prava imaš.", LP.privacy_html),
             ("kolacici", "Politika kolačića", "Koristi li stranica kolačiće i kako upravljati privolom.", LP.cookies_html)]
    ff = font_faces("../", n["fonts"])
    for slug, title, desc, fn in pages:
        os.makedirs(os.path.join(d, slug), exist_ok=True)
        page = head2(site, f"{title} | {n['name']}", LP.adapt(desc, tone), f"{canon}/{slug}/", n["kw"], title, "../", css + LP.LEGAL_CSS, ff, n["theme"])
        page += '</head>\n'
        page = page.replace('<meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large">', '<meta name="robots" content="noindex,follow">')
        body = (f'<body>\n<a class="skip" href="#main">Preskoči na sadržaj</a>\n<header class="hdr"><div class="wrap nav"><a class="logo" href="../" aria-label="{e(n["name"])} – početna">{n["logo"](44)}{n["wm"]}</a></div></header>\n'
                f'<main id="main"><section class="lg"><div class="wrap"><a class="lgb" href="../">← Natrag na početnu</a>{LP.adapt(fn(CFG, n["name"], canon), tone)}</div></section></main>\n'
                f'<footer><div class="wrap"><div class="fl"><a href="../politika-privatnosti/">Politika privatnosti</a><a href="../kolacici/">Kolačići</a>'
                + ('<button type="button" class="cc-set">Postavke kolačića</button>' if LP.has_analytics(CFG) else '') + '</div>'
                f'<div class="legal">Stranica je isključivo informativne naravi. © {__import__("datetime").date.today().year}</div></div></footer>\n'
                + (LP.adapt(LP.consent_js(CFG["analytics_ga4"], "../politika-privatnosti/", "../kolacici/"), tone) if LP.has_analytics(CFG) else "") + '</body></html>')
        open(os.path.join(d, slug, "index.html"), "w", encoding="utf-8").write(page + body)


def prune_fonts():
    import glob, re
    for k in ["main"] + list(NI):
        d = os.path.join(OUT, k)
        if not os.path.isdir(d): continue
        used = set()
        for f in glob.glob(d + "/**/index.html", recursive=True):
            used |= set(re.findall(r"fonts/([a-z0-9-]+\.woff2)", open(f, encoding="utf-8").read()))
        for f in os.listdir(os.path.join(d, "fonts")):
            if f not in used: os.remove(os.path.join(d, "fonts", f))

if __name__ == "__main__":
    import sys
    keys = sys.argv[1:] or list(NI)
    for k in keys: build_niche(k); print("OK", k)
    prune_fonts()
