# -*- coding: utf-8 -*-
"""Generator v2: nova glavna stranica + podstranice (stil LAQO/Kompare, vlastiti identitet). Pokretanje: python3 v2.py"""
import os, sys, re, json, shutil, html, subprocess, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B
from illus import obj, logo_mark, MAIN_P
from v2css import BASE_CSS, font_faces
from wizard2 import gen_js2, WIZ2_CSS
import infomode

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "sites")
CFG = B.CFG; e = html.escape; TODAY = B.TODAY

UI = {
 "phone": '<path d="M5 4h4l2 5-2.500 1.500a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "euro": '<circle cx="12" cy="12" r="9"/><path d="M15.500 9a4 4 0 1 0 0 6M7.500 11h6M7.500 13.500h6"/>',
 "shield": '<path d="M12 3l8 3v6c0 5-3.500 8-8 9-4.500-1-8-4-8-9V6z"/><path d="M8.500 12l2.500 2.500 4.500-5"/>',
 "chat": '<path d="M4 5h16v11H9l-5 4z"/><path d="M8 9.500h8M8 12.500h5"/>',
 "doc": '<path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4M10 12h5M10 16h5"/>',
 "check": '<path d="M5 12.500l4.500 4.500L19 7"/>',
}
def ui(n, cls="ico"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{UI[n]}</svg>'

# ---------- dodatni upitnici ----------
Q = B.Q; C = B.C; M = B.M; T = B.T
B.SETS["ostalo"] = dict(label="Drugo osiguranje", icon="🛡️", qs=[
    Q(T, "sto", "Što točno želiš osigurati?", ph="npr. brodica, motocikl, kredit"),
    Q(C, "vlasnik", "Osiguravaš kao…", opts=["Privatna osoba", "Obrt ili tvrtka"]),
    Q(T, "napomena", "Želiš li nešto dodati?", hint="Npr. vrijednost, rok ili trenutna polica.", opt=True, ph="Kratka napomena"),
])
B.SETS["poziv"] = dict(label="Poziv stručnjaka", icon="📞", qs=[
    Q(C, "tema", "Za što ti treba savjet?", opts=["Auto osiguranje", "Dom i imovina", "Život i zdravlje", "Putovanje", "Posao (obrt ili tvrtka)", "Nešto drugo"]),
    Q(C, "kada", "Kad ti najbolje odgovara poziv?", opts=["Jutro (9–12 h)", "Poslijepodne (12–17 h)", "Svejedno"]),
])
# ---- glavna stranica govori "ti": pitanja iz starog "Vi" seta prevodimo u "ti"
_TI = [("Koje vozilo osiguravate?", "Koje vozilo osiguravaš?"), ("Imate li oštećenja iz zadnjih godina (malus)?", "Imaš li štetne događaje iz zadnjih godina?"),
 ("Imate li trenutno policu za stan?", "Imaš li trenutno policu za stan?"), ("Imate li trenutno neku policu?", "Imaš li trenutno neku policu?"), ("Imate li trenutno policu?", "Imaš li trenutno policu?"),
 ("Želite li ponudu i za kasko?", "Želiš li ponudu i za kasko?"), ("Koliko opsežno pokriće želite?", "Koliko opsežno pokriće želiš?"), ("Što vam je važnije?", "Što ti je važnije?"),
 ("Gdje vozilo uglavnom parkirate?", "Gdje vozilo uglavnom parkiraš?"), ("Imate li štete iz zadnjih godina?", "Imaš li štete iz zadnjih godina?"), ("Jeste li vlasnik ili najmoprimac?", "Jesi li vlasnik ili najmoprimac?"),
 ("Što želite osigurati?", "Što želiš osigurati?"), ("Što još želite pokriti?", "Što još želiš pokriti?"), ("Imate li alarm ili sigurnosna vrata?", "Imaš li alarm ili sigurnosna vrata?"),
 ("Što osiguravate?", "Što osiguravaš?"), ("Imate li još nešto za osigurati?", "Imaš li još nešto za osigurati?"), ("Koja pokrića želite?", "Koja pokrića želiš?"),
 ("Što vam je glavni cilj?", "Što ti je glavni cilj?"), ("Koliko imate godina?", "Koliko imaš godina?"), ("Pušite li?", "Pušiš li?"), ("Koliko osoba ovisi o vašem prihodu?", "Koliko osoba ovisi o tvom prihodu?"),
 ("Imate li kredit koji želite zaštititi?", "Imaš li kredit koji želiš zaštititi?"), ("Koju osiguranu svotu zamišljate?", "Koju osiguranu svotu zamišljaš?"), ("Koliko mjesečno možete izdvojiti?", "Koliko mjesečno možeš izdvojiti?"),
 ("Je li vaše zanimanje rizično?", "Je li tvoje zanimanje rizično?"), ("Koja dodatna pokrića želite?", "Koja dodatna pokrića želiš?"), ("Kamo putujete?", "Kamo putuješ?"), ("Planirate li neku aktivnost?", "Planiraš li neku aktivnost?"),
 ("Putujete li često (više od 3 puta godišnje)?", "Putuješ li često (više od 3 puta godišnje)?"), ("Što vas zanima?", "Što te zanima?"), ("Imate li trenutno dopunsko osiguranje?", "Imaš li trenutno dopunsko osiguranje?"),
 ("U kojem živite gradu?", "U kojem gradu živiš?"), ("Što vam je najvažnije?", "Što ti je najvažnije?"), ("Za koga tražite osiguranje?", "Za koga tražiš osiguranje?"), ("Bavite li se sportom?", "Baviš li se sportom?"),
 ("Koju svotu pokrića zamišljate?", "Koju svotu pokrića zamišljaš?"), ("Što još želite uključiti?", "Što još želiš uključiti?"), ("Čime se bavite?", "Čime se baviš?"), ("Koliko imate zaposlenih?", "Koliko imaš zaposlenih?"),
 ("Možete odabrati više.", "Možeš odabrati više."), ("savjetujte me", "posavjetuj me"), ("Savjetujte me", "Posavjetuj me")]
def _ti(sv):
    def f(x):
        for a, b in _TI: x = x.replace(a, b)
        return x
    for q in sv["qs"]:
        for fld in ("q", "h", "ph"):
            if q.get(fld): q[fld] = f(q[fld])
        if q.get("o"): q["o"] = [f(o) for o in q["o"]]
for _k in ["auto", "kasko", "stan", "kuca", "zivotno", "putno", "zdravstveno", "nezgoda", "obrt"]: _ti(B.SETS[_k])
MAIN_ORDER = ["auto", "kasko", "stan", "kuca", "zivotno", "putno", "zdravstveno", "nezgoda", "obrt", "ostalo"]
B.SETS["ostalo"]["label"] = "Nešto drugo"

def sets_for(keys, extra=()):
    return {k: dict(B.SETS[k], icon=B.ICO(B.SETS[k]["icon"], 22)) for k in list(keys) + list(extra)}

# ---------- osnovni dijelovi ----------
def head2(site, title, desc, canon_url, kw, og_alt, pref, css, fonts, themecolor):
    base = CFG["domains"][site["key"]]
    gsc = CFG.get("google_site_verification", "")
    gsc_meta = f'<meta name="google-site-verification" content="{e(gsc)}">\n' if gsc else ""
    preload = "".join(f'<link rel="preload" as="font" type="font/woff2" href="{pref}fonts/{f}" crossorigin>' for f in site["preload"])
    return f'''<!doctype html>
<html lang="hr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="keywords" content="{e(kw)}">
<meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large">
{gsc_meta}<meta name="author" content="{e(site['name'])}">
<meta name="geo.region" content="HR"><meta name="geo.placename" content="{e(CFG['city'])}">
<meta name="theme-color" content="{themecolor}">
<link rel="canonical" href="{canon_url}">
<link rel="alternate" hreflang="hr-HR" href="{canon_url}">
<link rel="alternate" hreflang="x-default" href="{canon_url}">
<link rel="icon" href="{pref}img/favicon.svg" type="image/svg+xml">
<meta property="og:locale" content="hr_HR"><meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canon_url}"><meta property="og:site_name" content="{e(site['name'])}">
<meta property="og:image" content="{base}/img/og.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{e(og_alt)}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{base}/img/og.png">
{preload}
<style>{fonts}
{css}</style>
'''

def has_contact():
    return CFG.get("show_contact", True)

def phone_link(cls="tel", label=True):
    if not has_contact(): return ""
    return f'<a class="{cls}" href="tel:{CFG["phone_tel"]}" aria-label="Nazovi {e(CFG["phone_display"])}">{ui("phone")}<span class="n">{e(CFG["phone_display"])}</span></a>'

def form_card(setkey, tone_note=""):
    if not has_contact():
        return f'<div class="quote wiz" id="ponuda" data-set="{setkey}" aria-live="polite"><noscript><h2>Upitnik</h2><p>Za upitnik je potreban JavaScript.</p></noscript></div>'
    return (f'<div class="quote wiz" id="ponuda" data-set="{setkey}" aria-live="polite"><noscript><h2>Zatraži ponudu</h2><p>Za slanje upita omogući JavaScript ili nas nazovi: '
            f'<a href="tel:{CFG["phone_tel"]}">{e(CFG["phone_display"])}</a> · <a href="mailto:{CFG["email"]}">{e(CFG["email"])}</a></p></noscript></div>')

def legal_html(pron="vi"):
    your = "tvoje" if pron == "ti" else "vaše"; you = "pošalješ" if pron == "ti" else "pošaljete"; own = "tvoje" if pron == "ti" else "vaše"
    cons = "tvoje privole" if pron == "ti" else "vaše privole"
    return (f'<strong>Pravne informacije.</strong> {e(CFG["legal_name"])}, {e(CFG["street"])}, {e(CFG["city"])}. OIB: {e(CFG["oib"])}. Status distribucije osiguranja: {e(CFG["hanfa"])}. '
            f'Nadzor nad distribucijom osiguranja provodi Hrvatska agencija za nadzor financijskih usluga (Hanfa). Informacije na stranici općenite su naravi i ne predstavljaju ponudu ni savjet; '
            f'uvjeti, pokrića, isključenja i cijene ovise o odabranom društvu za osiguranje i utvrđuju se ugovorom o osiguranju. Podatke koje {you} koristimo isključivo za pripremu ponude i kontakt '
            f'te ih ne dijelimo bez {cons}, u skladu s Uredbom (EU) 2016/679 (GDPR); pravo na pristup, ispravak i brisanje ostvaruješ e-poštom. Pritužbe: {e(CFG["email"])}.<br>© {datetime.date.today().year} {e(CFG["legal_name"])}'
            ).replace("ostvaruješ", "ostvaruješ" if pron == "ti" else "ostvarujete")

def contact_col():
    if not has_contact():
        return f"<div><h3>Gdje smo</h3><p>{e(CFG['city'])}, Hrvatska<br>Upiti: preko upitnika na stranici</p></div>"
    return (f"<div><h3>Kontakt</h3><p>{e(CFG['street'])}, {e(CFG['postal'])} {e(CFG['city'])}<br><a href=\"tel:{CFG['phone_tel']}\">{e(CFG['phone_display'])}</a><br>"
            f"<a href=\"mailto:{CFG['email']}\">{e(CFG['email'])}</a><br>Pon–Pet 9–17 h</p></div>")

def float_btn():
    if not has_contact(): return ""
    return f'<a class="btn float" href="tel:{CFG["phone_tel"]}" aria-label="Nazovi {e(CFG["phone_display"])}">{ui("phone")} Nazovi</a>'

def footer2(site, cols_html, pron="vi", pref="", js_extra=""):
    return f'''</main>
<footer><div class="wrap">
<div class="fg">
<div><h3>{e(site['name'])}</h3><p>{e(site['foot'])}</p></div>
{contact_col()}
<div class="fl">{cols_html}</div>
</div>
<div class="legal" id="privatnost">{legal_html(pron)}</div>
</div></footer>
{float_btn()}
<script src="{pref}js/wizard.js" defer></script>
{js_extra}</body></html>
'''

def faq_html(faqs):
    return "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in faqs)

# ---------- mega izbornik (glavna) ----------
SUBOBJ = {"auto-osiguranje": "auto", "kasko-osiguranje": "kasko", "osiguranje-stana": "stan", "osiguranje-kuce": "kuca", "zivotno-osiguranje": "zivotno",
          "putno-osiguranje": "putno", "dopunsko-zdravstveno-osiguranje": "zdravstveno", "osiguranje-od-nezgode": "nezgoda", "osiguranje-obrta": "obrt"}
SUBS = B.SUBS
GROUPS = ["Vozila", "Nekretnine", "Zdravlje", "Putovanja", "Posao"]

def mega2(pref):
    tabs = "".join(f'<button type="button" class="mt{" on" if i == 0 else ""}" data-g="{g}">{g}</button>' for i, g in enumerate(GROUPS))
    panels = ""
    for i, g in enumerate(GROUPS):
        items = "".join(f'<a class="mi" href="{pref}{k}/"><span class="mic">{obj(SUBOBJ[k])}</span><span><b>{e(v["menu"])}</b><small>{e(v["sub"])}</small></span></a>' for k, v in SUBS.items() if v["group"] == g)
        panels += (f'<div class="mp{" on" if i == 0 else ""}" data-g="{g}"><div class="mcols"><div>{items}</div><div class="mo"><h4>Odmah do ponude</h4>'
                   f'<a href="{pref}#ponuda" data-open="main">Zatraži ponudu</a><a href="{pref}#stete">Što kad se dogodi šteta</a><a href="{pref}#savjetnik">Savjetnik</a><a href="{pref}#faq">Česta pitanja</a></div></div></div>')
    return f'<div class="mega" id="mega"><div class="mtabs"><div class="wrap">{tabs}</div></div><div class="wrap">{panels}</div></div>'

MEGA_JS = """<script>(function(){var b=document.querySelector('.has-mega>button'),m=document.getElementById('mega');if(!b||!m)return;
function t(o){m.classList.toggle('open',o);b.setAttribute('aria-expanded',o)}b.addEventListener('click',function(ev){ev.stopPropagation();t(!m.classList.contains('open'))});
document.addEventListener('click',function(ev){if(!m.contains(ev.target))t(false)});document.addEventListener('keydown',function(ev){if(ev.key==='Escape')t(false)});
m.querySelectorAll('.mi,.mo a').forEach(function(a){a.addEventListener('click',function(){t(false)})});
m.querySelectorAll('.mt').forEach(function(x){x.addEventListener('mouseenter',sel);x.addEventListener('click',sel)});
function sel(){var g=this.dataset.g;m.querySelectorAll('.mt').forEach(function(y){y.classList.toggle('on',y.dataset.g===g)});m.querySelectorAll('.mp').forEach(function(y){y.classList.toggle('on',y.dataset.g===g)})}})()</script>"""

MAIN_SITE = dict(key="main", name=CFG["brand"], foot="Zastupanje u osiguranju za građane, obrte i tvrtke. Jedan kontakt za sva osiguranja – od auta i doma do života i poslovanja.",
                 preload=["figtree-latin-wght-normal.woff2"])
MAIN_FONTS = [("Figtree", "figtree", "var")]

def header_main(pref):
    wm = '<span class="wm">Svijet <em>osiguranja</em></span>'
    nav = (f'<nav class="menu" aria-label="Glavna navigacija"><span class="has-mega"><button type="button" aria-expanded="false" aria-controls="mega">Osiguranja</button></span>'
           f'<a href="{pref}#kako">Kako radimo</a><a href="{pref}#stete">Štete</a><a href="{pref}#savjetnik">Savjetnik</a><a href="{pref}#faq">Pitanja</a></nav>')
    mnav = (f'<details class="mnav"><summary>Izbornik</summary><div><a href="{pref}#osiguranja">Osiguranja</a><a href="{pref}#kako">Kako radimo</a><a href="{pref}#stete">Štete</a>'
            f'<a href="{pref}#savjetnik">Savjetnik</a><a href="{pref}#faq">Pitanja</a><a href="{pref}#ponuda" data-open="main">Zatraži ponudu</a></div></details>')
    return (f'<body>\n<a class="skip" href="#main">Preskoči na sadržaj</a>\n<header class="hdr"><div class="wrap nav">'
            f'<a class="logo" href="{pref or "./"}" aria-label="Svijet osiguranja – početna">{logo_mark(46)}{wm}</a>{nav}{phone_link()}{mnav}</div>{mega2(pref)}</header>\n<main id="main">\n')

# ---------- tekstovi glavne stranice ----------
QLINKS = [("auto", "auto", "Auto osiguranje", "Obvezno (AO), kasko, autostakla"),
          ("kuca", "stan", "Stan i kuća", "Nekretnina i kućanstvo"),
          ("zivotno", "zivotno", "Životno osiguranje", "Zaštita obitelji i štednja"),
          ("putno", "putno", "Putno osiguranje", "Liječenje i asistencija u inozemstvu")]

PRODUCTS = [
 ("auto", "auto", "Auto osiguranje", "Obvezno osiguranje i kasko za osobne i poslovne automobile.", ["Obvezno (AO) i kasko na jednom mjestu", "Autostakla, pomoć na cesti, zamjensko vozilo", "Pomoć pri prijavi štete"], "auto-osiguranje/", "AO + kasko"),
 ("kuca", "stan", "Stan i kuća", "Zaštita nekretnine i svega što je u njoj.", ["Zgrada i kućanstvo", "Požar, poplava, provala, oluja", "Potres kao dopuna"], "osiguranje-stana/", ""),
 ("zivotno", "zivotno", "Životno osiguranje", "Za one koje voliš i za dugoročni mir.", ["Rizično, mješovito i ulagačko", "Svota prilagođena obitelji i obvezama", "Objašnjeno bez žargona"], "zivotno-osiguranje/", ""),
 ("putno", "putno", "Putno osiguranje", "Troškovi liječenja u inozemstvu mogu biti vrlo visoki.", ["Liječenje i repatrijacija", "Otkaz putovanja i prtljaga", "Pojedinačno, obiteljski ili godišnje"], "putno-osiguranje/", ""),
 ("zdravstveno", "zdravstveno", "Zdravlje i nezgoda", "Dopunsko, dodatno i osiguranje od nezgode.", ["Dopunsko i dodatno zdravstveno", "Trajni invaliditet i dnevna naknada", "Police za odrasle i djecu"], "dopunsko-zdravstveno-osiguranje/", ""),
 ("obrt", "obrt", "Obrt i tvrtke", "Da posao ne stane zbog jedne štete.", ["Imovina, strojevi i zalihe", "Odgovornost iz djelatnosti", "Prekid poslovanja i zaposlenici"], "osiguranje-obrta/", ""),
]
CHIPS = [("Kasko", "🛡️", "kasko"), ("Osiguranje kredita", "💳", None), ("Motocikli i skuteri", "🏍️", None), ("Plovila", "⛵", None), ("Bicikli i e-romobili", "🚲", None),
         ("Kućni ljubimci", "🐕", None), ("Dronovi", "🛸", None), ("Satovi i nakit", "⌚", None), ("Apartmani", "🛏️", None), ("Odgovornost", "⚖️", None),
         ("Poljoprivreda", "🌾", None), ("Prijevoz i teret", "🚚", None)]

MAIN_FAQS = [
 ("Što je zastupnik u osiguranju i po čemu se razlikuje od posrednika?", "Zastupnik nudi proizvode društava za osiguranje s kojima ima ugovor, dok posrednik radi za klijenta i nije vezan uz pojedino društvo. Točan status i popis društava koje zastupamo navest ćemo u podnožju stranice i u svakoj ponudi."),
 ("Koliko košta vaša usluga?", "Za tebe su savjetovanje i priprema ponude bez naknade. Premija je određena uvjetima društva za osiguranje i ista je kao da policu sklapaš izravno u njemu."),
 ("Mogu li kod vas dobiti sva osiguranja na jednom mjestu?", "Cilj nam je jedan kontakt za životna i neživotna osiguranja – vozila, imovina, zdravlje, putovanja, odgovornost i poslovna osiguranja. Točan opseg ovisi o društvima s kojima surađujemo, a za sve što ne možemo ponuditi iskreno ćemo ti to reći."),
 ("Kako dobiti ponudu za auto osiguranje?", "Klikni na Auto osiguranje i odgovori na nekoliko pitanja o vozilu. Pripremit ćemo ponude s jasnim razlikama u pokriću i franšizi i javiti ti se e-poštom ili telefonom."),
 ("Mogu li promijeniti društvo kad mi istekne polica?", "Da. Policu možeš otkazati u zakonskim rokovima prije isteka, a mi ti možemo pomoći s usporedbom i prelaskom da ne ostaneš bez pokrića ni jedan dan."),
 ("Kako se rješavaju štete?", "Štetu prijavljuješ društvu za osiguranje, a mi ti pomažemo oko dokumentacije, praćenja prijave i komunikacije kako bi lakše došao do isplate."),
 ("Osiguravate li obrte i tvrtke?", "Da. Nudimo osiguranje imovine, odgovornosti, prekida poslovanja, voznog parka i zaposlenika, uz police prilagođene djelatnosti."),
 ("Je li moj upit siguran?", "Podatke koristimo samo za pripremu ponude i kontakt, bez dijeljenja trećima bez tvoje privole, u skladu s GDPR-om. Za ponudu ne tražimo OIB."),
]

def stage_html():
    t = lambda n: obj(n)
    return (f'<div class="stage" role="img" aria-label="Ilustracija: auto, kuća, srce, kofer i štit – sve što možeš osigurati na jednom mjestu">'
            f'<div class="blob"></div><span class="dot" style="width:12%;height:12%;right:3%;top:8%"></span><span class="dot" style="width:5%;height:5%;left:4%;bottom:30%;background:#fff;opacity:.9"></span>'
            f'<div class="tl" style="left:0;top:9%;width:36%;transform:rotate(-7deg)">{t("auto")}</div>'
            f'<div class="tl" style="right:-1%;top:25%;width:34%;transform:rotate(6deg)">{t("kuca")}</div>'
            f'<div class="tl" style="left:4%;bottom:5%;width:33%;transform:rotate(5deg)">{t("zivotno")}</div>'
            f'<div class="tl" style="right:5%;bottom:3%;width:35%;transform:rotate(-6deg)">{t("putno")}</div>'
            f'<div class="tl" style="left:50%;top:50%;width:34%;transform:translate(-50%,-52%) rotate(2deg);border-radius:50%;padding:7%">{t("kasko")}</div>'
            f'<div class="stk" style="left:30%;top:2%">Savjet je besplatan</div></div>')

def main_body():
    pref = ""
    h = header_main(pref)
    h += f'''<div class="strip"><div class="wrap"><div><h2>Zatraži ponudu za auto osiguranje.</h2><p>Upiši registarsku oznaku i odgovori na par pitanja. <button type="button" data-open="auto">Nemaš registrirano vozilo? Klikni ovdje.</button></p></div>
<form class="qf" data-open="auto" aria-label="Brzi unos registarske oznake"><label class="plate"><b aria-hidden="true">HR</b><input type="text" name="plate" data-pre-q="Registarska oznaka" placeholder="ZG1234AB" maxlength="10" autocomplete="off" aria-label="Registarska oznaka vozila"></label><button class="btn" type="submit">Zatraži ponudu</button></form></div></div>
<section class="hero"><div class="wrap"><div>
<span class="kick">Osiguranja · {e(CFG['city'])} i cijela Hrvatska</span>
<h1>Sva osiguranja na jednom mjestu.</h1>
<p class="lead">Auto, dom, život, zdravlje, putovanja i posao. Ti odabereš što trebaš, mi pripremimo ponudu i objasnimo je ljudskim jezikom – bez naknade za tebe.</p>
<div class="qlinks">{"".join(f'<button type="button" class="ql" data-open="{k}"><span class="t">{obj(o)}</span><span>{e(t_)}<small>{e(s_)}</small></span><span class="ar">{ui("arrow")}</span></button>' for o,k,t_,s_ in QLINKS)}</div>
<a class="more-link" href="#osiguranja">Pogledaj sva osiguranja ↓</a>
</div>{stage_html()}</div></section>
<div class="trust"><div class="wrap"><span>{ui("euro")}Savjetovanje bez naknade</span><span>{ui("clock")}Odgovor isti radni dan</span><span>{ui("shield")}Pomoć pri prijavi štete</span><span>{ui("doc")}Jasni uvjeti, bez sitnih slova</span></div></div>
<section class="band" id="osiguranja"><div class="wrap"><div class="sec-head"><h2>Odaberi svoje osiguranje</h2><p>Za svako osiguranje pitamo samo ono što je stvarno potrebno za ponudu.</p></div>
<div class="pgrid">
{"".join(f'<article class="pc"><div class="tile">{("<span class=badge>"+bd+"</span>") if bd else ""}{obj(o)}</div><h3>{e(t_)}</h3><p>{e(d_)}</p><ul class="ticks">{"".join(f"<li>{e(x)}</li>" for x in tk)}</ul><div class="acts"><button type="button" class="btn s" data-open="{k}">Zatraži ponudu</button><a class="btn s o" href="{u}">Saznaj više</a></div></article>' for o,k,t_,d_,tk,u,bd in PRODUCTS)}
</div>
<div class="chips"><h3>A tu su i ostala osiguranja</h3>{"".join(f'<button type="button" class="chip" data-open="{k or "ostalo"}"' + ('' if k else f" data-pre='{json.dumps({chr(113): 'Što osiguravaš?', chr(97): n}, ensure_ascii=False)}'") + f'>{B.ICO(ic,20)}{e(n)}</button>' for n,ic,k in CHIPS)}</div>
</div></section>
<section id="kako"><div class="wrap"><div class="sec-head"><h2>Do ponude u tri koraka</h2><p>Bez čekaonica, bez papirologije na početku.</p></div>
<div class="steps3"><div class="s3"><div class="n">1</div><div class="b"><h3>Odaberi što osiguravaš</h3><p>Klikni na osiguranje i odgovori na nekoliko kratkih pitanja. Ne tražimo OIB.</p></div></div>
<div class="s3"><div class="n">2</div><div class="b"><h3>Mi pripremimo ponudu</h3><p>Pregledamo uvjete dostupnih društava i objasnimo razlike u pokriću i franšizi.</p></div></div>
<div class="s3"><div class="n">3</div><div class="b"><h3>Ti odlučiš</h3><p>Javimo ti se e-poštom ili telefonom. Polica se sklapa tek kad ti to želiš.</p></div></div></div>
<div class="callbar"><p>Lakše ti je razgovarati? Ostavi broj pa ćemo te nazvati i proći kroz ponudu zajedno.</p><div class="acts"><button type="button" class="btn" data-open="poziv">Zatraži poziv</button>{phone_link("btn w")}</div></div>
</div></section>
<section class="soft"><div class="wrap"><div class="stats"><div class="stat"><b>0 €</b><span>naknade za tebe za savjetovanje i ponudu</span></div><div class="stat"><b>18</b><span>vrsta osiguranja na jednom mjestu</span></div><div class="stat"><b>1 dan</b><span>odgovor na upit radnim danom</span></div><div class="stat"><b>1</b><span>kontakt za sva tvoja osiguranja</span></div></div></div></section>
<section class="ask"><div class="wrap"><div><h2>Zatraži ponudu za dvije minute</h2><p class="lead" style="margin-bottom:0">Odgovori na pitanja koja imaju smisla baš za tvoje osiguranje. Na kraju ostaviš e-poštu ili broj telefona i javimo ti se s ponudom.</p>
<ul class="ticks" style="margin-top:22px"><li>Pitanja prilagođena vrsti osiguranja</li><li>Bez OIB-a i bez obveze</li><li>Odgovor najkasnije sljedeći radni dan</li></ul>
<div class="after">Radije telefonom? Nazovi <a href="tel:{CFG['phone_tel']}"><strong>{e(CFG['phone_display'])}</strong></a>, pon–pet 9–17 h.</div></div>{form_card("main")}</div></section>
<section><div class="wrap two"><div class="prose">
<h2>Životno ili neživotno osiguranje – u čemu je razlika?</h2>
<p><strong>Životna osiguranja</strong> štite tebe i obitelj od financijskih posljedica smrti, bolesti ili invaliditeta, a neka uključuju i štednju. <strong>Neživotna osiguranja</strong> obuhvaćaju imovinu, vozila, odgovornost, putovanja, zdravlje i nezgode.</p>
<h2>Koja su osiguranja obvezna u Hrvatskoj?</h2>
<p>Najpoznatije je obvezno osiguranje od automobilske odgovornosti za sva registrirana vozila. Obveze osiguranja postoje i za neke djelatnosti, plovila i letjelice – ovisno o propisima koji se mijenjaju, zato provjeri stanje za svoju situaciju s nama.</p>
<h2>Kako odabrati pravo osiguranje?</h2>
<ul><li><strong>Pokriće:</strong> što je točno osigurano, a što je isključeno.</li><li><strong>Osigurana svota i franšiza:</strong> koliko dobivaš, a koliko snosiš sam.</li><li><strong>Karenca i čekanja:</strong> od kad polica stvarno vrijedi.</li><li><strong>Postupak štete:</strong> koliko je dokumentacije potrebno i koliko se čeka isplata.</li></ul></div>
<div><div class="tbl-wrap"><h3 style="margin-bottom:14px">Brzi vodič: što osigurati prvo</h3><table class="cmp"><thead><tr><th>Situacija</th><th>Početna zaštita</th></tr></thead><tbody>
<tr><td>Imaš auto</td><td>Obvezno AO, razmotri kasko i autostakla</td></tr><tr><td>Imaš stan ili kuću</td><td>Osiguranje nekretnine i kućanstva, dopuna za potres</td></tr>
<tr><td>Imaš obitelj ili kredit</td><td>Rizično životno, nezgoda</td></tr><tr><td>Putuješ</td><td>Putno osiguranje s liječenjem</td></tr>
<tr><td>Imaš obrt</td><td>Imovina, odgovornost, prekid poslovanja</td></tr><tr><td>Imaš ljubimca ili dron</td><td>Osiguranje odgovornosti i nezgode</td></tr></tbody></table></div>
<p class="note" style="margin-top:18px">Tablica je opći vodič, a ne ponuda. Konkretnu preporuku dajemo nakon razgovora o tvojim potrebama.</p></div></div></section>
<section class="soft"><div class="wrap free"><div class="prose"><h2>Za tebe je besplatno. Evo zašto.</h2><p>Premija koju plaćaš određena je uvjetima društva za osiguranje i ista je kao da policu sklapaš izravno u njemu. Našu uslugu u pravilu plaća društvo za osiguranje u obliku provizije, a ti ne plaćaš ništa dodatno. O načinu naše naknade uvijek te obavijestimo prije ugovaranja.</p></div>
<div class="panel"><h3>Što dobivaš</h3><ul class="ticks" style="margin:0"><li>Pomoć pri odabiru pokrića i franšize</li><li>Objašnjenje isključenja prije potpisa</li><li>Podršku pri prijavi i rješavanju štete</li><li>Podsjetnik prije isteka police</li></ul></div></div></section>
<section id="stete"><div class="wrap"><div class="sec-head"><h2>Dogodila se šteta? Evo što napraviti</h2><p>Mirno, korak po korak. Pomažemo ti kroz cijeli postupak.</p></div>
<div class="stepsd"><div class="sd"><i>1</i><h3>Osiguraj situaciju</h3><p>Pozovi hitne službe ako ima ozlijeđenih. Spriječi daljnju štetu ako je to sigurno.</p></div><div class="sd"><i>2</i><h3>Dokumentiraj</h3><p>Fotografiraj štetu, zapiši podatke svjedoka i drugih sudionika, sačuvaj račune.</p></div><div class="sd"><i>3</i><h3>Prijavi štetu</h3><p>Prijavi društvu za osiguranje u roku iz uvjeta police. Javi se nama ako trebaš pomoć.</p></div><div class="sd"><i>4</i><h3>Prati postupak</h3><p>Pomažemo oko dopune dokumentacije i komunikacije do isplate.</p></div></div></div></section>
<section class="soft" id="savjetnik"><div class="wrap"><div class="sec-head"><h2>Savjetnik: osiguranja ljudskim jezikom</h2><p>Kratki vodiči koji ti pomažu odlučiti prije nego što išta ugovoriš.</p></div>
<div class="mini">{"".join(f'<a class="mc" href="{k}/"><span class="t">{obj(SUBOBJ[k])}</span><span><h3>{e(v["menu"])}</h3><p>{e(v["sub"])}</p></span></a>' for k,v in SUBS.items())}</div></div></section>
<section id="faq"><div class="wrap" style="max-width:860px"><div class="sec-head"><h2>Česta pitanja o osiguranju</h2></div>{faq_html(MAIN_FAQS)}</div></section>
<section style="padding-top:0"><div class="wrap"><div class="final"><h2>Pokrij cijeli svijet oko sebe.</h2><p>Reći ćemo ti što ti stvarno treba, a što ne. Bez obveze.</p><button type="button" class="btn" data-open="main">Zatraži ponudu</button></div></div></section>
'''
    foot_links = '<h3>Osiguranja</h3>' + "".join(f'<a href="{k}/">{e(v["menu"])}</a>' for k, v in SUBS.items())
    h += footer2(MAIN_SITE, foot_links, "ti", "", MEGA_JS)
    return h

def write_assets(key, site_dir, site, brand_a, brand_b, bg, og_title, og_sub, font_css_path_pref="", logo_svg=None, fav_svg=None, wizard_js=""):
    os.makedirs(os.path.join(site_dir, "img"), exist_ok=True); os.makedirs(os.path.join(site_dir, "js"), exist_ok=True)
    shutil.copytree(os.path.join(HERE, "assets", "fonts"), os.path.join(site_dir, "fonts"), dirs_exist_ok=True)
    open(os.path.join(site_dir, "img", "logo.svg"), "w", encoding="utf-8").write(logo_svg)
    open(os.path.join(site_dir, "img", "favicon.svg"), "w", encoding="utf-8").write(fav_svg)
    open(os.path.join(site_dir, "js", "wizard.js"), "w", encoding="utf-8").write(wizard_js)
    canon = CFG["domains"][key]
    open(os.path.join(site_dir, "_headers"), "w").write("/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  X-Frame-Options: SAMEORIGIN\n  Permissions-Policy: camera=(), microphone=(), geolocation=()\n/fonts/*\n  Cache-Control: public, max-age=31536000, immutable\n/img/*\n  Cache-Control: public, max-age=2592000\n/js/*\n  Cache-Control: public, max-age=86400\n")
    open(os.path.join(site_dir, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {canon}/sitemap.xml\n")
    apex = canon.replace("https://www.", "").replace("https://", "")
    vj = {
        "$schema": "https://openapi.vercel.sh/vercel.json",
        "cleanUrls": True,
        "trailingSlash": True,
        "redirects": [{"source": "/(.*)", "has": [{"type": "host", "value": apex}], "destination": canon + "/$1", "permanent": True}],
        "headers": [
            {"source": "/(.*)", "headers": [
                {"key": "X-Content-Type-Options", "value": "nosniff"},
                {"key": "Referrer-Policy", "value": "strict-origin-when-cross-origin"},
                {"key": "X-Frame-Options", "value": "SAMEORIGIN"},
                {"key": "Permissions-Policy", "value": "camera=(), microphone=(), geolocation=()"}]},
            {"source": "/fonts/(.*)", "headers": [{"key": "Cache-Control", "value": "public, max-age=31536000, immutable"}]},
            {"source": "/img/(.*)", "headers": [{"key": "Cache-Control", "value": "public, max-age=2592000"}]},
            {"source": "/js/(.*)", "headers": [{"key": "Cache-Control", "value": "public, max-age=86400"}]},
        ],
    }
    open(os.path.join(site_dir, "vercel.json"), "w").write(json.dumps(vj, indent=2) + "\n")
    open(os.path.join(site_dir, ".htaccess"), "w").write("RewriteEngine On\nRewriteCond %{HTTPS} off\nRewriteRule ^(.*)$ https://%{HTTP_HOST}/$1 [R=301,L]\nAddOutputFilterByType DEFLATE text/html text/css image/svg+xml application/javascript\n<FilesMatch \"\\.(svg|png|woff2)$\">\nHeader set Cache-Control \"max-age=2592000\"\n</FilesMatch>\n")

def write_sitemap(key, site_dir, extra=()):
    canon = CFG["domains"][key]
    urls = [""] + list(extra)
    x = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f"<url><loc>{canon}/{u}</loc><lastmod>{TODAY}</lastmod><changefreq>monthly</changefreq><priority>{'1.0' if not u else '0.8'}</priority></url>\n" for u in urls) + "</urlset>"
    open(os.path.join(site_dir, "sitemap.xml"), "w", encoding="utf-8").write(x)

def make_og(site_dir, html_inner, fonts_css_inline):
    """OG slika 1200x630 iz HTML-a (isti fontovi kao stranica) preko headless Chrome."""
    p = os.path.join(site_dir, "_og.html")
    open(p, "w", encoding="utf-8").write(f'<!doctype html><meta charset="utf-8"><style>{fonts_css_inline}html,body{{margin:0}}body{{width:1200px;height:630px;overflow:hidden}}</style>{html_inner}')
    out = os.path.join(site_dir, "img", "og.png")
    try:
        subprocess.run(["google-chrome", "--headless", "--no-sandbox", "--disable-gpu", "--hide-scrollbars", "--window-size=1200,630", "--virtual-time-budget=2500", f"--screenshot={out}", "file://" + p],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60)
    except Exception as ex:
        print("OG neuspjeh", ex)
    os.remove(p)

def build_main():
    d = os.path.join(OUT, "main")
    if os.path.exists(d): shutil.rmtree(d)
    os.makedirs(d)
    js = gen_js2(sets_for(MAIN_ORDER, ["poziv"]), MAIN_ORDER, CFG["brand"], "ti", CFG)
    fav = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><rect width="48" height="48" rx="14" fill="{MAIN_P["a"]}"/><path d="M30.6 14.6A7 7 0 1 0 24 24" fill="none" stroke="#fff" stroke-width="5.5" stroke-linecap="round"/><path d="M24 24A7 7 0 1 1 17.4 33.4" fill="none" stroke="{MAIN_P["y"]}" stroke-width="5.5" stroke-linecap="round"/></svg>')
    write_assets("main", d, MAIN_SITE, None, None, None, "", "", logo_svg=logo_mark(96).replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" ', 1) if 'xmlns' not in logo_mark(96) else logo_mark(96), fav_svg=fav, wizard_js=js)
    css = BASE_CSS + WIZ2_CSS
    ff = font_faces("", MAIN_FONTS)
    title = "Svijet osiguranja: auto, dom, život, putno i obrt | Ponuda bez naknade"
    desc = "Sva osiguranja na jednom mjestu: auto, dom, životno, zdravstveno, putno i obrt. Zatraži ponudu u dva minute – savjetovanje je za tebe besplatno."
    kw = "osiguranje, online osiguranje, auto osiguranje, kasko osiguranje, životno osiguranje, osiguranje stana, osiguranje kuće, putno osiguranje, zdravstveno osiguranje, osiguranje obrta, zastupnik u osiguranju Zagreb, usporedba osiguranja"
    canon = CFG["domains"]["main"]
    page = head2(MAIN_SITE, title, desc, canon + "/", kw, "Svijet osiguranja – sva osiguranja na jednom mjestu", "", css, ff, MAIN_P["a"])
    page += B.schema({"name": CFG["brand"]}, canon, title, desc, MAIN_FAQS, [("Početna", "/")])
    page += main_body()
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(infomode.finalize(page))
    for k, v in SUBS.items(): sub_page(k, v)
    write_sitemap("main", d, [k + "/" for k in SUBS])
    og = (f'<div style="width:1200px;height:630px;background:{MAIN_P["a"]};position:relative;font-family:Figtree,sans-serif;color:#fff">'
          f'<div style="position:absolute;right:-120px;top:-140px;width:560px;height:560px;border-radius:50%;background:{MAIN_P["y"]}"></div>'
          f'<div style="position:absolute;left:70px;top:64px;display:flex;align-items:center;gap:18px">{logo_mark(84)}<div style="font-size:44px;font-weight:800;letter-spacing:-1px">Svijet osiguranja</div></div>'
          f'<div style="position:absolute;left:70px;top:230px;font-size:96px;line-height:1;font-weight:800;letter-spacing:-3px;width:900px">Sva osiguranja na jednom mjestu.</div>'
          f'<div style="position:absolute;left:70px;bottom:62px;font-size:34px;font-weight:600;opacity:.92">Auto · dom · život · putovanja · posao</div></div>')
    make_og(d, og, ff.replace("url(fonts/", "url(../../fonts/").replace("url(", "url(file://" + os.path.join(HERE, "assets") + "/").replace("file://" + os.path.join(HERE, "assets") + "/../../fonts/", "file://" + os.path.join(HERE, "assets") + "/fonts/"))

def sub_page(slug, d):
    pref = "../"; canon = CFG["domains"]["main"]; url = f"{canon}/{slug}/"
    css = BASE_CSS + WIZ2_CSS + ".sub-hero{padding:44px 0 64px}"
    ff = font_faces(pref, MAIN_FONTS)
    page = head2(MAIN_SITE, d["title"], d["desc"], url, d["kw"], d["h1"], pref, css, ff, MAIN_P["a"])
    org = {"@type": ["InsuranceAgency", "LocalBusiness"], "@id": canon + "/#org", "name": CFG["brand"], "url": canon + "/", "telephone": CFG["phone_tel"], "email": CFG["email"],
           "address": {"@type": "PostalAddress", "streetAddress": CFG["street"], "addressLocality": CFG["city"], "postalCode": CFG["postal"], "addressCountry": "HR"}}
    graph = [org, {"@type": "WebPage", "@id": url + "#page", "url": url, "name": d["title"], "description": d["desc"], "inLanguage": "hr-HR", "isPartOf": {"@id": canon + "/#web"}, "dateModified": TODAY},
             {"@type": "Service", "name": d["menu"], "serviceType": d["menu"], "provider": {"@id": canon + "/#org"}, "areaServed": {"@type": "Country", "name": "Hrvatska"}, "description": d["desc"]},
             {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Početna", "item": canon + "/"}, {"@type": "ListItem", "position": 2, "name": "Osiguranja", "item": canon + "/#osiguranja"}, {"@type": "ListItem", "position": 3, "name": d["menu"], "item": url}]},
             {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in d["faqs"]]}]
    page += '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False) + '</script>\n</head>\n'
    ticks = "".join(f"<li>{e(x)}</li>" for x in d["cover"][:3])
    page += header_main(pref)
    page += f'''<section class="hero sub-hero"><div class="wrap" style="align-items:start"><div><nav class="crumbs" aria-label="Breadcrumb" style="padding-top:0;margin-bottom:18px"><a href="../">Početna</a> › <a href="../#osiguranja">Osiguranja</a> › {e(d["menu"])}</nav>
<span class="kick">{e(d["group"])}</span><h1 style="font-size:clamp(2.1rem,4.4vw,3.4rem)">{e(d["h1"])}</h1><p class="lead">{e(d["lead"])}</p><ul class="ticks">{ticks}</ul>
<div style="display:flex;gap:12px;flex-wrap:wrap"><button type="button" class="btn" data-open="{B.SUBSET[slug]}">Zatraži ponudu</button>{phone_link("btn o")}</div></div>
{form_card(B.SUBSET[slug])}</div></section>
<section class="soft"><div class="wrap two"><div class="prose"><h2>Što osiguranje obično pokriva</h2><ul>{"".join(f"<li>{e(x)}</li>" for x in d["cover"])}</ul>
<h2>Što utječe na cijenu</h2><ul>{"".join(f"<li>{e(x)}</li>" for x in d["factors"])}</ul>
<h2>Savjeti prije ugovaranja</h2><ul>{"".join(f"<li>{e(x)}</li>" for x in d["tips"])}</ul>
<p class="note">Opće informacije, ne ponuda. Konkretna pokrića, isključenja i cijene određuju se ugovorom s odabranim društvom za osiguranje.</p></div>
<div><div class="panel" style="background:#fff"><h3>Kako do ponude</h3><ol style="padding-left:20px;color:var(--ink2)"><li>Odgovori na nekoliko pitanja ili nas nazovi.</li><li>Mi pripremimo ponude i objasnimo razlike.</li><li>Ti odlučiš – polica se sklapa tek kad ti želiš.</li></ol><p style="color:var(--ink2);margin:0">Savjetovanje je za tebe besplatno.</p></div></div></div></section>
<section id="faq"><div class="wrap" style="max-width:860px"><div class="sec-head"><h2>Česta pitanja: {e(d["menu"].lower())}</h2></div>{faq_html(d["faqs"])}</div></section>
<section class="soft"><div class="wrap"><div class="sec-head"><h2>Možda te zanima i</h2></div><div class="mini">{"".join(f'<a class="mc" href="../{k}/"><span class="t">{obj(SUBOBJ[k])}</span><span><h3>{e(v["menu"])}</h3><p>{e(v["sub"])}</p></span></a>' for k,v in list(SUBS.items()) if k!=slug)[:9000]}</div></div></section>
'''
    foot_links = '<h3>Osiguranja</h3>' + "".join(f'<a href="../{k}/">{e(v["menu"])}</a>' for k, v in SUBS.items())
    page += footer2(MAIN_SITE, foot_links, "ti", pref, MEGA_JS)
    os.makedirs(os.path.join(OUT, "main", slug), exist_ok=True)
    open(os.path.join(OUT, "main", slug, "index.html"), "w", encoding="utf-8").write(infomode.finalize(page))

if __name__ == "__main__":
    which = sys.argv[1:] or ["main"]
    if "main" in which: build_main()
    print("OK", which)
