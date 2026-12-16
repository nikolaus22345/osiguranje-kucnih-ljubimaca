# -*- coding: utf-8 -*-
# Sadržaj svih šest stranica. Izvršava se unutar build.py.

def main_site():
    global MAIN_S
    s = dict(name=CFG["brand"], mark='<svg viewBox="0 0 48 48" width="46" height="46" role="img" aria-label="Logo Svijet osiguranja"><circle cx="24" cy="24" r="23" fill="#00A86B"/><path d="M9.500 32a14.500 14.500 0 0 1 29 0" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round"/><circle cx="24" cy="31" r="5.500" fill="#FFC83D"/></svg>', freemark=True, wordmark='<span class="wm"><b>svijet</b><em>osiguranja</em></span>', tag="sva osiguranja na jednom mjestu", art="main", acc="#00A86B", accd="#047857", accl="#E3F6EE", pop="#FFC83D", popd="#F2B419", onpop="#10231C", ink="#0E2A23", ink2="#4A635A", bg="#ffffff", line="#DCEBE3", poptint="#FFF4D1",
             og="Svijet osiguranja – sva osiguranja na jednom mjestu", foot="Zastupanje u osiguranju za građane, obrte i tvrtke. Jedan kontakt za sva osiguranja – od auta i doma do života i poslovanja.")
    products = [
     ("🚗","Auto osiguranje","Obvezno osiguranje od automobilske odgovornosti (AO), kasko i dopune: autostakla, pomoć na cesti, zamjensko vozilo.","Najtraženije"),
     ("🏠","Osiguranje stana i kuće","Osiguranje nekretnine i kućanstva od požara, poplave, provale, olujnog nevremena i potresa.",""),
     ("❤️","Životno osiguranje","Rizično, mješovito i ulagačko životno osiguranje za zaštitu obitelji i dugoročnu štednju.",""),
     ("🩹","Osiguranje od nezgode","Naknada u slučaju trajnog invaliditeta, smrti uslijed nezgode i troškova liječenja. Za odrasle i djecu.",""),
     ("🩺","Zdravstveno osiguranje","Dopunsko i dodatno zdravstveno osiguranje te police privatnog zdravstvenog pokrića.",""),
     ("✈️","Putno osiguranje","Troškovi liječenja u inozemstvu, otkaz putovanja, prtljaga i asistencija – pojedinačno, obiteljski ili godišnje.",""),
     ("⚖️","Osiguranje od odgovornosti","Privatna odgovornost, odgovornost iz djelatnosti i profesionalna odgovornost za obrtnike, liječnike, IT, građevinu.",""),
     ("🏪","Osiguranje obrta i tvrtki","Imovina, strojevi, zalihe, prekid poslovanja, osiguranje zaposlenika i vozni park.",""),
     ("💳","Osiguranje kredita","Zaštita otplate kredita u slučaju smrti, invaliditeta, gubitka posla ili bolesti.",""),
     ("🏍️","Motocikli i skuteri","Obvezno i kasko osiguranje za motocikle, skutere, kvadove i mopede.",""),
     ("⛵","Osiguranje plovila","Brodice, jahte i jedrilice: kasko, odgovornost i osiguranje opreme.",""),
     ("🚲","Bicikli i e-romobili","Osiguranje od krađe, oštećenja i odgovornosti za bicikle, e-bicikle i romobile.",""),
     ("🐕","Kućni ljubimci","Odgovornost vlasnika, nezgoda i liječenje za pse i mačke.",""),
     ("🛸","Dronovi","Osiguranje odgovornosti i same letjelice za rekreativne i profesionalne operatere.",""),
     ("⌚","Satovi i nakit","Osiguranje vrijednih predmeta od krađe, gubitka i oštećenja.",""),
     ("🛏️","Apartmani i iznajmljivači","Osiguranje smještaja, inventara i odgovornosti prema gostima.",""),
     ("🌾","Poljoprivreda","Osiguranje usjeva, nasada, životinja, strojeva i gospodarskih objekata.",""),
     ("🚚","Prijevoz i teret","Osiguranje robe u prijevozu, odgovornost prijevoznika, vozila i flote.",""),
    ]
    faqs = [
     ("Što je zastupnik u osiguranju i kako se razlikuje od posrednika?","Zastupnik u osiguranju nudi proizvode društava za osiguranje s kojima ima ugovor i djeluje u njihovo ime ili za njih, dok posrednik radi za klijenta i nije vezan za pojedino društvo. O točnom statusu i društvima koja zastupamo obavijestit ćemo vas prije sklapanja svakog ugovora."),
     ("Koliko košta vaša usluga?","Za vas kao klijenta savjetovanje i priprema ponude su bez naknade. Premija koju plaćate određena je uvjetima društva za osiguranje i ista je kao da policu sklapate izravno u njemu."),
     ("Mogu li kod vas dobiti sva osiguranja na jednom mjestu?","Da, cilj nam je jedan kontakt za životna i neživotna osiguranja – vozila, imovina, zdravlje, putovanja, odgovornost i poslovna osiguranja. Točan opseg ovisi o društvima s kojima surađujemo, a za sve što ne možemo ponuditi iskreno ćemo vam to reći."),
     ("Kako dobiti ponudu za auto osiguranje?","Pošaljite podatke s prometne dozvole i OIB vlasnika te kažite želite li samo obvezno osiguranje ili i kasko. Pripremit ćemo ponude dostupnih društava s jasnim razlikama u pokriću i franšizi."),
     ("Mogu li promijeniti društvo za osiguranje kad mi istekne polica?","Da. Polici možete otkazati u zakonskim rokovima prije isteka, a mi vam možemo pomoći s usporedbom i prelaskom da ne ostanete bez pokrića ni jedan dan."),
     ("Kako se rješavaju štete?","Štetu prijavljujete društvu za osiguranje, a mi vam pomažemo oko dokumentacije, praćenja prijave i komunikacije kako biste lakše došli do isplate."),
     ("Osiguravate li obrte i tvrtke?","Da. Nudimo osiguranje imovine, odgovornosti, prekida poslovanja, voznog parka i zaposlenika, uz police prilagođene djelatnosti."),
     ("Je li moj upit sigurno zaštićen?","Podatke koristimo samo za pripremu ponude i kontakt, bez dijeljenja trećima bez vaše privole, u skladu s GDPR-om."),
    ]
    MAIN_S = s
    body = main_header(s,"")
    body += f'''<section class="hero"><div class="wrap hero-grid"><div>
<span class="eyebrow">Osiguranje · {e(CFG['city'])} i cijela Hrvatska</span>
<h1>Cijeli svijet osiguranja na jednom mjestu.</h1>
<p class="lead">Auto, dom, život, zdravlje, putovanja i posao – jedan stručnjak, jedan razgovor, ponuda prilagođena vama. Osiguranja objašnjavamo ljudskim jezikom.</p>
<ul class="ticks"><li>Savjetovanje i ponuda bez naknade</li><li>Životna i neživotna osiguranja na jednom mjestu</li><li>Pomoć pri prijavi i rješavanju štete</li></ul>
<div class="cta-row"><a class="btn" href="#ponuda">Zatraži ponudu</a><a class="btn ghost" href="tel:{CFG['phone_tel']}">📞 {e(CFG['phone_display'])}</a></div>
<div class="art"><img src="img/hero.svg" width="560" height="440" alt="Ilustracija štita s kvačicom – zaštita svih vaših osiguranja na jednom mjestu" fetchpriority="high"></div>
</div>{form(s,'main')}
</div></section>
<div class="trust"><span>Jedan kontakt za sva osiguranja</span><span>Odgovor isti radni dan</span><span>Pomoć pri prijavi štete</span><span>Pravne informacije transparentno navedene</span></div>
<section class="alt" id="osiguranja"><div class="wrap"><div class="sec-head"><h2>Sve vrste osiguranja koje možete urediti kod nas</h2><p>Od obveznih polica do onih koje vam se isplate tek kad zatreba. Odaberite područje – ostalo preuzimamo mi.</p></div><div class="grid">
{"".join(f'<article class="card">{("<span class=tag>"+t+"</span>") if t else ""}<div class="ic" aria-hidden="true">{ic}</div><h3>{e(n)}</h3><p>{e(d)}</p></article>' for ic,n,d,t in products)}
</div></div></section>
{steps_html()}
<section><div class="wrap two"><div class="prose">
<h2>Životno ili neživotno osiguranje – u čemu je razlika?</h2>
<p><strong>Životna osiguranja</strong> štite vas i obitelj od financijskih posljedica smrti, bolesti ili invaliditeta, a neka uključuju i štednju. <strong>Neživotna osiguranja</strong> obuhvaćaju imovinu, vozila, odgovornost, putovanja, zdravlje i nezgode.</p>
<h2>Koja su osiguranja obvezna u Hrvatskoj?</h2>
<p>Najpoznatije je obvezno osiguranje od automobilske odgovornosti za sva registrirana vozila. Obveze osiguranja postoje i za neke djelatnosti, plovila i letjelice – ovisno o propisima koji se mijenjaju, zato provjerite stanje za svoju situaciju s nama.</p>
<h2>Kako odabrati pravo osiguranje?</h2>
<ul><li><strong>Pokriće:</strong> što je točno osigurano, a što je isključeno.</li><li><strong>Osigurana svota i franšiza:</strong> koliko dobivate, a koliko sami snosite.</li><li><strong>Karenca i čekanja:</strong> od kad polica stvarno vrijedi.</li><li><strong>Postupak štete:</strong> koliko je dokumentacije potrebno.</li></ul>
</div><div><table class="cmp"><caption style="text-align:left;font-weight:700;padding:0 0 12px">Brzi vodič: što osigurati prvo</caption><thead><tr><th>Situacija</th><th>Početna zaštita</th></tr></thead><tbody>
<tr><td>Imate auto</td><td>Obvezno AO, razmotrite kasko i autostakla</td></tr>
<tr><td>Imate stan ili kuću</td><td>Osiguranje nekretnine + kućanstva, dopuna za potres</td></tr>
<tr><td>Imate obitelj ili kredit</td><td>Rizično životno, nezgoda</td></tr>
<tr><td>Putujete</td><td>Putno osiguranje s liječenjem</td></tr>
<tr><td>Imate obrt</td><td>Imovina, odgovornost, prekid poslovanja</td></tr>
<tr><td>Imate ljubimca ili dron</td><td>Osiguranje odgovornosti i nezgode</td></tr>
</tbody></table><p class="note" style="margin-top:18px">Tablica je opći vodič, a ne ponuda. Konkretnu preporuku dajemo nakon razgovora o vašim potrebama.</p></div></div></section>
<section><div class="wrap"><div class="stats"><div><b>0 €</b><span>naknada za vas za savjetovanje</span></div><div><b>18</b><span>vrsta osiguranja na jednom mjestu</span></div><div><b>1 dan</b><span>odgovor na upit radnim danom</span></div><div><b>1</b><span>kontakt za sva vaša osiguranja</span></div></div></div></section>
<section class="alt"><div class="wrap free"><div class="prose"><h2>Za vas je besplatno. Evo zašto.</h2><p>Premija koju plaćate određena je uvjetima društva za osiguranje i ista je kao da policu sklapate izravno u njemu. Našu uslugu u pravilu plaća društvo za osiguranje u obliku provizije, a vi ne plaćate ništa dodatno. Prije sklapanja svakog ugovora jasno ćemo vam reći za koje društvo radimo i kako smo plaćeni.</p></div><div class="panel"><h3>Što dobivate</h3><ul class="ticks"><li>Objašnjenje uvjeta ljudskim jezikom</li><li>Usporedbu pokrića i franšize</li><li>Pomoć pri prijavi štete</li></ul></div></div></section>
<section id="stete"><div class="wrap"><div class="sec-head"><h2>Dogodila se šteta? Evo što napraviti</h2><p>Mirno, korak po korak. Pomažemo vam kroz cijeli postupak.</p></div><div class="steps" style="grid-template-columns:repeat(auto-fit,minmax(220px,1fr))"><div class="step"><h3>Osigurajte situaciju</h3><p>Pozovite hitne službe ako ima ozlijeđenih, fotografirajte štetu i sačuvajte dokaze.</p></div><div class="step"><h3>Prijavite štetu</h3><p>Prijavite je društvu za osiguranje u roku iz uvjeta police. Nazovite nas ako trebate pomoć.</p></div><div class="step"><h3>Dostavite dokumentaciju</h3><p>Pomažemo složiti potrebne dokumente i pratimo tijek rješavanja.</p></div></div></div></section>
<section class="alt" id="savjetnik"><div class="wrap"><div class="sec-head"><h2>Savjetnik: osiguranja ljudskim jezikom</h2><p>Kratki vodiči koji vam pomažu odlučiti prije nego što ugovorite.</p></div><div class="mini">{"".join(f'<a class="card" href="{k}/"><div class="ic" aria-hidden="true">{v["ic"]}</div><h3>{e(v["menu"])}: vodič</h3><p>{e(v["sub"])}</p><span class="more">Pročitaj više →</span></a>' for k,v in list(SUBS.items())[:6])}</div></div></section>
<section class="alt" id="faq"><div class="wrap" style="max-width:820px"><div class="sec-head"><h2>Česta pitanja o osiguranju</h2></div>{faq_html(faqs)}</div></section>
<section><div class="wrap"><div class="final"><h2>Pokrijte cijeli svijet oko sebe.</h2><p>Reći ćemo vam što vam stvarno treba, a što ne. Bez obveze.</p><a class="btn" style="background:#fff;color:var(--acc-d)" href="#ponuda">Zatraži ponudu</a></div></div></section>
'''
    body += main_footer(s,"")
    body = body.replace('<section class="dark">','<section class="dark" id="kako">',1)
    title = f"Svijet osiguranja: auto, dom, život, putno, obrt"
    desc = "Sva osiguranja na jednom mjestu: auto, dom, životno, zdravstveno, putno i obrt. Besplatno savjetovanje i ponuda – zatražite je danas."
    kw = "osiguranje, online osiguranje, auto osiguranje, kasko osiguranje, životno osiguranje, osiguranje stana, osiguranje kuće, putno osiguranje, zdravstveno osiguranje, osiguranje obrta, zastupnik u osiguranju Zagreb, usporedba osiguranja"
    write_site("main", s, body, title, desc, faqs, kw)
    p=os.path.join(OUT,"main","index.html"); x=open(p,encoding="utf-8").read().replace("</style>",MEGA_CSS+"</style>",1); open(p,"w",encoding="utf-8").write(x)
    for k,v in SUBS.items(): sub_page(k,v)
    sm=os.path.join(OUT,"main","sitemap.xml"); c=open(sm).read(); c=c.replace("</urlset>","".join(f"<url><loc>{CFG['domains']['main']}/{k}/</loc><lastmod>{TODAY}</lastmod><changefreq>monthly</changefreq><priority>0.8</priority></url>\n" for k in SUBS)+"</urlset>"); open(sm,"w").write(c)

