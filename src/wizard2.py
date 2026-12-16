# -*- coding: utf-8 -*-
"""Upitnik v2: ton (ti/Vi) po stranici, otvaranje izvana (data-open), unaprijed upisani podatak (npr. registarska oznaka)."""
import json
import infomode

TONES = {
 "ti": dict(pickT="Što želiš osigurati?", pickS="Odaberi pa ćemo te voditi kroz nekoliko kratkih pitanja. Traje oko 2 minute.",
   back="← Natrag", step="Korak {n} od {t}", next="Dalje →", skip="Preskoči", e1="Odaberi barem jednu opciju.", e2="Upiši odgovor da nastavimo.",
   cT="Kamo da ti pošaljemo ponudu?", cS="Ostavi e-poštu ili broj telefona, što ti je lakše. Javit ćemo ti se. Za izradu ponude ne tražimo OIB niti druge osobne podatke.",
   lE="E-pošta", lT="ili broj telefona", lN="Kako da ti se obratimo? (neobavezno)", cons="Slažem se da me kontaktirate u vezi ponude i da obradite moje podatke u tu svrhu.",
   send="Pošalji upit", sending="Šaljem…", c1="Upiši e-poštu ili broj telefona.", c2="Provjeri adresu e-pošte.", c3="Provjeri broj telefona.", c4="Potrebna je privola da te možemo kontaktirati.",
   dT="Hvala, primili smo tvoj upit", dS="Javit ćemo ti se na {x} najkasnije sljedeći radni dan.", mail="Otvori e-poštu i pošalji upit", det="Pogledaj što si nam poslao"),
 "vi": dict(pickT="Što želite osigurati?", pickS="Odaberite pa ćemo vas voditi kroz nekoliko kratkih pitanja. Traje oko 2 minute.",
   back="← Natrag", step="Korak {n} od {t}", next="Dalje →", skip="Preskoči", e1="Odaberite barem jednu opciju.", e2="Upišite odgovor da nastavimo.",
   cT="Kamo da vam pošaljemo ponudu?", cS="Ostavite e-poštu ili broj telefona, što vam je lakše. Javit ćemo vam se. Za izradu ponude ne tražimo OIB niti druge osobne podatke.",
   lE="E-pošta", lT="ili broj telefona", lN="Kako da vam se obratimo? (neobavezno)", cons="Slažem se da me kontaktirate u vezi ponude i da obradite moje podatke u tu svrhu.",
   send="Pošalji upit", sending="Šaljem…", c1="Upišite e-poštu ili broj telefona.", c2="Provjerite adresu e-pošte.", c3="Provjerite broj telefona.", c4="Potrebna je privola da vas možemo kontaktirati.",
   dT="Hvala, primili smo vaš upit", dS="Javit ćemo vam se na {x} najkasnije sljedeći radni dan.", mail="Otvori e-poštu i pošalji upit", det="Pogledajte što ste nam poslali"),
}

