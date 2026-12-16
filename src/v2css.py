# -*- coding: utf-8 -*-
"""Zajednički CSS sustav v2 (svaka stranica ga boji svojim varijablama) + @font-face za samostalno hostirane fontove."""

LATIN = "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+2074,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD"
LATIN_EXT = "U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF"

def font_faces(pref, fams):
    """fams: lista (obitelj, datoteka-slug, tip) gdje je tip 'var' (variabilni 300-900) ili težine ('500','600','700')"""
    out = []
    for fam, slug, kind in fams:
        if kind == "var":
            for sub, rng in (("latin", LATIN), ("latin-ext", LATIN_EXT)):
                out.append(f"@font-face{{font-family:'{fam}';font-style:normal;font-weight:300 900;font-display:swap;src:url({pref}fonts/{slug}-{sub}-wght-normal.woff2) format('woff2');unicode-range:{rng}}}")
        else:
            for w in kind.split(","):
                for sub, rng in (("latin", LATIN), ("latin-ext", LATIN_EXT)):
                    out.append(f"@font-face{{font-family:'{fam}';font-style:normal;font-weight:{w};font-display:swap;src:url({pref}fonts/{slug}-{sub}-{w}-normal.woff2) format('woff2');unicode-range:{rng}}}")
    return "\n".join(out)

CHECK = "url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 20 20'%3E%3Cpath d='M5 10.500l3.200 3.200 6.800-7' fill='none' stroke='white' stroke-width='2.600' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E\")"