# ---------- Niše ----------
NICHES = {
"dronovi": dict(site=dict(name="Osiguranje dronova", mark="D", art="dronovi", acc="#2457d6", accd="#183d9c", accl="#e3ebff", pop="#ffb21e", popd="#e09500", og="Osiguranje dronova u Hrvatskoj", foot="Savjetovanje i ponuda za osiguranje dronova – hobi i profesionalni operateri."),
 title="Osiguranje drona i bespilotnih letjelica – online ponuda",
 desc="Osiguranje drona i bespilotnih letjelica u Hrvatskoj: odgovornost operatora, kasko, cijena i registracija. Hobi i profesionalci. Zatražite ponudu online.",
 kw="osiguranje dronova, osiguranje drona, osiguranje bespilotnih letjelica, dron osiguranje, kasko bespilotnog zrakoplova, odgovornost operatora drona, registracija operatora drona, osiguranje drona cijena, osiguranje drona Hrvatska, odgovornost drona, kasko dron, osiguranje DJI drona, osiguranje UAS operatera, profesionalni dron osiguranje",
 h1="Osiguranje drona i bespilotnih letjelica – let bez brige.",
 lead="Jedan nepažljiv trenutak i dron završi na tuđem automobilu. Pomažemo vam odabrati osiguranje odgovornosti i zaštitu same letjelice – za hobi, snimanje i komercijalni rad.",
 ticks=["Odgovornost prema trećim osobama","Zaštita letjelice i opreme (ovisno o ponudi)","Rješenja za hobiste i profesionalne operatere"],
 opts=["Osiguranje odgovornosti za dron","Osiguranje letjelice (kasko)","Profesionalni operater / snimanje","Više dronova / flota"],
 cards=[("🛡️","Odgovornost prema trećima","Pokriva štetu koju dron prouzroči drugoj osobi ili imovini – obično najvažniji dio zaštite."),("🔧","Oštećenje letjelice","Pad, udar, vodena šteta ili vandalizam, ovisno o uvjetima police."),("🔒","Krađa i gubitak","Moguće pokriće krađe, ovisno o načinu čuvanja i uvjetima društva."),("🎥","Oprema i teret","Kamere, gimbali i dodatna oprema mogu se obuhvatiti zasebnom stavkom."),("💼","Profesionalni rad","Snimanje, geodezija, inspekcije – veće osigurane svote i djelatnost u polici."),("🌍","Letenje u inozemstvu","Provjerite vrijedi li pokriće izvan Hrvatske i u kojim državama.")],
 table=[("Obvezno osiguranje odgovornosti operatora","Šteta trećima (ljudi, imovina, zračni promet); mjerodavno za operatera drona – provjerite zahtjev za svoju kategoriju"),("Kasko osiguranje letjelice","Šteta na samom dronu: oštećenje, uništenje, nestanak – dobrovoljno"),("Hobi, do 250 g (C0)","Provjera propisa i uvjeta; odgovornost je preporučena"),("Hobi, teži dron","Odgovornost prema trećima, razmotriti pokriće letjelice"),("Profesionalni operater","Odgovornost iz djelatnosti, viša svota, oprema, ev. prekid rada"),("Putujete s dronom","Provjera teritorijalnog važenja police")],
 prose=[("Treba li osiguranje drona u Hrvatskoj?","Za dio dronova i vrsta letenja propisana je ili preporučena zaštita od odgovornosti prema trećima. Pravila ovise o kategoriji, masi i namjeni leta (EU uredbe o bespilotnim zrakoplovima i nacionalni propisi), a mijenjaju se – zato prije kupnje police provjerite svoju kategoriju kod nadležne agencije za civilno zrakoplovstvo. Rado ćemo vam pomoći razumjeti što vam polica mora i što bi trebala pokrivati."),("Što osiguranje drona obično pokriva?","Najčešće dvije skupine: odgovornost (šteta drugima) i imovina (vaš dron i oprema). Odgovornost je zanimljiva jer jedan incident s autom, ljudima ili objektom može višestruko premašiti vrijednost drona. Pokriće letjelice vrijedi ako uvjeti uključuju pad, udar, krađu ili vodu – ovisno o društvu."),("Na što paziti pri odabiru","Pogledajte isključenja (letenje bez dozvole, pod utjecajem alkohola, izvan dopuštenih zona), osiguranu svotu, franšizu i teritorijalno važenje. Profesionalci trebaju paziti da je djelatnost jasno navedena jer polica za hobi obično ne pokriva komercijalni rad.")],
 faqs=[("Koliko košta osiguranje drona?","Cijena ovisi o vrsti polica, osiguranoj svoti, masi drona i namjeni leta. Nakon kratkog upita pripremamo ponude s jasnom razlikom u pokriću, bez obveze."),("Je li osiguranje drona obvezno?","Ovisi o kategoriji i namjeni letenja te važećim propisima. Provjerite zahtjeve nadležne agencije za civilno zrakoplovstvo za svoj slučaj; mi vam pomažemo prevesti to u konkretnu policu."),("Pokriva li polica štetu ako dron padne na tuđi auto?","Osiguranje odgovornosti prema trećima upravo je namijenjeno takvim slučajevima, uz uvjete i isključenja iz police."),("Mogu li osigurati dron za komercijalno snimanje?","Da, ali polica mora izričito obuhvaćati profesionalnu uporabu. Hobi polica obično ne vrijedi za naplaćen rad."),("Vrijedi li osiguranje i izvan Hrvatske?","To ovisi o teritorijalnom važenju police. Navedite nam gdje letite pa provjeravamo uvjete prije sklapanja."),("Što mi treba za ponudu?","Model i serijski broj drona, godina kupnje, vrijednost, vrsta letenja (hobi ili posao) i vaši kontakt podaci."),("Koja je razlika između obveznog osiguranja i kaska drona?","Osiguranje odgovornosti operatora pokriva štetu koju dron nanese drugima. Kasko pokriva štetu na vašem dronu. Mogu se ugovoriti zajedno."),("Treba li registracija operatora i osiguranje?","Operatori dronova registriraju se kod nadležne agencije za civilno zrakoplovstvo, a zahtjev za osiguranjem ovisi o kategoriji i masi drona. Pomažemo vam složiti ispravnu policu.")]),
"ljubimci": dict(site=dict(name="Osiguranje kućnih ljubimaca", mark="L", art="ljubimci", acc="#e0572f", accd="#b53d1c", accl="#ffe9e1", pop="#1f9d8b", popd="#157a6b", og="Osiguranje za pse i mačke", foot="Savjetovanje i ponuda za osiguranje pasa, mačaka i drugih kućnih ljubimaca."),
 title="Osiguranje kućnih ljubimaca: psi i mačke | Odgovornost i liječenje",
 desc="Osiguranje kućnih ljubimaca u Hrvatskoj: odgovornost vlasnika psa, nezgode i veterinarski troškovi. Usporedite uvjete i zatražite besplatnu ponudu.",
 kw="osiguranje kućnih ljubimaca, osiguranje pasa, osiguranje mačaka, osiguranje psa Hrvatska, odgovornost vlasnika psa, veterinarski troškovi osiguranje, osiguranje ljubimca cijena",
 h1="Osiguranje kućnih ljubimaca – jer su oni obitelj.",
 lead="Veterinarski računi znaju iznenaditi, a štenac koji ugrize ili razbije tuđe stvari može biti skup. Pomažemo vam odabrati zaštitu za psa, mačku ili drugog ljubimca.",
 ticks=["Odgovornost vlasnika za štetu koju ljubimac prouzroči","Pokriće nezgode i liječenja (ovisno o polici)","Jasno objašnjenje čekanja i isključenja"],
 opts=["Pas – odgovornost vlasnika","Pas – liječenje i nezgoda","Mačka","Drugi ljubimac","Ne znam, trebam savjet"],
 cards=[("🐕","Odgovornost vlasnika","Šteta koju ljubimac nanese drugoj osobi ili imovini – osobito važno za pse."),("🩺","Liječenje nakon nezgode","Dio veterinarskih troškova nakon ozljede, ovisno o polici i limitu."),("💊","Bolest","Neke police nude pokriće bolesti uz karencu i isključenja postojećih stanja."),("🧳","Putovanje s ljubimcem","Provjerite pokriće u inozemstvu i uvjete za putovnicu i cijepljenja."),("💛","Uginuće i eutanazija","Pokriće u određenim slučajevima, najčešće samo za nezgodu ili uz uvjete."),("🔎","Gubitak i krađa","Ponegdje dostupna dopuna – ovisi o društvu.")],
 table=[("Pas, ugriz ili šteta trećima","Osiguranje odgovornosti vlasnika"),("Aktivan pas, česte ozljede","Pokriće nezgode i liječenja"),("Mlad ljubimac","Prije prvih bolesti – čekanja su kraća, pokriće šire"),("Stariji ljubimac","Provjera dobnih ograničenja i isključenja")],
 prose=[("Treba li osigurati psa ili mačku?","Zakonska obveza osiguranja za ljubimce općenito ne postoji, ali jedna veterinarska operacija može biti značajan trošak. Odgovornost je posebno bitna za pse jer vlasnik odgovara za štetu koju pas prouzroči. Neki gradski i stambeni propisi mogu postaviti dodatne zahtjeve – provjerite kod svog stambenog upravitelja."),("Što je razlika između odgovornosti i liječenja?","<b>Odgovornost</b> štiti vas ako ljubimac naudi nekome drugome. <b>Liječenje</b> pokriva troškove vašeg ljubimca. Neke police sadrže oboje, neke samo jedno – zato uvijek provjerite točne uvjete."),("Na što paziti prije potpisa","Karenca (od kada vrijedi), isključenja postojećih bolesti, dobna granica, godišnji limit, franšiza i obveza cijepljenja ili mikročipa. Ako društvo traži veterinarsku potvrdu, imajte je spremnu.")],
 faqs=[("Koliko košta osiguranje psa?","Cijena ovisi o pasmini, dobi, opsegu pokrića i limitima. Pripremamo nekoliko ponuda s razlikama u pokriću, bez obveze."),("Što je osiguranje odgovornosti vlasnika psa?","Pokriva štetu koju vaš pas nanese drugoj osobi ili njezinoj imovini, prema uvjetima police."),("Pokriva li polica veterinarske troškove?","Neke police pokrivaju dio troškova liječenja nakon nezgode ili bolesti, uz limite, franšizu i čekanja. Pogledajte točne uvjete."),("Mogu li osigurati mačku?","Da, ovisno o ponudi društava. Mačke se najčešće osiguravaju za nezgodu i liječenje."),("Je li moguće osigurati ljubimca bez pedigrea?","To ovisi o društvu i proizvodu. Navedite nam podatke o ljubimcu pa provjeravamo."),("Što mi treba za ponudu?","Vrsta i pasmina, dob, mikročip i cijepljenja, kontakt podaci i želite li samo odgovornost ili i liječenje.")]),
"satovi": dict(site=dict(name="Osiguranje satova", mark="S", art="satovi", acc="#7a4b12", accd="#563208", accl="#f6ead5", pop="#c8102e", popd="#9c0c23", og="Osiguranje satova i nakita", foot="Savjetovanje i ponuda za osiguranje vrijednih satova i nakita."),
 title="Osiguranje satova: krađa, gubitak i oštećenje | Zatražite ponudu",
 desc="Osiguranje skupocjenih satova i nakita u Hrvatskoj: zaštita od krađe, gubitka i oštećenja. Procjena vrijednosti i besplatna ponuda.",
 kw="osiguranje satova, osiguranje sata, osiguranje skupocjenog sata, osiguranje nakita, osiguranje Rolex sata, osiguranje vrijednih predmeta, osiguranje kolekcije satova, osiguranje od krađe sata",
 h1="Osiguranje satova koje drži vrijednost vaše kolekcije.",
 lead="Sat nije samo predmet – često je investicija i uspomena. Pomažemo vam odabrati zaštitu od krađe, gubitka i oštećenja, za jedan komad ili cijelu kolekciju.",
 ticks=["Zaštita od krađe i provale","Pokriće gubitka i oštećenja (ovisno o polici)","Procjena vrijednosti i dokumentacija"],
 opts=["Jedan skupocjeni sat","Kolekcija satova","Nakit","Sat i nakit zajedno","Trebam procjenu vrijednosti"],
 cards=[("🔒","Provala i krađa","Zaštita kad je sat kod kuće, u sefu ili ukraden izvan kuće – ovisno o uvjetima."),("🌍","Pokriće u putovanju","Provjerite vrijedi li polica diljem svijeta ili samo u Hrvatskoj."),("💥","Slučajno oštećenje","Pad, udarac ili oštećenje stakla – ovisno o polici."),("🧾","Dokumentacija vrijednosti","Račun, certifikat, serijski broj i fotografije podižu uvjerljivost štete."),("🧰","Servis i restauracija","Ponekad uključena u naknadu štete – ovisi o polici."),("🗄️","Kolekcija","Pojedinačne stavke ili ukupna vrijednost – razlika je u načinu naknade.")],
 table=[("Jedan sat, svakodnevno nošenje","Pokriće krađe, gubitka i oštećenja"),("Kolekcija u sefu","Osiguranje od provale + uvjeti čuvanja"),("Putujete sa satom","Provjera svjetskog važenja police"),("Naslijeđeni ili rabljeni sat","Procjena vrijednosti prije osiguranja")],
 prose=[("Treba li osigurati skupocjeni sat?","Kućno osiguranje često pokriva vrijedne predmete samo do niske svote ili uz uvjete. Ako je vrijednost sata značajna, zasebno pokriće ili police s dopunom za vrijedne predmete mogu biti sigurniji put. Provjerite limite za pojedini predmet u polici doma."),("Što se zahtijeva za osiguranje sata?","Najčešće dokaz kupnje, serijski broj, fotografije i procjena vrijednosti ovlaštenog procjenitelja ili urara. Za kolekcije se traži popis s pojedinačnim vrijednostima."),("Gubitak, krađa, oštećenje – nije isto","Krađa često traži dokaz provale ili prijave policiji. Gubitak se rijetko pokriva u osnovnim policama, dok je slučajno oštećenje obično zasebna stavka. Zato je uvijek važno pročitati što je izričito pokriveno.")],
 faqs=[("Koliko košta osiguranje sata?","Cijena se računa kao postotak od vrijednosti sata i ovisi o pokriću, mjestu čuvanja i uvjetima. Izradit ćemo ponude bez obveze."),("Pokriva li kućno osiguranje moj sat?","Često samo do određenog limita po predmetu. Za skuplje satove provjerite uvjete ili razmotrite zasebno pokriće."),("Vrijedi li polica i kad nosim sat vani?","To ovisi o proizvodu. Neke police pokrivaju krađu i izvan kuće, druge samo u prostoru; pitajte točno prije potpisa."),("Treba li mi procjena vrijednosti?","Za skuplje komade da – račun, certifikat i fotografije olakšavaju ugovaranje i kasniju isplatu."),("Mogu li osigurati rabljeni ili naslijeđeni sat?","Moguće je uz procjenu vrijednosti i dokaz vlasništva, ovisno o društvu."),("Što mi treba za ponudu?","Marka i model, serijski broj, vrijednost, fotografije, mjesto čuvanja i vaši kontakt podaci.")]),
"romobili": dict(site=dict(name="Osiguranje e-romobila", mark="E", art="romobili", acc="#0d9f6e", accd="#07754f", accl="#d9f6ea", pop="#7c3aed", popd="#5b21b6", og="Osiguranje e-romobila i bicikala", foot="Savjetovanje i ponuda za osiguranje e-romobila, e-bicikla i bicikla."),
 title="Osiguranje e-romobila i bicikla: odgovornost i krađa | Ponuda",
 desc="Osiguranje električnog romobila i e-bicikla u Hrvatskoj: odgovornost za štetu, krađa i oštećenje. Provjerite pravila i zatražite besplatnu ponudu.",
 kw="osiguranje e-romobila, osiguranje električnog romobila, osiguranje e-bicikla, osiguranje bicikla, osiguranje romobila od krađe, odgovornost e-romobil, obvezno osiguranje e-romobil",
 h1="Osiguranje e-romobila i bicikla – vozite bez brige.",
 lead="Električni romobili i e-bicikli sve su češći na cestama, ali i u prometnim nezgodama i krađama. Pomažemo vam odabrati zaštitu od odgovornosti i od gubitka vozila.",
 ticks=["Odgovornost za štetu drugima","Zaštita od krađe i oštećenja","Za rekreativce, dostavljače i najmoprimce"],
 opts=["E-romobil","E-bicikl","Klasičan bicikl","Dostava / poslovna uporaba","Više vozila"],
 cards=[("⚖️","Odgovornost u prometu","Šteta koju prouzročite pješaku, vozilu ili imovini."),("🔒","Krađa","Pokriće obično uključuje uvjet zaključavanja i dokaz o prijavi."),("💥","Oštećenje i pad","Slučajno oštećenje, ovisno o polici."),("🔋","Baterija i oprema","Baterija je skupa – provjerite je li uključena u pokriće."),("🩹","Nezgoda vozača","Osiguranje od nezgode za ozljede vozača."),("🛵","Poslovna uporaba","Dostava i najam zahtijevaju poslovnu policu.")],
 table=[("Osobni e-romobil","Odgovornost + krađa"),("E-bicikl visoke vrijednosti","Krađa, oštećenje, baterija"),("Dostavljač","Poslovna uporaba i nezgoda"),("Obitelj s djecom","Nezgoda i odgovornost za maloljetne")],
 prose=[("Je li osiguranje e-romobila obvezno?","Pravila za električne romobile i slična sredstva mijenjaju se i ovise o brzini, snazi i klasifikaciji vozila. Prije kupnje police provjerite trenutne propise (Zakon o sigurnosti prometa na cestama i pripadajuće pravilnike), a mi vam pomažemo prevesti to u odgovarajuću zaštitu."),("Što pokriva osiguranje bicikla ili e-romobila?","Tipično: odgovornost prema trećima, krađa (uz uvjete čuvanja), slučajno oštećenje i nezgoda vozača. Posebno za e-bicikle pogledajte pokriva li polica bateriju i motor."),("Savjeti za krađu","Prijavite policiji, sačuvajte račun i serijski broj, koristite kvalitetnu bravu i fotografirajte vozilo. Bez toga isplata može biti otežana.")],
 faqs=[("Koliko košta osiguranje e-romobila?","Ovisi o vrijednosti vozila, opsegu pokrića i namjeni korištenja. Pripremamo ponudu bez obveze."),("Je li e-romobil obvezno osigurati?","Obveza ovisi o važećim propisima i vrsti vozila. Provjerit ćemo za vašu situaciju i objasniti što je potrebno."),("Pokriva li polica krađu?","Neke police da, uz uvjete zaključavanja i dokaz o prijavi. Provjerite izričito u uvjetima."),("Mogu li osigurati e-bicikl s baterijom?","Da, ali baterija se u nekim policama uključuje samo uz određene uvjete."),("Što ako sam dostavljač?","Za poslovnu uporabu potrebno je pokriće koje izričito uključuje taj rizik."),("Što mi treba za ponudu?","Marka i model, serijski broj, vrijednost, godina kupnje i vaši kontakt podaci.")]),
"apartmani": dict(site=dict(name="Osiguranje apartmana", mark="A", art="apartmani", acc="#1b6f9a", accd="#11506f", accl="#e0f1fa", pop="#f26b38", popd="#d04f20", og="Osiguranje apartmana za iznajmljivače", foot="Savjetovanje i ponuda za osiguranje apartmana, kuća za odmor i odgovornosti iznajmljivača."),
 title="Osiguranje apartmana za iznajmljivače: imovina i odgovornost | Ponuda",
 desc="Osiguranje apartmana i kuća za odmor u Hrvatskoj: imovina, inventar i odgovornost prema gostima. Pregled pokrića i besplatna ponuda za iznajmljivače.",
 kw="osiguranje apartmana, osiguranje apartmana za iznajmljivanje, osiguranje iznajmljivača, osiguranje kuće za odmor, osiguranje turističkog smještaja, odgovornost iznajmljivača, osiguranje inventara apartmana",
 h1="Osiguranje apartmana za iznajmljivače koje čuva sezonu.",
 lead="Gost poplavi kupaonicu, netko padne na stepenicama, dođe oluja – kad iznajmljujete, rizici su veći nego u običnom stanu. Pomažemo vam složiti zaštitu imovine i odgovornosti.",
 ticks=["Zgrada, inventar i oprema","Odgovornost prema gostima i trećima","Pokriće prekida iznajmljivanja (ovisno o ponudi)"],
 opts=["Apartman / stan","Kuća za odmor","Više objekata","Privatni iznajmljivač","Obrt ili tvrtka koja iznajmljuje"],
 cards=[("🏠","Zgrada i konstrukcija","Požar, olujno nevrijeme, poplava, potres – opseg ovisi o polici."),("🛋️","Inventar i oprema","Namještaj, klime, TV i kućanski aparati – s popisom vrijednosti."),("👥","Odgovornost prema gostima","Ozljede gostiju i šteta na njihovim stvarima, prema uvjetima."),("🔑","Provala i vandalizam","Zaštita od provale i štete koju prouzroče gosti, ovisno o polici."),("💧","Vodovod i instalacije","Puknuće cijevi je jedan od najčešćih štetnih događaja."),("📅","Gubitak zarade","Dopuna za prihod izgubljen nakon štete – ako je dostupna.")],
 table=[("Mali apartman, 1 objekt","Imovina + odgovornost iznajmljivača"),("Kuća s bazenom","Povećana odgovornost + sigurnosni uvjeti"),("Više objekata","Zajednička polica ili popust na paket"),("Sezonsko iznajmljivanje","Provjera važenja tijekom iznajmljivanja")],
 prose=[("Zašto običan polica doma nije dovoljna?","Standardna polica stana ili kuće često ne pokriva štetu koja nastane kad objekt komercijalno iznajmljujete ili kad su u njemu gosti. Provjerite je li iznajmljivanje navedeno u polici – inače šteta može biti odbijena."),("Što osigurati kod iznajmljivanja?","Objekt i inventar (od požara, poplave, provale), odgovornost prema gostima i trećima te po mogućnosti gubitak prihoda. Za bazene, okućnice i terase važni su dodatni uvjeti sigurnosti."),("Koja dokumenta pripremiti?","Popis opreme s vrijednostima, fotografije, dokaz vlasništva, rješenja o kategorizaciji (ako postoje) i podatke o načinu čuvanja ključeva i sigurnosnim sustavima.")],
 faqs=[("Koliko košta osiguranje apartmana?","Ovisi o veličini, lokaciji, vrijednosti inventara i pokriću. Pripremamo ponudu bez obveze."),("Pokriva li kućno osiguranje i kad iznajmljujem gostima?","Ne nužno. Provjerite izričito je li komercijalno iznajmljivanje uključeno u polici."),("Pokriva li polica štetu koju prouzroče gosti?","Neke police pokrivaju vandalizam i oštećenja, uz uvjete i isključenja – pogledajte točan opseg."),("Treba li mi osiguranje odgovornosti?","Preporučljivo je. Ozljeda gosta ili šteta na njegovoj imovini može biti vrlo skupa."),("Mogu li osigurati više objekata jednom polici?","Često da – ovisno o društvu, uz popust ili zajedničku policu."),("Što mi treba za ponudu?","Adresa, površina, godina izgradnje, popis opreme, vrsta i trajanje iznajmljivanja i kontakt podaci.")]),
}

