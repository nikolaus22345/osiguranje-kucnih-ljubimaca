# -*- coding: utf-8 -*-
P={
"🚗":'<path d="M5 16l1.5-5.5A2 2 0 0 1 8.4 9h7.2a2 2 0 0 1 1.9 1.5L19 16"/><rect x="3" y="16" width="18" height="4" rx="1.500"/><circle cx="7.500" cy="18" r=".6"/><circle cx="16.500" cy="18" r=".6"/><path d="M5 16h14"/>',
"🏠":'<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>',
"🏢":'<rect x="5" y="3" width="14" height="18" rx="1.500"/><path d="M9 7h2M13 7h2M9 11h2M13 11h2M9 15h2M13 15h2"/><path d="M10 21v-3h4v3"/>',
"❤️":'<path d="M12 20s-7-4.400-9-9.200C1.800 7.500 4 4.500 7 4.500c2 0 3.400 1 5 3 1.600-2 3-3 5-3 3 0 5.200 3 4 6.300C19 15.600 12 20 12 20z"/>',
"🩹":'<path d="M12 3l7 3v5c0 5-3 8.500-7 10-4-1.500-7-5-7-10V6z"/><path d="M12 9v6M9 12h6"/>',
"🩺":'<path d="M6 3v6a4 4 0 0 0 8 0V3"/><path d="M10 13v2a4 4 0 0 0 8 0v-1"/><circle cx="18" cy="12" r="2"/>',
"✈️":'<path d="M10.500 13.500L3 11l1.500-1.500 9 1.500 4.500-4.500a1.800 1.800 0 0 1 2.500 2.500L16 13.500l1.500 9L16 24l-4-8z" transform="translate(0 -2) scale(.95)"/>',
"⚖️":'<path d="M12 4v16M7 20h10M5 7h14"/><path d="M5 7l-3 7a3 3 0 0 0 6 0zM19 7l-3 7a3 3 0 0 0 6 0z"/>',
"🏪":'<path d="M4 9l1.500-5h13L20 9"/><path d="M4 9a2.700 2.700 0 0 0 5.300 0 2.700 2.700 0 0 0 5.400 0A2.700 2.700 0 0 0 20 9"/><path d="M5 12v8h14v-8"/><path d="M10 20v-4h4v4"/>',
"💳":'<rect x="3" y="5" width="18" height="14" rx="2.500"/><path d="M3 10h18M7 15h4"/>',
"🏍️":'<circle cx="6" cy="16" r="3.500"/><circle cx="18" cy="16" r="3.500"/><path d="M6 16l3-6h5l4 6M9 10L7.500 7H5M13 10l-1 3h-3"/>',
"⛵":'<path d="M12 3v13M12 4c3 2 5 6 5 12h-5M12 8c-2 2-4 5-4 8h4"/><path d="M3 19c2 2 4 2 6 0s4-2 6 0 4 2 6 0"/>',
"🚲":'<circle cx="6" cy="16" r="3.500"/><circle cx="18" cy="16" r="3.500"/><path d="M6 16l4-7h5l3 7M10 9L8.500 6.500H7M15 9l-3 7H6"/>',
"🐕":'<path d="M4 14c0-3 1-5 3-6l1-3 3 2h2l3-2 1 3c2 1 3 3 3 6 0 4-3 6-7 6s-7-2-7-6z"/><circle cx="9" cy="13" r=".7"/><circle cx="15" cy="13" r=".7"/><path d="M10.500 16.500h3l-1.500 1.500z"/>',
"🛸":'<ellipse cx="12" cy="14" rx="9" ry="3.500"/><path d="M7 12.500C7 9 9 7 12 7s5 2 5 5.500"/><path d="M8 19l-1 2M16 19l1 2M12 18v3"/>',
"⌚":'<rect x="7" y="6" width="10" height="12" rx="3"/><path d="M9 6l.7-3h4.600L15 6M9 18l.7 3h4.600L15 18"/><path d="M12 10v2.500l1.500 1"/>',
"🛏️":'<path d="M3 18V7M3 14h18v4M21 14v-2a3 3 0 0 0-3-3h-7v5"/><circle cx="7" cy="11" r="1.500"/>',
"🌾":'<path d="M12 21V8M12 8c0-2.500 1.500-4 3-5 .5 2.500-.5 4.500-3 5zM12 8c0-2.500-1.500-4-3-5-.5 2.500.5 4.500 3 5zM12 14c0-2 1.500-3.500 3.500-4 0 2-1 3.500-3.500 4zM12 14c0-2-1.500-3.500-3.500-4 0 2 1 3.500 3.500 4z"/>',
"🚚":'<path d="M3 6h11v10H3zM14 9h4l3 3v4h-7"/><circle cx="7" cy="18" r="2"/><circle cx="17" cy="18" r="2"/>',
"🛡️":'<path d="M12 3l7 3v5c0 5-3 8.500-7 10-4-1.500-7-5-7-10V6z"/><path d="M9 12l2 2 4-4"/>',
"🛴":'<circle cx="6" cy="18" r="2.500"/><circle cx="18" cy="18" r="2.500"/><path d="M6 18h7l3-13h3M14 5h4"/>',
}
def svg(em,size=24):
    p=P.get(em.replace("️","")) or P.get(em)
    if not p: return em
    return f'<svg class="ico" xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'
