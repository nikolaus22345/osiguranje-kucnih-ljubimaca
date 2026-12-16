# -*- coding: utf-8 -*-
"""Originalne ilustracije i logotipi za nišne stranice."""
import math

# ---------------- DRON ----------------
def drone_scene():
    o, bg, ln = "#FF7A1A", "#0D1B38", "#14284F"
    return f'''<svg class="art" viewBox="0 0 560 440" role="img" aria-label="Ilustracija: dron u letu iznad brda, s prikazom telemetrije" xmlns="http://www.w3.org/2000/svg">
<g fill="none" stroke="#fff"><circle cx="280" cy="215" r="196" stroke-opacity=".07" stroke-width="2"/><circle cx="280" cy="215" r="146" stroke-opacity=".09" stroke-width="2"/><circle cx="280" cy="215" r="96" stroke-opacity=".12" stroke-width="2"/>
<path d="M280 10V420M70 215H490" stroke-opacity=".06"/></g>
<g fill="none" stroke="{o}" stroke-width="4" stroke-linecap="round"><path d="M28 88V38H78"/><path d="M532 88V38H482"/><path d="M28 352v50h50"/><path d="M532 352v50h-50"/></g>
<circle cx="452" cy="112" r="46" fill="{o}" opacity=".14"/><circle cx="452" cy="112" r="28" fill="{o}"/>
<path d="M0 440V372Q90 322 190 362T370 352T560 338V440Z" fill="{bg}"/><path d="M0 440V404Q110 372 220 398T440 392T560 384V440Z" fill="{ln}"/>
<circle cx="280" cy="212" r="122" fill="none" stroke="{o}" stroke-width="2" stroke-dasharray="3 9" opacity=".7"/>
<g stroke-linecap="round" stroke="#C9D3E8" stroke-width="9"><path d="M244 206L174 178M316 206L386 178M254 196L212 150M306 196L348 150"/></g>
<g fill="#2A3658"><circle cx="174" cy="178" r="9"/><circle cx="386" cy="178" r="9"/><circle cx="212" cy="150" r="7"/><circle cx="348" cy="150" r="7"/></g>
<g fill="#fff"><ellipse cx="174" cy="168" rx="50" ry="8" opacity=".3"/><ellipse cx="386" cy="168" rx="50" ry="8" opacity=".3"/><ellipse cx="212" cy="142" rx="38" ry="6" opacity=".22"/><ellipse cx="348" cy="142" rx="38" ry="6" opacity=".22"/></g>
<g stroke="#fff" stroke-opacity=".7" stroke-width="2.500" stroke-linecap="round"><path d="M126 168h96M338 168h96M176 142h72M312 142h72"/></g>
<g stroke="#9FB0D1" stroke-width="5" stroke-linecap="round"><path d="M250 232l-12 28M310 232l12 28M228 262h20M312 262h20"/></g>
<rect x="228" y="186" width="104" height="48" rx="22" fill="#E7ECF7"/><rect x="228" y="186" width="104" height="22" rx="11" fill="#fff" opacity=".7"/><rect x="250" y="206" width="60" height="10" rx="5" fill="#9FB0D1"/>
<circle cx="174" cy="178" r="3.500" fill="{o}"/><circle cx="386" cy="178" r="3.500" fill="{o}"/>
<circle cx="280" cy="246" r="19" fill="#1A2540"/><circle cx="280" cy="246" r="11" fill="#0B1426" stroke="{o}" stroke-width="3"/><circle cx="276" cy="242" r="3" fill="#fff"/>
<g font-family="var(--fd),sans-serif" font-weight="600" font-size="15" letter-spacing="1.500" fill="#FFA463"><text x="46" y="128">ALT 82 m</text><text x="46" y="150" fill="#fff" fill-opacity=".6" font-size="12">VLOS · 120 m MAX</text><text x="418" y="318">BAT 74 %</text><text x="46" y="388" fill="#7FE0C8">GPS ● 14</text></g>
</svg>'''