def niche_site(key, n):
    s = n["site"]; canon = CFG["domains"][key]
    body = header(s,[("Pokrića","#pokrica"),("Vodič","#vodic"),("Pitanja","#faq")])
    body += f'''<section class="hero"><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="/">Početna</a> › {e(s['name'])}</nav></div><div class="wrap hero-grid" style="margin-top:14px"><div>
<span class="eyebrow">{e(s['name'])} · cijela Hrvatska</span>
<h1>{e(n['h1'])}</h1>
<p class="lead">{e(n['lead'])}</p>
<ul class="ticks">{"".join(f"<li>{e(t)}</li>" for t in n['ticks'])}</ul>
<div class="cta-row"><a class="btn" href="#ponuda">Zatraži ponudu</a><a class="btn ghost" href="tel:{CFG['phone_tel']}">📞 {e(CFG['phone_display'])}</a></div>
<div class="art"><img src="img/hero.svg" width="560" height="440" alt="Ilustracija: {e(s['name'].lower())} – zaštita i sigurnost" fetchpriority="high"></div>
</div>{form(s,key)}</div></section>
<div class="trust"><span>Besplatna ponuda</span><span>Odgovor isti radni dan</span><span>Jasni uvjeti bez sitnih slova</span></div>
<section class="alt" id="pokrica"><div class="wrap"><div class="sec-head"><h2>Što {e(s['name'].lower())} može pokrivati</h2><p>Točan opseg ovisi o polici i društvu za osiguranje – ovo je pregled stvari koje vrijedi provjeriti.</p></div><div class="grid">
{"".join(f'<article class="card"><div class="ic" aria-hidden="true">{ic}</div><h3>{e(t)}</h3><p>{e(d)}</p></article>' for ic,t,d in n['cards'])}</div></div></section>
{steps_html()}
<section id="vodic"><div class="wrap two"><div class="prose">{"".join(f"<h2>{e(h)}</h2><p>{p}</p>" for h,p in n['prose'])}</div>
<div><div class="tbl-wrap"><table class="cmp"><caption style="text-align:left;font-weight:700;padding:0 0 12px">Što vam treba u kojoj situaciji</caption><thead><tr><th>Situacija</th><th>Što razmotriti</th></tr></thead><tbody>{"".join(f"<tr><td>{e(a)}</td><td>{e(b)}</td></tr>" for a,b in n['table'])}</tbody></table></div>
<p class="note" style="margin-top:18px">Opći pregled, ne ponuda. Konkretna pokrića, isključenja i cijene određuju se ugovorom o osiguranju s odabranim društvom.</p></div></div></section>
<section class="alt" id="faq"><div class="wrap" style="max-width:820px"><div class="sec-head"><h2>Česta pitanja: {e(s['name'].lower())}</h2></div>{faq_html(n['faqs'])}</div></section>
<section><div class="wrap"><div class="final"><h2>Pošaljite upit – odgovaramo isti radni dan</h2><p>Reći ćemo vam što vam stvarno treba. Bez obveze.</p><a class="btn" style="background:#fff;color:var(--acc-d)" href="#ponuda">Zatraži ponudu</a></div></div></section>
'''
    body += footer(s,canon,'<a href="#pokrica">Pokrića</a><br><a href="#vodic">Vodič</a><br><a href="#faq">Česta pitanja</a><br><a href="#privatnost">Privatnost</a>')
    write_site(key, s, body, n["title"], n["desc"], n["faqs"], n["kw"])

