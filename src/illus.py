# -*- coding: utf-8 -*-
"""Originalne SVG ilustracije predmeta (soft-flat 3D). Bez gradijenata -> bez ID-eva, sigurno više instanci na stranici."""

MAIN_P = dict(ink="#0E1B4D", a="#2A5CFF", a2="#1B43D1", a3="#6E94FF", pale="#DCE6FF", y="#FFC233", y2="#F0A500", w="#FFFFFF", r="#FF6B6B")

def _wrap(inner, vb="0 0 120 120", label=""):
    return f'<svg class="obj" viewBox="{vb}" role="img" aria-label="{label}" xmlns="http://www.w3.org/2000/svg">{inner}</svg>'

def obj(name, p=None, label=""):
    p = p or MAIN_P
    ink, a, a2, a3, pale, y, y2, w, r = (p[k] for k in ("ink","a","a2","a3","pale","y","y2","w","r"))
    sh = f'<ellipse cx="60" cy="102" rx="38" ry="5" fill="{ink}" opacity=".13"/>'
    D = {}
    D["auto"] = sh + f'''<rect x="9" y="62" width="102" height="28" rx="12" fill="{a}"/>
<path d="M28 64 L39 44 Q42 40 48 40 H74 Q80 40 84 45 L95 64Z" fill="{a2}"/>
<path d="M35 62 L44 47 H58 V62Z M63 62 V47 H73 Q76 47 78 50 L87 62Z" fill="{pale}"/>
<rect x="9" y="74" width="102" height="5" fill="{w}" opacity=".22"/>
<rect x="100" y="68" width="10" height="7" rx="3.500" fill="{y}"/><rect x="10" y="68" width="7" height="7" rx="3.500" fill="{r}"/>
<circle cx="31" cy="90" r="11" fill="{ink}"/><circle cx="31" cy="90" r="4.500" fill="{w}"/><circle cx="89" cy="90" r="11" fill="{ink}"/><circle cx="89" cy="90" r="4.500" fill="{w}"/>'''
    D["kasko"] = sh + f'''<path d="M60 14 L94 26 V56 Q94 82 60 100 Q26 82 26 56 V26Z" fill="{a}"/>
<path d="M60 14 L94 26 V56 Q94 82 60 100Z" fill="{a2}"/>
<path d="M42 56 L56 70 L80 42" fill="none" stroke="{w}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="88" cy="22" r="9" fill="{y}"/><path d="M84 22h8M88 18v8" stroke="{ink}" stroke-width="2.500" stroke-linecap="round"/>'''
    D["kuca"] = sh + f'''<rect x="24" y="52" width="72" height="44" rx="5" fill="{pale}"/>
<path d="M12 57 L60 18 L108 57Z" fill="{a}" stroke="{a}" stroke-width="6" stroke-linejoin="round"/>
<path d="M60 18 L108 57 H60Z" fill="{a2}" stroke="{a2}" stroke-width="6" stroke-linejoin="round"/>
<rect x="84" y="24" width="10" height="20" rx="2" fill="{a2}"/>
<rect x="51" y="66" width="18" height="30" rx="9" fill="{y}"/><circle cx="64" cy="82" r="1.800" fill="{ink}"/>
<rect x="30" y="64" width="14" height="14" rx="3" fill="{w}"/><rect x="76" y="64" width="14" height="14" rx="3" fill="{w}"/>
<path d="M37 64v14M30 71h14M83 64v14M76 71h14" stroke="{a3}" stroke-width="2"/>'''
    D["stan"] = sh + f'''<rect x="20" y="32" width="44" height="64" rx="4" fill="{a}"/><rect x="64" y="50" width="38" height="46" rx="4" fill="{a2}"/>
<g fill="{pale}"><rect x="27" y="40" width="10" height="10" rx="2"/><rect x="46" y="40" width="10" height="10" rx="2"/><rect x="27" y="57" width="10" height="10" rx="2"/><rect x="46" y="57" width="10" height="10" rx="2"/><rect x="27" y="74" width="10" height="10" rx="2"/>
<rect x="71" y="58" width="9" height="9" rx="2"/><rect x="87" y="58" width="9" height="9" rx="2"/><rect x="71" y="74" width="9" height="9" rx="2"/></g>
<rect x="45" y="76" width="12" height="20" rx="6" fill="{y}"/><rect x="87" y="76" width="9" height="20" rx="4" fill="{y}" opacity=".0"/>
<rect x="16" y="94" width="92" height="5" rx="2.500" fill="{ink}" opacity=".2"/>'''
    D["zivotno"] = sh + f'''<path d="M60 96 C18 70 14 40 34 31 C47 26 58 33 60 43 C62 33 73 26 86 31 C106 40 102 70 60 96Z" fill="{r}"/>
<path d="M60 96 C102 70 106 40 86 31 C73 26 62 33 60 43Z" fill="#E94F5A"/>
<path d="M24 60 H46 L53 46 L65 72 L71 60 H96" fill="none" stroke="{w}" stroke-width="5.500" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="90" cy="24" r="8" fill="{y}"/>'''
    D["putno"] = sh + f'''<rect x="27" y="36" width="66" height="58" rx="11" fill="{a}"/><rect x="27" y="36" width="66" height="58" rx="11" fill="{a2}" opacity=".0"/>
<path d="M60 36 H93 V83 Q93 94 82 94 H60Z" fill="{a2}"/>
<path d="M46 36 V28 Q46 24 50 24 H70 Q74 24 74 28 V36" fill="none" stroke="{ink}" stroke-width="5.500" stroke-linecap="round"/>
<rect x="41" y="36" width="6" height="58" fill="{ink}" opacity=".22"/><rect x="73" y="36" width="6" height="58" fill="{ink}" opacity=".22"/>
<circle cx="86" cy="52" r="11" fill="{y}"/><path d="M80 53l6-6 3 3-4 5z M86 47l5-1" fill="{ink}" opacity=".0"/><path d="M81 55 L91 49 M88 48 l3 -2 l1 3" stroke="{ink}" stroke-width="2.200" stroke-linecap="round" fill="none"/>
<circle cx="40" cy="98" r="4" fill="{ink}"/><circle cx="80" cy="98" r="4" fill="{ink}"/>'''
    D["zdravstveno"] = sh + f'''<path d="M44 38 V30 Q44 26 48 26 H72 Q76 26 76 30 V38" fill="none" stroke="{ink}" stroke-width="5.500" stroke-linecap="round"/>
<rect x="20" y="36" width="80" height="58" rx="12" fill="{w}"/><rect x="20" y="36" width="80" height="58" rx="12" fill="none" stroke="{a}" stroke-width="4"/>
<rect x="53" y="48" width="14" height="34" rx="3" fill="{r}"/><rect x="43" y="58" width="34" height="14" rx="3" fill="{r}"/>
<circle cx="96" cy="32" r="8" fill="{y}"/>'''
    D["nezgoda"] = sh + f'''<g transform="rotate(-35 60 58)"><rect x="12" y="42" width="96" height="32" rx="16" fill="{y}"/><rect x="40" y="42" width="40" height="32" fill="{y2}" opacity=".55"/>
<g fill="{ink}" opacity=".35"><circle cx="50" cy="52" r="2.200"/><circle cx="60" cy="52" r="2.200"/><circle cx="70" cy="52" r="2.200"/><circle cx="50" cy="64" r="2.200"/><circle cx="60" cy="64" r="2.200"/><circle cx="70" cy="64" r="2.200"/></g></g>
<g transform="rotate(35 60 58)"><rect x="12" y="42" width="96" height="32" rx="16" fill="{a}"/><rect x="40" y="42" width="40" height="32" fill="{a2}"/>
<g fill="{w}" opacity=".55"><circle cx="50" cy="52" r="2.200"/><circle cx="60" cy="52" r="2.200"/><circle cx="70" cy="52" r="2.200"/><circle cx="50" cy="64" r="2.200"/><circle cx="60" cy="64" r="2.200"/><circle cx="70" cy="64" r="2.200"/></g></g>'''
    D["obrt"] = sh + f'''<rect x="22" y="52" width="76" height="44" rx="4" fill="{pale}"/>
<path d="M16 34 H104 L98 54 H22Z" fill="{a}"/>
<path d="M28 34 L28 54 H40 L40 34Z M52 34 L52 54 H64 L64 34Z M76 34 L76 54 H88 L88 34Z" fill="{y}"/>
<g fill="{a}"><circle cx="22" cy="54" r="6"/><circle cx="46" cy="54" r="6"/><circle cx="70" cy="54" r="6"/><circle cx="94" cy="54" r="6"/></g><g fill="{y}"><circle cx="34" cy="54" r="6"/><circle cx="58" cy="54" r="6"/><circle cx="82" cy="54" r="6"/></g>
<rect x="30" y="66" width="30" height="22" rx="4" fill="{w}"/><rect x="70" y="66" width="20" height="30" rx="4" fill="{y}"/><circle cx="85" cy="82" r="1.800" fill="{ink}"/>'''
    D["ostalo"] = sh + f'''<circle cx="60" cy="58" r="38" fill="{a}"/><path d="M60 20 A38 38 0 0 1 60 96Z" fill="{a2}"/>
<ellipse cx="60" cy="58" rx="16" ry="38" fill="none" stroke="{w}" stroke-width="3.500" opacity=".85"/><path d="M22 58H98M28 40H92M28 76H92" stroke="{w}" stroke-width="3.500" fill="none" opacity=".85"/>
<circle cx="94" cy="26" r="9" fill="{y}"/>'''
    return _wrap(D[name], label=label)


def logo_mark(size=46, p=None):
    p = p or MAIN_P
    return (f'<svg viewBox="0 0 48 48" width="{size}" height="{size}" role="img" aria-label="Logo Svijet osiguranja" xmlns="http://www.w3.org/2000/svg">'
            f'<rect width="48" height="48" rx="14" fill="{p["a"]}"/>'
            f'<path d="M30.6 14.6 A7 7 0 1 0 24 24" fill="none" stroke="#fff" stroke-width="5.500" stroke-linecap="round"/>'
            f'<path d="M24 24 A7 7 0 1 1 17.4 33.4" fill="none" stroke="{p["y"]}" stroke-width="5.500" stroke-linecap="round"/></svg>')
