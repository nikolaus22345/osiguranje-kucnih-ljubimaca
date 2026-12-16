# -*- coding: utf-8 -*-
"""Generator: 1 glavna + 5 nišnih SEO stranica. Pokretanje: python3 build.py
Sve kontakt podatke mijenjate u config.json pa ponovno pokrenete skriptu."""
import json, os, html, datetime, shutil, sys, re

CFG = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "config.json"), encoding="utf-8"))
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sites")
TODAY = datetime.date.today().isoformat()
e = html.escape

CSS = """
:root{--ink:#0f2a2e;--ink2:#41595c;--bg:#fffaf3;--card:#ffffff;--line:#e7dfd2;--acc:#0e8f83;--acc-d:#096a61;--acc-l:#dff5ef;--pop:#ff6b4a;--pop-d:#e4502f;--r:20px;--onpop:#fff;--poptint:#fff0ec}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;font-family:'DM Sans',system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:var(--ink);background:var(--bg);line-height:1.65;font-size:17px}
h1,h2,h3{font-family:'Plus Jakarta Sans','DM Sans',sans-serif;line-height:1.12;letter-spacing:-.02em;margin:0 0 .5em}
h1{font-size:clamp(2.1rem,4.4vw,3.3rem);font-weight:800}h2{font-size:clamp(1.7rem,3.6vw,2.5rem);font-weight:800}h3{font-size:1.2rem;font-weight:700}
a{color:var(--acc-d)}img{max-width:100%;height:auto;display:block}
.wrap{max-width:1160px;margin:0 auto;padding:0 22px}
.skip{position:absolute;left:-999px}.skip:focus{left:10px;top:10px;background:#fff;padding:8px 12px;z-index:99}
header.top{position:sticky;top:0;z-index:20;background:color-mix(in srgb,var(--bg) 92%,transparent);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
.nav{display:flex;align-items:center;justify-content:space-between;gap:16px;min-height:68px}
.logo{display:flex;align-items:center;gap:10px;text-decoration:none;color:var(--ink);font-family:'Plus Jakarta Sans',sans-serif;font-weight:800;font-size:1.3rem}
.logo i.free{background:none;width:auto;height:auto;border-radius:0;display:block;flex:none}.logo .wm{display:block;line-height:1.05}.logo b{font-weight:800;letter-spacing:-.03em}.logo em{margin-left:.28em;font-weight:700}.logo em{font-style:normal;color:var(--acc)}.logo span{white-space:nowrap;font-size:1.4rem;display:flex;flex-direction:column;line-height:1}.logo small{font:600 .62rem 'DM Sans';letter-spacing:.14em;text-transform:uppercase;color:var(--ink2);margin-top:3px}.logo i{width:40px;height:40px;border-radius:13px;background:var(--acc);display:grid;place-items:center;color:#fff;font-style:normal}
.nav nav{display:flex;gap:22px;align-items:center}.nav nav a{text-decoration:none;color:var(--ink2);font-weight:600;font-size:.96rem}.nav nav a:hover{color:var(--acc-d)}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;background:var(--pop);color:var(--onpop);border:0;border-radius:999px;padding:14px 26px;font:700 1rem 'DM Sans',sans-serif;text-decoration:none;cursor:pointer;box-shadow:0 8px 20px -8px var(--pop);transition:.18s}
.btn:hover{background:var(--pop-d);transform:translateY(-2px)}.btn.ghost{background:transparent;color:var(--ink);border:2px solid var(--ink);box-shadow:none}.btn.ghost:hover{background:var(--ink);color:#fff}
.hero{padding:56px 0 40px;background:radial-gradient(900px 400px at 85% -10%,var(--acc-l),transparent 70%)}
.hero-grid{display:grid;grid-template-columns:1.15fr .85fr;gap:44px;align-items:start}
.eyebrow{display:inline-block;background:var(--acc-l);color:var(--acc-d);font-weight:700;font-size:.82rem;letter-spacing:.06em;text-transform:uppercase;padding:6px 14px;border-radius:999px;margin-bottom:18px}
.hero p.lead{font-size:1.18rem;color:var(--ink2);max-width:36em}
.ticks{list-style:none;padding:0;margin:22px 0;display:grid;gap:8px}.ticks li{padding-left:30px;position:relative;font-weight:600}
.ticks li:before{content:"";position:absolute;left:0;top:5px;width:20px;height:20px;border-radius:50%;background:var(--acc) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 20 20'%3E%3Cpath d='M5.5 10.5l3 3 6-6.5' fill='none' stroke='white' stroke-width='2.2' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E")}
.cta-row{display:flex;gap:12px;flex-wrap:wrap;margin-top:8px}
.quote{background:var(--card);border:1px solid var(--line);border-radius:28px;padding:28px;box-shadow:0 30px 60px -30px rgba(15,42,46,.35)}
.quote h2{font-size:1.5rem;margin-bottom:6px}.quote small{color:var(--ink2)}
label{display:block;font-weight:700;font-size:.9rem;margin:14px 0 6px}
input,select,textarea{width:100%;font:inherit;padding:13px 14px;border:1.5px solid var(--line);border-radius:14px;background:#fff;color:var(--ink)}
input:focus,select:focus,textarea:focus{outline:3px solid var(--acc-l);border-color:var(--acc)}
.chk{display:flex;gap:10px;align-items:flex-start;font-size:.85rem;color:var(--ink2);margin:14px 0}.chk input{width:auto;margin-top:5px}
.quote .btn{width:100%;margin-top:6px}
.hero .art{display:none}.art{margin-top:26px}.art img{margin:auto;filter:drop-shadow(0 24px 30px rgba(15,42,46,.18))}
.trust{display:flex;flex-wrap:wrap;gap:12px 30px;justify-content:center;padding:22px 0;border-block:1px solid var(--line);background:#fff;font-weight:700;color:var(--ink2);font-size:.95rem}
.trust span:before{content:"✓";color:var(--acc);margin-right:8px}
section{padding:72px 0}section.alt{background:#fff}section.dark{background:var(--ink);color:#fff}section.dark p{color:#c7d6d4}
.sec-head{max-width:700px;margin-bottom:34px}.sec-head p{color:var(--ink2);font-size:1.08rem}
.grid{display:grid;gap:18px;grid-template-columns:repeat(auto-fill,minmax(250px,1fr))}
.card{background:var(--card);border:1px solid var(--line);border-radius:var(--r);padding:24px;transition:.2s;position:relative}
.card:hover{transform:translateY(-4px);box-shadow:0 20px 40px -24px rgba(15,42,46,.4);border-color:var(--acc)}
.card .ic{width:46px;height:46px;border-radius:14px;background:var(--acc-l);display:grid;place-items:center;font-size:1.4rem;margin-bottom:14px}
.card p{margin:0;color:var(--ink2);font-size:.97rem}.card .tag{position:absolute;top:18px;right:18px;font-size:.72rem;font-weight:700;background:var(--poptint);color:var(--ink);padding:3px 10px;border-radius:99px}
.steps{counter-reset:s;display:grid;gap:18px;grid-template-columns:repeat(auto-fit,minmax(240px,1fr))}
.step{background:rgba(255,255,255,.08);border-radius:var(--r);padding:26px}.step:before{counter-increment:s;content:counter(s);display:grid;place-items:center;width:42px;height:42px;border-radius:50%;background:var(--pop);color:var(--onpop);font:800 1.2rem 'Plus Jakarta Sans',sans-serif;margin-bottom:14px}
.step h3{color:#fff}.step p{margin:0}
.cmp{width:100%;border-collapse:separate;border-spacing:0;background:#fff;border:1px solid var(--line);border-radius:var(--r);overflow:hidden;font-size:.97rem}
.cmp th,.cmp td{padding:15px 18px;text-align:left;border-bottom:1px solid var(--line);vertical-align:top}.cmp th{background:var(--acc-l);color:var(--ink)}.cmp tr:last-child td{border-bottom:0}
.tbl-wrap{overflow-x:auto}
.two{display:grid;grid-template-columns:1fr 1fr;gap:44px;align-items:start}
.prose p{color:var(--ink2)}.prose h2{margin-top:1.3em}.prose h2:first-child{margin-top:0}.prose ul{color:var(--ink2);padding-left:20px}
.note{background:#fff7e0;border:1px solid #f1dc9a;border-radius:8px;padding:16px 20px;font-size:.93rem;color:#5d4a07}
details{background:#fff;border:1px solid var(--line);border-radius:16px;padding:0 22px;margin-bottom:12px}
summary{cursor:pointer;font-weight:700;padding:18px 0;list-style:none;display:flex;justify-content:space-between;gap:14px}summary::after{content:"+";font-size:1.5rem;line-height:1;color:var(--acc)}
details[open] summary::after{content:"–"}details p{margin:0 0 18px;color:var(--ink2)}
.final{background:linear-gradient(135deg,var(--acc),var(--acc-d));color:#fff;border-radius:32px;padding:54px 38px;text-align:center}.final p{color:#d9f3ee;max-width:40em;margin:0 auto 22px}
footer{background:var(--ink);color:#b8cbc9;padding:48px 0 30px;font-size:.92rem}footer a{color:#fff}footer .fg{display:grid;grid-template-columns:1.4fr 1fr 1fr;gap:30px}footer h3{color:#fff;font-size:1rem}
footer .legal{border-top:1px solid #24464b;margin-top:28px;padding-top:20px;font-size:.82rem;line-height:1.6}
.crumbs{font-size:.88rem;color:var(--ink2);padding:16px 0 0}.crumbs a{color:var(--ink2)}
.float{position:fixed;right:16px;bottom:16px;z-index:30;display:none}
@media(max-width:860px){.hero-grid,.two,footer .fg{grid-template-columns:1fr}.nav nav a:not(.btn){display:none}section{padding:52px 0}.float{display:block}.hero{padding-top:34px}}
@media(prefers-reduced-motion:reduce){*{transition:none!important;scroll-behavior:auto!important}}
"""