def build_all():
    main_site()
    for k,n in NICHES.items(): niche_site(k,n)


# ================= HUB & SPOKE: podstranice + mega izbornik (inspiracija: struktura komparatora) =================
SUBS = {
 "auto-osiguranje": dict(menu="Obvezno auto osiguranje", sub="Za svako registrirano vozilo", group="Vozila", ic="🚗",
  title="Obvezno auto osiguranje (AO): što pokriva i kako do ponude",
  desc="Obvezno auto osiguranje (AO) u Hrvatskoj: što pokriva, što utječe na cijenu i kako dobiti ponudu. Stručno savjetovanje i ponuda bez naknade.",
  kw="auto osiguranje, obvezno auto osiguranje, AO osiguranje, osiguranje automobila, cijena auto osiguranja, bonus malus, osiguranje od automobilske odgovornosti",
  h1="Obvezno auto osiguranje – bez nepotrebnog preplaćivanja",
  lead="Osiguranje od automobilske odgovornosti (AO) obvezno je za svako registrirano vozilo. Pomažemo vam razumjeti što dobivate i usporediti uvjete dostupnih društava.",
  cover=["Štetu koju vozilom prouzročite drugoj osobi (tjelesne ozljede i materijalna šteta)","Troškove sukladno zakonskim minimalnim svotama pokrića","Ne pokriva štetu na vašem vozilu – za to služi kasko"],
  factors=["Snaga motora (kW) i obujam","Vaš bonus ili malus (povijest šteta)","Dob i prebivalište vozača","Vrsta i namjena vozila"],
  tips=["Osiguranje mora biti važeće prije uporabe vozila.","Usporedite ponude prije isteka postojeće police.","Pitajte za pogodnosti i dopune (pomoć na cesti, zamjensko vozilo)."],
  faqs=[("Je li auto osiguranje obvezno?","Da, osiguranje od automobilske odgovornosti obvezno je za vlasnike registriranih motornih vozila."),("Što pokriva AO, a što kasko?","AO pokriva štetu koju vi nanesete drugima. Kasko pokriva štetu na vašem vozilu i ugovara se dobrovoljno."),("Što utječe na cijenu auto osiguranja?","Najčešće snaga vozila, bonus/malus, dob i prebivalište vozača te vrsta vozila. Točnu cijenu daje društvo za osiguranje na temelju vaših podataka."),("Kako dobiti ponudu?","Pošaljite podatke s prometne dozvole i OIB vlasnika. Pripremit ćemo ponude dostupnih društava bez obveze."),("Mogu li promijeniti osiguravatelja?","Da, u zakonskim rokovima prije isteka police. Pomažemo da ne ostanete bez pokrića ni jedan dan.")]),
 "kasko-osiguranje": dict(menu="Kasko osiguranje", sub="Zaštita vašeg vozila", group="Vozila", ic="🛡️",
  title="Kasko osiguranje: što pokriva, franšiza i savjeti | Ponuda",
  desc="Kasko osiguranje vozila: pokriće štete na vašem autu, krađe i elementarnih nepogoda. Razlika od AO, franšiza i autostakla. Zatražite ponudu.",
  kw="kasko osiguranje, kasko osiguranje cijena, kasko ili AO, franšiza kasko, osiguranje autostakla, kasko krađa vozila, potpuni kasko",
  h1="Kasko osiguranje – zaštita vašeg vozila",
  lead="Kasko štiti vaše vozilo, a ne samo tuđu štetu. Objasnit ćemo razliku u pokrićima, franšizi i dopunama kako biste platili samo ono što vam treba.",
  cover=["Štetu na vlastitom vozilu nakon sudara ili udarca","Krađu, vandalizam i elementarne nepogode (tuča, poplava, grad)","Opcionalno: autostakla, pomoć na cesti, zamjensko vozilo"],
  factors=["Vrijednost i starost vozila","Opseg pokrića (puni ili ograničeni kasko)","Visina franšize (vaš udio u šteti)","Bonus i povijest šteta"],
  tips=["Provjerite uključuje li polica štetu pri parkiranju i krađu.","Veća franšiza obično znači nižu premiju.","Pročitajte isključenja – što polica ne pokriva."],
  faqs=[("Treba li mi kasko ako imam AO?","AO ne pokriva štetu na vašem vozilu. Kasko se isplati osobito za novija ili skuplja vozila."),("Što je franšiza?","To je iznos štete koji snosite sami; osiguravatelj plaća ostatak. Viša franšiza obično snižava premiju."),("Pokriva li kasko krađu?","Većina polica uključuje krađu, uz uvjete iz ugovora (npr. zaključavanje, ključevi)."),("Mogu li osigurati autostakla posebno?","Neka društva nude zasebno ili dopunsko pokriće autostakala."),("Koliko traje ugovaranje?","Nakon što pošaljete podatke, ponudu pripremamo isti radni dan.")]),
 "osiguranje-stana": dict(menu="Osiguranje stana", sub="Stan i kućanstvo", group="Nekretnine", ic="🏢",
  title="Osiguranje stana: što pokriva i koliko osigurati | Ponuda",
  desc="Osiguranje stana i kućanstva: požar, poplava, provala, pucanje cijevi i potres. Kako odrediti osiguranu svotu. Besplatna ponuda.",
  kw="osiguranje stana, osiguranje stana cijena, osiguranje kućanstva, osiguranje od provale, osiguranje stana potres, osiguranje od poplave stana",
  h1="Osiguranje stana – mirni dom, mirni snovi",
  lead="Pucanje cijevi kod susjeda, provala ili požar mogu stajati više nego što mislite. Pomažemo odrediti pravu osiguranu svotu i pokrića za stan i stvari u njemu.",
  cover=["Stan (građevinski dio): požar, poplava, oluja, eksplozija","Kućanstvo: namještaj, aparati, osobne stvari","Dopune: provala, vandalizam, pucanje cijevi, potres"],
  factors=["Površina i vrijednost stana","Lokacija i starost zgrade","Osigurana svota i franšiza","Odabrane dopune (potres, odgovornost)"],
  tips=["Osigurajte na punu vrijednost da izbjegnete podosiguranje.","Napravite popis i fotografije vrijednih stvari.","Provjerite ima li polica pokriće odgovornosti prema susjedima."],
  faqs=[("Koliko osigurati stan?","Preporučuje se osigurati na stvarnu vrijednost obnove, ne na tržišnu cijenu. Pomažemo oko procjene."),("Pokriva li polica potres?","Potres je najčešće zasebna dopuna – provjerite je li uključena."),("Pokriva li polica štetu od susjeda?","Šteta od vode iz susjednog stana često je pokrivena, uz uvjete police."),("Treba li osigurati i stvari u stanu?","Da, osiguranje kućanstva zasebno je od osiguranja zgrade/stana."),("Mogu li osigurati unajmljen stan?","Da, najmoprimac može osigurati svoje stvari i odgovornost.")]),
 "osiguranje-kuce": dict(menu="Osiguranje kuće", sub="Kuća, vikendica, okućnica", group="Nekretnine", ic="🏠",
  title="Osiguranje kuće: požar, oluja, potres i provala | Ponuda",
  desc="Osiguranje kuće i vikendice: pokrića za požar, olujno nevrijeme, poplavu, potres i provalu. Kako odabrati svotu. Zatražite ponudu.",
  kw="osiguranje kuće, osiguranje kuće cijena, osiguranje vikendice, osiguranje kuće potres, osiguranje kuće od požara, osiguranje objekta",
  h1="Osiguranje kuće – cjelovita zaštita vašeg doma",
  lead="Kuća je najčešće najveća imovina obitelji. Uz osnovno osiguranje od požara i oluje, vrijedi razmotriti potres, poplavu i odgovornost vlasnika.",
  cover=["Zgrada i pomoćni objekti: požar, oluja, grad, poplava","Inventar i oprema u kući","Dopune: potres, provala, odgovornost vlasnika, bazen"],
  factors=["Građevinska vrijednost i površina","Lokacija (područje rizika)","Starost i materijal gradnje","Franšiza i odabrane dopune"],
  tips=["Redovito ažurirajte osiguranu svotu zbog rasta cijena gradnje.","Provjerite pokriće vikendice kad je neko vrijeme prazna.","Dokumentirajte stanje kuće fotografijama."],
  faqs=[("Vrijedi li osiguranje i za vikendicu?","Da, ali provjerite uvjete kad je objekt nenastanjen."),("Pokriva li polica poplavu?","To ovisi o proizvodu; poplava je često uključena ili ponuđena kao dopuna."),("Može li se osigurati bazen ili okućnica?","Neka društva nude pokriće za pomoćne objekte i okućnicu uz uvjete."),("Što je podosiguranje?","Ako je osigurana svota niža od stvarne vrijednosti, isplata može biti razmjerno umanjena."),("Kako dobiti ponudu?","Pošaljite adresu, površinu, godinu gradnje i želju za dopunama.")]),
 "zivotno-osiguranje": dict(menu="Životno osiguranje", sub="Zaštita obitelji i štednja", group="Zdravlje", ic="❤️",
  title="Životno osiguranje: rizično, mješovito i ulagačko | Savjet",
  desc="Životno osiguranje u Hrvatskoj: rizično, mješovito i ulagačko. Kako odabrati osiguranu svotu i što pitati. Besplatno savjetovanje.",
  kw="životno osiguranje, rizično životno osiguranje, mješovito životno osiguranje, ulagačko životno osiguranje, životno osiguranje cijena, osiguranje života",
  h1="Životno osiguranje – sigurnost za one koje volite",
  lead="Životno osiguranje osigurava financijsku zaštitu bližnjih i, kod nekih proizvoda, služi kao dugoročna štednja. Objasnit ćemo razlike bez stručnog žargona.",
  cover=["Rizično: isplata u slučaju smrti ili težih bolesti","Mješovito: zaštita + štednja, isplata i doživljenjem","Ulagačko: ulaganje u fondove, uz investicijski rizik"],
  factors=["Dob i zdravstveno stanje","Osigurana svota i trajanje","Dodatna pokrića (invaliditet, teške bolesti)","Vrsta proizvoda (štednja ili čista zaštita)"],
  tips=["Procijenite koliko bi obitelji trebalo za nekoliko godina bez vašeg prihoda.","Kod ulagačkog osiguranja provjerite troškove i rizik.","Pročitajte uvjete otkupa i raskida."],
  faqs=[("Koja je razlika između rizičnog i mješovitog osiguranja?","Rizično je čista zaštita i obično je jeftinije. Mješovito uključuje i štednju pa je skuplje."),("Koliko osigurati?","Ovisi o obvezama (kredit, djeca, prihodi). Pomažemo izračunati razumnu svotu."),("Što je ulagačko životno osiguranje?","Dio premije ulaže se u fondove; prinos nije zajamčen i postoji rizik gubitka."),("Mogu li raskinuti policu?","Da, ali uvjeti i otkupna vrijednost ovise o proizvodu; provjerite prije potpisa."),("Treba li zdravstveni upitnik?","Najčešće da, ovisno o svoti i dobi.")]),
 "putno-osiguranje": dict(menu="Putno osiguranje", sub="Troškovi liječenja i asistencija", group="Putovanja", ic="✈️",
  title="Putno osiguranje: liječenje u inozemstvu, otkaz, prtljaga | Ponuda",
  desc="Putno osiguranje za Hrvatsku i inozemstvo: troškovi liječenja, repatrijacija, otkaz putovanja i prtljaga. Pojedinačno, obiteljski ili godišnje.",
  kw="putno osiguranje, putno zdravstveno osiguranje, putno osiguranje cijena, osiguranje putovanja, godišnje putno osiguranje, osiguranje za skijanje, otkaz putovanja osiguranje",
  h1="Putno osiguranje – putujte bez brige",
  lead="Liječenje u inozemstvu može biti vrlo skupo. Putno osiguranje pokriva troškove liječenja i asistenciju, a po želji i otkaz putovanja i prtljagu.",
  cover=["Troškove liječenja i hospitalizacije u inozemstvu","Repatrijaciju i asistenciju 24/7","Opcionalno: otkaz putovanja, prtljaga, skijanje i sportske aktivnosti"],
  factors=["Odredište i trajanje putovanja","Broj putnika i dob","Limit pokrića troškova liječenja","Rizične aktivnosti (skijanje, ronjenje)"],
  tips=["Provjerite pokriva li polica vaše aktivnosti (skijanje, ronjenje).","Za česta putovanja razmotrite godišnju policu.","Europska kartica osiguranja ne pokriva sve – provjerite ograničenja."],
  faqs=[("Treba li mi putno osiguranje za EU?","Europska kartica pokriva samo javno zdravstvo uz ograničenja; putno osiguranje pokriva i privatno liječenje i repatrijaciju."),("Pokriva li polica skijanje?","Samo ako je skijanje uključeno u polici – pitajte izričito."),("Što je asistencija?","Pomoć 24/7: organizacija liječenja, prijevoz, prevoditelj i slično."),("Što je otkaz putovanja?","Povrat troškova ako morate otkazati zbog pokrivenog razloga (npr. bolest)."),("Mogu li osigurati cijelu obitelj?","Da, postoje obiteljske i godišnje police.")]),
 "dopunsko-zdravstveno-osiguranje": dict(menu="Dopunsko zdravstveno", sub="Participacija i dodatna pokrića", group="Zdravlje", ic="🩺",
  title="Dopunsko i dodatno zdravstveno osiguranje: vodič | Savjet",
  desc="Dopunsko i dodatno zdravstveno osiguranje: razlike, što pokrivaju i kako odabrati. Savjetovanje i ponuda. Zatražite ponudu.",
  kw="dopunsko zdravstveno osiguranje, dodatno zdravstveno osiguranje, privatno zdravstveno osiguranje, dopunsko osiguranje cijena, zdravstveno osiguranje za zaposlenike",
  h1="Dopunsko i dodatno zdravstveno osiguranje – bez zabune",
  lead="Dopunsko pokriva participaciju u javnom zdravstvu, a dodatno omogućuje brži pristup pregledima i privatnim ustanovama. Pomažemo odabrati što vam stvarno treba.",
  cover=["Dopunsko: participacija u troškovima javnog zdravstva","Dodatno: brži pristup specijalistima, pregledi, zahvati","Za poslodavce: grupna zdravstvena osiguranja zaposlenika"],
  factors=["Vrsta osiguranja i mreža ustanova","Dob osiguranika","Opseg pokrića i čekanja","Trajanje i uvjeti otkaza"],
  tips=["Provjerite mrežu ustanova i čekanja (karence).","Pitajte o isključenjima postojećih stanja.","Za zaposlenike razmotrite grupnu policu."],
  faqs=[("Što je dopunsko zdravstveno osiguranje?","Pokriva razliku do pune cijene zdravstvenih usluga u javnom sustavu (participaciju)."),("Što je dodatno zdravstveno osiguranje?","Privatno osiguranje koje omogućuje brži pristup uslugama i dodatne preglede."),("Mogu li imati obje police?","Da, imaju različitu namjenu."),("Postoji li karenca?","Kod nekih proizvoda da, pa pitajte prije ugovaranja."),("Može li poslodavac osigurati zaposlenike?","Da, grupnim zdravstvenim osiguranjem.")]),
 "osiguranje-od-nezgode": dict(menu="Osiguranje od nezgode", sub="Za odrasle i djecu", group="Zdravlje", ic="🩹",
  title="Osiguranje od nezgode: invaliditet, smrt i liječenje | Ponuda",
  desc="Osiguranje od nezgode (nesretnog slučaja) za odrasle i djecu: trajni invaliditet, smrt, dnevna naknada i troškovi liječenja. Zatražite ponudu.",
  kw="osiguranje od nezgode, osiguranje od nesretnog slučaja, osiguranje djece od nezgode, nezgoda trajni invaliditet, osiguranje od nezgode cijena",
  h1="Osiguranje od nezgode – kad život iznenadi",
  lead="Nezgoda se može dogoditi bilo kada, na poslu, doma ili u sportu. Osiguranje od nezgode isplaćuje naknadu za posljedice – invaliditet, smrt i liječenje.",
  cover=["Trajni invaliditet kao posljedicu nezgode","Smrt uslijed nezgode","Dnevnu naknadu i troškove liječenja (ovisno o polici)"],
  factors=["Dob i zanimanje","Osigurana svota","Dodatna pokrića","Sportske aktivnosti i opasna zanimanja"],
  tips=["Za djecu postoje posebne police (škola, sport).","Provjerite pokriva li polica sport kojim se bavite.","Provjerite razliku između osigurane svote i isplate invaliditeta."],
  faqs=[("Što se smatra nezgodom?","Iznenadan i nepredviđen događaj izvan volje osiguranika koji uzrokuje tjelesnu ozljedu."),("Pokriva li polica sport?","Rekreativni često da, rizični i profesionalni sportovi mogu zahtijevati dopunu."),("Kako se računa invaliditet?","Prema tablici invaliditeta iz uvjeta društva – postotak od osigurane svote."),("Može li se osigurati dijete?","Da, postoje police za djecu."),("Je li isplata odmah?","Ovisi o dokumentaciji i procjeni invaliditeta.")]),
 "osiguranje-obrta": dict(menu="Osiguranje obrta i tvrtki", sub="Imovina, odgovornost, prekid rada", group="Posao", ic="🏪",
  title="Osiguranje obrta i tvrtki: imovina i odgovornost | Ponuda",
  desc="Osiguranje obrta, tvrtki i poduzetnika: imovina, strojevi, zalihe, odgovornost iz djelatnosti i prekid poslovanja. Besplatna ponuda.",
  kw="osiguranje obrta, osiguranje tvrtke, osiguranje poduzetnika, osiguranje odgovornosti iz djelatnosti, osiguranje poslovnog prostora, profesionalna odgovornost",
  h1="Osiguranje obrta i tvrtki – zaštita vašeg posla",
  lead="Požar, provala ili tužba klijenta mogu zaustaviti posao. Pomažemo složiti pokrića za imovinu, odgovornost i prekid poslovanja.",
  cover=["Poslovni prostor, oprema, strojevi i zalihe","Odgovornost iz djelatnosti i profesionalna odgovornost","Prekid poslovanja, vozni park i zaposlenici"],
  factors=["Djelatnost i veličina poslovanja","Vrijednost imovine","Limiti odgovornosti","Broj zaposlenika i vozila"],
  tips=["Provjerite je li vaša djelatnost obvezno osiguranje odgovornosti.","Popišite opremu i zalihe s vrijednostima.","Razmotrite pokriće prekida poslovanja."],
  faqs=[("Treba li obrtniku osiguranje?","Neke djelatnosti imaju obvezu osiguranja odgovornosti; za ostale je preporučljivo."),("Što je profesionalna odgovornost?","Osiguranje štete koju klijentu uzrokujete greškom u obavljanju djelatnosti."),("Pokriva li polica gubitak prihoda?","Samo ako je ugovoreno pokriće prekida poslovanja."),("Mogu li osigurati opremu i zalihe?","Da, uz popis i vrijednosti."),("Mogu li osigurati zaposlenike?","Da, osiguranjem od nezgode ili zdravstvenim osiguranjem.")]),
}
GROUPS = ["Vozila","Zdravlje","Nekretnine","Putovanja","Posao"]

