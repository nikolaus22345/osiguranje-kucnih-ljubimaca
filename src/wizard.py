# -*- coding: utf-8 -*-
# Upitnici po vrsti osiguranja (čarobnjak korak-po-korak). Generira js/wizard.js za svaku stranicu.
def Q(t,k,q,hint="",opts=None,opt=False,ph="",unit=""):
    d={"t":t,"k":k,"q":q}
    if hint:d["h"]=hint
    if opts:d["o"]=opts
    if opt:d["opt"]=1
    if ph:d["ph"]=ph
    if unit:d["u"]=unit
    return d
C="choice";M="multi";T="text";N="number";D="date"
SETS={
"auto":dict(label="Obvezno auto osiguranje (AO)",icon="🚗",qs=[
 Q(C,"vozilo","Koje vozilo osiguravate?",opts=["Osobni automobil","Motocikl ili skuter","Kombi ili laki teretni","Teretno ili drugo vozilo"]),
 Q(C,"status","Je li vozilo već registrirano?",opts=["Da, već je registrirano","Tek ga kupujem","Uvozim ga iz inozemstva"]),
 Q(T,"model","Marka i model vozila",ph="npr. Škoda Octavia"),
 Q(N,"godina","Godina proizvodnje",ph="npr. 2018"),
 Q(N,"kw","Snaga motora u kW",hint="Piše u prometnoj dozvoli, polje P.2.",ph="npr. 85",unit="kW",opt=True),
 Q(C,"gorivo","Koje je gorivo?",opts=["Benzin","Dizel","Hibrid","Električno","Plin (LPG/CNG)"]),
 Q(C,"bonus","Imate li oštećenja iz zadnjih godina (malus)?",opts=["Nemam štetnih događaja","1 šteta u zadnjih 5 godina","2 ili više šteta","Ne znam"]),
 Q(C,"polica","Imate li trenutno policu?",opts=["Da, uskoro mi ističe","Da, ali želim promijeniti osiguravatelja","Nemam, vozilo je novo","Nemam, vozilo je bilo odjavljeno"]),
 Q(C,"dob","Koliko godina ima vlasnik vozila?",opts=["Do 25","26 do 35","36 do 60","Više od 60"]),
 Q(T,"grad","U kojem mjestu živi vlasnik?",ph="npr. Zagreb"),
 Q(C,"kasko","Želite li ponudu i za kasko?",opts=["Da, uz AO","Ne, samo AO","Savjetujte me"]),
]),
"kasko":dict(label="Kasko osiguranje",icon="🛡️",qs=[
 Q(T,"model","Marka i model vozila",ph="npr. VW Golf"),
 Q(N,"godina","Godina proizvodnje",ph="npr. 2021"),
 Q(C,"vrijednost","Okvirna vrijednost vozila",opts=["Do 10.000 €","10.000 – 25.000 €","25.000 – 50.000 €","Više od 50.000 €"]),
 Q(C,"opseg","Koliko opsežno pokriće želite?",opts=["Puni kasko (sve štete)","Djelomični (krađa i elementarne nepogode)","Ne znam, savjetujte me"]),
 Q(C,"franšiza","Što vam je važnije?",opts=["Niža premija (veća franšiza)","Manja franšiza (viša premija)","Ravnoteža"]),
 Q(C,"parking","Gdje vozilo uglavnom parkirate?",opts=["Garaža ili privatno dvorište","Ulica ili javni parking"]),
 Q(C,"stakla","Treba li osigurati i autostakla?",opts=["Da","Ne","Ne znam"]),
 Q(C,"bonus","Imate li štete iz zadnjih godina?",opts=["Nemam","1 šteta","2 ili više","Ne znam"]),
 Q(T,"grad","Mjesto prebivališta",ph="npr. Split"),
]),
"stan":dict(label="Osiguranje stana",icon="🏢",qs=[
 Q(C,"odnos","Jeste li vlasnik ili najmoprimac?",opts=["Vlasnik","Najmoprimac","Vlasnik i iznajmljujem ga"]),
 Q(N,"povrsina","Površina stana u m²",ph="npr. 62",unit="m²"),
 Q(N,"godina","Godina izgradnje zgrade",ph="npr. 1985",opt=True),
 Q(T,"grad","U kojem je gradu stan?",ph="npr. Zagreb"),
 Q(C,"predmet","Što želite osigurati?",opts=["Samo stan (zidovi, instalacije)","Samo stvari u stanu","I stan i stvari"]),
 Q(C,"stvari","Okvirna vrijednost stvari u stanu",opts=["Do 10.000 €","10.000 – 25.000 €","25.000 – 50.000 €","Više od 50.000 €"]),
 Q(M,"dopune","Što još želite pokriti?",hint="Možete odabrati više.",opts=["Potres","Provala i krađa","Pucanje cijevi i voda","Odgovornost prema susjedima","Staklo"]),
 Q(C,"zastita","Imate li alarm ili sigurnosna vrata?",opts=["Da","Ne"]),
 Q(C,"polica","Imate li trenutno policu za stan?",opts=["Da, želim promijeniti","Da, uskoro ističe","Nemam"]),
]),
"kuca":dict(label="Osiguranje kuće",icon="🏠",qs=[
 Q(C,"vrsta","Što osiguravate?",opts=["Obiteljska kuća","Vikendica ili kuća za odmor","Montažna kuća","Kuća u izgradnji"]),
 Q(N,"povrsina","Površina kuće u m²",ph="npr. 140",unit="m²"),
 Q(N,"godina","Godina izgradnje",ph="npr. 2005"),
 Q(C,"materijal","Od čega je građena?",opts=["Opeka ili blok","Armirani beton","Drvo","Kamen","Ne znam"]),
 Q(T,"grad","U kojem je mjestu kuća?",ph="npr. Zadar"),
 Q(C,"nastanjena","Je li kuća stalno nastanjena?",opts=["Da, stalno","Povremeno (sezonski)","Uglavnom prazna"]),
 Q(M,"dodatno","Imate li još nešto za osigurati?",hint="Možete odabrati više.",opts=["Pomoćni objekt (garaža, ljetna kuhinja)","Bazen","Inventar i namještaj","Ništa od navedenog"]),
 Q(M,"dopune","Koja pokrića želite?",opts=["Potres","Poplava","Provala","Odgovornost vlasnika","Olujno nevrijeme i grad"]),
 Q(C,"polica","Imate li trenutno policu?",opts=["Da, želim promijeniti","Nemam"]),
]),
"zivotno":dict(label="Životno osiguranje",icon="❤️",qs=[
 Q(C,"cilj","Što vam je glavni cilj?",opts=["Zaštita obitelji","Osiguranje kredita","Štednja","Ulaganje"]),
 Q(N,"dob","Koliko imate godina?",ph="npr. 34"),
 Q(C,"pusac","Pušite li?",opts=["Ne","Da","Prestao/la sam u zadnjih 5 godina"]),
 Q(C,"uzdrzavani","Koliko osoba ovisi o vašem prihodu?",opts=["Nitko","1 do 2 osobe","3 ili više"]),
 Q(C,"kredit","Imate li kredit koji želite zaštititi?",opts=["Ne","Da, do 50.000 €","Da, 50.000 – 150.000 €","Da, više od 150.000 €"]),
 Q(C,"svota","Koju osiguranu svotu zamišljate?",opts=["Do 50.000 €","50.000 – 100.000 €","100.000 – 250.000 €","Ne znam, savjetujte me"]),
 Q(C,"budzet","Koliko mjesečno možete izdvojiti?",opts=["Do 20 €","20 – 50 €","50 – 100 €","Više od 100 €"]),
 Q(C,"zanimanje","Je li vaše zanimanje rizično?",hint="Npr. rad na visini, vatrogasac, profesionalni vozač.",opts=["Ne","Da","Nisam siguran/na"]),
 Q(M,"dodatno","Koja dodatna pokrića želite?",opts=["Teške bolesti","Trajni invaliditet","Nezgoda","Ništa dodatno"]),
]),
"putno":dict(label="Putno osiguranje",icon="✈️",qs=[
 Q(C,"odrediste","Kamo putujete?",opts=["Unutar Hrvatske","Europa","Cijeli svijet osim SAD-a i Kanade","SAD ili Kanada"]),
 Q(D,"od","Datum polaska"),
 Q(D,"do","Datum povratka"),
 Q(C,"putnici","Koliko putnika?",opts=["1 osoba","2 osobe","Obitelj (do 5 osoba)","Grupa (više od 5)"]),
 Q(N,"dob","Dob najstarijeg putnika",ph="npr. 45"),
 Q(M,"aktivnosti","Planirate li neku aktivnost?",hint="Možete odabrati više.",opts=["Skijanje ili snowboard","Ronjenje","Planinarenje","Sportsko natjecanje","Samo odmor"]),
 Q(M,"pokrica","Što još želite pokriti?",opts=["Otkaz putovanja","Prtljaga","Odgovornost","Samo liječenje"]),
 Q(C,"kronicna","Ima li putnik kroničnu bolest?",opts=["Ne","Da","Radije ne kažem"],opt=True),
 Q(C,"godisnja","Putujete li često (više od 3 puta godišnje)?",opts=["Da, treba mi godišnja polica","Ne, samo ovo putovanje"]),
]),
"zdravstveno":dict(label="Dopunsko i dodatno zdravstveno",icon="🩺",qs=[
 Q(C,"vrsta","Što vas zanima?",opts=["Dopunsko (participacija)","Dodatno (brži pristup, privatne ustanove)","Oba","Za zaposlenike u tvrtki"]),
 Q(C,"za","Za koga je osiguranje?",opts=["Samo za mene","Za mene i partnera","Za obitelj s djecom","Za dijete"]),
 Q(N,"dob","Dob najstarije osobe",ph="npr. 42"),
 Q(T,"grad","U kojem živite gradu?",ph="npr. Rijeka"),
 Q(C,"trenutno","Imate li trenutno dopunsko osiguranje?",opts=["Da, kod HZZO-a","Da, kod privatnog osiguravatelja","Nemam"]),
 Q(M,"vazno","Što vam je najvažnije?",hint="Možete odabrati više.",opts=["Brzi pregledi kod specijalista","Dijagnostika (MR, UZV)","Operativni zahvati","Stomatologija","Liječenje u inozemstvu"]),
 Q(C,"kronicna","Postoji li kronična bolest koju bismo trebali znati?",opts=["Ne","Da","Radije ne kažem"],opt=True),
]),
"nezgoda":dict(label="Osiguranje od nezgode",icon="🩹",qs=[
 Q(C,"za","Za koga tražite osiguranje?",opts=["Za sebe","Za sebe i obitelj","Za dijete","Za zaposlenike"]),
 Q(N,"dob","Dob osiguranika",ph="npr. 35"),
 Q(C,"zanimanje","Kakvo je zanimanje?",opts=["Uredski posao","Terenski ili fizički posao","Rizično zanimanje (visina, strojevi, vožnja)","Učenik ili student","Umirovljenik"]),
 Q(C,"sport","Bavite li se sportom?",opts=["Ne","Rekreativno","Aktivno, natjecateljski","Rizični sportovi (skijanje, motori, planinarenje)"]),
 Q(C,"svota","Koju svotu pokrića zamišljate?",opts=["Do 20.000 €","20.000 – 50.000 €","Više od 50.000 €","Ne znam, savjetujte me"]),
 Q(M,"dodatno","Što još želite uključiti?",opts=["Dnevna naknada za bolovanje","Troškovi liječenja","Pokriće smrti","Samo trajni invaliditet"]),
]),
"obrt":dict(label="Osiguranje obrta i tvrtki",icon="🏪",qs=[
 Q(C,"oblik","Koji je oblik poslovanja?",opts=["Obrt","d.o.o. ili j.d.o.o.","Slobodno zanimanje","Udruga ili ostalo"]),
 Q(T,"djelatnost","Čime se bavite?",ph="npr. frizerski salon, restoran, IT usluge"),
 Q(C,"zaposleni","Koliko imate zaposlenih?",opts=["Samo ja","1 do 5","6 do 20","Više od 20"]),
 Q(C,"prostor","Poslovni prostor",opts=["U vlasništvu","U zakupu","Radim od kuće","Nemam prostor (teren)"]),
 Q(N,"povrsina","Površina prostora u m²",ph="npr. 80",unit="m²",opt=True),
 Q(M,"osigurati","Što želite osigurati?",hint="Možete odabrati više.",opts=["Imovina i oprema","Zalihe robe","Odgovornost iz djelatnosti","Profesionalna odgovornost","Prekid poslovanja","Vozila","Zaposlenici"]),
 Q(C,"promet","Okvirni godišnji promet",opts=["Do 40.000 €","40.000 – 150.000 €","150.000 – 500.000 €","Više od 500.000 €"],opt=True),
 Q(C,"polica","Imate li trenutno neku policu?",opts=["Da, želim usporedbu","Nemam"]),
]),
"dronovi":dict(label="Osiguranje drona",icon="🛸",qs=[
 Q(T,"model","Koji je model drona?",ph="npr. DJI Mavic 3"),
 Q(C,"masa","Koliko je dron težak?",opts=["Do 250 g","250 g – 900 g","900 g – 4 kg","Više od 4 kg"]),
 Q(C,"namjena","Za što ga koristite?",opts=["Hobi i rekreacija","Snimanje (foto, video) uz naplatu","Inspekcije i geodezija","Poljoprivreda ili drugo"]),
 Q(C,"operator","Jeste li registrirani kao operator?",opts=["Da","Ne","U postupku","Ne znam je li potrebno"]),
 Q(M,"osigurati","Što želite osigurati?",hint="Možete odabrati više.",opts=["Odgovornost prema trećima","Sam dron (kasko)","Dodatna oprema (kamere, baterije)","Krađa"]),
 Q(C,"vrijednost","Vrijednost drona s opremom",opts=["Do 1.000 €","1.000 – 3.000 €","3.000 – 10.000 €","Više od 10.000 €"]),
 Q(C,"inozemstvo","Letite li i u inozemstvu?",opts=["Ne, samo u Hrvatskoj","Da, povremeno","Da, redovito"]),
 Q(C,"broj","Koliko dronova osiguravate?",opts=["1","2 do 3","Više od 3 (flota)"]),
]),
"ljubimci":dict(label="Osiguranje kućnih ljubimaca",icon="🐕",qs=[
 Q(C,"vrsta","Koju životinju osiguravate?",opts=["Pas","Mačka","Drugo"]),
 Q(T,"pasmina","Pasmina (ili „mješanac“)",ph="npr. labrador"),
 Q(C,"dob","Koliko je star ljubimac?",opts=["Do 1 godine","1 do 5 godina","5 do 9 godina","Stariji od 9 godina"]),
 Q(C,"cip","Ima li mikročip i važeća cijepljenja?",opts=["Da, oboje","Samo mikročip","Ne još"]),
 Q(M,"osigurati","Što želite pokriti?",hint="Možete odabrati više.",opts=["Odgovornost vlasnika (šteta drugima)","Liječenje nakon nezgode","Liječenje bolesti","Uginuće ili eutanazija"]),
 Q(C,"zdravlje","Je li ljubimac imao veće zdravstvene probleme?",opts=["Ne","Da","Radije ne kažem"],opt=True),
 Q(C,"putuje","Putujete li s ljubimcem u inozemstvo?",opts=["Ne","Povremeno","Često"]),
 Q(C,"polica","Imate li već neku policu za ljubimca?",opts=["Ne","Da, želim promijeniti"]),
]),
"satovi":dict(label="Osiguranje satova",icon="⌚",qs=[
 Q(T,"model","Marka i model sata",ph="npr. Omega Speedmaster"),
 Q(C,"vrijednost","Okvirna vrijednost sata",opts=["Do 2.000 €","2.000 – 5.000 €","5.000 – 15.000 €","Više od 15.000 €"]),
 Q(C,"stanje","Kako ste ga stekli?",opts=["Novi, kupljen u trgovini","Rabljen, kupljen","Naslijeđen ili poklon"]),
 Q(C,"dokumenti","Imate li račun i certifikat?",opts=["Da, oboje","Samo jedno","Nemam"]),
 Q(C,"cuvanje","Kako ga uglavnom čuvate?",opts=["Nosim ga svaki dan","U sefu","U kući (ladica, kutija)","Dijelom nosim, dijelom u sefu"]),
 Q(M,"pokriti","Što želite pokriti?",hint="Možete odabrati više.",opts=["Krađa i provala","Gubitak","Slučajno oštećenje","Servis ili restauracija"]),
 Q(C,"kolekcija","Koliko satova osiguravate?",opts=["1","2 do 5","Više od 5 (kolekcija)"]),
 Q(C,"putuje","Nosite li sat na putovanja u inozemstvo?",opts=["Ne","Povremeno","Često"]),
]),
"romobili":dict(label="Osiguranje e-romobila i bicikla",icon="🛴",qs=[
 Q(C,"vozilo","Što osiguravate?",opts=["Električni romobil","E-bicikl","Klasični bicikl","Vozilo za dostavu"]),
 Q(T,"model","Marka i model",ph="npr. Xiaomi Pro 4"),
 Q(C,"vrijednost","Vrijednost vozila",opts=["Do 500 €","500 – 1.500 €","1.500 – 4.000 €","Više od 4.000 €"]),
 Q(C,"brzina","Maksimalna brzina",opts=["Do 25 km/h","25 – 45 km/h","Više od 45 km/h","Ne znam"]),
 Q(C,"koristenje","Kako ga koristite?",opts=["Rekreacija","Vožnja na posao ili faks","Dostava ili posao","Iznajmljivanje drugima"]),
 Q(C,"cuvanje","Gdje ga čuvate?",opts=["U stanu ili garaži","Na stubištu zgrade","Vani, zaključan lokotom"]),
 Q(M,"pokriti","Što želite pokriti?",hint="Možete odabrati više.",opts=["Odgovornost za štetu drugima","Krađa","Oštećenje","Nezgoda vozača"]),
 Q(C,"kradja","Je li vam već bio ukraden?",opts=["Ne","Da"],opt=True),
]),
"apartmani":dict(label="Osiguranje apartmana",icon="🛏️",qs=[
 Q(C,"vrsta","Što iznajmljujete?",opts=["Apartman ili stan","Kuću za odmor","Sobe u kući","Više objekata"]),
 Q(T,"lokacija","Gdje se objekt nalazi?",ph="npr. Makarska"),
 Q(N,"povrsina","Ukupna površina u m²",ph="npr. 70",unit="m²"),
 Q(N,"jedinice","Broj smještajnih jedinica",ph="npr. 2"),
 Q(C,"sezona","Kad iznajmljujete?",opts=["Samo sezonski","Cijele godine","Povremeno"]),
 Q(C,"bazen","Ima li objekt bazen ili okućnicu?",opts=["Bazen","Samo okućnica","Ništa od toga"]),
 Q(M,"osigurati","Što želite osigurati?",hint="Možete odabrati više.",opts=["Zgrada i konstrukcija","Inventar i oprema","Odgovornost prema gostima","Gubitak zarade","Šteta koju prouzroče gosti"]),
 Q(C,"inventar","Okvirna vrijednost inventara",opts=["Do 10.000 €","10.000 – 30.000 €","Više od 30.000 €"]),
 Q(C,"vlasnik","Tko je vlasnik i iznajmljivač?",opts=["Fizička osoba","Obrt","d.o.o."]),
 Q(C,"polica","Imate li neku policu?",opts=["Da, želim usporedbu","Nemam"]),
]),
}
MAIN_SETS=["auto","kasko","stan","kuca","zivotno","putno","zdravstveno","nezgoda","obrt"]
SUBSET={"auto-osiguranje":"auto","kasko-osiguranje":"kasko","osiguranje-stana":"stan","osiguranje-kuce":"kuca","zivotno-osiguranje":"zivotno","putno-osiguranje":"putno","dopunsko-zdravstveno-osiguranje":"zdravstveno","osiguranje-od-nezgode":"nezgoda","osiguranje-obrta":"obrt"}

