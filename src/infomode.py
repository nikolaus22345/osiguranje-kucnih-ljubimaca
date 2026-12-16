# -*- coding: utf-8 -*-
"""Informativni način rada (dok obrt nema upis u registar Hanfa).

Uključuje se s  "mode": "info"  u config.json (zadano). Kad dobiješ upis/licencu, stavi "mode": "live"
i ponovno pokreni generatore – vraća se prodajni tekst ("Zatraži ponudu") i upitnik šalje upit.

Što radi u "info" načinu:
  1. traka na vrhu svake stranice ("Samo informativno …")
  2. proširen pravni podnožak (nismo upisani u registar Hanfa, ne posredujemo, ne dajemo ponude/savjete)
  3. zamjenjuje prodajne formulacije ("zatraži ponudu", "javimo ti se s ponudom", "besplatno savjetovanje",
     "provizija" …) informativnim
  4. JSON-LD: umjesto InsuranceAgency stavlja Organization
  5. upitnik (wizard2.py) postaje informativni: na kraju daje opće smjernice, a kontakt ostavlja samo
     za obavijest o pokretanju usluge (izborno, s privolom); odgovori se NE šalju.
"""
import json, os, re, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
CFG = json.load(open(os.path.join(HERE, "config.json"), encoding="utf-8"))


def on():
    return CFG.get("mode", "info") == "info"


BANNER = ('<div class="infobar" role="note"><div class="wrap"><strong>Samo informativno.</strong> Ova stranica donosi opće informacije o osiguranju. '
          'Ne posredujemo u osiguranju, ne dajemo ponude ni savjete i ne sklapamo police – upis u registar Hanfa je u tijeku. <a href="#privatnost">Pravne informacije</a></div></div>\n')

CSS = """
.infobar{background:#FFF4D6;color:#5B4300;border-bottom:1px solid #F0D58A;font:600 .86rem/1.45 var(--fb,system-ui,sans-serif)}
.infobar .wrap{padding-top:9px;padding-bottom:9px}.infobar strong{font-weight:800}.infobar a{color:inherit;text-decoration:underline;white-space:nowrap}
.wz-note{margin:0 0 14px;padding:9px 12px;border-radius:12px;background:#FFF4D6;color:#5B4300;font-size:.84rem;font-weight:600}
.wz-ul{margin:0 0 14px;padding-left:20px;display:grid;gap:8px;color:var(--ink);font-size:.97rem}
.wz-notify{margin-top:22px;padding-top:18px;border-top:1px solid var(--line)}.wz-notify h3{margin:0 0 6px;font-size:1.05rem}
.wz-ghost{background:transparent;color:var(--brand-d);border:2px solid var(--brand);margin-top:6px}.wz-ghost:hover{background:var(--brand-l);transform:none}
"""

LEGAL_TI = ('<strong>Pravne informacije i status.</strong> {name}, {street}, {city}. OIB: {oib}. '
            '<strong>Ova je stranica isključivo informativne naravi.</strong> Vlasnik stranice trenutno nije upisan u registar zastupnika/posrednika u osiguranju '
            'koji vodi Hrvatska agencija za nadzor financijskih usluga (Hanfa); upis je u tijeku. Do upisa ne posredujemo u sklapanju ugovora o osiguranju, '
            'ne dajemo ponude, preporuke ni savjete o osiguranju, ne primamo uplate premije i ne zastupamo nijedno društvo za osiguranje. '
            'Sadržaj je opće naravi i ne predstavlja ponudu ni savjet; uvjeti, pokrića, isključenja i cijene ovise o odabranom društvu za osiguranje i utvrđuju se ugovorom o osiguranju. '
            'Prije sklapanja police provjeri je li prodavatelj upisan u registar Hanfa (hanfa.hr). '
            'Odgovori u upitniku ostaju u tvom pregledniku i ne šalju se nama. Ako izričito odabereš obavijest o pokretanju usluge, koristimo samo tvoj kontakt i samo u tu svrhu, '
            'na temelju tvoje privole koju možeš opozvati u svakom trenutku, u skladu s Uredbom (EU) 2016/679 (GDPR); pravo na pristup, ispravak i brisanje ostvaruješ e-poštom. '
            'Pitanja i pritužbe: {email}.<br>© {year} {name}')
LEGAL_VI = (LEGAL_TI.replace("provjeri je li", "provjerite je li").replace("tvom pregledniku", "vašem pregledniku").replace("odabereš", "odaberete")
            .replace("tvoj kontakt", "vaš kontakt").replace("tvoje privole koju možeš", "vaše privole koju možete").replace("ostvaruješ", "ostvarujete"))