ANCHOR_FAV='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><circle cx="24" cy="24" r="24" fill="#00A86B"/><path d="M9.500 32a14.500 14.500 0 0 1 29 0" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round"/><circle cx="24" cy="31" r="5.500" fill="#FFC83D"/></svg>'
# ---------- SVG ilustracije (originalne) ----------
def svg(kind, acc, pop):
    base = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 440" width="560" height="440"><rect x="30" y="40" width="500" height="360" rx="60" fill="{acc}" opacity=".13"/><circle cx="440" cy="110" r="46" fill="{pop}" opacity=".9"/>'
    g = {
    "main": f'<defs><clipPath id="lh"><circle cx="220" cy="230" r="120"/></clipPath></defs><circle cx="220" cy="230" r="120" fill="{acc}"/><circle cx="340" cy="230" r="120" fill="#12b5e5"/><circle cx="340" cy="230" r="120" fill="{pop}" clip-path="url(#lh)"/><path d="M262 232l24 24 44-50" fill="none" stroke="#0a1f44" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/>',
    "dronovi": f'<g stroke="#0f2a2e" stroke-width="10" stroke-linecap="round"><path d="M150 170l90 60M410 170l-90 60"/><path d="M130 160h60M370 160h60"/></g><ellipse cx="160" cy="154" rx="52" ry="9" fill="{acc}"/><ellipse cx="400" cy="154" rx="52" ry="9" fill="{acc}"/><rect x="215" y="215" width="130" height="64" rx="28" fill="#0f2a2e"/><circle cx="280" cy="262" r="20" fill="{pop}"/><circle cx="280" cy="262" r="8" fill="#fff"/><path d="M200 330q80 36 160 0" fill="none" stroke="{acc}" stroke-width="8" stroke-dasharray="4 14" stroke-linecap="round"/>',
    "ljubimci": f'<ellipse cx="280" cy="270" rx="80" ry="66" fill="#0f2a2e"/><ellipse cx="170" cy="200" rx="34" ry="46" fill="#0f2a2e" transform="rotate(-18 170 200)"/><ellipse cx="390" cy="200" rx="34" ry="46" fill="#0f2a2e" transform="rotate(18 390 200)"/><ellipse cx="236" cy="150" rx="32" ry="44" fill="#0f2a2e" transform="rotate(-8 236 150)"/><ellipse cx="324" cy="150" rx="32" ry="44" fill="#0f2a2e" transform="rotate(8 324 150)"/><path d="M280 330c-46-30-60-56-40-76 18-16 34-6 40 8 6-14 22-24 40-8 20 20 6 46-40 76z" fill="{pop}"/>',
    "satovi": f'<rect x="236" y="60" width="88" height="90" rx="14" fill="#0f2a2e"/><rect x="236" y="290" width="88" height="90" rx="14" fill="#0f2a2e"/><circle cx="280" cy="220" r="104" fill="#0f2a2e"/><circle cx="280" cy="220" r="86" fill="#fffaf3"/><g stroke="#0f2a2e" stroke-width="6" stroke-linecap="round"><path d="M280 146v14M280 280v14M206 220h14M340 220h14"/></g><path d="M280 220V170M280 220l36 22" stroke="{pop}" stroke-width="9" stroke-linecap="round"/><circle cx="280" cy="220" r="9" fill="{acc}"/><rect x="384" y="206" width="22" height="28" rx="6" fill="{acc}"/>',
    "romobili": f'<circle cx="150" cy="340" r="42" fill="#0f2a2e"/><circle cx="150" cy="340" r="16" fill="{acc}"/><circle cx="410" cy="340" r="42" fill="#0f2a2e"/><circle cx="410" cy="340" r="16" fill="{acc}"/><path d="M150 340h210l-30-230h60" fill="none" stroke="#0f2a2e" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/><rect x="190" y="300" width="170" height="30" rx="12" fill="{pop}"/><path d="M262 205l18-26 24 6" stroke="{acc}" stroke-width="12" stroke-linecap="round" fill="none"/><path d="M118 130l30 26-18 0 18 34-34-30h20z" fill="{pop}"/>',
    "apartmani": f'<path d="M110 220L280 90l170 130v150H110z" fill="#0f2a2e"/><path d="M96 228L280 80l184 148" fill="none" stroke="{acc}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/><rect x="236" y="270" width="88" height="100" rx="12" fill="{pop}"/><rect x="146" y="240" width="62" height="52" rx="10" fill="#fffaf3"/><rect x="352" y="240" width="62" height="52" rx="10" fill="#fffaf3"/><circle cx="310" cy="324" r="6" fill="#fff"/><path d="M420 190v-60h28v80" fill="#0f2a2e"/>',
    }
    return base + g[kind] + "</svg>"