def drone_logo(sz=44):
    return (f'<svg viewBox="0 0 48 48" width="{sz}" height="{sz}" role="img" aria-label="Logo Osiguranje dronova" xmlns="http://www.w3.org/2000/svg"><rect width="48" height="48" rx="12" fill="#0A1224"/>'
            '<g stroke="#fff" stroke-width="3" stroke-linecap="round"><path d="M18 18l-6-6M30 18l6-6M18 30l-6 6M30 30l6 6"/></g><rect x="17" y="17" width="14" height="14" rx="5" fill="#FF7A1A"/>'
            '<g fill="none" stroke="#fff" stroke-width="2.200"><circle cx="10" cy="10" r="4.500"/><circle cx="38" cy="10" r="4.500"/><circle cx="10" cy="38" r="4.500"/><circle cx="38" cy="38" r="4.500"/></g></svg>')

# ---------------- LJUBIMCI ----------------
def dog_face(bg="#FFD9A8"):
    return f'''<svg class="face" viewBox="0 0 200 200" role="img" aria-label="Ilustracija psa" xmlns="http://www.w3.org/2000/svg"><circle cx="100" cy="100" r="98" fill="{bg}"/>
<ellipse cx="46" cy="96" rx="24" ry="46" transform="rotate(14 46 96)" fill="#8A4F25"/><ellipse cx="154" cy="96" rx="24" ry="46" transform="rotate(-14 154 96)" fill="#8A4F25"/>
<ellipse cx="100" cy="104" rx="58" ry="60" fill="#E9A857"/><path d="M100 46c-12 0-20 10-22 22 14-6 30-6 44 0-2-12-10-22-22-22z" fill="#D58E3A" opacity=".7"/>
<ellipse cx="100" cy="132" rx="35" ry="29" fill="#FFEBC9"/><path d="M85 114q15-11 30 0-2 15-15 17-13-2-15-17z" fill="#2B1B17"/>
<path d="M100 131v9M100 140q-11 10-21 2M100 140q11 10 21 2" fill="none" stroke="#2B1B17" stroke-width="3.500" stroke-linecap="round"/><path d="M91 144q9 24 18 0z" fill="#FF7A8A"/>
<circle cx="76" cy="92" r="7.500" fill="#2B1B17"/><circle cx="124" cy="92" r="7.500" fill="#2B1B17"/><circle cx="78.500" cy="89" r="2.500" fill="#fff"/><circle cx="126.500" cy="89" r="2.500" fill="#fff"/>
<path d="M64 76q10-7 20-2M136 76q-10-7-20-2" fill="none" stroke="#8A4F25" stroke-width="4" stroke-linecap="round"/></svg>'''

def cat_face(bg="#CFEFE8"):
    return f'''<svg class="face" viewBox="0 0 200 200" role="img" aria-label="Ilustracija mačke" xmlns="http://www.w3.org/2000/svg"><circle cx="100" cy="100" r="98" fill="{bg}"/>
<path d="M42 82L50 16L96 52z" fill="#B7B1C9"/><path d="M158 82L150 16L104 52z" fill="#B7B1C9"/><path d="M54 64L58 34L80 52z" fill="#F6B8C4"/><path d="M146 64L142 34L120 52z" fill="#F6B8C4"/>
<ellipse cx="100" cy="112" rx="64" ry="56" fill="#CBC6DA"/><path d="M100 58v18M82 62l5 14M118 62l-5 14" stroke="#9F99B3" stroke-width="5.500" stroke-linecap="round" fill="none"/>
<ellipse cx="100" cy="134" rx="24" ry="17" fill="#F4F1F8"/>
<ellipse cx="72" cy="106" rx="11" ry="13" fill="#7ED1AB"/><ellipse cx="128" cy="106" rx="11" ry="13" fill="#7ED1AB"/><ellipse cx="72" cy="106" rx="3.800" ry="10" fill="#17202A"/><ellipse cx="128" cy="106" rx="3.800" ry="10" fill="#17202A"/><circle cx="75" cy="101" r="2.600" fill="#fff"/><circle cx="131" cy="101" r="2.600" fill="#fff"/>
<path d="M92 124h16l-8 9z" fill="#F08FA3"/><path d="M100 133v6M100 139q-9 9-17 2M100 139q9 9 17 2" fill="none" stroke="#6B6580" stroke-width="3" stroke-linecap="round"/>
<g stroke="#6B6580" stroke-width="2" stroke-linecap="round" opacity=".7"><path d="M72 136L36 130M72 142L38 148M128 136L164 130M128 142L162 148"/></g></svg>'''