JS2 = r"""(function(){
var SETS=__SETS__,ORDER=__ORDER__,CFG=__CFG__,T=__T__;
function h(tag,cls,txt){var x=document.createElement(tag);if(cls)x.className=cls;if(txt!=null)x.textContent=txt;return x}
function mount(root){
 var key=root.getAttribute('data-set'),picker=(key==='main'),set=picker?null:SETS[key],ans=[],pre=[],i=0;
 function head(n,total){var w=h('div','wz-top'),b=h('div','wz-bar'),f=h('i');f.style.width=Math.round(100*n/total)+'%';b.appendChild(f);w.appendChild(b);
  var r=h('div','wz-row');if(i>0||(picker&&set)){var bk=h('button','wz-back',T.back);bk.type='button';bk.onclick=function(){if(i>0){i--;ans.pop();draw()}else if(picker){set=null;ans=[];pre=[];draw()}};r.appendChild(bk)}else r.appendChild(h('span'));
  r.appendChild(h('span','wz-n',total>1?T.step.replace('{n}',n).replace('{t}',total):''));w.appendChild(r);return w}
 function next(v,q){ans[i]={q:q.q,a:v};i++;draw()}
 function draw(){root.innerHTML='';if(T.note)root.appendChild(h('p','wz-note',T.note));
  if(picker&&!set){root.appendChild(h('h2','wz-t',T.pickT));root.appendChild(h('p','wz-s',T.pickS));
   var g=h('div','wz-grid');ORDER.forEach(function(k){var b=h('button','wz-opt');b.type='button';var ic=h('span','wz-ic');ic.innerHTML=SETS[k].icon;b.appendChild(ic);b.appendChild(h('span',null,SETS[k].label));b.onclick=function(){set=SETS[k];i=0;ans=[];pre=[];draw()};g.appendChild(b)});root.appendChild(g);return}
  var total=set.qs.length+1;
  if(i>=set.qs.length)return CFG.info?infoEnd(total):contact(total);
  var q=set.qs[i];root.appendChild(head(i+1,total));root.appendChild(h('h2','wz-t',q.q));if(q.h)root.appendChild(h('p','wz-s',q.h));
  var box=h('div','wz-box');
  if(q.t==='choice'){var g=h('div','wz-list');q.o.forEach(function(o){var b=h('button','wz-opt',o);b.type='button';b.onclick=function(){next(o,q)};g.appendChild(b)});box.appendChild(g)}
  else if(q.t==='multi'){var sel={},g=h('div','wz-list');q.o.forEach(function(o){var b=h('button','wz-opt wz-chk',o);b.type='button';b.setAttribute('aria-pressed','false');b.onclick=function(){sel[o]=!sel[o];b.classList.toggle('on',!!sel[o]);b.setAttribute('aria-pressed',!!sel[o])};g.appendChild(b)});box.appendChild(g);
   var nx=h('button','wz-go',T.next);nx.type='button';nx.onclick=function(){var v=q.o.filter(function(o){return sel[o]});if(!v.length){err(box,T.e1);return}next(v.join(', '),q)};box.appendChild(nx)}
  else{var inp=h('input','wz-in');inp.type=q.t==='number'?'number':(q.t==='date'?'date':'text');if(q.ph)inp.placeholder=q.ph;if(q.t==='number'){inp.inputMode='numeric';inp.min='0'}inp.setAttribute('aria-label',q.q);
   var wrap=h('div','wz-inw');wrap.appendChild(inp);if(q.u)wrap.appendChild(h('span','wz-u',q.u));box.appendChild(wrap);
   var go=function(){var v=(inp.value||'').trim();if(!v){if(q.opt){next('— preskočeno',q);return}err(box,T.e2);return}next(v,q)};
   var nx=h('button','wz-go',T.next);nx.type='button';nx.onclick=go;box.appendChild(nx);inp.onkeydown=function(e){if(e.key==='Enter'){e.preventDefault();go()}};
   if(q.opt){var sk=h('button','wz-skip',T.skip);sk.type='button';sk.onclick=function(){next('— preskočeno',q)};box.appendChild(sk)}
   setTimeout(function(){try{inp.focus({preventScroll:true})}catch(e){}},50)}
  root.appendChild(box)}
 function err(box,m){var o=box.querySelector('.wz-err');if(o)o.remove();var e=h('p','wz-err',m);e.setAttribute('role','alert');box.appendChild(e)}
 function contact(total){root.appendChild(head(total,total));root.appendChild(h('h2','wz-t',T.cT));root.appendChild(h('p','wz-s',T.cS));
  var box=h('div','wz-box');root.appendChild(box);cform(box)}
 function infoEnd(total){root.appendChild(head(total,total));root.appendChild(h('h2','wz-t',T.iT));root.appendChild(h('p','wz-s',T.iS));
  var ul=h('ul','wz-ul');T.iL.forEach(function(x){ul.appendChild(h('li',null,x))});root.appendChild(ul);
  var sm=document.createElement('details');sm.className='wz-det';sm.appendChild(h('summary',null,T.sumT));sm.appendChild(h('pre',null,pre.concat(ans).map(function(x){return x.q+' → '+x.a}).join('\n')));root.appendChild(sm);
  if(CFG.endpoint){var nb=h('div','wz-notify');nb.appendChild(h('h3',null,T.nT));nb.appendChild(h('p','wz-s',T.nS));
  var b=h('button','wz-go wz-ghost',T.nB);b.type='button';b.onclick=function(){nb.innerHTML='';nb.appendChild(h('h3',null,T.nT));cform(nb)};nb.appendChild(b);root.appendChild(nb)}
  var r=h('button','wz-skip',T.again);r.type='button';r.onclick=function(){i=0;ans=[];if(picker){set=null}draw()};root.appendChild(r)}
 function cform(box){var f=document.createElement('form');f.noValidate=true;
  function fld(l,type,ph,ac){var w=h('label','wz-l',l);var x=h('input','wz-in');x.type=type;x.placeholder=ph;x.autocomplete=ac;w.appendChild(x);f.appendChild(w);return x}
  var em=fld(T.lE,'email','ime@primjer.hr','email'),tel=fld(T.lT,'tel','+385 …','tel'),nm=fld(T.lN,'text','Ime','given-name');
  var cw=h('label','wz-c'),cb=document.createElement('input');cb.type='checkbox';cw.appendChild(cb);cw.appendChild(h('span',null,T.cons));f.appendChild(cw);
  var hp=document.createElement('input');hp.type='text';hp.name='_gotcha';hp.tabIndex=-1;hp.autocomplete='off';hp.style.cssText='position:absolute;left:-9999px';f.appendChild(hp);
  var sb=h('button','wz-go',T.send);sb.type='submit';f.appendChild(sb);box.appendChild(f);
  f.onsubmit=function(e){e.preventDefault();var ev=em.value.trim(),tv=tel.value.trim();var o=f.querySelector('.wz-err');if(o)o.remove();
   var okE=/^[^@\s]+@[^@\s]+\.[^@\s]{2,}$/.test(ev),okT=tv.replace(/\D/g,'').length>=6;
   if(!ev&&!tv){err(f,T.c1);return}if(ev&&!okE){err(f,T.c2);return}if(tv&&!okT){err(f,T.c3);return}
   if(!cb.checked){err(f,T.c4);return}if(hp.value)return;
   send({e:ev,t:tv,n:nm.value.trim()},sb)};
 }
 function send(c,btn){var lines=CFG.info?[]:pre.concat(ans).map(function(x){return x.q+' → '+x.a}),sub=(CFG.info?'Obavijest o pokretanju: ':'Upit: ')+(set.label)+' ('+CFG.site+')',
   body='Vrsta: '+set.label+(CFG.info?'':'\n\n'+lines.join('\n'))+'\n\nKontakt: '+[c.n,c.e,c.t].filter(Boolean).join(' | ');
  function done(auto){root.innerHTML='';var d=h('div','wz-done');d.appendChild(h('div','wz-ok','✓'));d.appendChild(h('h2','wz-t',T.dT));d.appendChild(h('p','wz-s',T.dS.replace('{x}',c.e||c.t)));
   if(!auto&&CFG.email){var a=h('a','wz-go',T.mail);a.href='mailto:'+CFG.email+'?subject='+encodeURIComponent(sub)+'&body='+encodeURIComponent(body);d.appendChild(a)}
   var det=document.createElement('details');det.className='wz-det';det.appendChild(h('summary',null,T.det));det.appendChild(h('pre',null,body));d.appendChild(det);root.appendChild(d)}
  if(CFG.endpoint){btn.disabled=true;btn.textContent=T.sending;
   fetch(CFG.endpoint,{method:'POST',headers:{'Content-Type':'application/json','Accept':'application/json'},body:JSON.stringify({_subject:sub,vrsta:set.label,odgovori:lines.join('\n'),ime:c.n,email:c.e,telefon:c.t,_replyto:c.e||undefined})}).then(function(r){if(!r.ok)throw 0;done(true)}).catch(function(){btn.disabled=false;btn.textContent=T.send;done(false)})}
  else done(false)}
 root._start=function(k,p){if(k&&SETS[k]){set=Object.assign({},SETS[k]);if(p&&p.k)set.qs=set.qs.filter(function(q){return q.k!==p.k})}else if(picker){set=null}i=0;ans=[];pre=p?[p]:[];draw()};
 draw()}
var els=document.querySelectorAll('.wiz');for(var k=0;k<els.length;k++)mount(els[k]);
function openW(k,p){var r=document.querySelector('.wiz');if(!r||!r._start)return;r._start(k,p);r.scrollIntoView({behavior:window.matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth',block:'start'})}
document.addEventListener('click',function(ev){var t=ev.target.closest('[data-open]');if(!t||t.tagName==='FORM')return;ev.preventDefault();var p=t.getAttribute('data-pre');openW(t.getAttribute('data-open'),p?JSON.parse(p):null)});
document.addEventListener('submit',function(ev){var f=ev.target;if(!f.matches||!f.matches('form[data-open]'))return;ev.preventDefault();var inp=f.querySelector('input[data-pre-q]'),v=inp?inp.value.trim():'';openW(f.getAttribute('data-open'),v?{q:inp.getAttribute('data-pre-q'),a:v.toUpperCase(),k:'tablica'}:null)});
})();
"""