JS_TMPL = r"""(function(){
var SETS=__SETS__,ORDER=__ORDER__,CFG=__CFG__;
function h(tag,cls,txt){var x=document.createElement(tag);if(cls)x.className=cls;if(txt!=null)x.textContent=txt;return x}
function mount(root){
 var key=root.getAttribute('data-set'),picker=(key==='main'),set=picker?null:SETS[key],ans=[],i=0,chosen=set&&key;
 function steps(){return set?set.qs.length+1:1}
 function head(n,total){var w=h('div','wz-top'),b=h('div','wz-bar'),f=h('i');f.style.width=Math.round(100*n/total)+'%';b.appendChild(f);w.appendChild(b);
  var r=h('div','wz-row');if(i>0||(picker&&set)){var bk=h('button','wz-back','← Natrag');bk.type='button';bk.onclick=function(){if(i>0){i--;ans.pop();draw()}else{set=null;chosen=null;ans=[];draw()}};r.appendChild(bk)}else r.appendChild(h('span'));
  r.appendChild(h('span','wz-n',total>1?('Korak '+(n)+' od '+total):''));w.appendChild(r);return w}
 function next(v,q){ans[i]={q:q.q,a:v};i++;draw()}
 function draw(){root.innerHTML='';
  if(picker&&!set){var t=h('h2','wz-t','Što želite osigurati?');root.appendChild(t);root.appendChild(h('p','wz-s','Odaberite pa ćemo vas voditi kroz nekoliko kratkih pitanja. Traje oko 2 minute.'));
   var g=h('div','wz-grid');ORDER.forEach(function(k){var b=h('button','wz-opt');b.type='button';var ic=h('span','wz-ic');ic.innerHTML=SETS[k].icon;b.appendChild(ic);b.appendChild(h('span',null,SETS[k].label));b.onclick=function(){set=SETS[k];chosen=k;i=0;ans=[];draw()};g.appendChild(b)});root.appendChild(g);return}
  var total=set.qs.length+1;
  if(i>=set.qs.length)return contact(total);
  var q=set.qs[i];root.appendChild(head(i+1,total));root.appendChild(h('h2','wz-t',q.q));if(q.h)root.appendChild(h('p','wz-s',q.h));
  var box=h('div','wz-box');
  if(q.t==='choice'){var g=h('div','wz-list');q.o.forEach(function(o){var b=h('button','wz-opt',o);b.type='button';b.onclick=function(){next(o,q)};g.appendChild(b)});box.appendChild(g)}
  else if(q.t==='multi'){var sel={},g=h('div','wz-list');q.o.forEach(function(o){var b=h('button','wz-opt wz-chk',o);b.type='button';b.setAttribute('aria-pressed','false');b.onclick=function(){sel[o]=!sel[o];b.classList.toggle('on',!!sel[o]);b.setAttribute('aria-pressed',!!sel[o])};g.appendChild(b)});box.appendChild(g);
   var nx=h('button','wz-go','Dalje →');nx.type='button';nx.onclick=function(){var v=q.o.filter(function(o){return sel[o]});if(!v.length){err(box,'Odaberite barem jednu opciju.');return}next(v.join(', '),q)};box.appendChild(nx)}
  else{var inp=h('input','wz-in');inp.type=q.t==='number'?'number':(q.t==='date'?'date':'text');if(q.ph)inp.placeholder=q.ph;if(q.t==='number'){inp.inputMode='numeric';inp.min='0'}inp.setAttribute('aria-label',q.q);
   var wrap=h('div','wz-inw');wrap.appendChild(inp);if(q.u)wrap.appendChild(h('span','wz-u',q.u));box.appendChild(wrap);
   var go=function(){var v=(inp.value||'').trim();if(!v){if(q.opt){next('— preskočeno',q);return}err(box,'Upišite odgovor da nastavimo.');return}next(v,q)};
   var nx=h('button','wz-go','Dalje →');nx.type='button';nx.onclick=go;box.appendChild(nx);inp.onkeydown=function(e){if(e.key==='Enter'){e.preventDefault();go()}};
   if(q.opt){var sk=h('button','wz-skip','Preskoči');sk.type='button';sk.onclick=function(){next('— preskočeno',q)};box.appendChild(sk)}
   setTimeout(function(){try{inp.focus({preventScroll:true})}catch(e){}},50)}
  root.appendChild(box)}
 function err(box,m){var o=box.querySelector('.wz-err');if(o)o.remove();var e=h('p','wz-err',m);e.setAttribute('role','alert');box.appendChild(e)}
 function contact(total){root.appendChild(head(total,total));root.appendChild(h('h2','wz-t','Kamo da vam pošaljemo ponudu?'));root.appendChild(h('p','wz-s','Ostavite e-poštu ili broj telefona, što vam je lakše. Javit ćemo vam se. Za izradu ponude ne tražimo OIB niti druge osobne podatke.'));
  var box=h('div','wz-box'),f=document.createElement('form');f.noValidate=true;
  function fld(l,type,ph,ac){var w=h('label','wz-l',l);var x=h('input','wz-in');x.type=type;x.placeholder=ph;x.autocomplete=ac;w.appendChild(x);f.appendChild(w);return x}
  var em=fld('E-pošta','email','ime@primjer.hr','email'),tel=fld('ili broj telefona','tel','+385 …','tel'),nm=fld('Kako vam se obratiti? (neobavezno)','text','Ime','given-name');
  var cw=h('label','wz-c'),cb=document.createElement('input');cb.type='checkbox';cw.appendChild(cb);cw.appendChild(h('span',null,'Slažem se da me kontaktirate u vezi ponude i da obradite moje podatke u tu svrhu.'));f.appendChild(cw);
  var hp=document.createElement('input');hp.type='text';hp.name='_gotcha';hp.tabIndex=-1;hp.autocomplete='off';hp.style.cssText='position:absolute;left:-9999px';f.appendChild(hp);
  var sb=h('button','wz-go','Pošalji upit');sb.type='submit';f.appendChild(sb);box.appendChild(f);root.appendChild(box);
  f.onsubmit=function(e){e.preventDefault();var ev=em.value.trim(),tv=tel.value.trim();var o=f.querySelector('.wz-err');if(o)o.remove();
   var okE=/^[^@\s]+@[^@\s]+\.[^@\s]{2,}$/.test(ev),okT=tv.replace(/\D/g,'').length>=6;
   if(!ev&&!tv){err(f,'Upišite e-poštu ili broj telefona.');return}
   if(ev&&!okE){err(f,'Provjerite adresu e-pošte.');return}if(tv&&!okT){err(f,'Provjerite broj telefona.');return}
   if(!cb.checked){err(f,'Potrebna je privola da vas možemo kontaktirati.');return}
   if(hp.value)return;
   send({e:ev,t:tv,n:nm.value.trim()},sb)};
 }
 function send(c,btn){var lines=ans.map(function(x){return x.q+' → '+x.a}),sub='Upit: '+(set.label)+' ('+CFG.site+')',
   body='Vrsta: '+set.label+'\n\n'+lines.join('\n')+'\n\nKontakt: '+[c.n,c.e,c.t].filter(Boolean).join(' | ');
  function done(auto){root.innerHTML='';var d=h('div','wz-done');d.appendChild(h('div','wz-ok','✓'));d.appendChild(h('h2','wz-t','Hvala, primili smo vaš upit'));d.appendChild(h('p','wz-s','Javit ćemo vam se na '+(c.e||c.t)+' najkasnije sljedeći radni dan.'));
   if(!auto){var a=h('a','wz-go','Otvori e-poštu i pošalji upit');a.href='mailto:'+CFG.email+'?subject='+encodeURIComponent(sub)+'&body='+encodeURIComponent(body);d.appendChild(a)}
   var det=document.createElement('details');det.className='wz-det';det.appendChild(h('summary',null,'Pogledajte što ste nam poslali'));det.appendChild(h('pre',null,body));d.appendChild(det);root.appendChild(d)}
  if(CFG.endpoint){btn.disabled=true;btn.textContent='Šaljem…';
   fetch(CFG.endpoint,{method:'POST',headers:{'Content-Type':'application/json','Accept':'application/json'},body:JSON.stringify({_subject:sub,vrsta:set.label,odgovori:lines.join('\n'),ime:c.n,email:c.e,telefon:c.t,_replyto:c.e||undefined})}).then(function(r){if(!r.ok)throw 0;done(true)}).catch(function(){btn.disabled=false;btn.textContent='Pošalji upit';done(false)})}
  else done(false)}
 draw()}
var els=document.querySelectorAll('.wiz');for(var k=0;k<els.length;k++)mount(els[k]);
})();
"""
def gen_js(keys, site_name, picker=False):
    import json
    sets={k:dict(SETS[k],icon=ICO(SETS[k]['icon'],22)) for k in keys}
    return (JS_TMPL.replace("__SETS__",json.dumps(sets,ensure_ascii=False)).replace("__ORDER__",json.dumps(keys,ensure_ascii=False))
        .replace("__CFG__",json.dumps({"email":CFG["email"],"endpoint":CFG.get("form_endpoint",""),"site":site_name},ensure_ascii=False)))