def pets_scene():
    return (f'<div class="pets" role="img" aria-label="Ilustracija: pas i mačka"><div class="pf pf1">{dog_face("#FFD9A8")}</div><div class="pf pf2">{cat_face("#CFEFE8")}</div>'
            '<svg class="paw p1" viewBox="0 0 24 24" aria-hidden="true"><g fill="#E8573B"><circle cx="7" cy="10" r="2.200"/><circle cx="12" cy="7" r="2.200"/><circle cx="17" cy="10" r="2.200"/><path d="M12 12c-3.200 0-5.500 3-5.500 5.200 0 2 2.200 2 5.500 1 3.300 1 5.500 1 5.500-1 0-2.200-2.300-5.200-5.500-5.200z"/></g></svg>'
            '<svg class="paw p2" viewBox="0 0 24 24" aria-hidden="true"><g fill="#1F8F82"><circle cx="7" cy="10" r="2.200"/><circle cx="12" cy="7" r="2.200"/><circle cx="17" cy="10" r="2.200"/><path d="M12 12c-3.200 0-5.500 3-5.500 5.200 0 2 2.200 2 5.500 1 3.300 1 5.500 1 5.500-1 0-2.200-2.300-5.200-5.500-5.200z"/></g></svg></div>')

def pets_logo(sz=44):
    return (f'<svg viewBox="0 0 48 48" width="{sz}" height="{sz}" role="img" aria-label="Logo Osiguranje kućnih ljubimaca" xmlns="http://www.w3.org/2000/svg"><rect width="48" height="48" rx="24" fill="#E8573B"/>'
            '<g fill="#fff"><ellipse cx="14.500" cy="22" rx="3.600" ry="4.600"/><ellipse cx="22" cy="14.500" rx="3.600" ry="4.600"/><ellipse cx="30" cy="14.500" rx="3.600" ry="4.600"/><ellipse cx="37.500" cy="22" rx="3.600" ry="4.600"/>'
            '<path d="M26 24c-6 0-11 5-11 9.500 0 3.500 4 3.500 11 1.500 7 2 11 2 11-1.500C37 29 32 24 26 24z"/></g></svg>')

# ---------------- SAT ----------------
def watch_art():
    g, g2, iv = "#D9B56B", "#B28A3F", "#F6F0E0"
    ticks = "".join(f'<line x1="200" y1="{240-92}" x2="200" y2="{240-(84 if i%5 else 78)}" stroke="#7A6A48" stroke-width="{1.2 if i%5 else 2.4}" transform="rotate({i*6} 200 240)"/>' for i in range(60))
    batons = "".join(f'<rect x="196.5" y="{240-74}" width="7" height="22" rx="1.5" fill="{g2}" transform="rotate({i*30} 200 240)"/>' for i in range(12))
    bez = "".join(f'<line x1="200" y1="{240-117}" x2="200" y2="{240-108}" stroke="{g2}" stroke-width="3" transform="rotate({i*30} 200 240)"/>' for i in range(12))
    return f'''<svg class="art" viewBox="0 0 400 480" role="img" aria-label="Ilustracija: ručni sat s krunom i zlatnim kućištem" xmlns="http://www.w3.org/2000/svg">
<g fill="none" stroke="{g}" stroke-opacity=".28"><circle cx="200" cy="240" r="228"/><circle cx="200" cy="240" r="188"/><circle cx="200" cy="240" r="152"/></g>
<path d="M152 0h96l-8 112h-80z" fill="#16130F"/><path d="M160 480h80l8-112h-96z" fill="#16130F"/><g stroke="{g}" stroke-width="2" stroke-dasharray="6 6" stroke-opacity=".7" fill="none"><path d="M166 6l8 100M234 6l-8 100M174 374l-8 100M226 374l8 100"/></g>
<rect x="316" y="226" width="22" height="28" rx="5" fill="{g2}"/><circle cx="200" cy="240" r="124" fill="{g2}"/><circle cx="200" cy="240" r="118" fill="{g}"/>{bez}<circle cx="200" cy="240" r="100" fill="{g2}"/><circle cx="200" cy="240" r="96" fill="{iv}"/>
{ticks}{batons}
<g stroke-linecap="round"><path d="M200 240L200 176" stroke="#1B1712" stroke-width="7"/><path d="M200 240L246 262" stroke="#1B1712" stroke-width="9"/><path d="M200 262L200 160" stroke="{g2}" stroke-width="2.500" transform="rotate(-48 200 240)"/></g>
<circle cx="200" cy="240" r="7" fill="{g2}"/><circle cx="200" cy="240" r="2.800" fill="#1B1712"/><rect x="164" y="206" width="72" height="8" rx="2" fill="none"/>
</svg>'''

