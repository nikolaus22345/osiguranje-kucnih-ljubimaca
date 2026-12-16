# -*- coding: utf-8 -*-
"""Politika privatnosti, politika kolačića i (uvjetni) baner za privolu.

Tekstovi se slažu prema stvarnom stanju iz config.json:
  show_contact   – objavljuje li stranica kontakt operatora (e-pošta, adresa, OIB)
  form_endpoint  – prikuplja li stranica kontakt podatke (obrazac za obavijest)
  analytics_ga4  – ID mjerenja (G-XXXXXXXXXX); prazno = nema analitike i nema banera
Kad se stanje promijeni, ponovno pokreni generator, a tekstovi se prilagode sami.
"""
import datetime, html

TODAY_HR = datetime.date.today().strftime("%d.%m.%Y.")


def _e(s):
    return html.escape(str(s), quote=True)


def has_form(cfg):
    return bool(cfg.get("form_endpoint"))


def has_analytics(cfg):
    return bool(cfg.get("analytics_ga4"))


def operator_html(cfg):
    if cfg.get("show_contact", True):
        return (f'{_e(cfg["legal_name"])}, {_e(cfg["street"])}, {_e(cfg["postal"])} {_e(cfg["city"])}, OIB: {_e(cfg["oib"])}, '
                f'e-pošta: <a href="mailto:{_e(cfg["email"])}">{_e(cfg["email"])}</a>.')
    return ('Operator ove stranice je obrt u osnivanju sa sjedištem u Zagrebu. Puni podaci (naziv, OIB, adresa i kontakt za zaštitu podataka) '
            'bit će objavljeni na ovoj stranici nakon upisa u obrtni registar.')


def rights_contact_html(cfg):
    if cfg.get("show_contact", True):
        return f'Zahtjev možeš poslati e-poštom na <a href="mailto:{_e(cfg["email"])}">{_e(cfg["email"])}</a>.'
    if has_form(cfg):
        return 'Zahtjev možeš poslati preko obrasca za obavijest na ovoj stranici, uz napomenu da je riječ o zahtjevu u vezi s osobnim podacima.'
    return ('Stranica trenutno ne prikuplja kontakt podatke posjetitelja, pa operator nema podataka koje bi mogao povezati s tobom, osim tehničkih zapisa koje vodi '
            'pružatelj hostinga (točka 2.1). Kontakt za zahtjeve bit će objavljen nakon upisa obrta.')