LEGAL_NC_HEAD = ('<strong>Pravne informacije i status.</strong> Stranicu vodi obrt u osnivanju (Zagreb, Hrvatska); podaci o obrtu bit će objavljeni nakon upisa u obrtni registar. '
                 '<strong>Ova je stranica isključivo informativne naravi.</strong> Vlasnik stranice trenutno nije upisan u registar zastupnika/posrednika u osiguranju '
                 'koji vodi Hrvatska agencija za nadzor financijskih usluga (Hanfa); upis je u tijeku. Do upisa ne posredujemo u sklapanju ugovora o osiguranju, '
                 'ne dajemo ponude, preporuke ni savjete o osiguranju, ne primamo uplate premije i ne zastupamo nijedno društvo za osiguranje. '
                 'Sadržaj je opće naravi i ne predstavlja ponudu ni savjet; uvjeti, pokrića, isključenja i cijene ovise o odabranom društvu za osiguranje i utvrđuju se ugovorom o osiguranju. '
                 'Prije sklapanja police provjeri je li prodavatelj upisan u registar Hanfa (hanfa.hr). ')
LEGAL_NC_NODATA = 'Stranica ne prikuplja osobne podatke: odgovori u upitniku ostaju u tvom pregledniku i ne šalju se nama.<br>© {year}'
LEGAL_NC_DATA = ('Odgovori u upitniku ostaju u tvom pregledniku i ne šalju se nama. Ako izričito odabereš obavijest o pokretanju usluge, koristimo samo tvoj kontakt i samo u tu svrhu, '
                 'na temelju tvoje privole koju možeš opozvati u svakom trenutku, u skladu s Uredbom (EU) 2016/679 (GDPR); pravo na pristup, ispravak i brisanje ostvaruješ putem obrasca na ovoj stranici.<br>© {year}')


def _vi(t):
    return (t.replace("provjeri je li", "provjerite je li").replace("tvom pregledniku", "vašem pregledniku").replace("odabereš", "odaberete")
            .replace("tvoj kontakt", "vaš kontakt").replace("tvoje privole koju možeš", "vaše privole koju možete").replace("ostvaruješ", "ostvarujete"))


def legal(vi):
    if not CFG.get("show_contact", True):
        t = LEGAL_NC_HEAD + (LEGAL_NC_DATA if CFG.get("form_endpoint") else LEGAL_NC_NODATA)
        return (_vi(t) if vi else t).format(year=datetime.date.today().year)
    t = LEGAL_VI if vi else LEGAL_TI
    return t.format(name=CFG["legal_name"], street=CFG["street"], city=CFG["city"], oib=CFG["oib"], hanfa=CFG["hanfa"], email=CFG["email"], year=datetime.date.today().year)


