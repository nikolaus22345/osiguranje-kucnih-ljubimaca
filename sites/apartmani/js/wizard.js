(function(){
var SETS={"apartmani": {"label": "Osiguranje apartmana", "icon": "<svg class=\"ico\" xmlns=\"http://www.w3.org/2000/svg\" width=\"22\" height=\"22\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.8\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><path d=\"M3 18V7M3 14h18v4M21 14v-2a3 3 0 0 0-3-3h-7v5\"/><circle cx=\"7\" cy=\"11\" r=\"1.500\"/></svg>", "qs": [{"t": "choice", "k": "vrsta", "q": "Što iznajmljujete?", "o": ["Apartman ili stan", "Kuću za odmor", "Sobe u kući", "Više objekata"]}, {"t": "text", "k": "lokacija", "q": "Gdje se objekt nalazi?", "ph": "npr. Makarska"}, {"t": "number", "k": "povrsina", "q": "Ukupna površina u m²", "ph": "npr. 70", "u": "m²"}, {"t": "number", "k": "jedinice", "q": "Broj smještajnih jedinica", "ph": "npr. 2"}, {"t": "choice", "k": "sezona", "q": "Kad iznajmljujete?", "o": ["Samo sezonski", "Cijele godine", "Povremeno"]}, {"t": "choice", "k": "bazen", "q": "Ima li objekt bazen ili okućnicu?", "o": ["Bazen", "Samo okućnica", "Ništa od toga"]}, {"t": "multi", "k": "osigurati", "q": "Što želite osigurati?", "h": "Možete odabrati više.", "o": ["Zgrada i konstrukcija", "Inventar i oprema", "Odgovornost prema gostima", "Gubitak zarade", "Šteta koju prouzroče gosti"]}, {"t": "choice", "k": "inventar", "q": "Okvirna vrijednost inventara", "o": ["Do 10.000 €", "10.000 – 30.000 €", "Više od 30.000 €"]}, {"t": "choice", "k": "vlasnik", "q": "Tko je vlasnik i iznajmljivač?", "o": ["Fizička osoba", "Obrt", "d.o.o."]}, {"t": "choice", "k": "polica", "q": "Imate li neku policu?", "o": ["Da, želim usporedbu", "Nemam"]}]}},ORDER=["apartmani"],CFG={"email": "info@example.hr", "endpoint": "", "site": "Osiguranje apartmana", "info": true},T={"pickT": "Što vas zanima?", "pickS": "Odaberite pa ćemo vas kroz nekoliko kratkih pitanja provesti kroz ono što je dobro znati prije osiguranja. Traje oko 2 minute.", "back": "← Natrag", "step": "Korak {n} od {t}", "next": "Dalje →", "skip": "Preskoči", "e1": "Odaberite barem jednu opciju.", "e2": "Upišite odgovor da nastavimo.", "cT": "Kamo da vam pošaljemo ponudu?", "cS": "Ostavite e-poštu ili broj telefona, što vam je lakše. Javit ćemo vam se. Za izradu ponude ne tražimo OIB niti druge osobne podatke.", "lE": "E-pošta", "lT": "ili broj telefona", "lN": "Kako da vam se obratimo? (neobavezno)", "cons": "Slažem se da me obavijestite o pokretanju usluge i da u tu svrhu obradite moj kontakt. Privolu mogu opozvati u svakom trenutku.", "send": "Obavijesti me", "sending": "Šaljem…", "c1": "Upišite e-poštu ili broj telefona.", "c2": "Provjerite adresu e-pošte.", "c3": "Provjerite broj telefona.", "c4": "Potrebna je privola da vas možemo kontaktirati.", "dT": "Hvala, zabilježili smo vaš kontakt", "dS": "Javit ćemo vam se na {x} samo kad usluga postane dostupna – ne prije.", "mail": "Otvori e-poštu i pošalji", "det": "Pogledajte što šaljemo", "note": "Informativni upitnik: ne ponuda i ne savjet. Ne posredujemo u osiguranju.", "iT": "Hvala – evo na što paziti", "iS": "Ovo su opće smjernice, a ne ponuda ni savjet. Konkretne uvjete i cijene uvijek provjerite izravno kod društva za osiguranje ili ovlaštenog zastupnika/posrednika.", "iL": ["Što je pokriveno, a što isključeno – pročitajte opće uvjete i isključenja.", "Franšiza (vaš udio u šteti) i limiti isplate.", "Čekanja i rokovi prije nego pokriće počne vrijediti.", "Je li prodavatelj upisan u registar Hanfa (hanfa.hr) – provjerite prije potpisa.", "Usporedite uvjete barem dvaju-triju društava prije odluke."], "sumT": "Vaši odgovori (ostaju samo u vašem pregledniku)", "nT": "Želite li obavijest kad usluga bude dostupna?", "nS": "Trenutno ne posredujemo u osiguranju i ne dajemo ponude. Ako želite, ostavite e-poštu pa ćemo vam se javiti tek kad (i ako) usluga postane dostupna nakon upisa u registar Hanfa. Nije obvezno, a odgovori iz upitnika se ne šalju.", "nB": "Da, obavijestite me", "again": "Ne treba, hvala – počnite ispočetka"};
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
  var nb=h('div','wz-notify');nb.appendChild(h('h3',null,T.nT));nb.appendChild(h('p','wz-s',T.nS));
  var b=h('button','wz-go wz-ghost',T.nB);b.type='button';b.onclick=function(){nb.innerHTML='';nb.appendChild(h('h3',null,T.nT));cform(nb)};nb.appendChild(b);root.appendChild(nb);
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
   if(!auto){var a=h('a','wz-go',T.mail);a.href='mailto:'+CFG.email+'?subject='+encodeURIComponent(sub)+'&body='+encodeURIComponent(body);d.appendChild(a)}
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
