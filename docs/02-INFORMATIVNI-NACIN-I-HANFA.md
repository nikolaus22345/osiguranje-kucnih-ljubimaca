# Informativni način: što stranice smiju reći dok nema upisa u registar Hanfa

> Nisam pravnik. Ovo je radna podloga, ne pravni savjet. Koliko mi je poznato, Zakon o distribuciji osiguranja dopušta zastupanje i posredovanje u osiguranju samo osobama upisanima u registar koji vodi Hanfa. Prije objave pitaj Hanfu (hanfa.hr) ili pravnika je li tekst na stranicama u redu, osobito pitanje prikupljanja kontakata.

## Što sam napravio na svih 6 stranica (`"mode": "info"`)
1. **Žuta traka na vrhu svake stranice:** "Samo informativno. Ova stranica donosi opće informacije o osiguranju. Ne posredujemo u osiguranju, ne dajemo ponude ni savjete i ne sklapamo police – upis u registar Hanfa je u tijeku."
2. **Pravni podnožak:** izričito piše da je stranica isključivo informativna, da vlasnik nije upisan u registar, da do upisa ne posreduje, ne daje ponude, preporuke ni savjete, ne prima premiju i ne zastupa nijedno društvo; upućuje posjetitelja da provjeri prodavatelja u registru Hanfa; objašnjava GDPR (privola, opoziv).
3. **Nema "Zatraži ponudu":** svi gumbi, naslovi, meta opisi (Google rezultati) i FAQ zamijenjeni su informativnim ("Informativni upitnik", "Informativni vodič"). Izbrisane su tvrdnje "mi pripremimo ponudu", "javimo ti se s ponudom", "savjetovanje je besplatno", "naknadu plaća društvo (provizija)", "zastupanje u osiguranju za građane…".
4. **Upitnik je informativni:** pri vrhu piše da nije ponuda ni savjet; na kraju daje opće smjernice (na što paziti, provjeri registar Hanfa) umjesto slanja upita. **Odgovori se ne šalju nikome** (ostaju u pregledniku). Kontakt se ostavlja samo ako posjetitelj izričito odabere "obavijesti me kad usluga bude dostupna", uz privolu.
5. **Strukturirani podaci (Google):** umjesto `InsuranceAgency` stranice se označavaju kao `Organization`.
6. Glavna stranica: "Za tebe je besplatno… provizija" zamijenjeno s "Informativno i besplatno. Ova stranica ne prodaje osiguranja, ne posreduje i ništa ne naplaćuje."

Prekidač: `src/config.json › "mode": "info" | "live"` (vidi README).

## Što još ti moraš odlučiti/provjeriti
- **Naziv obrta.** U `config.json` privremeno piše "Obrt za zastupanje u osiguranju (u osnivanju)". Upiši stvarni naziv obrta. Ako naziv ili djelatnost sadrže "zastupanje/posredovanje u osiguranju", pitaj Hanfu smije li se to isticati prije upisa.
- **Obavijest o pokretanju (kontakt-obrazac).** Najkonzervativnije je potpuno ga ukloniti; pitaj Hanfu/pravnika. Ako ga ostaviš: privola, svrha samo obavijest, brisanje na zahtjev. U kodu: u `src/wizard2.py` funkcija `infoEnd` (blok `wz-notify`).
- **Telefon "Nazovi".** Dok nema licence, na pozive treba odgovarati samo općenito. Ako želiš, ukloni plutajući gumb "Nazovi" u `footer2` (`src/v2.py`).
- **Spominjanje društava za osiguranje.** Stranice ne preporučuju niti uspoređuju konkretna društva ili proizvode, i tako treba ostati.
- **Provizije/uputnice.** Ako bi ikad primao naknadu za preusmjeravanje posjetitelja društvu za osiguranje, to može biti posredovanje: prije toga pitaj Hanfu.
- **Činjenice u tekstu.** Pravila za dronove (HACZ, Uredba (EZ) 785/2004) i romobile se mijenjaju; provjeri prije objave i povremeno kasnije. Za dronove sam tekst uskladio s HACZ-ovim materijalom (obveza osiguranja od odgovornosti po Uredbi 785/2004 za operatore u otvorenoj i specifičnoj kategoriji, minimalno 750.000 SDR za treće osobe, iznimka modeli do 20 kg za rekreaciju i sport), ali je izvor bez datuma pa ga provjeri na ccaa.hr.

## Kad dobiješ upis (`"mode": "live"`)
1. Upiši `hanfa` u `config.json` (npr. "upis u registar zastupnika u osiguranju Hanfa, br. …").
2. Preradi tekst u podnožju (`src/build.py` / `legal_html` u `src/v2.py`) prema stvarnom statusu: zastupnik ili posrednik, društva s kojima surađuješ, način naknade (obveza informiranja klijenta), pritužbe i izvansudsko rješavanje.
3. `"mode": "live"` → `python3 v2.py main && python3 niche2.py && python3 provjera.py` → push.
4. Tada upitnik ponovno šalje upite (treba `form_endpoint`), a tekstovi "Zatraži ponudu" se vraćaju.
5. Za svaku nišu potvrdi da imaš društvo koje stvarno nudi taj proizvod (satovi, dronovi, e-romobili, apartmani su specifični) – inače ne obećavaj ponudu.

## Zašto ovo ima smisla i za SEO
Informativni sadržaj s jasnim vodičima i FAQ-om gradi autoritet i promet i prije licence. Kad dobiješ upis, stranice već imaju povijest indeksiranja i povratne veze, a prebacuješ samo prekidač.