# ---------- Zajednički dijelovi ----------
def head(site, title, desc, canon, kw, og_alt):
    return f'''<!doctype html>
<html lang="hr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="keywords" content="{e(kw)}">
<meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large">
<meta name="author" content="{e(site['name'])}">
<meta name="geo.region" content="HR"><meta name="geo.placename" content="{e(CFG['city'])}">
<meta name="theme-color" content="{site['acc']}">
<link rel="canonical" href="{canon}/">
<link rel="alternate" hreflang="hr-HR" href="{canon}/">
<link rel="alternate" hreflang="x-default" href="{canon}/">
<link rel="icon" href="img/favicon.svg" type="image/svg+xml">
<meta property="og:locale" content="hr_HR"><meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canon}/"><meta property="og:site_name" content="{e(site['name'])}">
<meta property="og:image" content="{canon}/img/og.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{e(og_alt)}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{canon}/img/og.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preload" as="style" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap">
<style>{CSS.replace("--acc:#0e8f83","--acc:"+site['acc']).replace("--acc-d:#096a61","--acc-d:"+site['accd']).replace("--acc-l:#dff5ef","--acc-l:"+site['accl']).replace("--pop:#ff6b4a","--pop:"+site['pop']).replace("--pop-d:#e4502f","--pop-d:"+site['popd']).replace("--onpop:#fff","--onpop:"+site.get('onpop','#fff')).replace("--poptint:#fff0ec","--poptint:"+site.get('poptint','#fff0ec')).replace("--ink:#0f2a2e","--ink:"+site.get('ink','#0f2a2e')).replace("--ink2:#41595c","--ink2:"+site.get('ink2','#41595c')).replace("--line:#e7dfd2","--line:"+site.get('line','#e7dfd2')).replace("--bg:#fffaf3","--bg:"+site.get('bg','#fffaf3'))}</style>
'''