# ---------- zamjene teksta (redoslijed je bitan: konkretno prije općenitog) ----------
EXACT = [
    # meta / naslovi
    ("Zatraži ponudu u dva minute – savjetovanje je za tebe besplatno.", "Informativni vodič i upitnik – bez ponuda i bez posredovanja."),
    ("Zatraži ponudu u dvije minute.", "Informativni upitnik traje dvije minute."),
    ("Zatraži ponudu za dvije minute", "Informativni upitnik za dvije minute"),
    ("Stručno savjetovanje i ponuda bez naknade.", "Informativni vodič."),
    ("Besplatna ponuda za iznajmljivače.", "Informativni vodič za iznajmljivače."),
    ("Besplatna ponuda.", "Informativni vodič."),
    ("Besplatno savjetovanje.", "Informativni vodič."),
    ("Savjetovanje i ponuda. Zatražite ponudu.", "Informativni vodič."),
    ("Dokumentacija, procjena vrijednosti i diskretna ponuda.", "Dokumentacija i procjena vrijednosti."),
    ("Provjeri tko plaća štetu i zatraži ponudu.", "Provjeri tko plaća štetu."),
    ("što utječe na cijenu i kako dobiti ponudu.", "što utječe na cijenu i na što paziti."),
    ("što pokriva i kako do ponude", "što pokriva i na što paziti"),
    ("Kako dobiti ponudu za auto osiguranje?", "Na što paziti kod auto osiguranja?"),
    ("Klikni na Auto osiguranje i odgovori na nekoliko pitanja o vozilu. Pripremit ćemo ponude s jasnim razlikama u pokriću i franšizi i javiti ti se e-poštom ili telefonom.",
     "Obvezno auto osiguranje nudi društvo za osiguranje, a ne ova stranica. Pri usporedbi gledaj pokriće, franšizu, bonus/malus i postupak prijave štete."),
    ("Kako dobiti ponudu?", "Na što paziti?"),
    ("Pošaljite podatke s prometne dozvole i OIB vlasnika. Pripremit ćemo ponude dostupnih društava bez obveze.",
     "Ponudu daje društvo za osiguranje ili ovlašteni zastupnik/posrednik; za nju su obično potrebni podaci iz prometne dozvole i OIB vlasnika."),
    ("Usporedite ponude prije isteka postojeće police.", "Usporedite ponude društava prije isteka postojeće police."),
    ("Nakon što pošaljete podatke, ponudu pripremamo isti radni dan.", "Rokove i uvjete ponude određuje društvo za osiguranje."),
    ("Zatraži ponudu za auto osiguranje.", "Informativni upitnik o auto osiguranju."),
    ("Zatraži ponudu za ljubimca", "Informativni upitnik o ljubimcu"),
    ("Zatraži ponudu za romobil", "Informativni upitnik o romobilu"),
    ("Zatraži ponudu za dron", "Informativni upitnik o dronu"),
    ("Zatražite ponudu za sat", "Informativni upitnik o satu"),
    ("Zatražite ponudu za apartman", "Informativni upitnik o apartmanu"),
    ("Zatraži poziv", "Pošalji pitanje e-poštom"),
    # glavna: hero i blokovi
    ("Auto, dom, život, zdravlje, putovanja i posao. Ti odabereš što trebaš, mi pripremimo ponudu i objasnimo je ljudskim jezikom – bez naknade za tebe.",
     "Auto, dom, život, zdravlje, putovanja i posao. Informativni vodiči koji objašnjavaju osiguranja ljudskim jezikom – da prije odluke znaš što pitati."),
    ("Savjet je besplatan", "Samo informativno"),
    ("Savjetovanje bez naknade", "Informacije bez naknade"),
    ("Odgovor isti radni dan", "Odgovori se ne šalju nikome"),
    ("Pomoć pri prijavi štete", "Vodič za prijavu štete"),
    ("Za svako osiguranje pitamo samo ono što je stvarno potrebno za ponudu.", "Za svako osiguranje pitamo samo ono što je stvarno potrebno da ti damo korisne smjernice."),
    ("Bez čekaonica, bez papirologije na početku.", "Bez registracije i bez davanja osobnih podataka."),
    ("Odaberi što osiguravaš", "Odaberi što te zanima"),
    ("Klikni na osiguranje i odgovori na nekoliko kratkih pitanja. Ne tražimo OIB.", "Klikni na osiguranje i odgovori na nekoliko kratkih pitanja. Ne tražimo OIB."),
    ("Mi pripremimo ponudu", "Dobiješ opće smjernice"),
    ("Pregledamo uvjete dostupnih društava i objasnimo razlike u pokriću i franšizi.", "Opći pregled na što paziti kod pokrića i franšize – informativno, bez ponude."),
    ("Lakše ti je razgovarati? Ostavi broj pa ćemo te nazvati i proći kroz ponudu zajedno.", "Imaš pitanje o stranici? Piši nam. Opće informacije rado dajemo, ali ne posredujemo u osiguranju."),
    ("naknade za tebe za savjetovanje i ponudu", "naknade za čitanje i upitnik"),
    ("odgovor na upit radnim danom", "bez davanja osobnih podataka"),
    ("kontakt za sva tvoja osiguranja", "mjesto za sve informacije o osiguranjima"),
    ("Za tebe je besplatno. Evo zašto.", "Informativno i besplatno."),
    ("Premija koju plaćaš određena je uvjetima društva za osiguranje i ista je kao da policu sklapaš izravno u njemu. Našu uslugu u pravilu plaća društvo za osiguranje u obliku provizije, a ti ne plaćaš ništa dodatno. O načinu naše naknade uvijek te obavijestimo prije ugovaranja.",
     "Ova stranica ne prodaje osiguranja, ne posreduje u njihovu sklapanju i ništa ne naplaćuje. Služi isključivo kao informativni vodič. Kad budemo upisani u registar Hanfa, na ovom ćemo mjestu jasno navesti što nudimo i kako se naplaćuje."),
    ("Što dobivaš", "Što ovdje nalaziš"),
    ("Pomoć pri odabiru pokrića i franšize", "Objašnjenja pokrića i franšize"),
    ("Objašnjenje isključenja prije potpisa", "Pitanja koja vrijedi postaviti prije potpisa"),
    ("Podršku pri prijavi i rješavanju štete", "Opći vodič kroz prijavu štete"),
    ("Podsjetnik prije isteka police", "Podsjetnik što provjeriti prije isteka police"),
    ("Mirno, korak po korak. Pomažemo ti kroz cijeli postupak.", "Mirno, korak po korak. Opći vodič kroz postupak."),
    ("Prijavi društvu za osiguranje u roku iz uvjeta police. Javi se nama ako trebaš pomoć.", "Prijavi društvu za osiguranje u roku iz uvjeta police."),
    ("Pomažemo oko dopune dokumentacije i komunikacije do isplate.", "Odgovaraj na zahtjeve društva za dopunom dokumentacije i čuvaj svu komunikaciju do isplate."),
    ("Kratki vodiči koji ti pomažu odlučiti prije nego što išta ugovoriš.", "Kratki vodiči koji ti pomažu da prije ugovaranja znaš što pitati."),
    ("Reći ćemo vam što vam stvarno treba, a što ne. Bez obveze.", "Informirajte se prije odluke. Bez obveze i bez davanja podataka."),
    ("Reći ćemo ti što ti stvarno treba, a što ne. Bez obveze.", "Informiraj se prije odluke. Bez obveze i bez davanja podataka."),
    ("Zastupanje u osiguranju za građane, obrte i tvrtke. Jedan kontakt za sva osiguranja – od auta i doma do života i poslovanja.",
     "Informativni vodič kroz osiguranja za građane, obrte i tvrtke – od auta i doma do života i poslovanja."),
    ("Cilj nam je jedan kontakt za životna i neživotna osiguranja – vozila, imovina, zdravlje, putovanja, odgovornost i poslovna osiguranja. Točan opseg ovisi o društvima s kojima surađujemo, a za sve što ne možemo ponuditi iskreno ćemo ti to reći.",
     "Cilj nam je jasno objasniti životna i neživotna osiguranja – vozila, imovina, zdravlje, putovanja, odgovornost i poslovna osiguranja. Za sada ne nudimo i ne posredujemo u osiguranjima."),
    ("Zastupnik nudi proizvode društava za osiguranje s kojima ima ugovor, dok posrednik radi za klijenta i nije vezan uz pojedino društvo. Točan status i popis društava koje zastupamo navest ćemo u podnožju stranice i u svakoj ponudi.",
     "Zastupnik nudi proizvode društava za osiguranje s kojima ima ugovor, dok posrednik radi za klijenta i nije vezan uz pojedino društvo. Mi trenutno nismo ni jedno ni drugo: upis u registar Hanfa je u tijeku."),
    ("Za tebe su savjetovanje i priprema ponude bez naknade. Premija je određena uvjetima društva za osiguranje i ista je kao da policu sklapaš izravno u njemu.",
     "Ova stranica ne naplaćuje ništa jer ne prodaje osiguranja. Premija je određena uvjetima društva za osiguranje."),
    ("Podatke koristimo samo za pripremu ponude i kontakt, bez dijeljenja trećima bez tvoje privole, u skladu s GDPR-om. Za ponudu ne tražimo OIB.",
     "Odgovori iz upitnika ostaju u tvom pregledniku. Kontakt ostavljaš samo ako to izričito želiš, i koristimo ga samo uz tvoju privolu, u skladu s GDPR-om."),
    ("Da. Policu možeš otkazati u zakonskim rokovima prije isteka, a mi ti možemo pomoći s usporedbom i prelaskom da ne ostaneš bez pokrića ni jedan dan.",
     "Da. Policu možeš otkazati u zakonskim rokovima prije isteka. Pripazi da ne ostaneš bez pokrića ni jedan dan: novu policu ugovori prije nego završi stara."),
    ("Da. Nudimo osiguranje imovine, odgovornosti, prekida poslovanja, voznog parka i zaposlenika, uz police prilagođene djelatnosti.",
     "Da. Društva za osiguranje nude osiguranje imovine, odgovornosti, prekida poslovanja, voznog parka i zaposlenika, uz police prilagođene djelatnosti."),
    ("Prije kupnje police provjeri aktualne propise, a mi ti pomažemo prevesti to u odgovarajuće pokriće.", "Prije kupnje police provjeri aktualne propise i pitaj društvo za osiguranje što točno pokriva."),
    ("Prije ponude provjerimo aktualno stanje.", "Prije ugovaranja provjeri aktualno stanje."),
    ("Konkretnu preporuku dajemo nakon razgovora o tvojim potrebama.", "Za konkretnu preporuku obrati se ovlaštenom zastupniku ili posredniku."),
    ("Odgovor najkasnije sljedeći radni dan", "Odgovori se ne šalju nikome"),
    ("Ponuda bez obveze", "Bez obveze i bez podataka"),
    ("Odmah do ponude", "Odmah do vodiča"),
    ("Do ponude u tri koraka", "Upitnik u tri koraka"),
    ("Kako do ponude", "Kako radi upitnik"),
    ("Pripremimo ponudu", "Dobiješ smjernice"),
    ("Opće informacije, ne ponuda.", "Samo informativno – nije ponuda ni savjet."),
    ("Opći pregled, ne ponuda.", "Samo informativno – nije ponuda ni savjet."),
    ("Tablica je opći vodič, a ne ponuda.", "Tablica je opći informativni vodič, a ne ponuda."),
    ("Odgovori na nekoliko pitanja ili nas nazovi.", "Odgovori na nekoliko pitanja."),
    ("Mi pripremimo ponude i objasnimo razlike.", "Dobiješ opće smjernice o razlikama u pokriću."),
    ("Ti odlučiš – polica se sklapa tek kad ti želiš.", "Ti odlučiš – policu sklapaš izravno s društvom za osiguranje ili ovlaštenim posrednikom."),
    ("Savjetovanje je za tebe besplatno.", "Informacije su besplatne."),
    ("Radije telefonom? Nazovi", "Pitanje o stranici? Nazovi"),
    ("Radije telefonom? Nazovite", "Pitanje o stranici? Nazovite"),
    ("Za slanje upita omogući JavaScript ili nas nazovi:", "Upitnik traži JavaScript. Pitanja o stranici:"),
    ("Za slanje upita omogućite JavaScript ili nas nazovite:", "Upitnik traži JavaScript. Pitanja o stranici:"),
    ("Zatraži ponudu", "Informativni upitnik"),
    ("Zatražite ponudu", "Informativni upitnik"),
    # niše: koraci, faq
    ("Pregledamo uvjete dostupnih društava i objasnimo što pokrivaju i što ne.", "Opći pregled što police obično pokrivaju i što ne – informativno, bez ponude."),
    ("Pregledamo uvjete dostupnih društava i objasnimo razlike u pokriću.", "Opći pregled razlika u pokriću – informativno, bez ponude."),
    ("Pregledamo uvjete dostupnih društava i objasnimo razlike.", "Opći pregled razlika među policama – informativno, bez ponude."),
    ("Javimo ti se mailom ili telefonom. Polica se sklapa tek kad ti to želiš.", "Odluka je tvoja. Policu sklapaš izravno s društvom za osiguranje ili ovlaštenim posrednikom."),
    ("Javimo ti se e-poštom ili telefonom. Polica se sklapa tek kad ti to želiš.", "Odluka je tvoja. Policu sklapaš izravno s društvom za osiguranje ili ovlaštenim posrednikom."),
    ("Javimo vam se e-poštom ili telefonom. Polica se sklapa tek kad vi to želite.", "Odluka je vaša. Policu sklapate izravno s društvom za osiguranje ili ovlaštenim posrednikom."),
    ("Svaka polica je drugačija, zato ovdje pišemo što provjeravamo prije nego išta ponudimo.", "Svaka polica je drugačija, zato ovdje pišemo na što obratiti pažnju prije ugovaranja."),
    ("Cijena ovisi o pasmini, dobi, opsegu pokrića i limitima. Pripremamo nekoliko ponuda s jasnim razlikama u pokriću, bez obveze.", "Cijena ovisi o pasmini, dobi, opsegu pokrića i limitima. Cijenu određuje društvo za osiguranje; ovdje ne dajemo ponude."),
    ("Rutinska skrb najčešće nije pokrivena osim kod paketa prevencije. Provjerit ćemo što točno uključuje svaka ponuda.", "Rutinska skrb najčešće nije pokrivena osim kod paketa prevencije. Provjeri što točno uključuje svaka ponuda."),
    ("Možemo usporediti uvjete i objasniti isplati li se promjena, uključujući čekanja kod nove police.", "Usporedi uvjete i provjeri isplati li se promjena, uključujući čekanja kod nove police."),
    ("Cijena ovisi o vrsti police, vrijednosti drona i opreme, masi te o tome letiš li iz hobija ili za klijente. Nakon kratkog upita pripremamo ponude s jasnom razlikom u pokriću.", "Cijena ovisi o vrsti police, vrijednosti drona i opreme, masi te o tome letiš li iz hobija ili za klijente. Cijenu određuje društvo za osiguranje."),
    ("Provjeri zahtjeve HACZ-a za svoj slučaj, a mi ćemo ti pomoći odabrati odgovarajuće pokriće.", "Provjeri zahtjeve HACZ-a za svoj slučaj."),
    ("To je jedna od stvari koje provjeravamo u ponudi.", "To je jedna od stvari koje vrijedi provjeriti u ponudi."),
    ("Ovisi o vrijednosti vozila, opsegu pokrića i namjeni korištenja. Pripremamo ponudu bez obveze.", "Ovisi o vrijednosti vozila, opsegu pokrića i namjeni korištenja. Cijenu određuje društvo za osiguranje."),
    ("Obveza ovisi o važećim propisima i vrsti vozila. Provjerit ćemo za tvoju situaciju i objasniti što ti treba.", "Obveza ovisi o važećim propisima i vrsti vozila. Provjeri za svoju situaciju."),
    ("Cijena se obično računa kao postotak vrijednosti sata i ovisi o pokriću, načinu čuvanja i uvjetima. Izradit ćemo ponude bez obveze.", "Cijena se obično računa kao postotak vrijednosti sata i ovisi o pokriću, načinu čuvanja i uvjetima. Cijenu određuje društvo za osiguranje."),
    ("Za veće vrijednosti i naslijeđene ili rabljene satove gotovo uvijek. Pomažemo vam odrediti što i kome predočiti.", "Za veće vrijednosti i naslijeđene ili rabljene satove gotovo uvijek. Provjerite što i kome treba predočiti."),
    ("Osiguravatelj traži dokaz vlasništva i vrijednosti, prijavu policiji kod krađe i opis okolnosti. Zato je dosje sata važniji nego što se čini. Pomažemo vam složiti ga i pripremiti prijavu.", "Osiguravatelj traži dokaz vlasništva i vrijednosti, prijavu policiji kod krađe i opis okolnosti. Zato je dosje sata važniji nego što se čini."),
    ("Ovisi o veličini, lokaciji, vrijednosti inventara i opsegu pokrića. Pripremamo ponudu bez obveze.", "Ovisi o veličini, lokaciji, vrijednosti inventara i opsegu pokrića. Cijenu određuje društvo za osiguranje."),
    ("Često uz uvjete za nenastanjene objekte. To provjeravamo za svaku ponudu.", "Često uz uvjete za nenastanjene objekte. To vrijedi provjeriti za svaku ponudu."),
    ("Gost poplavi kupaonicu, netko padne na stepenicama, dođe nevrijeme. Pomažemo složiti zaštitu imovine, inventara i odgovornosti za cijelu godinu, ne samo za sezonu.", "Gost poplavi kupaonicu, netko padne na stepenicama, dođe nevrijeme. Vrijedi promisliti o zaštiti imovine, inventara i odgovornosti za cijelu godinu, ne samo za sezonu."),
    ("Požar, provala ili tužba klijenta mogu zaustaviti posao. Pomažemo složiti pokrića za imovinu, odgovornost i prekid poslovanja.", "Požar, provala ili tužba klijenta mogu zaustaviti posao. Vrijedi promisliti o pokrićima za imovinu, odgovornost i prekid poslovanja."),
    ("Osiguranje od automobilske odgovornosti (AO) obvezno je za svako registrirano vozilo. Pomažemo vam razumjeti što dobivate i usporediti uvjete dostupnih društava.", "Osiguranje od automobilske odgovornosti (AO) obvezno je za svako registrirano vozilo. Evo kako razumjeti što dobivate i na što paziti pri usporedbi uvjeta."),
    ("Objasnit ćemo razlike bez stručnog žargona.", "Razlike objašnjavamo bez stručnog žargona."),
    ("Odaberi koga osiguravaš pa ćemo ti objasniti što polica pokriva, a što ne.", "Odaberi koga osiguravaš pa ćeš vidjeti što polica obično pokriva, a što ne."),
    ("Objasnimo ti sve bez sitnih slova. Bez obveze.", "Sve objašnjeno bez sitnih slova. Bez obveze."),
    ("Pomažemo odabrati zaštitu od krađe, gubitka i oštećenja, za jedan komad ili cijelu kolekciju.", "Vrijedi razmisliti o zaštiti od krađe, gubitka i oštećenja, za jedan komad ili cijelu kolekciju."),
    ("Štetu prijavljuješ društvu za osiguranje, a mi ti pomažemo oko dokumentacije, praćenja prijave i komunikacije kako bi lakše došao do isplate.", "Štetu prijavljuješ društvu za osiguranje. Uredna dokumentacija i praćenje prijave olakšavaju put do isplate."),
    ("Ovisi o obvezama (kredit, djeca, prihodi). Pomažemo izračunati razumnu svotu.", "Ovisi o obvezama (kredit, djeca, prihodi). Razumnu svotu najbolje je izračunati uz ovlaštenog savjetnika."),
    ("Pomažemo odrediti pravu osiguranu svotu i pokrića za stan i stvari u njemu.", "Vrijedi pažljivo odrediti osiguranu svotu i pokrića za stan i stvari u njemu."),
    ("Preporučuje se osigurati na stvarnu vrijednost obnove, ne na tržišnu cijenu. Pomažemo oko procjene.", "Preporučuje se osigurati na stvarnu vrijednost obnove, ne na tržišnu cijenu."),
    ("Pomažemo da ne ostanete bez pokrića ni jedan dan.", "Pripazite da ne ostanete bez pokrića ni jedan dan."),
    ("Pomažemo odabrati što vam stvarno treba.", "Dobro je unaprijed znati što vam stvarno treba."),
    ("Objasnit ćemo razliku u pokrićima, franšizi i dopunama kako biste platili samo ono što vam treba.", "Vrijedi razumjeti razliku u pokrićima, franšizi i dopunama kako biste platili samo ono što vam treba."),
    ("Pomažemo vam", "Evo kako"),
]