def watch_logo(sz=44):
    return (f'<svg viewBox="0 0 48 48" width="{sz}" height="{sz}" role="img" aria-label="Logo Osiguranje satova" xmlns="http://www.w3.org/2000/svg"><rect width="48" height="48" rx="3" fill="#0F3D2E"/>'
            '<circle cx="24" cy="24" r="14" fill="none" stroke="#D9B56B" stroke-width="2.600"/><circle cx="24" cy="24" r="10" fill="#F6F0E0"/><path d="M24 24V17M24 24l5 3" stroke="#0F3D2E" stroke-width="2.200" stroke-linecap="round"/><circle cx="24" cy="24" r="1.600" fill="#D9B56B"/></svg>')

# ---------------- ROMOBIL ----------------
def scooter_art():
    v, l, k = "#6C3BFF", "#C8FF3D", "#14101F"
    return f'''<svg class="art" viewBox="0 0 520 440" role="img" aria-label="Ilustracija: električni romobil" xmlns="http://www.w3.org/2000/svg">
<path d="M80 250C60 150 150 60 270 64c120 4 200 80 180 190-16 90-110 142-206 126C150 364 100 330 80 250Z" fill="{v}"/>
<circle cx="420" cy="96" r="30" fill="{l}" stroke="{k}" stroke-width="5"/><path d="M420 82l4 10h11l-9 7 4 11-10-7-10 7 4-11-9-7h11z" fill="{k}"/>
<g stroke="{l}" stroke-width="9" stroke-linecap="round"><path d="M34 244h58M18 272h50M40 300h46"/></g>
<path d="M96 322c8-30 38-46 74-40" fill="none" stroke="#fff" stroke-width="11" stroke-linecap="round" opacity=".9"/>
<rect x="104" y="296" width="316" height="28" rx="14" fill="{k}"/><rect x="132" y="304" width="230" height="8" rx="4" fill="{l}"/><rect x="196" y="322" width="124" height="22" rx="11" fill="#fff"/>
<path d="M398 302L352 92" stroke="{k}" stroke-width="18" stroke-linecap="round"/><path d="M312 92H400" stroke="{k}" stroke-width="16" stroke-linecap="round"/><circle cx="312" cy="92" r="11" fill="{l}" stroke="{k}" stroke-width="4"/><circle cx="400" cy="92" r="11" fill="{l}" stroke="{k}" stroke-width="4"/>
<rect x="352" y="104" width="22" height="22" rx="7" fill="{l}" stroke="{k}" stroke-width="4"/><path d="M398 302V332" stroke="{k}" stroke-width="14" stroke-linecap="round"/>
<g><circle cx="140" cy="338" r="46" fill="{k}"/><circle cx="140" cy="338" r="24" fill="#fff"/><circle cx="140" cy="338" r="9" fill="{v}"/>
<circle cx="398" cy="338" r="46" fill="{k}"/><circle cx="398" cy="338" r="24" fill="#fff"/><circle cx="398" cy="338" r="9" fill="{v}"/></g>
<path d="M452 210l-24 38h22l-10 36 34-48h-24l14-26z" fill="{l}" stroke="{k}" stroke-width="4" stroke-linejoin="round"/>
</svg>'''

def scooter_logo(sz=44):
    return (f'<svg viewBox="0 0 48 48" width="{sz}" height="{sz}" role="img" aria-label="Logo Osiguranje e-romobila" xmlns="http://www.w3.org/2000/svg"><rect width="48" height="48" rx="14" fill="#6C3BFF"/><rect x="2" y="2" width="44" height="44" rx="12" fill="none" stroke="#14101F" stroke-width="3"/>'
            '<path d="M27 8l-9 18h7l-3 14 12-20h-8z" fill="#C8FF3D" stroke="#14101F" stroke-width="2" stroke-linejoin="round"/></svg>')