def schema(site, canon, name, desc, faqs, crumbs):
    addr = {"@type":"PostalAddress","streetAddress":CFG["street"],"addressLocality":CFG["city"],"postalCode":CFG["postal"],"addressCountry":"HR"}
    org = {"@type":["InsuranceAgency","LocalBusiness"],"@id":canon+"/#org","name":site["name"],"url":canon+"/","telephone":CFG["phone_tel"],"email":CFG["email"],
           "image":canon+"/img/og.png","logo":canon+"/img/logo.svg","address":addr,"areaServed":{"@type":"Country","name":"Hrvatska"},"priceRange":"€",
           "description":desc,"openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday"],"opens":"09:00","closes":"17:00"}],
           "contactPoint":{"@type":"ContactPoint","telephone":CFG["phone_tel"],"contactType":"customer service","areaServed":"HR","availableLanguage":["hr","en"]}}
    web = {"@type":"WebSite","@id":canon+"/#web","url":canon+"/","name":site["name"],"inLanguage":"hr-HR","publisher":{"@id":canon+"/#org"}}
    page = {"@type":"WebPage","@id":canon+"/#page","url":canon+"/","name":name,"description":desc,"inLanguage":"hr-HR","isPartOf":{"@id":canon+"/#web"},"about":{"@id":canon+"/#org"},"dateModified":TODAY,"primaryImageOfPage":{"@type":"ImageObject","url":canon+"/img/hero.svg"}}
    bc = {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":canon+u} for i,(n,u) in enumerate(crumbs)]}
    faq = {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]}
    return '<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@graph":[org,web,page,bc,faq]},ensure_ascii=False)+'</script>\n</head>\n'