REGEX = [
    (r'(\|\s*)Ponuda bez naknade', r'\1Informativni vodič'),
    (r'(\|\s*)Ponuda(?![\w ])', r'\1Informativni vodič'),
    (r'(\|\s*)Savjet(?!\w)', r'\1Informativni vodič'),
    (r' – ponuda online', ' – informativni vodič'),
    (r'Savjetovanje i ponuda za osiguranje ', 'Informativni vodič o osiguranju '),
    (r'Na kraju ostav(iš|ite) e-poštu ili (?:broj )?telefon(?:a)? i jav(?:imo ti|it ćemo vam) se s ponudom\.',
     lambda m: 'Na kraju dobiješ opće smjernice na što paziti. Kontakt nije potreban.' if m.group(1) == 'iš' else 'Na kraju dobijete opće smjernice na što paziti. Kontakt nije potreban.'),
    (r'Za ponudu ne tražimo OIB', 'Ne tražimo OIB'),
]


def _text_swap(html):
    for a, b in EXACT:
        html = html.replace(a, b)
    for pat, rep in REGEX:
        html = re.sub(pat, rep, html)
    return html


def _strip_contact(raw):
    """Makni telefon, e-poštu, adresu i contactPoint iz JSON-LD-a (kad stranica ne objavljuje kontakt)."""
    import json as _j
    try:
        d = _j.loads(raw)
    except Exception:
        return raw
    def walk(x):
        if isinstance(x, dict):
            for k in ("telephone", "email", "contactPoint"):
                x.pop(k, None)
            if isinstance(x.get("address"), dict) and x["address"].get("@type") == "PostalAddress":
                x["address"] = {"@type": "PostalAddress", "addressLocality": CFG["city"], "addressCountry": "HR"}
            for v in x.values(): walk(v)
        elif isinstance(x, list):
            for v in x: walk(v)
    walk(d)
    return _j.dumps(d, ensure_ascii=False)