def privacy_html(cfg, site_name, domain):
    host = domain.replace("https://", "").replace("http://", "").rstrip("/")
    forms = has_form(cfg)
    ga = has_analytics(cfg)
    p = []
    p.append(f'<h1>Politika privatnosti</h1><p class="meta">Stranica: {_e(host)} · Zadnja izmjena: {TODAY_HR}</p>')
    p.append('<p>Ovdje je opisano koje osobne podatke obrađuje stranica ' + _e(site_name) + ', zašto, na kojoj pravnoj osnovi, koliko dugo i koja prava imaš. '
             'Pišemo je jednostavno i držimo se onoga što stranica doista radi.</p>')
    p.append('<h2>1. Tko je voditelj obrade</h2><p>' + operator_html(cfg) + '</p>')
    p.append('<p>Stranica je isključivo informativne naravi. Operator trenutno ne posreduje u sklapanju ugovora o osiguranju i ne daje ponude ni savjete o osiguranju.</p>')
    p.append('<h2>2. Koje podatke obrađujemo</h2>')
    p.append('<h3>2.1. Posjet stranici (tehnički zapisi)</h3><p>Kad otvoriš stranicu, poslužitelj na kojem je stranica objavljena automatski bilježi tehničke podatke: '
             'IP adresu, datum i vrijeme zahtjeva, adresu tražene stranice, podatke o pregledniku i uređaju te kod odgovora. '
             'Svrha je isporuka stranice, sigurnost i sprječavanje zlouporabe. Pravna osnova je legitimni interes (čl. 6. st. 1. t. f) Opće uredbe o zaštiti podataka, GDPR). '
             'Podatke za nas kao izvršitelj obrade vodi pružatelj hostinga Vercel Inc. (SAD). Prijenos u SAD temelji se na tome da je pružatelj certificiran u okviru EU-SAD Okvira za privatnost podataka '
             '(Data Privacy Framework) i na ugovoru o obradi podataka. Zapise pružatelj čuva prema vlastitim rokovima i oni nisu dostupni operatoru kao popis osoba.</p>')
    p.append('<h3>2.2. Upitnik na stranici</h3><p>Odgovori koje odabereš u upitniku ostaju u tvom pregledniku, ne šalju se nama ni trećima i ne spremaju se. '
             'Kad zatvoriš ili osvježiš stranicu, nestaju.</p>')
    if forms:
        p.append('<h3>2.3. Obavijest o pokretanju usluge</h3><p>Ako izričito odabereš obavijest, obrađujemo ime (neobavezno), e-adresu ili broj telefona i vrstu osiguranja koju si odabrao/la. '
                 'Svrha je jednokratna obavijest kad usluga bude dostupna. Pravna osnova je tvoja privola (čl. 6. st. 1. t. a GDPR) koju možeš opozvati u svakom trenutku; opoziv ne utječe na zakonitost obrade prije opoziva. '
                 'Podatke čuvamo do slanja obavijesti, najdulje 12 mjeseci, ili do opoziva privole, što god nastupi prije. '
                 'Obrazac prima i prosljeđuje pružatelj usluge obrazaca kao izvršitelj obrade; podaci se ne prodaju i ne dijele s društvima za osiguranje.</p>')
    else:
        p.append('<h3>2.3. Kontakt podaci</h3><p>Stranica trenutno ne prikuplja e-adrese, brojeve telefona ni druge kontakt podatke. '
                 'Kad se to promijeni (npr. obrazac za obavijest), ova politika bit će prije toga ažurirana.</p>')
    if ga:
        p.append('<h3>2.4. Mjerenje posjeta</h3><p>Uz tvoju privolu koristimo Google Analytics 4 (Google Ireland Limited / Google LLC) za statistiku posjeta. '
                 'Bez privole se ne učitava i ne postavlja nikakve kolačiće. Pojedinosti su u <a href="../kolacici/">Politici kolačića</a>. Pravna osnova je privola (čl. 6. st. 1. t. a GDPR).</p>')
    else:
        p.append('<h3>2.4. Analitika i oglašavanje</h3><p>Ne koristimo alate za analitiku, oglašavanje, praćenje ni ugrađene sadržaje trećih strana. Fontovi se učitavaju s ove iste domene.</p>')
    p.append('<h2>3. Primatelji podataka</h2><p>Podatke ne prodajemo. Primatelji su samo pružatelji usluga koje stranica koristi kao izvršitelje obrade (hosting' + (', obrazac' if forms else '') + (', analitika uz privolu' if ga else '') + '). '
             'Ne provodimo automatizirano odlučivanje ni profiliranje.</p>')
    p.append('<h2>4. Tvoja prava</h2><p>Imaš pravo na pristup podacima, ispravak, brisanje, ograničenje obrade, prenosivost podataka i prigovor na obradu temeljenu na legitimnom interesu, '
             'te pravo opozvati privolu u bilo kojem trenutku. ' + rights_contact_html(cfg) + ' Odgovaramo u roku od mjesec dana.</p>')
    p.append('<h2>5. Pritužba nadzornom tijelu</h2><p>Ako smatraš da se tvoji podaci obrađuju protivno propisima, možeš podnijeti pritužbu Agenciji za zaštitu osobnih podataka (AZOP), Selska cesta 136, 10000 Zagreb, '
             '<a href="https://azop.hr" rel="noopener">azop.hr</a>.</p>')
    p.append('<h2>6. Djeca</h2><p>Stranica nije namijenjena osobama mlađima od 16 godina i svjesno ne prikupljamo njihove podatke.</p>')
    p.append('<h2>7. Sigurnost</h2><p>Stranica se posluži isključivo preko šifrirane veze (HTTPS). Pristup podacima koje bismo čuvali ograničen je na operatora.</p>')
    p.append('<h2>8. Izmjene</h2><p>Politiku ažuriramo kad se promijeni način rada stranice. Datum zadnje izmjene uvijek je naveden na vrhu.</p>')
    return "".join(p)