# ---------------- APARTMANI ----------------
def coast_art():
    sea, sea2, sea3, sun, terr, sand, pink = "#0F6B80", "#1D8CA3", "#7CC6D3", "#F2A93B", "#C8552B", "#F3E4C9", "#E5567B"
    tiles = "".join(f'<path d="M{190+i*14} {215-i*0} L{196+i*14} 240" stroke="#A8431F" stroke-width="2" opacity=".5"/>' for i in range(0, 16))
    stones = "".join(f'<path d="M{228+ (i%3)*50} {244+ (i//3)*26}h{34 if i%2 else 28}" stroke="#CDB68E" stroke-width="3" stroke-linecap="round"/>' for i in range(0, 9))
    return f'''<svg class="art" viewBox="0 0 560 440" role="img" aria-label="Ilustracija: kamena kuća s crvenim crijepom uz more i jedrilicu" xmlns="http://www.w3.org/2000/svg">
<rect x="10" y="10" width="540" height="420" rx="36" fill="#FBE9CC"/><circle cx="430" cy="110" r="64" fill="{sun}" opacity=".28"/><circle cx="430" cy="110" r="42" fill="{sun}"/>
<path d="M10 300q70-26 140 0t140 0 140 0 120-8V394a36 36 0 0 1-36 36H46a36 36 0 0 1-36-36z" fill="{sea3}"/><path d="M10 338q70-24 140 0t140 0 140 0 120-6V394a36 36 0 0 1-36 36H46a36 36 0 0 1-36-36z" fill="{sea2}"/><path d="M10 378q70-20 140 0t140 0 140 0 120-4V394a36 36 0 0 1-36 36H46a36 36 0 0 1-36-36z" fill="{sea}"/>
<path d="M440 292l0-70 44 70z" fill="#fff"/><path d="M432 292l0-52-34 52z" fill="#FFF4DF"/><path d="M392 298h104l-14 20h-76z" fill="{terr}"/><path d="M436 222v76" stroke="#7A5A3A" stroke-width="4"/>
<path d="M10 350C110 334 250 340 340 352C396 360 424 378 458 430H46a36 36 0 0 1-36-36z" fill="#EBD6AE"/><path d="M10 372C120 358 250 364 330 376C380 384 410 400 430 430H46a36 36 0 0 1-36-36z" fill="#DDC594" opacity=".55"/><rect x="188" y="226" width="224" height="132" rx="6" fill="{sand}"/>{stones}
<path d="M168 232L300 148l132 84z" fill="{terr}"/><path d="M300 148l132 84H300z" fill="#A8431F" opacity=".5"/>{tiles}
<rect x="352" y="166" width="22" height="40" rx="3" fill="#E7D2AC"/><rect x="346" y="160" width="34" height="9" rx="3" fill="#CDB68E"/>
<path d="M276 358v-64a24 24 0 0 1 48 0v64z" fill="{sea}"/><circle cx="314" cy="330" r="3.500" fill="{sun}"/>
<rect x="212" y="262" width="38" height="46" rx="4" fill="#fff"/><rect x="350" y="262" width="38" height="46" rx="4" fill="#fff"/><rect x="198" y="258" width="16" height="54" rx="3" fill="{sea}"/><rect x="248" y="258" width="16" height="54" rx="3" fill="{sea}" opacity="0"/><rect x="386" y="258" width="16" height="54" rx="3" fill="{sea}"/>
<path d="M231 262v46M212 285h38M369 262v46M350 285h38" stroke="{sea3}" stroke-width="2.500"/>
<g fill="{pink}"><circle cx="196" cy="248" r="9"/><circle cx="184" cy="262" r="8"/><circle cx="198" cy="272" r="9"/><circle cx="182" cy="284" r="7"/><circle cx="204" cy="290" r="8"/></g><g fill="#3E8E5A"><circle cx="190" cy="276" r="5"/><circle cx="196" cy="296" r="5"/></g>
<rect x="170" y="358" width="260" height="14" rx="7" fill="#E7D2AC"/>
<path d="M92 118q12-12 24 0M122 96q10-10 20 0" fill="none" stroke="#0B2F3A" stroke-width="3" stroke-linecap="round"/></svg>'''

def coast_logo(sz=44):
    return (f'<svg viewBox="0 0 48 48" width="{sz}" height="{sz}" role="img" aria-label="Logo Osiguranje apartmana" xmlns="http://www.w3.org/2000/svg"><rect width="48" height="48" rx="12" fill="#0F6B80"/>'
            '<circle cx="32" cy="14" r="6" fill="#F2A93B"/><path d="M8 26L24 14l16 12z" fill="#fff"/><rect x="12" y="26" width="24" height="14" fill="#F3E4C9"/><path d="M20 40v-7a4 4 0 0 1 8 0v7z" fill="#0F6B80"/></svg>')