def finalize(html):
    """Primijeni na gotov HTML stranice (samo u info načinu)."""
    if not on():
        return html
    # poziv-traka na glavnoj: gumb vodi na e-poštu umjesto na upitnik
    html = re.sub(r'<button type="button" class="btn" data-open="poziv">([^<]*)</button>',
                  lambda m: (f'<a class="btn" href="mailto:{CFG["email"]}">{m.group(1)}</a>' if CFG.get("show_contact", True) else f'<a class="btn" href="#ponuda">{m.group(1)}</a>'), html)
    # JSON-LD: nismo agencija
    html = html.replace('"@type": ["InsuranceAgency", "LocalBusiness"]', '"@type": "Organization"')
    html = html.replace(', "priceRange": "€"', '')
    if not CFG.get("show_contact", True):
        html = re.sub(r'(<script type="application/ld\+json">)(.*?)(</script>)', lambda m: m.group(1) + _strip_contact(m.group(2)) + m.group(3), html, flags=re.S)
    # pravni blok
    def _legal(m):
        vi = "ostvarujete" in m.group(0)
        return '<div class="legal" id="privatnost">' + legal(vi) + '</div>'
    html = re.sub(r'<div class="legal" id="privatnost">.*?</div>', _legal, html, flags=re.S)
    html = _text_swap(html)
    html = html.replace('<body>\n', '<body>\n' + BANNER, 1)
    html = html.replace('</style>', CSS + '</style>', 1)
    return html


