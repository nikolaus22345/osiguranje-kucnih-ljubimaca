# -*- coding: utf-8 -*-
"""Dodaje Semrush volumene i provjeru domena u keyword-research.xlsx (izvor: Semrush Bulk Analysis, baza Hrvatska, 16.12.2026.)."""
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment

VOL = {  # ključna riječ: (mjesečni volumen HR, KD ili None)
 "osiguranje": (12100, 53), "zdravstveno osiguranje": (8100, 27), "putno osiguranje": (3600, 23), "auto osiguranje": (2400, 27),
 "osiguranje plovila": (2400, 15), "osiguranje vozila": (1900, 31), "kasko osiguranje": (1600, 22), "životno osiguranje": (1300, 28),
 "osiguranje automobila": (590, None), "osiguranje kuće": (390, 22), "osiguranje stana": (260, None), "osiguranje od nezgode": (110, None),
 "zastupnik u osiguranju": (30, None), "online osiguranje": (10, None), "usporedba osiguranja": (10, None), "osiguranje obrta": (0, None),
 "osiguranje za psa": (210, None), "osiguranje kućnih ljubimaca": (170, None), "osiguranje kućnog ljubimca": (140, None),
 "osiguranje za kućne ljubimce": (140, None), "osiguranje psa": (110, None), "osiguranje za pse": (90, None), "osiguranje ljubimaca": (30, None),
 "osiguranje pasa": (20, None), "osiguranje životinja": (20, None), "osiguranje za mačke": (0, None),
 "osiguranje drona": (210, None), "osiguranje dronova": (20, None), "osiguranje za dron": (20, None), "dron osiguranje": (20, None), "osiguranje dron": (0, None),
 "osiguranje brodice": (140, None), "obvezno osiguranje brodice": (20, None), "obvezno osiguranje plovila": (20, None), "osiguranje broda": (20, None),
 "osiguranje čamca": (10, None), "osiguranje barke": (0, None),
 "osiguranje bicikla": (110, None),
 "osiguranje apartmana": (90, None), "osiguranje vikendice": (20, None), "osiguranje iznajmljivača": (0, None),
 "osiguranje od otkazivanja putovanja": (10, None), "osiguranje putnika": (20, None),
}
NODATA = ["osiguranje mačaka", "osiguranje za mačku", "osiguranje za ljubimce", "veterinarsko osiguranje", "osiguranje odgovornosti vlasnika psa",
          "osiguranje e-romobila", "osiguranje električnog romobila", "osiguranje romobila", "obvezno osiguranje romobila", "osiguranje e-bicikla",
          "osiguranje za romobil", "osiguranje električnih romobila", "osiguranje satova", "osiguranje sata", "osiguranje za satove", "osiguranje luksuznih satova",
          "osiguranje apartmana za iznajmljivanje", "osiguranje turističkog smještaja", "osiguranje za iznajmljivanje", "osiguranje jedrilice", "osiguranje jahte",
          "osiguranje jet ski", "obvezno osiguranje drona"]

DOM = [  # domena, stanje na domene.hr 16.12.2026., napomena
 ("svijetosiguranja.hr", "slobodna", "Glavna stranica – brend"),
 ("svijet-osiguranja.hr", "slobodna", "Alternativa s crticom"),
 ("osiguranje-kucnih-ljubimaca.hr", "slobodna", "Ljubimci – preporuka (170/mj. + 140 + 140 srodnih izraza)"),
 ("osiguranjekucnihljubimaca.hr", "slobodna", "Ljubimci – bez crtica (opcija)"),
 ("osiguranje-ljubimaca.hr", "slobodna", "Ljubimci – kraća opcija"),
 ("osiguranje-za-psa.hr", "slobodna", "Samo psi, ali najtraženiji izraz (210/mj.) – opcionalno kao drugi domen"),
 ("osiguranje-psa.hr", "slobodna", "Psi (110/mj.)"),
 ("osiguranje-za-pse.hr", "slobodna", "Psi (90/mj.)"),
 ("osiguranje-pasa.hr", "slobodna", "Psi (20/mj.)"),
 ("osiguranje-za-kucne-ljubimce.hr", "slobodna", "Ljubimci (140/mj.)"),
 ("osiguranje-kucnog-ljubimca.hr", "slobodna", "Ljubimci (140/mj.)"),
 ("osiguranje-drona.hr", "slobodna", "Dronovi – preporuka (210/mj. naspram 20 za 'dronova')"),
 ("osiguranje-dronova.hr", "slobodna", "Dronovi – prvotni plan (20/mj.)"),
 ("osiguranjedrona.hr", "ZAUZETA", "SEMEL PRO SEMPER d.o.o. (Klenovnik)"),
 ("osiguranje-satova.hr", "slobodna", "Satovi – nema Semrush podataka"),
 ("osiguranje-sata.hr", "slobodna", "Satovi – opcija"),
 ("osiguranje-e-romobila.hr", "slobodna", "Romobili – nema Semrush podataka"),
 ("osiguranje-romobila.hr", "slobodna", "Romobili – šira opcija (e-romobili + romobili)"),
 ("osiguranje-elektricnog-romobila.hr", "slobodna", "Romobili – dulja opcija"),
 ("osiguranje-bicikla.hr", "slobodna", "Bicikli (110/mj.)"),
 ("osiguranje-apartmana.hr", "slobodna", "Apartmani (90/mj.)"),
 ("osiguranjeapartmana.hr", "slobodna", "Apartmani – bez crtice (opcija)"),
 ("osiguranje-plovila.hr", "slobodna", "NOVA NIŠA: plovila (2.400/mj., KD 15)"),
 ("osiguranjeplovila.hr", "slobodna", "Plovila – bez crtice"),
 ("osiguranje-brodice.hr", "slobodna", "Plovila – brodice (140/mj.)"),
 ("osiguranje-vozila.hr", "slobodna", "Vozila (1.900/mj.) – za glavnu/auto temu"),
]

