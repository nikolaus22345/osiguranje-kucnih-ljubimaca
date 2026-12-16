# -*- coding: utf-8 -*-
"""Provjera prije objave:  python3 provjera.py
Javlja što je još privremeno (placeholder) i koji su linkovi/podaci neispravni. Izlaz 1 = nešto treba ispraviti."""
import glob, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SITES = os.path.join(HERE, "..", "sites")
cfg = json.load(open(os.path.join(HERE, "config.json"), encoding="utf-8"))
problems, notes = [], []

for key, label, ph in [("phone_display", "telefon", "000 0000"), ("email", "e-pošta", "example.hr"), ("legal_name", "naziv obrta", "u osnivanju"), ("oib", "OIB", "u postupku")]:
    if key in ("phone_display", "email") and not cfg.get("show_contact", True):
        continue  # kontakt se ne prikazuje, pa placeholder nije problem
    if ph in str(cfg.get(key, "")):
        problems.append(f"config.json › {key} ({label}) je još privremen: {cfg.get(key)!r}")
if not cfg.get("form_endpoint"):
    notes.append("config.json › form_endpoint je prazan: obavijest o pokretanju usluge šalje se preko mailto: (otvara mail program posjetitelja). Za pravi prijem postavi Formspree/Getform/vlastiti endpoint.")
if cfg.get("mode", "info") == "info":
    notes.append('config.json › mode = "info": stranice su informativne (traka, pravni podnožak, bez "zatraži ponudu"). Nakon upisa u registar Hanfa postavi "live".')
else:
    notes.append('config.json › mode = "live": prodajni tekst je uključen. Provjeri da si upisan u registar Hanfa i da su podaci u podnožju točni.')

aktivne = cfg.get("aktivne_stranice") or list(cfg["domains"].keys())
notes.append("Provjeravaju se samo stranice iz config.json › aktivne_stranice: " + ", ".join(aktivne))
files = [f for k in aktivne for f in glob.glob(os.path.join(SITES, k, "**", "index.html"), recursive=True)]
for f in sorted(files):
    t = open(f, encoding="utf-8").read()
    rel = os.path.relpath(f, SITES)
    if "example.hr" in t or "000 0000" in t:
        problems.append(f"{rel}: u stranici su još privremeni kontakt podaci")
    pravna = 'content="noindex,follow"' in t  # politika privatnosti / kolačići
    for tag in ("<title>", 'rel="canonical"', 'name="description"') + (() if pravna else ("application/ld+json",)):
        if tag not in t:
            problems.append(f"{rel}: nedostaje {tag}")
    if cfg.get("mode", "info") == "info" and "infobar" not in t and not pravna:
        problems.append(f"{rel}: nema trake 'Samo informativno' (pokreni generator ponovno)")
    if re.search(r"Zatraži ponudu|Zatražite ponudu", t) and cfg.get("mode", "info") == "info":
        problems.append(f"{rel}: u informativnom načinu ostalo je 'Zatraži ponudu'")

# nema međusobnog povezivanja niša
doms = {k: re.sub(r"^https?://(www\.)?", "", v) for k, v in cfg["domains"].items()}
for key, d in doms.items():
    if key not in aktivne: continue
    folder = os.path.join(SITES, key)
    for f in glob.glob(os.path.join(folder, "**", "*.html"), recursive=True):
        t = open(f, encoding="utf-8").read()
        for other, od in doms.items():
            if other != key and od in t:
                problems.append(f"{os.path.relpath(f, SITES)}: sadrži domenu druge stranice ({od}) – stranice se ne smiju spominjati/linkati")

print("PROBLEMI (ispravi prije objave):" if problems else "Nema problema.")
for p in problems: print("  ✗", p)
print("NAPOMENE:")
for n in notes: print("  •", n)
sys.exit(1 if problems else 0)