def header(site, links):
    nav = "".join(f'<a href="{h}">{t}</a>' for t,h in links)
    return f'''<body>
<a class="skip" href="#main">Preskoči na sadržaj</a>
<header class="top"><div class="wrap nav">
<a class="logo" href="/" aria-label="{e(site['name'])} – početna"><i class="{'free' if site.get('freemark') else ''}" aria-hidden="true">{site['mark']}</i><span>{site.get('wordmark') or e(site['name'])}{('<small>'+site['tag']+'</small>') if site.get('tag') else ''}</span></a>
<nav aria-label="Glavna navigacija">{nav}<a class="btn" href="#ponuda">Zatraži ponudu</a></nav>
</div></header>
<main id="main">
'''

def form(site, setkey, title="Zatraži ponudu bez obveze", sub="Odgovorite na nekoliko kratkih pitanja. Bez obveze."):
    return f'''<div class="quote wiz" id="ponuda" data-set="{setkey}" aria-live="polite"><h2>{e(title)}</h2><p>{e(sub)}</p><noscript><p>Za slanje upita omogućite JavaScript ili nas nazovite: <a href="tel:{CFG['phone_tel']}">{e(CFG['phone_display'])}</a> · <a href="mailto:{CFG['email']}">{e(CFG['email'])}</a></p></noscript></div>'''

def faq_html(faqs):
    return "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q,a in faqs)

def footer(site, canon, extra_links):
    return f'''</main>
<footer><div class="wrap">
<div class="fg">
<div><h3>{e(site['name'])}</h3><p>{e(site['foot'])}</p></div>
<div><h3>Kontakt</h3><p>{e(CFG['street'])}, {e(CFG['postal'])} {e(CFG['city'])}<br><a href="tel:{CFG['phone_tel']}">{e(CFG['phone_display'])}</a><br><a href="mailto:{CFG['email']}">{e(CFG['email'])}</a><br>Pon–Pet 9–17 h</p></div>
<div><h3>Na stranici</h3><p>{extra_links}</p></div>
</div>
<div class="legal" id="privatnost"><strong>Pravne informacije.</strong> {e(CFG['legal_name'])}, {e(CFG['street'])}, {e(CFG['city'])}. OIB: {e(CFG['oib'])}. Status distribucije osiguranja: {e(CFG['hanfa'])}. Nadzor nad distribucijom osiguranja provodi Hrvatska agencija za nadzor financijskih usluga (Hanfa). Informacije na stranici općenite su naravi i ne predstavljaju ponudu ni savjet; uvjeti, pokrića, isključenja i cijene ovise o odabranom društvu za osiguranje i utvrđuju se ugovorom o osiguranju. Podatke koje pošaljete koristimo isključivo za pripremu ponude i kontakt te ih ne dijelimo bez vaše privole, u skladu s Uredbom (EU) 2016/679 (GDPR); pravo na pristup, ispravak i brisanje ostvarujete e-poštom. Pritužbe: {e(CFG['email'])}.<br>© {datetime.date.today().year} {e(CFG['legal_name'])}</div>
</div></footer>
<a class="btn float" href="tel:{CFG['phone_tel']}" aria-label="Nazovi {e(CFG['phone_display'])}">📞 Nazovi</a>
<script src="js/wizard.js" defer></script>
</body></html>
'''