WIZ_CSS = """
.wiz{padding:26px 26px 30px}.wz-top{margin-bottom:18px}.wz-bar{height:6px;background:var(--acc-l);border-radius:99px;overflow:hidden}.wz-bar i{display:block;height:100%;background:var(--pop);border-radius:99px;transition:width .3s}
.wz-row{display:flex;justify-content:space-between;align-items:center;margin-top:8px;font-size:.85rem;color:var(--ink2)}.wz-back{background:none;border:0;color:var(--acc-d);font:600 .9rem 'DM Sans',sans-serif;cursor:pointer;padding:4px 0}
.wz-t{font-size:1.35rem;margin:6px 0 6px}.wz-s{margin:0 0 14px;color:var(--ink2);font-size:.95rem}
.wz-list,.wz-grid{display:grid;gap:10px}.wz-grid{grid-template-columns:1fr 1fr}
.wz-opt{display:flex;align-items:center;gap:10px;text-align:left;width:100%;background:#fff;border:1.5px solid var(--line);border-radius:14px;padding:14px 16px;font:600 1rem 'DM Sans',sans-serif;color:var(--ink);cursor:pointer;transition:.15s}
.wz-opt:hover,.wz-opt:focus-visible{border-color:var(--acc);background:var(--acc-l);outline:none}.wz-chk:before{content:"";flex:none;width:20px;height:20px;border-radius:6px;border:2px solid var(--line);background:#fff}
.wz-chk.on{border-color:var(--acc);background:var(--acc-l)}.wz-chk.on:before{background:var(--acc) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 20 20'%3E%3Cpath d='M5 10.500l3 3 6-6.500' fill='none' stroke='white' stroke-width='2.400' stroke-linecap='round'/%3E%3C/svg%3E");border-color:var(--acc)}
.wz-ic{flex:none;width:40px;height:40px;border-radius:12px;background:var(--acc-l);color:var(--acc-d);display:grid;place-items:center}.wz-inw{display:flex;align-items:center;gap:8px}.wz-u{font-weight:700;color:var(--ink2)}
.wz-go{display:inline-flex;justify-content:center;align-items:center;width:100%;margin-top:14px;background:var(--pop);color:var(--onpop);border:0;border-radius:999px;padding:14px 26px;font:700 1rem 'DM Sans',sans-serif;cursor:pointer;text-decoration:none}.wz-go:hover{background:var(--pop-d)}
.wz-skip{display:block;margin:12px auto 0;background:none;border:0;color:var(--ink2);text-decoration:underline;font:inherit;cursor:pointer}.wz-err{color:#b42318;font-weight:600;font-size:.9rem;margin:10px 0 0}
.wz-l{display:block;font-weight:700;font-size:.9rem;margin:14px 0 6px}.wz-c{display:flex;gap:10px;align-items:flex-start;font-size:.85rem;color:var(--ink2);margin:16px 0 0}.wz-c input{width:auto;margin-top:4px}
.wz-done{text-align:center}.wz-ok{width:64px;height:64px;border-radius:50%;background:var(--acc);color:#fff;font-size:2rem;display:grid;place-items:center;margin:0 auto 12px}.wz-det{text-align:left;margin-top:16px}.wz-det pre{white-space:pre-wrap;font:inherit;font-size:.85rem;color:var(--ink2)}
@media(max-width:560px){.wz-grid{grid-template-columns:1fr}.wiz{padding:20px 18px 24px}}
"""