# ---------- tekstovi upitnika ----------
INFO_TONES = {
    "ti": dict(
        note="Informativni upitnik: ne ponuda i ne savjet. Ne posredujemo u osiguranju.",
        pickT="Što te zanima?", pickS="Odaberi pa ćemo te kroz nekoliko kratkih pitanja provesti kroz ono što je dobro znati prije osiguranja. Traje oko 2 minute.",
        iT="Hvala – evo na što paziti", iS="Ovo su opće smjernice, a ne ponuda ni savjet. Konkretne uvjete i cijene uvijek provjeri izravno kod društva za osiguranje ili ovlaštenog zastupnika/posrednika.",
        iL=["Što je pokriveno, a što isključeno – pročitaj opće uvjete i isključenja.", "Franšiza (tvoj udio u šteti) i limiti isplate.", "Čekanja i rokovi prije nego pokriće počne vrijediti.",
            "Je li prodavatelj upisan u registar Hanfa (hanfa.hr) – provjeri prije potpisa.", "Usporedi uvjete barem dvaju-triju društava prije odluke."],
        sumT="Tvoji odgovori (ostaju samo u tvom pregledniku)",
        nT="Želiš li obavijest kad usluga bude dostupna?",
        nS="Trenutno ne posredujemo u osiguranju i ne dajemo ponude. Ako želiš, ostavi e-poštu pa ćemo ti se javiti tek kad (i ako) usluga postane dostupna nakon upisa u registar Hanfa. Nije obvezno, a odgovori iz upitnika se ne šalju.",
        nB="Da, obavijestite me", again="Ne treba, hvala – počni ispočetka",
        cons="Slažem se da me obavijestite o pokretanju usluge i da u tu svrhu obradite moj kontakt. Privolu mogu opozvati u svakom trenutku.",
        send="Obavijesti me", dT="Hvala, zabilježili smo tvoj kontakt", dS="Javit ćemo ti se na {x} samo kad usluga postane dostupna – ne prije.", mail="Otvori e-poštu i pošalji", det="Pogledaj što šaljemo"),
    "vi": dict(
        note="Informativni upitnik: ne ponuda i ne savjet. Ne posredujemo u osiguranju.",
        pickT="Što vas zanima?", pickS="Odaberite pa ćemo vas kroz nekoliko kratkih pitanja provesti kroz ono što je dobro znati prije osiguranja. Traje oko 2 minute.",
        iT="Hvala – evo na što paziti", iS="Ovo su opće smjernice, a ne ponuda ni savjet. Konkretne uvjete i cijene uvijek provjerite izravno kod društva za osiguranje ili ovlaštenog zastupnika/posrednika.",
        iL=["Što je pokriveno, a što isključeno – pročitajte opće uvjete i isključenja.", "Franšiza (vaš udio u šteti) i limiti isplate.", "Čekanja i rokovi prije nego pokriće počne vrijediti.",
            "Je li prodavatelj upisan u registar Hanfa (hanfa.hr) – provjerite prije potpisa.", "Usporedite uvjete barem dvaju-triju društava prije odluke."],
        sumT="Vaši odgovori (ostaju samo u vašem pregledniku)",
        nT="Želite li obavijest kad usluga bude dostupna?",
        nS="Trenutno ne posredujemo u osiguranju i ne dajemo ponude. Ako želite, ostavite e-poštu pa ćemo vam se javiti tek kad (i ako) usluga postane dostupna nakon upisa u registar Hanfa. Nije obvezno, a odgovori iz upitnika se ne šalju.",
        nB="Da, obavijestite me", again="Ne treba, hvala – počnite ispočetka",
        cons="Slažem se da me obavijestite o pokretanju usluge i da u tu svrhu obradite moj kontakt. Privolu mogu opozvati u svakom trenutku.",
        send="Obavijesti me", dT="Hvala, zabilježili smo vaš kontakt", dS="Javit ćemo vam se na {x} samo kad usluga postane dostupna – ne prije.", mail="Otvori e-poštu i pošalji", det="Pogledajte što šaljemo"),
}
