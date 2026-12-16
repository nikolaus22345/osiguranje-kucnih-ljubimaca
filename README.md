# Svijet osiguranja – 6 web stranica (informativni način)

Statične stranice (čisti HTML/CSS/JS, bez baze i bez servera) + generatori koji ih izrađuju.
**Faza 1: samo `ljubimci` i `dronovi`.** Ostale četiri stranice (`main`, `satovi`, `romobili`, `apartmani`) su gotove, ali se zasad ne objavljuju.
Stanje: **informativni način** – nema upisa u registar Hanfa, pa stranice ne prodaju i ne posreduju (vidi `docs/02-INFORMATIVNI-NACIN-I-HANFA.md`).

| Mapa u `sites/` | Domena (config.json) | Sadržaj |
|---|---|---|
| `main` | svijetosiguranja.hr (parkirano) | glavna stranica + 9 podstranica (auto, kasko, stan, kuća, život, putno, dopunsko zdravstveno, nezgoda, obrt) |
| `ljubimci` | **osiguranje-kucnih-ljubimaca.com** | kućni ljubimci (faza 1) |
| `dronovi` | **osiguranje-drona.com** | dronovi (faza 1) |
| `satovi` | osiguranje-satova.hr (parkirano) | satovi i nakit |
| `romobili` | osiguranje-e-romobila.hr (parkirano) | e-romobili i bicikli |
| `apartmani` | osiguranje-apartmana.hr (parkirano) | apartmani i kuće za odmor |

Stranice se **međusobno ne spominju niti linkaju** (provjerava `src/provjera.py`).

## Struktura repozitorija
```
sites/   gotove stranice – ovo se objavljuje (svaka mapa = jedna domena)
src/     generatori (Python 3) + config.json (svi podaci o obrtu) + fontovi
data/    keyword-research.xlsx (Semrush volumeni + provjera domena)
docs/    upute i dizajn-brief
```

## Što prvo napraviti (10 minuta)
1. **Otvori `src/config.json`** i upiši prave podatke: `legal_name` (točan naziv obrta kako je upisan), `oib`, `phone_display` + `phone_tel` (npr. `+38511234567`), `email`, `street/postal/city` ako se razlikuju. `hanfa` ostavi kako jest dok nema upisa.
2. Pokreni generatore:
   ```bash
   cd src
   python3 v2.py main      # glavna stranica + podstranice
   python3 niche2.py       # pet nišnih stranica
   python3 provjera.py     # javlja što je još privremeno (samo za stranice iz config.json › aktivne_stranice) – mora pisati "Nema problema."
   ```
   (Treba samo Python 3. Za OG sliku generator koristi Google Chrome ako je instaliran; ako nije, stare slike u `sites/*/img/og.png` ostaju.)
3. Git:
   ```bash
   git init -b main
   git add .
   git commit -m "Prva verzija – 6 stranica, informativni način"
   git remote add origin git@github.com:TVOJ-KORISNIK/svijet-osiguranja.git   # privatni repozitorij
   git push -u origin main
   ```
4. Objava i DNS: **`docs/01-OBJAVA-KORAK-PO-KORAK.md`**.

## Kad dobiješ upis u registar Hanfa
U `src/config.json` promijeni `"mode": "info"` u `"mode": "live"`, upiši `hanfa` (broj/datum upisa), ponovno pokreni generatore, provjeri tekst u podnožju s pravnikom i objavi. Vraćaju se "Zatraži ponudu" i upitnik koji šalje upit. Detalji u `docs/02-…`.

## Datoteke dokumentacije
- `docs/01-OBJAVA-KORAK-PO-KORAK.md` – domene, hosting, DNS, obrazac, Search Console, kontrolna lista
- `docs/02-INFORMATIVNI-NACIN-I-HANFA.md` – što stranice smiju/ne smiju reći bez licence, što je promijenjeno, što provjeriti
- `docs/03-DOMENE-I-KLJUCNE-RIJECI.md` – Semrush brojevi i preporuka domena
- `docs/DIZAJN-BRIEF.md`, `docs/PLAN-I-MODEL.md` – dizajn i poslovni model


## Stanje objave (16.12.2026.)
- Hosting: **Vercel**, jedan projekt po stranici. Za ljubimce: *Root Directory* = `sites/ljubimci`, Framework Preset = *Other*, build command prazan. `vercel.json` je u svakoj `sites/<stranica>/` mapi (generira ga `src/v2.py`).
- `config.json › show_contact: false` – stranice ne prikazuju telefon, e-poštu ni adresu (nema obrta/kontakata). Upitnik završava informativnim popisom; obrazac za obavijest pojavljuje se tek kad se u `form_endpoint` upiše adresa obrasca (Formspree, Web3Forms ili slično).
- Nakon izmjena u `src/` pokreni `python3 niche2.py ljubimci dronovi` i commitaj promijenjene datoteke iz `sites/`.
- **GDPR i kolačići:** `src/legalpages.py` generira `/politika-privatnosti/` i `/kolacici/` (noindex) za svaku nišnu stranicu; tekstovi se prilagođavaju stanju iz `config.json` (`show_contact`, `form_endpoint`, `analytics_ga4`). Dok `analytics_ga4` ostaje prazan, stranica ne postavlja kolačiće i baner se ne prikazuje. Upiši li se ID (npr. `G-XXXXXXXXXX`), pojavljuje se baner s jednako istaknutim gumbima „Prihvaćam / Odbijam“, a Google Analytics se učitava tek nakon prihvaćanja.
- Nakon upisa pravih podataka obrta (`legal_name`, `oib`, `street`, `email`, `show_contact: true`) ponovno generiraj stranice; politika privatnosti sama prikaže voditelja obrade.