BASE_CSS = """
:root{--ink:#0E1B4D;--ink2:#46507A;--bg:#fff;--soft:#EEF3FF;--line:#DCE4F7;--brand:#2A5CFF;--brand-d:#1B43D1;--brand-l:#E4ECFF;--cta:#FFC233;--cta-d:#F0A500;--on-cta:#0E1B4D;--dark:#0E1B4D;--r:28px;--ro:18px;--rq:32px;--fd:'Figtree',system-ui,sans-serif;--fb:'Figtree',system-ui,sans-serif;--hw:800;--hls:-.025em;--rbtn:999px}
*{box-sizing:border-box}html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{margin:0;font:500 17px/1.62 var(--fb);color:var(--ink);background:var(--bg);overflow-x:hidden}
h1,h2,h3,h4{font-family:var(--fd);margin:0 0 .5em;letter-spacing:var(--hls);line-height:1.08;color:var(--ink);font-weight:var(--hw)}
h1{font-size:clamp(2.35rem,5vw,4rem)}h2{font-size:clamp(1.75rem,3.5vw,2.65rem)}h3{font-size:1.25rem;font-weight:750}
a{color:var(--brand-d)}img,svg{max-width:100%}
.wrap{max-width:1200px;margin:0 auto;padding:0 24px}
.skip{position:absolute;left:-999px}.skip:focus{left:10px;top:10px;background:#fff;padding:8px 12px;z-index:99}
:focus-visible{outline:3px solid var(--brand);outline-offset:3px;border-radius:6px}
/* zaglavlje */
.hdr{position:sticky;top:0;z-index:40;background:#fff;border-bottom:1px solid var(--line)}
.nav{display:flex;align-items:center;justify-content:space-between;gap:18px;height:76px}
.logo{display:flex;align-items:center;gap:12px;text-decoration:none;color:var(--ink);flex:none}.logo svg{display:block;flex:none}
.wm{font:var(--hw) 1.32rem/1 var(--fd);letter-spacing:-.03em;white-space:nowrap}.wm em{font-style:normal;color:var(--brand)}.wm small{display:block;font:700 .64rem var(--fb);letter-spacing:.02em;color:var(--ink2);margin-top:4px}
.menu{display:flex;gap:2px;align-items:center;margin-left:auto}
.menu>a,.menu .has-mega>button{background:none;border:0;padding:10px 14px;border-radius:999px;font:700 .98rem var(--fb);color:var(--ink);text-decoration:none;cursor:pointer}
.menu>a:hover,.menu .has-mega>button:hover,.menu .has-mega>button[aria-expanded=true]{background:var(--soft)}
.has-mega>button:after{content:"";display:inline-block;width:7px;height:7px;border:solid currentColor;border-width:0 2px 2px 0;transform:rotate(45deg);margin:0 0 3px 9px}
.tel{display:inline-flex;align-items:center;gap:9px;background:var(--cta);color:var(--on-cta);padding:12px 20px;border-radius:var(--rbtn,999px);font:800 1rem var(--fb);text-decoration:none;white-space:nowrap;flex:none;transition:background .15s}
.tel:hover{background:var(--cta-d)}.tel .ico{width:18px;height:18px}
.mnav{display:none;position:relative;border:0;padding:0;margin:0;background:none;border-radius:0}.mnav summary::after{display:none}.mnav summary{padding:0}.mnav summary{list-style:none;width:46px;height:46px;border-radius:14px;background:var(--soft);display:grid;place-items:center;cursor:pointer;font-size:0}
.mnav summary{position:relative}.mnav summary:before{content:"";position:absolute;left:13px;top:22px;width:20px;height:2px;background:var(--ink);box-shadow:0 -7px 0 var(--ink),0 7px 0 var(--ink)}
.mnav div{position:absolute;right:0;top:56px;background:#fff;border:1px solid var(--line);border-radius:20px;padding:10px;min-width:230px;box-shadow:0 24px 50px -20px rgba(14,27,77,.35)}
.mnav a{display:block;padding:12px 14px;border-radius:12px;color:var(--ink);font-weight:700;text-decoration:none}.mnav a:hover{background:var(--soft)}
/* gumbi */
.btn{display:inline-flex;align-items:center;justify-content:center;gap:9px;background:var(--cta);color:var(--on-cta);border:2px solid var(--cta);border-radius:var(--rbtn,999px);padding:14px 26px;font:800 1rem var(--fb);text-decoration:none;cursor:pointer;transition:background .15s,border-color .15s,transform .15s}
.btn:hover{background:var(--cta-d);border-color:var(--cta-d);transform:translateY(-2px)}
.btn.o{background:transparent;border-color:currentColor;color:var(--ink)}.btn.o:hover{background:var(--ink);border-color:var(--ink);color:#fff}
.btn.w{background:#fff;border-color:#fff;color:var(--ink)}.btn.w:hover{background:var(--soft);border-color:var(--soft)}
.btn.s{padding:10px 20px;font-size:.95rem}.btn .ico{width:18px;height:18px}
/* traka za brzi unos */
.strip{background:var(--dark);color:#fff}
.strip .wrap{display:flex;align-items:center;justify-content:space-between;gap:20px 36px;padding-top:18px;padding-bottom:18px;flex-wrap:wrap}
.strip h2{font-size:1.4rem;color:#fff;margin:0;letter-spacing:-.02em}.strip p{margin:3px 0 0;font-size:.9rem;color:rgba(255,255,255,.72)}.strip p a,.strip p button{color:#fff;font-weight:800;background:none;border:0;padding:0;font:inherit;font-weight:800;text-decoration:underline;cursor:pointer}
.qf{display:flex;gap:12px;align-items:center;flex-wrap:wrap}
.plate{display:flex;align-items:stretch;background:#fff;border:2px solid #15171c;border-radius:10px;overflow:hidden;height:56px;box-shadow:0 0 0 3px rgba(255,255,255,.18)}
.plate b{background:#1B3FA8;color:#fff;width:32px;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;padding:0 0 6px;font:800 .62rem/1 var(--fb);letter-spacing:.04em;position:relative}
.plate b:before{content:"";position:absolute;top:7px;left:50%;width:14px;height:14px;margin-left:-7px;border-radius:50%;border:2px dotted #FFD84D}
.plate input{border:0;outline:0;font:800 1.55rem var(--fb);letter-spacing:.12em;text-transform:uppercase;width:190px;text-align:center;color:#15171c;background:#fff;padding:0 8px}
.plate input::placeholder{color:#B5B8C4}
/* hero */
.hero{background:var(--soft);padding:60px 0 76px;position:relative;overflow:hidden}
.hero .wrap{display:grid;grid-template-columns:1.02fr .98fr;gap:52px;align-items:center}
.kick{display:inline-block;font:800 .92rem var(--fb);color:var(--brand-d);margin-bottom:16px}
.hero h1{margin-bottom:.4em;max-width:11.5em}
.lead{font-size:1.2rem;color:var(--ink2);max-width:31em;margin:0 0 28px}
.qlinks{display:grid;gap:12px;max-width:540px}
.ql{display:flex;align-items:center;gap:16px;background:#fff;border:2px solid var(--line);border-radius:22px;padding:11px 14px 11px 11px;text-decoration:none;color:var(--ink);font:800 1.1rem var(--fb);cursor:pointer;width:100%;text-align:left;transition:border-color .15s,transform .15s,box-shadow .15s}
.ql:hover{border-color:var(--brand);transform:translateX(5px);box-shadow:0 14px 28px -18px rgba(14,27,77,.5)}
.ql .t{width:54px;height:54px;border-radius:16px;background:var(--brand-l);display:grid;place-items:center;flex:none}.ql .t svg{width:42px;height:42px}
.ql small{display:block;font:600 .85rem var(--fb);color:var(--ink2);margin-top:1px}
.ql .ar{margin-left:auto;width:38px;height:38px;border-radius:50%;background:var(--brand);color:#fff;display:grid;place-items:center;flex:none}.ql .ar svg{width:18px;height:18px}
.more-link{display:inline-block;margin-top:16px;font-weight:800;color:var(--brand-d)}
.obj{width:100%;height:100%;display:block}
/* scena s predmetima */
.stage{position:relative;max-width:540px;margin:0 auto;aspect-ratio:1/1;width:100%}
.stage .blob{position:absolute;inset:5%;background:var(--brand);border-radius:54% 46% 52% 48%/48% 54% 46% 52%}
.stage .dot{position:absolute;border-radius:50%;background:var(--cta)}
.stage .tl{position:absolute;background:#fff;border-radius:26px;padding:12px;box-shadow:0 22px 40px -18px rgba(14,27,77,.55)}
.stage .big{position:absolute;left:50%;top:50%;width:44%;transform:translate(-50%,-50%)}
.stage .stk{position:absolute;background:var(--cta);color:var(--on-cta);font:800 .95rem var(--fb);padding:10px 16px;border-radius:14px;transform:rotate(-5deg);box-shadow:0 14px 26px -14px rgba(14,27,77,.6)}
/* sekcije */
section{padding:88px 0}.band{background:var(--brand);color:#fff}.band h2{color:#fff}.soft{background:var(--soft)}
.sec-head{max-width:44em;margin:0 auto 44px;text-align:center}.sec-head p{color:var(--ink2);font-size:1.12rem;margin:0}.band .sec-head p{color:rgba(255,255,255,.85)}
.sec-head.l{margin-left:0;text-align:left}
.trust{background:#fff;border-bottom:1px solid var(--line);padding:20px 0}.trust .wrap{display:flex;flex-wrap:wrap;gap:12px 44px;justify-content:center}
.trust span{display:inline-flex;align-items:center;gap:10px;font-weight:750;font-size:.96rem}.trust .ico{width:22px;height:22px;color:var(--brand)}
.pgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}
.pc{background:#fff;color:var(--ink);border-radius:var(--r);padding:24px;display:flex;flex-direction:column}
.pc .tile{background:var(--brand-l);border-radius:22px;height:156px;display:grid;place-items:center;margin-bottom:20px;position:relative;overflow:hidden}.pc .tile svg{width:138px;height:138px}
.pc .badge{position:absolute;top:12px;left:12px;background:var(--cta);color:var(--on-cta);font:800 .76rem var(--fb);padding:5px 12px;border-radius:99px}
.pc h3{font-size:1.5rem;margin-bottom:6px}.pc p{color:var(--ink2);margin:0 0 16px;font-size:.98rem}
.ticks{list-style:none;padding:0;margin:0 0 22px;display:grid;gap:10px}.ticks li{display:flex;gap:11px;align-items:flex-start;font-weight:700;font-size:.97rem;line-height:1.4}
.ticks li:before{content:"";flex:none;width:22px;height:22px;border-radius:50%;margin-top:0;background:var(--brand) __CHECK__ center/13px no-repeat}
.pc .acts{margin-top:auto;display:flex;gap:10px;flex-wrap:wrap}
.chips{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin-top:40px}.chips h3{width:100%;text-align:center;color:#fff;font-size:1.15rem;margin:0 0 6px}
.chip{display:inline-flex;gap:9px;align-items:center;background:rgba(255,255,255,.13);color:#fff;border:1.5px solid rgba(255,255,255,.4);border-radius:var(--rbtn,999px);padding:10px 18px;font:750 .98rem var(--fb);cursor:pointer;text-decoration:none;transition:background .15s}
.chip:hover{background:#fff;color:var(--brand-d)}.chip .ico{width:20px;height:20px}
/* koraci */
.steps3{display:grid;grid-template-columns:repeat(3,1fr);gap:26px;position:relative}
.steps3:before{content:"";position:absolute;left:17%;right:17%;top:22px;height:3px;background:var(--brand-l)}
.s3{text-align:center;position:relative}.s3 .n{width:46px;height:46px;border-radius:50%;background:var(--brand);color:#fff;font:800 1.2rem var(--fd);display:grid;place-items:center;margin:0 auto 18px;position:relative;z-index:1;box-shadow:0 0 0 8px #fff}
.s3 .b{background:var(--soft);border-radius:var(--r);padding:26px 22px}.s3 h3{margin-bottom:8px}.s3 p{margin:0;color:var(--ink2)}
.callbar{background:var(--dark);color:#fff;border-radius:var(--r);padding:26px 34px;display:flex;align-items:center;justify-content:space-between;gap:20px;flex-wrap:wrap;margin-top:44px}
.callbar p{margin:0;font-size:1.15rem;font-weight:700;max-width:34em}.callbar .acts{display:flex;gap:10px;flex-wrap:wrap}
.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}.stat{background:#fff;border:2px solid var(--line);border-radius:var(--r);padding:26px 22px;text-align:center}
.stat b{display:block;font:var(--hw) 3rem/1 var(--fd);letter-spacing:-.04em;color:var(--brand);margin-bottom:8px}.stat span{color:var(--ink2);font-weight:650;font-size:.97rem;line-height:1.35;display:block}
.ask{background:var(--soft)}.ask .wrap{display:grid;grid-template-columns:.9fr 1.1fr;gap:56px;align-items:center}
.ask ul{margin:22px 0 0}.ask .after{margin-top:26px;background:#fff;border-radius:22px;padding:20px 22px;color:var(--ink2);font-size:.96rem}
.two{display:grid;grid-template-columns:1fr 1fr;gap:56px;align-items:start}
.prose p,.prose li{color:var(--ink2)}.prose h2{margin-top:1.5em;font-size:clamp(1.45rem,2.5vw,1.9rem)}.prose h2:first-child{margin-top:0}.prose ul{padding-left:20px}
.note{background:#FFF6DC;border:1px solid #F1DC9A;border-radius:16px;padding:16px 20px;font-size:.94rem;color:#5A4707}
.tbl-wrap{overflow-x:auto}.cmp{width:100%;border-collapse:separate;border-spacing:0;background:#fff;border:2px solid var(--line);border-radius:22px;overflow:hidden;font-size:.97rem}
.cmp th,.cmp td{padding:15px 18px;text-align:left;border-bottom:1px solid var(--line);vertical-align:top}.cmp th{background:var(--brand-l);color:var(--ink);font-weight:800}.cmp tr:last-child td{border-bottom:0}.cmp td:first-child{font-weight:750}
.panel{background:var(--soft);border-radius:var(--r);padding:34px}
.free{display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:center}
.mini{display:grid;gap:18px;grid-template-columns:repeat(3,1fr)}
.mc{display:flex;gap:16px;align-items:center;background:#fff;border:2px solid var(--line);border-radius:24px;padding:14px 18px 14px 14px;text-decoration:none;color:var(--ink);transition:border-color .15s,transform .15s}
.mc:hover{border-color:var(--brand);transform:translateY(-3px)}.mc .t{width:72px;height:72px;border-radius:18px;background:var(--brand-l);flex:none;padding:6px}
.mc h3{font-size:1.08rem;margin:0 0 2px}.mc p{margin:0;font-size:.9rem;color:var(--ink2);line-height:1.35}
.stepsd{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}.sd{background:var(--soft);border-radius:24px;padding:24px}.sd i{display:grid;place-items:center;width:40px;height:40px;border-radius:50%;background:var(--cta);color:var(--on-cta);font:800 1.1rem var(--fd);font-style:normal;margin-bottom:14px}.sd p{margin:0;color:var(--ink2);font-size:.96rem}
details{background:#fff;border:2px solid var(--line);border-radius:20px;padding:0 24px;margin-bottom:12px}
summary{cursor:pointer;font-weight:800;padding:20px 0;list-style:none;display:flex;justify-content:space-between;gap:14px;font-size:1.05rem}summary::-webkit-details-marker{display:none}
summary::after{content:"+";font-size:1.6rem;line-height:1;color:var(--brand);font-weight:700}details[open]{border-color:var(--brand)}details[open] summary::after{content:"–"}details p{margin:0 0 20px;color:var(--ink2)}
.final{background:var(--brand);color:#fff;border-radius:36px;padding:60px 36px;text-align:center;position:relative;overflow:hidden}.final h2{color:#fff}.final p{color:rgba(255,255,255,.88);max-width:36em;margin:0 auto 26px;font-size:1.12rem}
.crumbs{font-size:.88rem;color:var(--ink2);padding:18px 0 0}.crumbs a{color:var(--ink2)}
footer{background:var(--dark);color:#B9C3E8;padding:56px 0 34px;font-size:.94rem}footer a{color:#fff;text-underline-offset:3px}footer h3{color:#fff;font-size:1.02rem;margin-bottom:12px}
footer .fg{display:grid;grid-template-columns:1.3fr 1fr 1fr;gap:34px}footer .fl a{display:block;padding:3px 0;text-decoration:none}footer .fl a:hover{text-decoration:underline}
footer .legal{border-top:1px solid rgba(255,255,255,.16);margin-top:32px;padding-top:22px;font-size:.84rem;line-height:1.65}
.float{position:fixed;right:14px;bottom:14px;z-index:30;display:none}
/* mega izbornik */
.mega{display:none;position:absolute;left:0;right:0;top:100%;background:#fff;border-bottom:1px solid var(--line);box-shadow:0 36px 60px -30px rgba(14,27,77,.45)}.mega.open{display:block}
.mtabs{border-bottom:1px solid var(--line)}.mtabs .wrap{display:flex;gap:6px;padding-top:12px}.mt{background:none;border:0;font:800 1rem var(--fb);color:var(--ink2);padding:12px 20px;cursor:pointer;border-radius:14px 14px 0 0;border-bottom:3px solid transparent}.mt.on{color:var(--brand-d);border-bottom-color:var(--brand)}
.mp{display:none;padding:22px 0 30px}.mp.on{display:block}.mcols{display:grid;grid-template-columns:1.5fr 1fr;gap:44px}
.mi{display:flex;gap:14px;align-items:center;text-decoration:none;color:var(--ink);padding:10px 12px;border-radius:18px}.mi:hover{background:var(--soft)}.mi b{display:block;font:800 1.08rem var(--fb)}.mi small{color:var(--ink2);font-size:.9rem}
.mic{width:52px;height:52px;border-radius:16px;background:var(--brand-l);display:grid;place-items:center;flex:none;padding:5px}
.mo{background:var(--soft);border-radius:22px;padding:20px 22px}.mo h4{font:800 1rem var(--fb);margin:0 0 8px}.mo a{display:block;color:var(--ink);padding:8px 0;font-weight:700;text-decoration:none}.mo a:hover{color:var(--brand-d)}
@media(max-width:1020px){.menu>a,.menu .has-mega{display:none}.mnav{display:block;margin-left:auto}.tel span.n{display:none}.tel{padding:12px 14px}}
@media(max-width:430px){.hdr .nav>.tel{display:none}}
@media(max-width:940px){.hero .wrap,.ask .wrap,.two,.free{grid-template-columns:1fr}.pgrid,.mini{grid-template-columns:1fr 1fr}.stats{grid-template-columns:1fr 1fr}.stepsd{grid-template-columns:1fr 1fr}footer .fg{grid-template-columns:1fr}.mega{display:none!important}.stage{max-width:420px}section{padding:64px 0}}
@media(max-width:640px){.pgrid,.mini,.steps3,.stats,.stepsd{grid-template-columns:1fr}.steps3:before{display:none}.hero{padding:36px 0 52px}.float{display:inline-flex}.plate input{width:150px;font-size:1.3rem}.qf{width:100%}.qf .btn{flex:1}.callbar{padding:22px}.wm small{display:none}.final{padding:44px 22px}}
@media(prefers-reduced-motion:reduce){*{transition:none!important;scroll-behavior:auto!important}}
""".replace("__CHECK__", CHECK)
