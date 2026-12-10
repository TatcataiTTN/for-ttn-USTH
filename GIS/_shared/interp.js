/* Image interpretation workshop: band guessing, self interpretation, radar orbit, spectra table. Data: interp/data/<area>.json */
(function(){
"use strict";
var root=document.getElementById("iapp"); if(!root) return;
var LANG=localStorage.getItem("gis:qlang")||"both";
function h(tag,attrs,kids){var e=document.createElement(tag);for(var k in (attrs||{})){if(k==="html")e.innerHTML=attrs[k];else if(k.slice(0,2)==="on")e.addEventListener(k.slice(2),attrs[k]);else e.setAttribute(k,attrs[k])}(kids||[]).forEach(function(c){if(c!=null)e.append(typeof c==="string"?document.createTextNode(c):c)});return e}
function bi(p){ if(!p) return null; if(typeof p==="string") return h("span",{},[p]); var d=h("span",{}); if(LANG!=="vi")d.append(h("span",{},[p[0]])); if(LANG==="both")d.append(h("br")); if(LANG!=="en")d.append(h("span",{"class":"vi"},[p[1]])); return d }
function shuffle(a){for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),t=a[i];a[i]=a[j];a[j]=t}return a}
function langBar(redraw){var s=h("select",{onchange:function(){LANG=this.value;localStorage.setItem("gis:qlang",LANG);redraw()}},[["en","English"],["both","English + Việt"],["vi","Tiếng Việt"]].map(function(o){var op=h("option",{value:o[0]},[o[1]]);if(o[0]===LANG)op.selected=true;return op}));return h("label",{},["Language ",s])}
function zoomable(src){var im=h("img",{"class":"qpic",src:src,alt:"Satellite image",loading:"lazy"});im.addEventListener("click",function(){im.classList.toggle("zoom")});return im}

var S2=[["B02","B2 · blue · 490 nm","blue"],["B03","B3 · green · 560 nm","green"],["B04","B4 · red · 665 nm","red"],["B05","B5 · red edge · 705 nm","red edge"],["B08","B8 · NIR · 842 nm","NIR"],["B8A","B8A · NIR narrow · 865 nm","NIR"],["B11","B11 · MIR · 1610 nm","MIR"],["B12","B12 · SWIR · 2190 nm","SWIR"]];
var L8=[["2","2 · blue · 0.45-0.51 µm","blue"],["3","3 · green · 0.53-0.59 µm","green"],["4","4 · red · 0.64-0.67 µm","red"],["5","5 · NIR · 0.85-0.88 µm","NIR"],["6","6 · MIR · 1.57-1.65 µm","MIR"],["7","7 · SWIR · 2.11-2.29 µm","SWIR"]];
function bandsOf(img){return img.sensor==="S2"?S2:L8}
function cat(img,code){var b=bandsOf(img).filter(function(x){return x[0]===code})[0];return b?b[2]:"?"}
function isRadar(img){return /^S1/.test(img.sensor)}
function sensorName(img){return img.sensor==="S2"?"Sentinel-2 MSI (L2A)":img.sensor==="L8"?"Landsat 8 OLI":img.sensor==="L9"?"Landsat 9 OLI-2":"Sentinel-1 "+img.sensor.slice(2)+" C-band SAR ("+(img.mode||"IW")+")"}
function rgbcss(c){return "rgb("+c.join(",")+")"}
function fmt(x,n){return x==null?"?":(+x).toFixed(n==null?3:n)}

function metaTable(img){
  var rows=[["Sensor",sensorName(img)],["Date",img.date],["Scene",img.item]];
  if(img.mgrs) rows.push(["MGRS tile",img.mgrs]); if(img.wrs) rows.push(["WRS-2 path / row",img.wrs.join(" / ")]);
  if(img.sun_el!=null) rows.push(["Sun elevation / azimuth",fmt(img.sun_el,1)+"° / "+fmt(img.sun_az,1)+"°"]);
  if(img.cloud!=null) rows.push(["Scene cloud cover",fmt(img.cloud,1)+" %"]);
  if(img.orbit) rows.push(["Orbit",img.orbit+(img.rel_orbit?" (relative orbit "+img.rel_orbit+")":"")+", looking "+(img.orbit==="ascending"?"about east (right of a northward track)":"about west (right of a southward track)")]);
  return h("table",{"class":"tbl cheat"},rows.map(function(r){return h("tr",{},[h("th",{},[r[0]]),h("td",{},[r[1]])])}));
}
function channelTable(img){
  var rng=img.rng||[];
  return h("table",{"class":"tbl cheat"},[h("tr",{},[h("th",{},["Gun"]),h("th",{},["Band"]),h("th",{},["Name"]),h("th",{},["Wavelength"]),h("th",{},["Stretch range"])])].concat(
    img.channels.map(function(c,k){var r=rng&&rng[k];var wl=c.wavelength_um==null?"":(typeof c.wavelength_um==="number"?c.wavelength_um+" µm":c.wavelength_um+" µm");
      return h("tr",{},[h("td",{},[["R","G","B"][k]]),h("td",{},[c.band]),h("td",{},[c.name]),h("td",{},[wl]),h("td",{},[r?fmt(r[0],isRadar(img)?0:3)+" to "+fmt(r[1],isRadar(img)?0:3)+(isRadar(img)?" dB":""):""])])})));
}
function swatchTable(img){
  if(!img.swatches||!img.swatches.length) return null;
  return h("div",{},[h("p",{"class":"muted"},["Colour each land cover class should take in this composite, computed from its median reflectance (ESA WorldCover 2021 classes) and the stretch above:"]),
    h("div",{"class":"swatches"},img.swatches.map(function(s){return h("span",{"class":"sw"},[h("i",{style:"background:"+rgbcss(s.rgb)}),s.cls])}))]);
}
function selfBlock(img){
  if(!img.interp) return h("p",{"class":"muted"},["Model answer in preparation."]);
  var ta=h("textarea",{"class":"ans",placeholder:"Write your own interpretation first (not saved)."});
  var det=h("details",{"class":"ans"},[h("summary",{},["Model interpretation"]),bi(img.interp)]);
  return h("div",{},[ta,det]);
}