wb = load_workbook("keyword-research.xlsx")
ws = wb["Keyword research"]
hdr_font = Font(name="Calibri", bold=True, color="FFFFFF"); hdr_fill = PatternFill("solid", fgColor="0E8F83")
col = ws.max_column + 1
ws.cell(1, col, "Semrush vol. HR (mj.)"); ws.cell(1, col).font = hdr_font; ws.cell(1, col).fill = hdr_fill
ws.column_dimensions[ws.cell(1, col).column_letter].width = 22
matched = 0
for r in range(2, ws.max_row + 1):
    k = (ws.cell(r, 3).value or "").strip().lower()
    if k in VOL:
        ws.cell(r, col, VOL[k][0]); ws.cell(r, col).number_format = "#,##0"; matched += 1
    elif k in NODATA:
        ws.cell(r, col, "nema podataka")
ws.auto_filter.ref = ws.dimensions

sv = wb.create_sheet("Semrush volumeni (HR)", 1)
sv.append(["Ključna riječ", "Mj. volumen (Hrvatska)", "KD % (ako je dostupan)", "Napomena"])
for c in sv[1]: c.font = hdr_font; c.fill = hdr_fill
for k, (v, kd) in sorted(VOL.items(), key=lambda x: -x[1][0]):
    sv.append([k, v, kd, ""])
for k in NODATA: sv.append([k, "nema podataka", None, "Semrush nema zapis – vjerojatno vrlo mali volumen (nije nužno 0)"])
for row in sv.iter_rows(min_row=2):
    row[1].number_format = "#,##0"
sv.append([]); sv.append(["Izvor: Semrush > Keyword Overview > Bulk Analysis, baza Hrvatska, 16.12.2026. Volumeni su okvirni mjesečni prosjeci."])
sv.append(["Prazno/'nema podataka' znači da Semrush nema zapis (ispod praga) – ne mora značiti 0. Za sitne niše provjeri i Google Keyword Planner."])
for c, w in zip("ABCD", [42, 24, 22, 60]): sv.column_dimensions[c].width = w
sv.freeze_panes = "A2"

dm = wb.create_sheet("Domene (.hr)", 2)
dm.append(["Domena", "Stanje 16.12.2026.", "Napomena"])
for c in dm[1]: c.font = hdr_font; c.fill = hdr_fill
for d in DOM: dm.append(list(d))
for row in dm.iter_rows(min_row=2):
    if row[1].value == "ZAUZETA": row[1].font = Font(name="Calibri", bold=True, color="B42318")
dm.append([]); dm.append(["Izvor: službeni .hr registar (domene.hr > Provjeri dostupnost), 16.12.2026. Slobodna domena može biti registrirana do trenutka tvoje narudžbe – provjeri opet kod registrara."])
for c, w in zip("ABC", [38, 22, 78]): dm.column_dimensions[c].width = w
dm.freeze_panes = "A2"

nt = wb["Napomene"]
nt.append(["AŽURIRANO 16.12.2026.: dodani su mjesečni volumeni iz Semrusha (list 'Semrush volumeni (HR)', zadnji stupac na prvom listu) i provjera .hr domena (list 'Domene (.hr)')."])
wb.save("keyword-research.xlsx")
print("matched", matched)