def cookies_html(cfg, site_name, domain):
    host = domain.replace("https://", "").replace("http://", "").rstrip("/")
    ga = has_analytics(cfg)
    p = [f'<h1>Politika kolačića</h1><p class="meta">Stranica: {_e(host)} · Zadnja izmjena: {TODAY_HR}</p>']
    p.append('<h2>Što su kolačići</h2><p>Kolačići su male datoteke koje stranica sprema u tvom pregledniku. Prema Zakonu o elektroničkim komunikacijama, '
             'kolačići koji nisu nužni za rad stranice smiju se postavljati samo uz tvoju privolu.</p>')
    if not ga:
        p.append('<h2>Što koristi ova stranica</h2><p><strong>Stranica ne postavlja kolačiće</strong> i ne sprema podatke u tvom pregledniku (ni kolačiće, ni lokalnu pohranu). '
                 'Ne koristimo analitiku, oglašavanje ni ugrađene sadržaje trećih strana koji bi to činili, pa ti zato ne prikazujemo baner s pitanjem o privoli.</p>'
                 '<p>Ako ubuduće uvedemo mjerenje posjeta ili sličnu uslugu, prije toga ćemo ažurirati ovu politiku i tražiti tvoju privolu.</p>')
    else:
        p.append('<h2>Što koristi ova stranica</h2><h3>Nužno</h3><p>Pamtimo tvoj izbor o kolačićima (lokalna pohrana preglednika, ključ <code>cc_v1</code>, do 6 mjeseci). Bez toga bismo te pitali pri svakom posjetu. '
                 'Za to nije potrebna privola.</p>'
                 '<h3>Analitika (samo uz privolu)</h3><p>Google Analytics 4 mjeri koliko ljudi posjećuje stranicu i koje dijelove čitaju. Učitava se tek nakon što klikneš „Prihvaćam“.</p>'
                 '<div class="tbl-wrap"><table class="cmp"><thead><tr><th>Kolačić</th><th>Svrha</th><th>Trajanje</th></tr></thead><tbody>'
                 '<tr><td>_ga</td><td>razlikuje posjetitelje za statistiku</td><td>2 godine</td></tr>'
                 '<tr><td>_ga_&lt;ID&gt;</td><td>pamti stanje sesije</td><td>2 godine</td></tr></tbody></table></div>'
                 '<p>Podatke obrađuje Google Ireland Limited (uz mogući prijenos Google LLC, SAD). Detalji su u <a href="../politika-privatnosti/">Politici privatnosti</a>.</p>'
                 '<h2>Kako promijeniti izbor</h2><p>Klikni „Postavke kolačića“ u podnožju stranice i odaberi ponovno. Kolačiće možeš obrisati i u postavkama preglednika.</p>')
    p.append('<h2>Pitanja</h2><p>Sve o obradi osobnih podataka pročitaj u <a href="../politika-privatnosti/">Politici privatnosti</a>.</p>')
    return "".join(p)


LEGAL_CSS = """
.lg{padding:44px 0 72px}.lg .wrap{max-width:820px}.lg h1{font-size:clamp(1.9rem,4vw,2.6rem);margin-bottom:.2em}.lg .meta{color:var(--ink2);font-size:.92rem;margin-bottom:28px}
.lg h2{font-size:clamp(1.25rem,2.2vw,1.55rem);margin:1.8em 0 .5em}.lg h3{font-size:1.08rem;margin:1.3em 0 .3em}.lg p,.lg li{color:var(--ink2);line-height:1.7}
.lg a{color:var(--brand-d);text-underline-offset:3px}.lg code{background:var(--line);padding:1px 6px;border-radius:6px;font-size:.9em}
.lg .tbl-wrap{margin:14px 0}.lgb{display:inline-block;margin-bottom:22px;font-weight:700;text-decoration:none}
"""


CONSENT_CSS = """
#cc{position:fixed;left:16px;right:16px;bottom:16px;z-index:60;max-width:680px;margin:0 auto;background:#fff;color:#1c1c1c;border:2px solid var(--line,#ddd);border-radius:16px;padding:18px 20px;box-shadow:0 10px 40px rgba(0,0,0,.18);font:400 .95rem/1.55 var(--fb,system-ui,sans-serif)}
#cc p{margin:0 0 12px}#cc a{color:inherit;text-underline-offset:3px}#cc .cc-b{display:flex;gap:10px;flex-wrap:wrap}
#cc button{font:700 .98rem var(--fb,system-ui,sans-serif);padding:11px 20px;border-radius:999px;border:2px solid #1c1c1c;background:#fff;color:#1c1c1c;cursor:pointer;min-height:44px}
#cc button:hover{background:#1c1c1c;color:#fff}#cc button:focus-visible{outline:3px solid #1c1c1c;outline-offset:2px}
.cc-set{background:none;border:0;padding:0;color:inherit;font:inherit;text-decoration:underline;text-underline-offset:3px;cursor:pointer}
"""