/* ---- 1. which bands? ---- */
function guessCard(img,n,areaName){
  var opts=bandsOf(img), sels=[0,1,2].map(function(k){return h("select",{},[h("option",{value:""},["?"])].concat(opts.map(function(o){return h("option",{value:o[0]},[o[1]])})))});
  var res=h("div",{}), done=false;
  var card=h("div",{"class":"panel"},[h("h3",{},["Image "+n+(areaName?" · "+areaName:"")]),h("p",{"class":"muted"},[sensorName(img)+", "+img.date+". Which band is displayed in red, green and blue?"]),zoomable(img.src),
    h("div",{"class":"controls"},[h("label",{},["R ",sels[0]]),h("label",{},["G ",sels[1]]),h("label",{},["B ",sels[2]]),
      h("button",{"class":"btn",onclick:function(){check(false)}},["Check"]),h("button",{"class":"btn alt",onclick:function(){check(true)}},["Show answer"])]),res]);
  function check(give){
    if(done) return; var truth=img.channels.map(function(c){return c.band}), pts=0, line=[];
    sels.forEach(function(s,k){var v=s.value, ok=v===truth[k], near=!ok&&v&&cat(img,v)===cat(img,truth[k]); pts+=ok?1:near?0.5:0;
      s.classList.add(ok?"right":near?"near":"wrong"); line.push(["R","G","B"][k]+": "+(v||"?")+(ok?" ✓":near?" (same range, "+truth[k]+")":" ✗ "+truth[k]))});
    if(give) pts=0; done=true; sels.forEach(function(s){s.disabled=true});
    res.append(h("div",{"class":"expl"},[h("b",{},[give?"Answer: ":("Score "+pts+" / 3. ")]),h("span",{},[line.join(" · ")]),h("p",{},["Composite "+img.combo+"."]),channelTable(img),swatchTable(img),metaTable(img)]),
      h("h4",{},["Interpret it yourself"]),selfBlock(img));
  }
  return card;
}
/* ---- 2. radar ---- */
function radarCard(img,n,D){
  var res=h("div",{}), done=false;
  var choices=[["ascending","Ascending (looks about east)"],["descending","Descending (looks about west)"],["cannot","Cannot be told from the image alone"]];
  var card=h("div",{"class":"panel"},[h("h3",{},["Radar image "+n]),h("p",{"class":"muted"},["Sentinel-1, C band (5.6 cm), "+img.date+". "+(img.combo==="VV"?"Grey: VV backscatter in dB.":"Colour: R = VV, G = VH, B = VV/VH ratio.")+" Which orbit?"]),zoomable(img.src)]);
  choices.forEach(function(c){card.append(h("button",{"class":"opt",onclick:function(){answer(c[0],this)}},[c[1]]))});
  card.append(res);
  function answer(v,btn){
    if(done) return; done=true; var dist=D.radar&&D.radar.asc_desc_distinguishable;
    var ok=v===img.orbit||(v==="cannot"&&dist===false);
    btn.classList.add(ok?"right":"wrong");
    res.append(h("div",{"class":"expl"},[h("b",{},["Metadata: "+img.orbit+" orbit. "]),
      dist===false?h("span",{},["Here the image alone cannot tell (flat terrain): \"cannot be told\" is also accepted. "]):null,
      D.radar?bi(D.radar.why):null,channelTable(img),metaTable(img)]),h("h4",{},["Interpret it yourself"]),selfBlock(img));
  }
  return card;
}
/* ---- 3. spectra table ---- */
function spectraCard(D){
  var cls=D.spectra&&D.spectra.classes; if(!cls) return null;
  var names=Object.keys(cls), order=shuffle(names.slice()), letters="ABCDEFGHIJ".split(""), bands=["B02","B03","B04","B05","B08","B8A","B11","B12"];
  var sels=[], res=h("div",{});
  var head=h("tr",{},[h("th",{},["Unit"])].concat(bands.map(function(b){return h("th",{},[b])})).concat([h("th",{},["Your answer"])]));
  var rows=order.map(function(n,k){var s=h("select",{},[h("option",{value:""},["?"])].concat(names.slice().sort().map(function(x){return h("option",{value:x},[x])}))); sels.push([s,n]);
    return h("tr",{},[h("td",{},[h("b",{},[letters[k]])])].concat(bands.map(function(b){var v=cls[n].median[b];return h("td",{},[v==null?"":(100*v).toFixed(1)])})).concat([h("td",{},[s])]))});
  return h("div",{"class":"panel"},[h("p",{},["Median surface reflectance (%) of "+names.length+" land cover classes in the Sentinel-2 scene of "+(D.spectra.date||"").slice(0,10)+". Name each unit."]),
    h("div",{"class":"scroll"},[h("table",{"class":"tbl cheat"},[head].concat(rows))]),
    h("button",{"class":"btn",onclick:function(){var sc=0;sels.forEach(function(p){var ok=p[0].value===p[1];if(ok)sc++;p[0].classList.add(ok?"right":"wrong");p[0].disabled=true});
      res.innerHTML="";res.append(h("div",{"class":"expl"},[h("b",{},["Score "+sc+" / "+sels.length+". "]),h("span",{},[order.map(function(n,k){return letters[k]+" = "+n}).join(" · ")]),
        (D.spectra.omitted&&D.spectra.omitted.length?h("p",{"class":"muted"},["Left out: "+D.spectra.omitted.join("; ")+"."]):null),h("p",{"class":"muted"},["Clues: water lowest in B08 to B12 (unless sun glint raises it); vegetation jumps from B04 to B08; bare soil and built-up rise to B11; trees lower in B11 than grass and crops because of leaf water."])]))}},["Check"]),res]);
}