def mega(pref):
    tabs = "".join(f'<button type="button" class="mt{" on" if i==0 else ""}" data-g="{g}">{g}</button>' for i,g in enumerate(GROUPS))
    panels = ""
    for i,g in enumerate(GROUPS):
        items = "".join(f'<a class="mi" href="{pref}{k}/"><span class="mic">{v["ic"]}</span><span><b>{e(v["menu"])}</b><small>{e(v["sub"])}</small></span></a>' for k,v in SUBS.items() if v["group"]==g)
        panels += f'<div class="mp{" on" if i==0 else ""}" data-g="{g}"><div class="mcols"><div>{items}</div><div class="mo"><h4>Ostalo</h4><a href="{pref}#stete">Prijava štete</a><a href="{pref}#savjetnik">Savjetnik</a><a href="{pref}#faq">Česta pitanja</a><a href="{pref}#ponuda">Zatraži ponudu</a></div></div></div>'
    return f'<div class="mega" id="mega"><div class="mtabs"><div class="wrap">{tabs}</div></div><div class="wrap">{panels}</div></div>'

MEGA_CSS = """
.has-mega>button{background:none;border:0;font:600 .96rem 'Plus Jakarta Sans',sans-serif;color:var(--ink2);cursor:pointer;padding:0}
.has-mega>button:after{content:" ▾"}.has-mega>button:hover,.has-mega>button[aria-expanded=true]{color:var(--acc-d)}
.mega{display:none;position:absolute;left:0;right:0;top:100%;background:var(--ink);color:#fff;box-shadow:0 30px 50px -20px rgba(0,0,0,.4)}.mega.open{display:block}
.mtabs{background:var(--acc-d)}.mtabs .wrap{display:flex;gap:4px}.mt{background:none;border:0;color:#cfeadc;font:600 1rem 'Plus Jakarta Sans',sans-serif;padding:14px 22px;cursor:pointer}.mt.on{background:var(--ink);color:#fff}
.mp{display:none;padding:26px 0 34px}.mp.on{display:block}.mcols{display:grid;grid-template-columns:1.4fr 1fr;gap:40px}
.mi{display:flex;gap:14px;align-items:center;text-decoration:none;color:#fff;padding:12px 0}.mi b{display:block;font:700 1.1rem 'Plus Jakarta Sans',sans-serif}.mi small{color:#bfe0d0;font-size:.9rem}.mi:hover b{color:var(--pop)}
.mic{font-size:1.6rem;width:46px;height:46px;border-radius:14px;background:rgba(255,255,255,.1);display:grid;place-items:center}
.mo h4{color:var(--pop);text-transform:uppercase;letter-spacing:.06em;font-size:.8rem;margin:0 0 10px}.mo a{display:block;color:#fff;text-decoration:none;padding:9px 0}.mo a:hover{color:var(--pop)}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:18px;text-align:left;border-top:1px solid var(--line);padding-top:28px}.stats b{display:block;font:400 3.4rem/1.1 'Plus Jakarta Sans',sans-serif;color:var(--ink)}.stats span{color:var(--ink2);font-weight:600;font-size:.95rem}
.free{display:grid;grid-template-columns:1fr 1fr;gap:34px;align-items:center}.panel{background:#F3F6FA;border-radius:10px;padding:34px}
.mini{display:grid;gap:16px;grid-template-columns:repeat(auto-fit,minmax(260px,1fr))}.mini a.card{text-decoration:none;color:inherit}.mini .more{color:var(--acc-d);font-weight:700;margin-top:10px;display:block}
@media(max-width:860px){.has-mega,.mega{display:none!important}.free{grid-template-columns:1fr}}
"""
MEGA_JS = """<script>(function(){var b=document.querySelector('.has-mega>button'),m=document.getElementById('mega');if(!b||!m)return;
function t(o){m.classList.toggle('open',o);b.setAttribute('aria-expanded',o)}b.addEventListener('click',function(ev){ev.stopPropagation();t(!m.classList.contains('open'))});
document.addEventListener('click',function(ev){if(!m.contains(ev.target))t(false)});document.addEventListener('keydown',function(ev){if(ev.key==='Escape')t(false)});
m.querySelectorAll('.mt').forEach(function(x){x.addEventListener('mouseenter',sel);x.addEventListener('click',sel)});
function sel(){var g=this.dataset.g;m.querySelectorAll('.mt').forEach(function(y){y.classList.toggle('on',y.dataset.g===g)});m.querySelectorAll('.mp').forEach(function(y){y.classList.toggle('on',y.dataset.g===g)})}})()</script>"""