PREMIUM_CSS = """
:root{--r:22px}
body{font-family:'Plus Jakarta Sans','DM Sans',system-ui,sans-serif;font-size:17px;line-height:1.6;background:#fff;color:var(--ink)}
h1,h2,h3,.logo,.mi b,.stats b{font-family:'Plus Jakarta Sans',system-ui,sans-serif}
h1,h2{font-weight:800;letter-spacing:-.035em;line-height:1.05}h1{font-size:clamp(2.5rem,5.4vw,4.3rem)}h2{font-size:clamp(1.9rem,3.6vw,2.8rem)}h3{font-weight:700;font-size:1.1rem;letter-spacing:-.01em}
.logo{font-weight:800}.logo b{font-weight:800;letter-spacing:-.04em}.logo em{font-weight:800}.logo span{font-size:1.45rem}
.nav nav a{font-weight:600}.nav nav a.btn{color:var(--onpop)}
.btn{border-radius:999px;box-shadow:none;padding:15px 28px;font-family:'Plus Jakarta Sans',sans-serif;font-weight:700;transition:transform .15s,box-shadow .15s}.btn:hover{transform:translateY(-2px);box-shadow:0 10px 24px -10px var(--pop)}
.btn.ghost{background:#fff;color:var(--ink);border:2px solid var(--ink)}
.hero{position:relative;overflow:hidden;color:var(--ink);padding:64px 0 88px;background:linear-gradient(180deg,var(--acc-l) 0%,#fff 100%)}.hero:before{display:none}
.hero:after{content:"";position:absolute;right:-140px;top:-160px;width:560px;height:560px;border-radius:50%;background:var(--pop);opacity:.35;filter:blur(2px)}
.hero .wrap{position:relative;z-index:1}.hero h1{color:var(--ink);max-width:11em}.hero p.lead{color:var(--ink2);font-size:1.15rem;max-width:30em}
.hero .eyebrow{display:inline-flex;align-items:center;gap:8px;background:#fff;border:1px solid var(--line);color:var(--ink);padding:7px 16px;border-radius:999px;font-size:.9rem;font-weight:600;letter-spacing:0;text-transform:none;margin-bottom:24px}
.hero .eyebrow:before{content:"";width:8px;height:8px;border-radius:50%;background:var(--acc)}
.hero .ticks li{color:var(--ink);font-weight:600}.hero .ticks li:before{background-color:var(--acc)}
.hero nav.crumbs,.hero nav.crumbs a{color:var(--ink2)}
.hero-grid{gap:64px}@media(min-width:861px){.hero-grid{grid-template-columns:1.05fr .95fr}}@media(max-width:860px){.hero-grid{grid-template-columns:1fr}}
.quote{background:#fff;border:1px solid var(--line);border-radius:28px;padding:32px;box-shadow:0 40px 80px -40px rgba(14,42,35,.35)}.quote h2{font-size:1.65rem;color:var(--ink)}.quote .wz-s,.quote p{color:var(--ink2)}
.wz-t{color:var(--ink);font-weight:800;letter-spacing:-.02em}
.wz-grid{grid-template-columns:1fr 1fr;gap:10px}.wz-opt{border:1.5px solid var(--line);border-radius:16px;background:#fff;padding:13px 14px;font-weight:600;font-size:.97rem}
.wz-opt:hover,.wz-opt:focus-visible{border-color:var(--acc);background:var(--acc-l)}.wz-grid .wz-opt:after{display:none}.wz-ic{flex:none;width:38px;height:38px;border-radius:50%;background:var(--acc-l);color:var(--acc-d);display:grid;place-items:center}
.wz-bar{height:8px}.wz-bar i{background:var(--pop)}.wz-go{border-radius:999px;font-weight:700}
.trust{background:#fff;border-block:1px solid var(--line);box-shadow:none;border-radius:0;margin:0;max-width:none;justify-content:center;gap:10px 40px;padding:20px 24px;font-size:.95rem;font-weight:600;color:var(--ink)}
.trust span:before{color:var(--acc)}
section{padding:88px 0}.sec-head{max-width:40em;margin-bottom:44px}.sec-head p{color:var(--ink2);font-size:1.1rem}
.grid,.mini{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
.card{background:#fff;border:1.5px solid var(--line);border-radius:24px;padding:26px;box-shadow:none;display:block;text-decoration:none;color:inherit;transition:transform .2s,box-shadow .2s,border-color .2s}
.card:hover{transform:translateY(-4px);border-color:var(--acc);box-shadow:0 24px 40px -28px rgba(14,42,35,.45)}
.card .ic{width:54px;height:54px;border-radius:50%;background:var(--acc-l);color:var(--acc-d);display:grid;place-items:center;margin:0 0 16px;box-shadow:none}.card .ic .ico{width:26px;height:26px;stroke-width:1.7}
.card h3{margin:0 0 6px}.card p{font-size:.97rem;color:var(--ink2)}.card .tag{position:absolute;top:20px;right:20px;background:var(--pop);color:var(--onpop);font-size:.74rem;font-weight:700;padding:4px 11px;border-radius:99px}
.card .more{display:block;margin-top:10px;font-weight:700;color:var(--acc-d)}
.mic{color:var(--pop)}.mic .ico{width:22px;height:22px}
section.dark{background:linear-gradient(135deg,var(--acc-d),var(--ink));color:#fff}section.dark p{color:rgba(255,255,255,.8)}
.step{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.14);border-radius:24px;padding:28px}
.step:before{width:46px;height:46px;border-radius:50%;background:var(--pop);color:var(--onpop);font-family:'Plus Jakarta Sans',sans-serif;font-weight:800;font-size:1.15rem}
.stats b{font-weight:800;font-size:3rem;letter-spacing:-.04em;color:var(--acc)}
.panel{background:var(--acc-l);border-radius:28px}
.cmp th{background:var(--acc-l);color:var(--ink);font-family:'Plus Jakarta Sans',sans-serif}
@media(max-width:900px){.grid,.mini{grid-template-columns:1fr 1fr}.hero{padding:40px 0 56px}.hero-grid{gap:36px}section{padding:60px 0}}
@media(max-width:600px){.grid,.mini{grid-template-columns:1fr}.wz-grid{grid-template-columns:1fr}}
"""