def consent_js(ga_id, privacy_href, cookies_href):
    """Baner za privolu: dva jednako istaknuta gumba; GA4 se učitava tek nakon prihvaćanja."""
    return ("<style>" + CONSENT_CSS + "</style><script>(function(){var ID=" + repr(ga_id) + ",K='cc_v1',MAX=15552000000;"
            "function rd(){try{var o=JSON.parse(localStorage.getItem(K)||'null');if(o&&Date.now()-o.t<MAX)return o.v}catch(e){}return null}"
            "function wr(v){try{localStorage.setItem(K,JSON.stringify({v:v,t:Date.now()}))}catch(e){}}"
            "function load(){if(window.__ga)return;window.__ga=1;window.dataLayer=window.dataLayer||[];window.gtag=function(){dataLayer.push(arguments)};gtag('js',new Date());gtag('config',ID,{anonymize_ip:true});"
            "var s=document.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id='+ID;document.head.appendChild(s)}"
            "function close(){var b=document.getElementById('cc');if(b)b.remove()}"
            "function show(){close();var b=document.createElement('div');b.id='cc';b.setAttribute('role','dialog');b.setAttribute('aria-label','Kolačići');"
            "b.innerHTML='<p>Uz tvoju privolu koristimo analitiku (Google Analytics) da vidimo što je na stranici korisno. Bez privole ne postavljamo nikakve kolačiće. "
            "<a href=\"" + cookies_href + "\">Politika kolačića</a> · <a href=\"" + privacy_href + "\">Privatnost</a></p><div class=\"cc-b\"><button type=\"button\" data-v=\"granted\">Prihvaćam</button><button type=\"button\" data-v=\"denied\">Odbijam</button></div>';"
            "b.addEventListener('click',function(e){var v=e.target&&e.target.getAttribute&&e.target.getAttribute('data-v');if(!v)return;wr(v);close();if(v==='granted')load()});"
            "document.body.appendChild(b);var f=b.querySelector('button');if(f)f.focus({preventScroll:true})}"
            "var st=rd();if(st==='granted')load();else if(st!=='denied')show();"
            "document.addEventListener('click',function(e){var t=e.target;if(t&&t.closest&&t.closest('.cc-set')){e.preventDefault();show()}});"
            "})();</script>")


_VI = [("koja prava imaš", "koja prava imate"), ("Kad otvoriš", "Kad otvorite"), ("koje odabereš", "koje odaberete"), ("tvom pregledniku", "vašem pregledniku"),
       ("Kad zatvoriš ili osvježiš", "Kad zatvorite ili osvježite"), ("Ako izričito odabereš", "Ako izričito odaberete"), ("odabrao/la", "odabrali"),
       ("tvoja privola", "vaša privola"), ("koju možeš opozvati", "koju možete opozvati"), ("Imaš pravo", "Imate pravo"), ("možeš poslati", "možete poslati"),
       ("s tobom", "s vama"), ("Ako smatraš", "Ako smatrate"), ("tvoji podaci", "vaši podaci"), ("Uz tvoju privolu", "Uz vašu privolu"), ("tvoju privolu", "vašu privolu"),
       ("Klikni", "Kliknite"), ("klikneš", "kliknete"), ("odaberi ponovno", "odaberite ponovno"), ("možeš obrisati", "možete obrisati"), ("pročitaj", "pročitajte"),
       ("tvoj izbor", "vaš izbor"), ("pitali te", "pitali vas"), ("ne prikazujemo ti", "ne prikazujemo vam"), ("pa ti zato", "pa vam zato"), ("tvoje privole", "vaše privole"),
       ("tvoju", "vašu"), ("tvoj ", "vaš "), ("tvoje", "vaše"), ("tvom", "vašem"), ("tvoja", "vaša"), ("tvoji", "vaši"), ("možeš", "možete"), ("odabereš", "odaberete"),
       ("zahtjev možeš", "zahtjev možete"), ("Zahtjev možeš", "Zahtjev možete"), ("ti ", "vam ")]


def adapt(text, tone):
    """Tekstovi su pisani u 'ti' obliku; za 'vi' ton zamijeni oblike obraćanja."""
    if tone != "vi":
        return text
    for a, b in _VI[:-1]:
        text = text.replace(a, b)
    return text