def main_header(site, pref):
    h = header(site,[])  # base
    h = h.replace('<nav aria-label="Glavna navigacija"><a class="btn" href="#ponuda">Zatraži ponudu</a></nav>',
       f'<nav aria-label="Glavna navigacija"><span class="has-mega"><button type="button" aria-expanded="false" aria-controls="mega">Osiguranja</button></span><a href="{pref}#kako">Kako radi</a><a href="{pref}#savjetnik">Savjetnik</a><a href="{pref}#faq">Pitanja</a><a class="btn" href="{pref}#ponuda">Zatraži ponudu</a></nav>')
    h = h.replace('href="/" aria-label',f'href="{pref or "./"}" aria-label')
    h = h.replace('</header>','</header>',1)
    # mega mora biti unutar header-a
    return h.replace('</div></header>','</div>'+mega(pref)+'</header>',1)

def sub_page(slug, d):
    s = MAIN_S; canon = CFG["domains"]["main"]; url = f"{canon}/{slug}/"
    pref = "../"
    body = main_header(s, pref).replace('href="img/','href="../img/')
    body += f'''<section class="hero"><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="../">Početna</a> › <a href="../#osiguranja">Osiguranja</a> › {e(d["menu"])}</nav></div><div class="wrap hero-grid" style="margin-top:14px"><div>
<span class="eyebrow">{e(d["group"])}</span><h1>{e(d["h1"])}</h1><p class="lead">{e(d["lead"])}</p>
<div class="cta-row"><a class="btn" href="#ponuda">Zatraži ponudu</a><a class="btn ghost" href="tel:{CFG['phone_tel']}">📞 {e(CFG['phone_display'])}</a></div></div>
{form(s,SUBSET[slug])}</div></section>
<section class="alt"><div class="wrap two"><div class="prose"><h2>Što osiguranje obično pokriva</h2><ul>{"".join(f"<li>{e(x)}</li>" for x in d["cover"])}</ul>
<h2>Što utječe na cijenu</h2><ul>{"".join(f"<li>{e(x)}</li>" for x in d["factors"])}</ul>
<h2>Savjeti prije ugovaranja</h2><ul>{"".join(f"<li>{e(x)}</li>" for x in d["tips"])}</ul>
<p class="note">Opće informacije, ne ponuda. Konkretna pokrića, isključenja i cijene određuju se ugovorom s odabranim društvom za osiguranje.</p></div>
<div><div class="panel"><h3>Kako do ponude</h3><ol style="padding-left:20px;color:var(--ink2)"><li>Pošaljite upit ili nas nazovite.</li><li>Prikupimo osnovne podatke.</li><li>Pripremimo ponudu i objasnimo je jednostavnim jezikom.</li></ol><p style="color:var(--ink2);margin:0">Savjetovanje je za vas bez naknade.</p></div></div></div></section>
<section id="faq"><div class="wrap" style="max-width:820px"><div class="sec-head"><h2>Česta pitanja: {e(d["menu"].lower())}</h2></div>{faq_html(d["faqs"])}</div></section>
<section class="alt"><div class="wrap"><div class="sec-head"><h2>Možda će vas zanimati i</h2></div><div class="mini">{"".join(f'<a class="card" href="../{k}/"><div class="ic" aria-hidden="true">{v["ic"]}</div><h3>{e(v["menu"])}</h3><p>{e(v["sub"])}</p></a>' for k,v in list(SUBS.items()) if k!=slug)[:4000]}</div></div></section>
'''
    body += main_footer(s,"../")
    head_ = head(s,d["title"],d["desc"],canon+"/"+slug,d["kw"],d["h1"]).replace("img/favicon.svg","../img/favicon.svg").replace(f'{canon}/{slug}/img/og.png',f'{canon}/img/og.png')
    org = {"@type":["InsuranceAgency","LocalBusiness"],"@id":canon+"/#org","name":s["name"],"url":canon+"/","telephone":CFG["phone_tel"],"email":CFG["email"],"address":{"@type":"PostalAddress","streetAddress":CFG["street"],"addressLocality":CFG["city"],"postalCode":CFG["postal"],"addressCountry":"HR"}}
    graph=[org,{"@type":"WebPage","@id":url+"#page","url":url,"name":d["title"],"description":d["desc"],"inLanguage":"hr-HR","isPartOf":{"@id":canon+"/#web"},"dateModified":TODAY},
      {"@type":"Service","name":d["menu"],"serviceType":d["menu"],"provider":{"@id":canon+"/#org"},"areaServed":{"@type":"Country","name":"Hrvatska"},"description":d["desc"]},
      {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Početna","item":canon+"/"},{"@type":"ListItem","position":2,"name":"Osiguranja","item":canon+"/#osiguranja"},{"@type":"ListItem","position":3,"name":d["menu"],"item":url}]},
      {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in d["faqs"]]}]
    head_ += '<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@graph":graph},ensure_ascii=False)+'</script>\n</head>\n'
    os.makedirs(os.path.join(OUT,"main",slug),exist_ok=True)
    open(os.path.join(OUT,"main",slug,"index.html"),"w",encoding="utf-8").write(head_.replace("</style>",MEGA_CSS+"</style>",1)+body)

def main_footer(s, pref):
    f = footer(s, CFG["domains"]["main"], "")
    links = "".join(f'<a href="{pref}{k}/">{e(v["menu"])}</a><br>' for k,v in SUBS.items())
    f = f.replace('<h3>Na stranici</h3><p></p>',f'<h3>Usluge</h3><p>{links}</p>')
    f = f.replace('Pon–Pet 9–17 h','Pon–Pet 9–17 h')
    return f.replace('src="js/wizard.js"','src="'+pref+'js/wizard.js"').replace("</body>",MEGA_JS+"</body>")

MAIN_S = None