def write_site(key, site, body, title, desc, faqs, kw, crumbs_extra=None):
    canon = CFG["domains"][key]
    d = os.path.join(OUT, key); os.makedirs(os.path.join(d, "img"), exist_ok=True)
    open(os.path.join(d, "img", "hero.svg"), "w", encoding="utf-8").write(svg(site["art"], site["acc"], site["pop"]))
    open(os.path.join(d, "img", "favicon.svg"), "w", encoding="utf-8").write(ANCHOR_FAV.format(acc=site["acc"]) if site["mark"].startswith("<svg") else f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="16" fill="{site["acc"]}"/><text x="32" y="44" font-size="34" text-anchor="middle" fill="#fff" font-family="Arial" font-weight="700">{e(site["mark"])}</text></svg>')
    if site.get("freemark"): open(os.path.join(d,"img","logo.svg"),"w",encoding="utf-8").write(site["mark"].replace('<svg ','<svg xmlns="http://www.w3.org/2000/svg" ',1))
    else: open(os.path.join(d,"img","logo.svg"),"w",encoding="utf-8").write(open(os.path.join(d,"img","favicon.svg"),encoding="utf-8").read())
    try:
        from PIL import Image, ImageDraw, ImageFont
        im = Image.new("RGB",(1200,630),site["acc"]); dr = ImageDraw.Draw(im)
        dr.ellipse((820,-120,1320,380),fill=site["pop"])
        try: f1=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",64); f2=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",34)
        except Exception: f1=f2=ImageFont.load_default()
        words=site["og"].split(); lines=[];cur=""
        for w in words:
            if len(cur+" "+w)>24: lines.append(cur);cur=w
            else: cur=(cur+" "+w).strip()
        lines.append(cur)
        for i,l in enumerate(lines): dr.text((70,150+i*84),l,font=f1,fill="white")
        dr.text((70,520),site["name"]+" · "+CFG["city"],font=f2,fill="white")
        im.save(os.path.join(d,"img","og.png"))
    except Exception as ex: print("OG skip",ex)
    os.makedirs(os.path.join(d,"js"),exist_ok=True)
    open(os.path.join(d,"js","wizard.js"),"w",encoding="utf-8").write(gen_js(MAIN_SETS if key=="main" else [key],site["name"]))
    crumbs = [("Početna","/")] + (crumbs_extra or [])
    page = head(site,title,desc,canon,kw,site["og"]) + schema(site,canon,title,desc,faqs,crumbs) + body
    open(os.path.join(d,"index.html"),"w",encoding="utf-8").write(page)
    open(os.path.join(d,"robots.txt"),"w").write(f"User-agent: *\nAllow: /\nSitemap: {canon}/sitemap.xml\n")
    open(os.path.join(d,"sitemap.xml"),"w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.w3.org/2005/Atom">\n</urlset>'.replace("http://www.w3.org/2005/Atom","http://www.sitemaps.org/schemas/sitemap/0.9").replace("</urlset>",f"<url><loc>{canon}/</loc><lastmod>{TODAY}</lastmod><changefreq>monthly</changefreq><priority>1.0</priority></url>\n</urlset>"))
    open(os.path.join(d,".htaccess"),"w").write("RewriteEngine On\nRewriteCond %{HTTPS} off\nRewriteRule ^(.*)$ https://%{HTTP_HOST}/$1 [R=301,L]\nAddOutputFilterByType DEFLATE text/html text/css image/svg+xml\n<FilesMatch \"\\.(svg|png)$\">\nHeader set Cache-Control \"max-age=2592000\"\n</FilesMatch>\n")

STEPS = [("Javite nam što osiguravate","Ispunite kratki upit ili nas nazovite – dovoljno je nekoliko podataka."),
         ("Usporedimo ponude","Pregledamo uvjete dostupnih društava za osiguranje i pripremimo prijedlog koji odgovara vašoj situaciji."),
         ("Vi odlučite","Sve objasnimo na hrvatskom, bez sitnih slova. Polica se sklapa tek kad vi to želite.")]
def steps_html(steps=STEPS):
    return '<section class="dark"><div class="wrap"><div class="sec-head"><h2>Kako to funkcionira</h2><p>Tri koraka, bez čekaonica.</p></div><div class="steps">'+"".join(f"<div class='step'><h3>{e(a)}</h3><p>{e(b)}</p></div>" for a,b in steps)+"</div></div></section>"

sys_path_hack=1
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from icons import svg as ICO, P as ICOP
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"wizard.py"),encoding="utf-8").read())
CSS += WIZ_CSS + PREMIUM_CSS
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"content.py"),encoding="utf-8").read())

if __name__ == "__main__":
    if os.path.exists(OUT): shutil.rmtree(OUT)
    build_all()
    for root_,_,fs in os.walk(OUT):
        for fn in fs:
            if fn.endswith(".html"):
                p=os.path.join(root_,fn);x=open(p,encoding="utf-8").read()
                x=re.sub(r'(<(?:div|span) class="(?:ic|mic)"[^>]*>)([^<]{1,4})(</(?:div|span)>)',lambda m:m.group(1)+ICO(m.group(2))+m.group(3),x)
                open(p,"w",encoding="utf-8").write(x)
    print("Gotovo:", OUT)
