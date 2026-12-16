# Model, tajming i upute – web stranice za osiguranja

## Model (1 glavna + 5 nišnih)
- **Glavna** (svijetosiguranja.hr – radni naziv): širok upit "osiguranje + vrsta + Zagreb", lokalni SEO, 18 vrsta osiguranja, FAQ.
- **Niše** (exact-match domene, samostalne, bez međusobnih poveznica):
  osiguranje-drona.hr · osiguranje-kucnih-ljubimaca.hr · osiguranje-satova.hr · osiguranje-e-romobila.hr · osiguranje-apartmana.hr
  (zašto ove: slaba konkurencija i jasna namjera kupnje; apartmani i e-romobili imaju sezonski/regulatorni poticaj). Rezervne niše: vidi xlsx.
- Svaka stranica: jedan H1, title ≤ 65 znakova, meta ≤ 160, canonical, hreflang hr-HR, Open Graph/Twitter, JSON-LD (InsuranceAgency, WebSite, WebPage, BreadcrumbList, FAQPage), alt na svim slikama, sitemap.xml, robots.txt, .htaccess (HTTPS + cache).
- Pravne napomene na dnu svake stranice (status distribucije, Hanfa, GDPR). Nisu navedene cijene ni obećanja pokrića.

## Tajming (od 27. 11. 2026.)
| Tjedan | Zadatak |
|---|---|
| 1 | Potvrditi podatke (telefon, e-pošta, naziv obrta, grad), kupiti 6 domena, završiti registraciju obrta |
| 1–2 | Upis kod Hanfe kao zastupnik, ugovori s društvima za osiguranje; potvrda koji se nišni proizvodi mogu nuditi |
| 2 | Postaviti stranice na hosting (SSL), Google Search Console + Analytics, slanje sitemapa |
| 2–3 | Google Business Profile (adresa Poranovska cesta 81a) za glavnu stranicu |
| 3–8 | 2 članka mjesečno po stranici (vodiči), lokalni upisi, backlinkovi (poslovni imenici, partneri) |
| 8–12 | Mjerenje pozicija, pojačati stranice koje su na pozicijama 8–20 |
Realno: za slabu konkurenciju niša TOP 10 je moguć u 2–4 mjeseca; za "osiguranje"/"auto osiguranje" treba 9–18 mjeseci i backlinkovi. Prvo mjesto se ne može jamčiti.

## Što moram potvrditi prije objave
1. **Broj telefona** – nisam mogao pouzdano pronaći broj Zagreb Transfersa na webu. U config.json je placeholder +385 00 000 0000 – upišite pravi broj.
2. **Adresa/grad** – postavljeno "Poranovska cesta 81a, 10000 Zagreb"; potvrdite grad i poštanski broj.
3. **Naziv obrta, OIB, Hanfa** – tek kad su registrirani; do tada ne objavljivati javno (propisi o distribuciji osiguranja).
4. **Domena i e-pošta** – domene su prijedlozi, provjerite dostupnost.
5. Dostupnost proizvoda kod vaših osiguratelja (dronovi, satovi, ljubimci, e-romobili, apartmani).

## Promjena podataka
Uredite `config.json`, pokrenite `python3 build.py` – stranice se ponovno generiraju u mapi `sites/`.