def gen_js2(sets, order, site_name, tone, cfg):
    return (JS2.replace("__SETS__", json.dumps(sets, ensure_ascii=False)).replace("__ORDER__", json.dumps(order, ensure_ascii=False))
            .replace("__CFG__", json.dumps({"email": cfg["email"] if cfg.get("show_contact", True) else "", "endpoint": cfg.get("form_endpoint", ""), "site": site_name, "info": infomode.on()}, ensure_ascii=False))
            .replace("__T__", json.dumps(dict(TONES[tone], **(infomode.INFO_TONES[tone] if infomode.on() else {})), ensure_ascii=False)))

WIZ2_CSS = """
.quote{background:#fff;border-radius:var(--rq,32px);padding:32px;box-shadow:0 40px 80px -36px rgba(14,27,77,.35);border:1px solid var(--line);scroll-margin-top:96px;color:var(--ink)}
.wiz{min-height:420px}
.wz-top{margin-bottom:20px}.wz-bar{height:8px;background:var(--brand-l);border-radius:99px;overflow:hidden}.wz-bar i{display:block;height:100%;background:var(--brand);border-radius:99px;transition:width .3s}
.wz-row{display:flex;justify-content:space-between;align-items:center;margin-top:10px;font-size:.86rem;color:var(--ink2)}
.wz-back{background:none;border:0;color:var(--brand-d);font:700 .92rem var(--fb);cursor:pointer;padding:4px 0}
.wz-t{font-size:1.55rem;margin:4px 0 8px;letter-spacing:-.02em}.wz-s{margin:0 0 16px;color:var(--ink2);font-size:.97rem}
.wz-list,.wz-grid{display:grid;gap:10px}.wz-grid{grid-template-columns:1fr 1fr}
.wz-opt{display:flex;align-items:center;gap:12px;text-align:left;width:100%;background:#fff;border:2px solid var(--line);border-radius:var(--ro,18px);padding:14px 16px;font:700 1rem var(--fb);color:var(--ink);cursor:pointer;transition:border-color .15s,background .15s}
.wz-opt:hover,.wz-opt:focus-visible{border-color:var(--brand);background:var(--brand-l);outline:none}
.wz-chk:before{content:"";flex:none;width:22px;height:22px;border-radius:7px;border:2px solid var(--line);background:#fff}
.wz-chk.on{border-color:var(--brand);background:var(--brand-l)}.wz-chk.on:before{background:var(--brand) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 20 20'%3E%3Cpath d='M5 10.500l3 3 6-6.500' fill='none' stroke='white' stroke-width='2.400' stroke-linecap='round'/%3E%3C/svg%3E");border-color:var(--brand)}
.wz-ic{flex:none;width:42px;height:42px;border-radius:14px;background:var(--brand-l);color:var(--brand-d);display:grid;place-items:center}.wz-ic .ico{width:22px;height:22px}
.wz-in{width:100%;font:600 1.05rem var(--fb);padding:14px 16px;border:2px solid var(--line);border-radius:var(--ro,18px);background:#fff;color:var(--ink)}.wz-in:focus{outline:0;border-color:var(--brand);box-shadow:0 0 0 4px var(--brand-l)}
.wz-inw{display:flex;align-items:center;gap:10px}.wz-u{font-weight:800;color:var(--ink2)}
.wz-go{display:inline-flex;justify-content:center;align-items:center;width:100%;margin-top:16px;background:var(--cta);color:var(--on-cta);border:0;border-radius:var(--rbtn,999px);padding:16px 26px;font:800 1.05rem var(--fb);cursor:pointer;text-decoration:none;transition:background .15s,transform .15s}.wz-go:hover{background:var(--cta-d);transform:translateY(-1px)}.wz-go:disabled{opacity:.6}
.wz-skip{display:block;margin:12px auto 0;background:none;border:0;color:var(--ink2);text-decoration:underline;font:inherit;cursor:pointer}.wz-err{color:#B42318;font-weight:700;font-size:.92rem;margin:12px 0 0}
.wz-l{display:block;font-weight:700;font-size:.92rem;margin:14px 0 6px}.wz-c{display:flex;gap:10px;align-items:flex-start;font-size:.87rem;color:var(--ink2);margin:16px 0 0}.wz-c input{width:auto;margin-top:4px}
.wz-done{text-align:center}.wz-ok{width:68px;height:68px;border-radius:50%;background:var(--brand);color:#fff;font-size:2rem;display:grid;place-items:center;margin:8px auto 14px}.wz-det{text-align:left;margin-top:16px}.wz-det pre{white-space:pre-wrap;font:inherit;font-size:.86rem;color:var(--ink2)}
@media(max-width:560px){.wz-grid{grid-template-columns:1fr}.quote{padding:22px 18px}}
"""