function areaPage(D){
  function draw(){
    root.innerHTML="";
    root.append(h("div",{"class":"controls"},[langBar(draw)]));
    root.append(h("div",{"class":"callout"},[bi(D.place),D.bbox?h("p",{"class":"muted"},["Area: "+D.bbox[0]+"° to "+D.bbox[2]+"° E, "+D.bbox[1]+"° to "+D.bbox[3]+"° N. ",h("a",{href:"https://www.google.com/maps/@"+((D.bbox[1]+D.bbox[3])/2)+","+((D.bbox[0]+D.bbox[2])/2)+",12z",target:"_blank",rel:"noopener"},["Open in a map"])]):null]));
    if(D.units&&D.units.length){root.append(h("details",{"class":"ans"},[h("summary",{},["Landscape units to look for (open after a first try)"]),h("ul",{},D.units.map(function(u){return h("li",{},[h("b",{},[u.id+". "]),bi(u.name)," ",h("span",{"class":"muted"},[bi(u.where)])])}))]))}
    var opt=shuffle(D.images.filter(function(i){return !isRadar(i)})), rad=D.images.filter(isRadar);
    root.append(h("h2",{},["1. Which bands? Then interpret"]));
    opt.forEach(function(img,k){root.append(guessCard(img,k+1))});
    if(rad.length){root.append(h("h2",{},["2. Radar: orbit and interpretation"])); shuffle(rad.slice()).forEach(function(img,k){root.append(radarCard(img,k+1,D))})}
    var sp=spectraCard(D); if(sp){root.append(h("h2",{},["3. Spectra table"]));root.append(sp)}
  }
  draw();
}
function mixed(list){
  var pool=[]; list.forEach(function(D){D.images.forEach(function(i){if(!isRadar(i))pool.push([i,D.name[0]])})});
  function draw(){root.innerHTML=""; root.append(h("div",{"class":"controls"},[langBar(draw),h("button",{"class":"btn",onclick:draw},["New draw"])]));
    shuffle(pool).slice(0,10).forEach(function(p,k){root.append(guessCard(p[0],k+1,p[1]))})}
  draw();
}
var mode=root.dataset.mode;
if(mode==="area") fetch("data/"+root.dataset.area+".json").then(function(r){return r.json()}).then(areaPage).catch(function(e){root.textContent="Data could not be loaded: "+e.message});
else Promise.all(root.dataset.areas.split(",").map(function(a){return fetch("data/"+a+".json").then(function(r){return r.json()})})).then(mixed).catch(function(e){root.textContent="Data could not be loaded: "+e.message});
})();
