# Objava stranica – korak po korak

## 0. Prije svega
- [ ] `src/config.json` ima prave podatke, `python3 provjera.py` ispisuje "Nema problema."
- [ ] Obrt je upisan (OIB postoji) – potreban je za ugovor s registrarom, fakture i podatke u podnožju.
- [ ] Pravni tekst u podnožju pregledao je pravnik ili si ga provjerio s Hanfom (vidi dokument 02).

## 1. Registracija domena (faza 1: dvije .com domene)
Paid .hr domene su skupe (kod registrara oko 90–260 € godišnje, vidi dokument 03), pa za ljubimce i dronove koristimo **.com**:
- **osiguranje-kucnih-ljubimaca.com** i **osiguranje-drona.com** (slobodne 16.12.2026., provjereno na whois.com).
- Registrar: **Cloudflare Registrar** (cijena po trošku, bez poskupljenja kod produljenja, oko 10–11 USD/god po .com domeni) ili Porkbun. Ako koristiš Cloudflare Pages za hosting, sve ti je na jednom mjestu.
- Pri kupnji: WHOIS privatnost (besplatna), automatsko produljenje uključeno, vlasnik = tvoj obrt. Ne kupuj preko whois.com (preskuplje: 14,48 USD).
- Opcija za kasnije: .eu domene (oko 6 USD/god) ili .hr kad posao zaradi.
- Prvu godinu možeš dobiti jeftinije kod nekih registrara (npr. Hostinger 2,99 € za prvu godinu), ali produljenje je tamo oko 17 €/god. Gledaj cijenu produljenja, ne prve godine.

## 2. Hosting (preporuka: Cloudflare Pages, besplatno)
Stranice su statične, pa ne treba WordPress ni server. Svaka domena = jedan zasebni "projekt" iz istog repozitorija:

| Projekt | Root/Output directory | Build command |
|---|---|---|
| osiguranje-kucnih-ljubimaca.com | `sites/ljubimci` | (prazno) |
| osiguranje-drona.com | `sites/dronovi` | (prazno) |
| *(kasnije)* svijetosiguranja, satovi, romobili, apartmani | `sites/main`, `sites/satovi`, `sites/romobili`, `sites/apartmani` | (prazno) |

1. Cloudflare › Workers & Pages › Create › Pages › Connect to Git › odaberi repozitorij.
2. Za svaki projekt upiši "Build output directory" iz tablice (build command ostavi prazno).
3. Nakon svakog `git push` stranica se sama ažurira.
4. Alternative: Netlify (isto: "Publish directory"), ili klasični hosting (uploadaj sadržaj mape `sites/<ime>` u `public_html`; `.htaccess` već forsira HTTPS). GitHub Pages poslužuje jednu stranicu po repozitoriju, pa je nezgodan za monorepo.

## 3. DNS i HTTPS
1. U Cloudflare projektu › Custom domains › dodaj `www.<domena>` (canonical u stranicama je **www**) i `<domena>` (apex).
2. Najjednostavnije: kod registrara postavi **nameservere na Cloudflare** (`.hr` to podržava); Cloudflare tada sam dodaje DNS zapise i SSL.
3. Postavi preusmjeravanje (301) s apex domene na www (Cloudflare › Rules › Redirect Rules).
4. Provjeri da https radi i da `http://` preusmjerava na `https://`.

## 4. Obrazac/obavijest o pokretanju
U informativnom načinu upitnik na kraju daje opće smjernice, a kontakt se ostavlja **samo ako posjetitelj želi obavijest o pokretanju usluge** (uz privolu). Odgovori iz upitnika se ne šalju.
- Bez ičega: radi preko `mailto:` (otvara posjetiteljev mail program) – dovoljno za test.
- Za pravi prijem upiši u `config.json › form_endpoint` adresu servisa (npr. Formspree, Getform) ili vlastiti endpoint, ponovno generiraj i push. Servis mora biti GDPR-usklađen (EU poslužitelji/DPA).
- Kontakte čuvaj samo dok traje svrha (obavijest o pokretanju) i obriši na zahtjev.

## 5. Google i analitika
1. Search Console: za **svaku domenu** dodaj "Domain property" i potvrdi preko DNS TXT zapisa (ne treba kolačiće). Pošalji `https://www.<domena>/sitemap.xml`.
2. Bing Webmaster Tools: uvezi iz Search Consolea.
3. Analitika: stranice sada **ne koriste kolačiće ni praćenje**. Ako dodaš Google Analytics, treba kolačić-banner i privola (ePrivacy/GDPR). Jednostavnije: cookieless analitika (Cloudflare Web Analytics ili Plausible).
4. Ne postavljaj poveznice s jedne od ovih stranica na drugu.

## 6. Kontrola nakon objave
- [ ] Svih 6 domena otvara https, bez upozorenja
- [ ] Traka "Samo informativno" vidi se na vrhu svake stranice (i na mobitelu)
- [ ] Podnožje: točan naziv obrta, adresa, OIB, e-pošta
- [ ] Upitnik radi do kraja na mobitelu
- [ ] Telefon i e-pošta ispravni (klik na broj zove)
- [ ] `robots.txt` i `sitemap.xml` otvaraju se na svakoj domeni
- [ ] PageSpeed Insights (mobitel) > 90 na glavnoj i jednoj niši
- [ ] Nema google "ne-sigurno" upozorenja, nema mixed content

## 7. Ažuriranje sadržaja
Uredi tekst u `src/niche2.py` (niše) ili `src/v2.py` (glavna), pokreni generator, provjeri u pregledniku, `git commit` + `git push`.
