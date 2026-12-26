# Sunset Circuit • GT Series V19

## Einbau in V18

Die spielbare HTML-Datei enthält bereits alle Änderungen. Für den manuellen Einbau beziehen sich die Zeilen auf die unveränderte Datei `Sunset-Circuit-GT-v18.html`. Arbeite von unten nach oben oder verwende die angegebenen Suchstellen. Bei einer Teilzeile tausche nur das genannte Element aus. Alle JavaScript-Angaben betreffen das Modulskript.

### 1. Version im Browser-Tab

Ersetze in **Zeile 6** nur den Ausschnitt `<title>Sunset Circuit • GT Series V18</title>`.

```html
  <title>Sunset Circuit • GT Series V19</title>
```

### 2. Vollständiger HUD-Stil

Füge den folgenden Block in einem eigenen `<style>`-Element unmittelbar vor `</head>` ein. Die vier vorhandenen Stylesheets bleiben als Basis erhalten. Die vollständige Fassung aller CSS-Regeln steht außerdem im Anhang.

```css
/* Sunset Circuit · GT 19. Dieser Block steht hinter den bisherigen Regeln. */
:root {
  --gt-font: "Arial", "Helvetica Neue", Roboto, sans-serif;
  --gt-cyan: #62efff;
  --gt-frost: #ecf5ff;
  --gt-line: rgba(255,255,255,.16);
  --gt-glass: linear-gradient(135deg, rgba(14,18,32,.72), rgba(8,10,20,.48));
  --gt-boost: linear-gradient(106deg,#0ee7f7 0%,#018df9 39%,#435bff 67%,#914bff 100%);
  --gt-gap: clamp(6px,1vw,12px);
  --gt-edge: clamp(12px,1.9vw,26px);
  --gt-top: max(13px,env(safe-area-inset-top,0px));
  --gt-left: max(var(--gt-edge),calc(env(safe-area-inset-left,0px) + 6px));
  --gt-right: max(var(--gt-edge),calc(env(safe-area-inset-right,0px) + 6px));
  --gt-bottom: max(15px,calc(env(safe-area-inset-bottom,0px) + 7px));
  --gt-stat-h: clamp(49px,6.1vw,61px);
  --gt-dash-h: clamp(88px,10.75vw,110px);
  --gt-dash-w: clamp(178px,21.5vw,222px);
  --gt-digits: clamp(37px,4.7vw,50px);
}
#top-bar, #cue, #district, #touch-controls {
  font-family: var(--gt-font);
  font-variant-numeric: tabular-nums lining-nums;
  -webkit-font-smoothing: antialiased;
  text-rendering: geometricPrecision;
}
#top-bar {
  position: fixed;
  inset: var(--gt-top) var(--gt-right) auto var(--gt-left);
  align-items: flex-start;
  pointer-events: none;
  gap: var(--gt-gap);
}
#top-bar :is(#race-stats,#btn-settings,#tacho-card),
#cue:not(:empty), #district:not([hidden]), #countdown-box .lights-bar {
  background: var(--gt-glass) !important;
  border: 1px solid rgba(255,255,255,.065);
  border-top-color: var(--gt-line);
  border-left-color: var(--gt-line);
  border-radius: 4px 4px 13px 4px !important;
  box-shadow: 0 6px 18px #02061740, inset 0 1px 0 #ffffff08;
  backdrop-filter: blur(10px);
  -webkit-backdrop-filter: blur(10px);
  color: var(--gt-frost);
}
#top-bar :is(#race-stats,#minimap-wrap,#tacho-card), #touch-controls :is(svg,span,small) {pointer-events:none}
#meter {height:3px; background:#0b152a55; pointer-events:none}
#meter i {background:linear-gradient(90deg,#4079ff,#56efff); box-shadow:0 0 7px #00cfff9c}
#meter::after {
  content:""; position:absolute; inset:0;
  background:repeating-linear-gradient(90deg,transparent 0 calc(25% - 2px),#121e32 0 25%);
}
#left-hud {max-width:none; flex-flow:row nowrap; align-items:flex-start; gap:var(--gt-gap)}
#race-stats {
  display:grid; height:var(--gt-stat-h);
  grid-template-columns:1fr .95fr 1.51fr;
  width:clamp(207px,26vw,267px); gap:0; padding:0;
}
#race-stats .stat-block {
  align-items:center; justify-content:center; gap:3px;
  min-width:0; position:relative;
}
#race-stats .stat-block + .stat-block::before {
  content:""; position:absolute; left:0; height:88%; width:1px;
  transform:skewX(-11deg); background:var(--gt-line);
}
#race-stats .stat-label {
  color:#d5dfef; font:700 clamp(9px,1.04vw,11px)/1 var(--gt-font);
  letter-spacing:.12em;
}
#race-stats .stat-val {
  color:white; font:italic 900 clamp(18px,2.2vw,24px)/1 var(--gt-font);
  font-variant-numeric:tabular-nums; letter-spacing:-.03em;
  text-shadow:0 2px 3px #020a1e5c; white-space:nowrap;
}
#race-stats #pos-val {color:var(--gt-cyan)}
#race-stats #time-val {font-style:normal; font-size:clamp(16px,1.96vw,21px)}
#top-bar #btn-settings {
  order:-1; width:var(--gt-stat-h); height:var(--gt-stat-h); padding:0;
  flex:none; pointer-events:auto; touch-action:manipulation;
  transition:transform 90ms,box-shadow 100ms;
}
#btn-settings svg {width:52%;height:52%;pointer-events:none}
#top-bar #btn-settings:is(:active,.active) {
  color:var(--gt-cyan);transform:scale(.94);box-shadow:0 0 16px #2ce3ff61;
}
#btn-settings:focus-visible, .touch-btn:focus-visible {outline:2px solid #fff;outline-offset:3px}

/* Rechts oben. Die Karte und der Tacho teilen sich eine Oberkante. */
#right-hud {flex-flow:row-reverse nowrap; gap:var(--gt-gap);align-items:flex-start}
#top-bar #tacho-card {
  display:grid; align-content:center; gap:6px; flex:none;
  width:var(--gt-dash-w);height:var(--gt-dash-h);min-width:0;
  padding:8px clamp(11px,1.4vw,16px) 7px;
  border-radius:4px 4px 0 4px !important;
  clip-path:polygon(0 0,100% 0,100% calc(100% - 13px),calc(100% - 13px) 100%,0 100%);
}
.gt-readout {
  display:grid; align-items:center;
  grid-template-columns: minmax(30px,21%) minmax(0,1fr) max-content;
  gap:6px;line-height:1;
}
.gt-gear {
  display:grid; place-items:center;
  height:calc(var(--gt-digits)*.91); transform:skewX(-10deg);
  border:1px solid #76eaff61; border-left:3px solid var(--gt-cyan);
  border-radius:3px; background:linear-gradient(120deg,#19d9fa47,#1f6ccb16);
  box-shadow:inset 4px 0 11px #36d8ff1c;
}
#gear-val {
  transform:skewX(5deg); font:900 calc(var(--gt-digits)*.72)/1 var(--gt-font);
  color:#beffff;text-shadow:0 0 12px #2dc1ff80;
}
#speed-val {
  text-align:right; font:italic 900 var(--gt-digits)/1 var(--gt-font);
  font-variant-numeric:tabular-nums; letter-spacing:-.052em;
  padding-right:2px; color:#fff; text-shadow:0 2px 8px #01081752;
}
#speed-sub {
  margin:2px 0 0; text-align:right; display:grid; gap:5px;
  color:#fcfdff; font:800 clamp(10px,1.25vw,13px)/1 var(--gt-font);
  letter-spacing:.055em;
}
.gt-revs {
  white-space:nowrap; color:#ccdaef; font-size:clamp(8px,.92vw,10px);
  letter-spacing:0;font-weight:600;
}
#rpm-num {color:#fff;font-variant-numeric:tabular-nums}
#tacho-card .bar-bg {
  position:relative; margin:0; border-radius:1px;
  background:#e1eeff30; transform:skewX(-18deg); overflow:hidden;
}
.gt-rpm {height:clamp(8px,1vw,10px)}
#rpm-fill {background:linear-gradient(90deg,#72e6ff,#e6fcff 54%,#fff 79%,#ffd486)}
.gt-rpm::after {
  content:""; position:absolute; inset:0;
  background:repeating-linear-gradient(90deg,transparent 0 calc(5% - 1.6px),#151e30 0 5%);
}
#tacho-card.is-redline .gt-rpm {
  background:#ff284a42;box-shadow:0 0 11px #ff204caa;
}
#tacho-card.is-redline #rpm-fill {
  background:linear-gradient(90deg,#ff714a,#ff2345 64%,#ff163d);
  animation:gt-shift .5s ease-in-out infinite alternate;
}
#tacho-card.is-redline #rpm-num {color:#ff8490}
@keyframes gt-shift {from{opacity:.68}to{opacity:1}}
.gt-charge {display:flex;align-items:center;gap:4px;height:10px}
.gt-charge svg {width:12px; height:13px; flex:none;color:var(--gt-cyan)}
.gt-fuel {height:5px;flex:1}
#nitro-fill {background:var(--gt-boost)}
#tacho-card.has-nitro .gt-fuel {box-shadow:0 0 8px #268cff80,0 0 13px #733aff36}
#tacho-card.has-nitro #nitro-fill {box-shadow:1px 0 8px #836bff}
#tacho-card:not(.has-nitro) .gt-charge svg {color:#8592a7}
#top-bar #minimap-wrap {
  flex:none; height:var(--gt-dash-h);padding:3px;
  width:calc(var(--gt-dash-h)*1.17);
  transform:none; border-radius:5px 5px 12px 5px !important;
  background:rgba(10,14,26,.38) !important;
  backdrop-filter:blur(6px);-webkit-backdrop-filter:blur(6px);
  border:1px solid #e8f4ff24;box-shadow:0 4px 14px #0810261c;
}
#minimap {width:100%;height:100%;object-fit:contain}

/* Sektorzeiten, Positionsmeldungen und Moskauer Streckenabschnitte. */
#cue:empty, .lobby #cue, .lobby #district {display:none}
#cue:not(:empty) {
  top:max(24%,calc(var(--gt-top) + 64px)); z-index:28;
  padding:8px 14px; letter-spacing:.09em;
  font:italic 800 clamp(11px,1.4vw,16px)/1.15 var(--gt-font);
  font-variant-numeric:tabular-nums;
  text-shadow:0 2px 4px #01061659; pointer-events:none;
}
#cue[data-sector]:not(:empty) {
  display:flex;gap:11px;align-items:center;
  font-size:clamp(17px,2.1vw,24px);letter-spacing:-.015em;
  padding:8px 15px;border-left:3px solid currentColor;
}
#cue[data-sector]::before {
  content:attr(data-sector);color:#eaf1fc;letter-spacing:.1em;
  font:700 clamp(10px,1.13vw,13px)/1 var(--gt-font);
  padding:3px 11px 3px 0;border-right:1px solid #ffffff47;
}
#cue[data-pace="best"]:not(:empty) {color:#5dffb4}
#cue[data-pace="slow"]:not(:empty) {color:#ff7184}
#cue[data-pace="tie"]:not(:empty) {color:var(--gt-cyan)}
#district:not([hidden]) {
  top:var(--gt-top);padding:8px 13px;gap:4px;
  font:700 clamp(11px,1.3vw,15px)/1 var(--gt-font);
}
#district b {color:#bcecff;font-weight:600;font-size:10px}
#countdown-box .lights-bar {padding:10px 16px}
#countdown-text {font:italic 900 46px/1 var(--gt-font)}
#halt #panel {
  background:linear-gradient(135deg,#101728f5,#080e1cec);border:1px solid var(--gt-line);
  border-radius:5px 5px 19px 5px;backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);
}
#halt #panel .mini-btns .mini-btn {border-color:var(--gt-line);background:#d6e0ff14!important}
#panel #resume,#finish-overlay #btn-restart-race {color:#052334;background:var(--gt-cyan)}
#finish-overlay #finish-rank {font-style:italic;font-weight:900;color:var(--gt-cyan)}

/* Brems- und Gaspedal. Die originale Pointer-Capture-Logik nutzt .pressed. */
#touch-controls {
  position:fixed;left:var(--gt-left);right:var(--gt-right);bottom:var(--gt-bottom);
  --pad-w:clamp(74px,9vw,100px);
  --pad-h:clamp(96px,25vh,138px);
  --joy:clamp(110px,32vh,148px);
}
.pedal-cluster {transform:none;gap:12px;align-items:flex-end}
.pedal-row {gap:12px;align-items:flex-end;pointer-events:none}
#touch-controls .touch-btn {
  position:relative;isolation:isolate;touch-action:none;overflow:hidden;
  appearance:none;-webkit-appearance:none;pointer-events:auto;
  padding:0; font:italic 900 clamp(13px,1.55vw,17px)/1 var(--gt-font);
  text-transform:uppercase;letter-spacing:.035em;text-shadow:0 1px 5px #010818b3;
  color:#fff; border:1px solid #ffffff42; border-top-color:#ffffff69;
  backdrop-filter:blur(7px);-webkit-backdrop-filter:blur(7px);
  transition:transform 75ms ease-out,box-shadow 110ms,background-color 110ms;
  -webkit-touch-callout:none;
}
#touch-controls .pedal-row .touch-btn {
  width:var(--pad-w);height:var(--pad-h);
  justify-content:flex-end;gap:6px;padding:12px 4px 15px;
  border-radius:9px 9px 16px 9px;
  border-bottom:3px solid rgb(var(--tone));
  background-color:rgba(15,20,32,.42);
  background-image:linear-gradient(180deg,#ffffff15,transparent 40%,rgba(var(--tone),.13));
  box-shadow:inset 0 -7px 16px rgba(var(--tone),.11),0 6px 16px #0003;
}
.pedal-row .touch-btn::before {
  content:""; position:absolute;inset:9px 10px 8px;z-index:-1;
  background:repeating-linear-gradient(0deg,#06091450 0 2px,#ffffff20 2px 3px,transparent 3px 7px);
  mask-image:linear-gradient(#000 14%,#0004 80%);
  -webkit-mask-image:linear-gradient(#000 14%,#0004 80%);
}
#touch-controls #touch-brake {
  --tone:255,64,90;height:calc(var(--pad-h)*.82);font-size:clamp(11px,1.32vw,15px);
}
#touch-brake small {font-size:.84em;color:#ffbcc6;font-style:normal;letter-spacing:.12em}
#touch-controls #touch-gas {--tone:26,237,157}
#touch-gas svg {color:#81ffd0;width:29px;height:23px;margin:auto}
#touch-controls .pedal-row .touch-btn:is(.pressed,.active,:active) {
  transform:scale(.94); background-color:rgba(var(--tone),.48);
  border-color:rgb(var(--tone));
  box-shadow:0 0 10px rgba(var(--tone),.7),0 0 28px rgba(var(--tone),.48),
             inset 0 0 26px rgba(var(--tone),.37);
}
#touch-controls #touch-nitro {
  width:calc(var(--pad-w)*1.54);height:clamp(45px,11vh,56px);
  flex-direction:row;gap:6px;border-radius:6px 6px 15px 6px;
  background:var(--gt-boost);font-style:italic;
  box-shadow:0 3px 12px #263eff63,inset 0 1px 0 #ffffff3d;
}
#touch-nitro svg {width:17px;height:21px;filter:drop-shadow(0 1px 3px #267be6)}
#touch-controls #touch-nitro.is-ready {animation:gt-ready 1.9s ease-in-out infinite}
@keyframes gt-ready {
  0%,100% {box-shadow:0 3px 12px #0abfff66,inset 0 1px 0 #ffffff3d}
  50% {box-shadow:0 0 16px #0dccff99,0 0 24px #5d38ff77,inset 0 1px 0 #ffffff69}
}
#touch-controls #touch-nitro:is(.pressed,.active,:active), .boost #touch-controls #touch-nitro {
  transform:scale(.94);animation:none;filter:brightness(1.23);
  box-shadow:0 0 12px #39eaff,0 0 26px #5357ffb0;
}
#touch-controls #touch-nitro:is(.is-empty,.is-locked) {
  opacity:.58;filter:grayscale(.86);animation:none;box-shadow:none;
}
#joystick-zone {
  width:var(--joy);height:var(--joy);border:1px solid #ffffff4d;
  background:radial-gradient(circle,#1724383d 30%,#0b11249c);
  backdrop-filter:blur(5px);-webkit-backdrop-filter:blur(5px);
  box-shadow:0 4px 16px #02071940,inset 0 0 0 5px #ffffff0a;
}
#joystick-zone::before {height:2px;background:#d6f1ff40}
#joystick-zone::after {width:82%;height:82%;border-radius:50%;border:1px dashed #d6f1ff42;background:none}
#joystick-knob {
  width:36%;height:36%;background:linear-gradient(145deg,#d9e8ef,#66839e);
  border:2px solid #f3fbff;box-shadow:0 3px 10px #060e2273;
}
#joystick-knob::after {
  content:"";position:absolute;inset:13%;border-radius:50%;
  background:linear-gradient(140deg,#42566d,#1a2636);
  box-shadow:inset 0 2px 4px #0004;
}
.joy-mark {color:#f2fbffcf;font-size:12px}
#joystick-zone.active {border-color:var(--gt-cyan)}
#joystick-zone.active #joystick-knob {border-color:var(--gt-cyan);box-shadow:0 0 15px #1adfff8f}

@media (any-pointer:coarse) {
  body:not(.lobby) #touch-controls {display:flex}
}
@media (min-width:781px) {
  #district:not([hidden]) {left:47%}
}
@media (max-width:780px) {
  :root {--gt-edge:10px;--gt-dash-w:170px;--gt-dash-h:83px;--gt-digits:35px;--gt-stat-h:46px}
  #race-stats {width:193px}
  #top-bar #tacho-card {gap:5px}
  #district:not([hidden]) {
    left:var(--gt-left);transform:none;top:calc(var(--gt-top) + 54px);
    display:flex;align-items:center;gap:8px;
  }
  .moscow #cue:not(:empty) {top:max(30%,calc(var(--gt-top) + 91px))}
}
@media (max-width:620px) {
  :root {--gt-dash-w:156px;--gt-dash-h:78px;--gt-digits:32px;--gt-stat-h:44px}
  #race-stats {width:175px}
  #race-stats #time-val {font-size:14px}
  #right-hud {flex-direction:column;align-items:flex-end}
  #top-bar #tacho-card {padding:7px 10px}
  #top-bar #minimap-wrap {height:66px;width:78px}
  .gt-readout {gap:5px}
  #speed-sub {font-size:9px}
  #district:not([hidden]) {
    top:calc(var(--gt-top) + 52px);left:var(--gt-left);transform:none;
    padding:6px 9px;display:flex;gap:7px;letter-spacing:0;font-size:10px;
  }
  .moscow #cue:not(:empty) {top:max(25%,calc(var(--gt-top) + 86px))}
}
@media (max-width:480px) {
  :root {--gt-left:max(8px,env(safe-area-inset-left,0px));--gt-right:max(8px,env(safe-area-inset-right,0px))}
  #left-hud {flex-direction:column;align-items:flex-start}
  #btn-settings {order:1 !important}
  #race-stats {width:clamp(153px,46vw,183px)}
  #race-stats .stat-val {font-size:16px}
  #race-stats .stat-label {font-size:8px;letter-spacing:.075em}
  #race-stats #time-val {font-size:13px}
  #district:not([hidden]) {
    display:grid;left:calc(var(--gt-left) + 52px);top:calc(var(--gt-top) + 57px);
    padding:7px 9px;gap:4px;
  }
  #cue:not(:empty),.moscow #cue:not(:empty) {top:max(26%,calc(var(--gt-top) + 158px))}
  #touch-controls {--joy:clamp(108px,31vw,130px);--pad-h:104px}
}
@media (max-width:340px) {
  :root {--gt-dash-w:144px;--gt-digits:29px}
  #race-stats {width:148px}
  #top-bar #tacho-card {padding-inline:7px}
  #touch-controls {--pad-w:67px;--joy:103px}
}
@media (max-height:374px) and (orientation:landscape) {
  :root {--gt-top:max(8px,env(safe-area-inset-top,0px));--gt-bottom:max(9px,env(safe-area-inset-bottom,0px))}
  #touch-controls {--pad-h:86px;--pad-w:70px;--joy:106px}
  .pedal-cluster {gap:8px}
  #touch-controls .pedal-row .touch-btn {padding-bottom:10px}
  #touch-controls #touch-nitro {height:43px}
  #cue[data-sector]:not(:empty) {padding:6px 10px;gap:7px}
  #top-bar #minimap-wrap {height:68px;width:80px}
}
@media (max-height:325px) and (orientation:landscape) {
  #right-hud {flex-direction:row-reverse;align-items:flex-start}
  #top-bar #minimap-wrap {height:59px;width:69px}
  #race-stats {width:160px}
  #district:not([hidden]) {top:calc(var(--gt-top) + 50px);left:var(--gt-left);transform:none}
  .moscow #cue:not(:empty) {top:90px}
}
@media (max-width:480px) and (max-height:325px) and (orientation:landscape) {
  #right-hud {flex-direction:column;align-items:flex-end}
  #top-bar #minimap-wrap {height:48px;width:58px}
  #cue:not(:empty),.moscow #cue:not(:empty) {top:96px}
  #district:not([hidden]) {left:calc(var(--gt-left) + 52px)}
  #touch-controls {--pad-w:64px;--pad-h:75px;--joy:91px}
}
@media (prefers-reduced-motion:reduce) {
  #tacho-card.is-redline #rpm-fill,#touch-controls #touch-nitro.is-ready {animation:none}
}
```

### 3. Statusmeldung für Sektoren und Rennereignisse

Ersetze in **Zeile 704** nur den Ausschnitt `<div id="cue"></div>`.

```html
<div id="cue" role="status" aria-live="polite" aria-atomic="true"></div>
```

### 4. Einstellungen

Ersetze in **Zeile 805** nur den Ausschnitt `<button id="btn-settings" aria-label="Rennmenü öffnen" disabled>⚙</button>`.

```html
      <button id="btn-settings" type="button" aria-label="Rennmenü öffnen" disabled>
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linejoin="round" stroke-width="1.8" aria-hidden="true">
          <path d="m9.9 2-.7 2.4-1.6.9L5.1 5 3 8.6l1.6 1.9v3L3 15.4 5.1 19l2.5-.3 1.6.9.7 2.4h4.2l.7-2.4 1.6-.9 2.5.3 2.1-3.6-1.6-1.9v-3L21 8.6 18.9 5l-2.5.3-1.6-.9-.7-2.4z"/>
          <circle cx="12" cy="12" r="3.4"/>
        </svg>
      </button>
```

### 5. Tacho, Minimap und Touch-Steuerung

Ersetze **Zeilen 831–859** einschließlich der ersten und letzten Zeile. Der Block beginnt mit `<div id="right-hud">`.

Ersetze alles ab `<div id="right-hud">` bis direkt vor dem Modulskript. Das zweite schließende `</div>` nach der Karte schließt die obere HUD-Leiste.

```html
    <div id="right-hud">
      <div id="tacho-card" class="glass" aria-label="Fahrdaten">
        <div class="gt-readout">
          <div class="gt-gear"><span id="gear-val">N</span></div>
          <div id="speed-val">0</div>
          <div id="speed-sub"><span>KM/H</span><span class="gt-revs"><b id="rpm-num">1,2k</b> RPM</span></div>
        </div>
        <div class="bar-bg gt-rpm"><div id="rpm-fill"></div></div>
        <div class="gt-charge">
          <svg aria-hidden="true" viewBox="0 0 16 18"><path fill="currentColor" d="M8.2 1H15L9.1 7.3h4.5L2.8 17l3.1-7H1z"/></svg>
          <div class="bar-bg gt-fuel"><div id="nitro-fill"></div></div>
        </div>
      </div>
      <div id="minimap-wrap" class="glass">
        <canvas id="minimap" width="280" height="232" role="img" aria-label="Streckenkarte · eigener Wagen mit weißem Kern"></canvas>
      </div>
    </div>
  </div>

  <!-- Untere Touch-Steuerung -->
  <div id="touch-controls">
    <div id="joystick-zone">
      <span class="joy-mark left">◀</span>
      <span class="joy-mark right">▶</span>
      <div id="joystick-knob"></div>
    </div>
    <div class="pedal-cluster">
      <button id="touch-nitro" type="button" class="touch-btn nitro-btn" aria-label="Nitro">
        <svg aria-hidden="true" viewBox="0 0 20 24"><path fill="currentColor" d="M10 1h9L11 10h6L3 23l4-10H1z"/></svg>
        <span>Nitro</span>
      </button>
      <div class="pedal-row">
        <button id="touch-brake" type="button" class="touch-btn brake-btn" aria-label="Bremsen oder rückwärts fahren">
          <span>Bremse</span><small>Rück</small>
        </button>
        <button id="touch-gas" type="button" class="touch-btn gas-btn" aria-label="Gas geben">
          <svg aria-hidden="true" viewBox="0 0 32 22" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linejoin="round"><path opacity=".5" d="m3 20 13-7 13 7"/><path d="m3 11 13-7 13 7"/></svg>
          <span>Gas</span>
        </button>
      </div>
    </div>
  </div>
```

### 6. Exponentieller Nebel beim Laden

Ersetze in **Zeile 1214** nur den Ausschnitt `scene.fog = new THREE.FogExp2(0xe18887, 0.00142);`.

```js
    scene.fog = new THREE.FogExp2(0xe18887, 0.00160);
```

### 7. Standardwerte des UnrealBloomPass

Ersetze in **Zeile 1240** nur den Ausschnitt `constructor(resolution,strength=.65,radius=.45,threshold=.82){`.

```js
      constructor(resolution,strength=0.42,radius=0.45,threshold=0.98){
```

### 8. Selektiver Lichtfilter

Ersetze in **Zeile 1262** nur den Ausschnitt `return min(c.rgb*(1.+ldr),vec3(5.))*(1.-c.a)*smoothstep(cut,cut+.13,peak);`.

Die Funktion `pickLight` im Fragment-Shader behält die Emissionsmaske. Bei einer 8-Bit-Textur endet die Übergangszone bei 1, damit voll gesättigte Lampen sichtbar bleiben.

```glsl
            float gate=smoothstep(cut,mix(cut+.13,1.,ldr),peak);
            return min(c.rgb*(1.+ldr),vec3(5.))*(1.-c.a)*gate;
```

### 9. Aktiver Bloom-Pass

Ersetze in **Zeile 1371** nur den Ausschnitt `const bloomPass=new UnrealBloomPass(new THREE.Vector2(1,1),.65,.45,.82);`.

Die Argumente nach der Auflösung sind Stärke, Radius und Schwelle.

```js
    const bloomPass=new UnrealBloomPass(new THREE.Vector2(1,1),0.42,0.45,0.98);
```

### 10. Farbe und Dichte pro Strecke

Ersetze **Zeilen 1692–1693** einschließlich der ersten und letzten Zeile. Der Block beginnt mit `scene.fog.color.setHex([0xe18887,0x231741,0xffac6c,0xc0e4fc,0xd7e0e5][course]);`.

```js
      scene.fog.color.setHex([0xe18887,0x231741,0xffac6c,0xc9e0f0,0xd7e0e5][course]);
      scene.fog.density=[.00160,.00352,.00206,.00310,.00228][course];
```

### 11. Weiche Ringgeometrie und Tannen

Ersetze **Zeilen 1977–2001** einschließlich der ersten und letzten Zeile. Der Block beginnt mit `const trunkMat = new THREE.MeshStandardMaterial({ color: 0x5c4033, roughness: 0.9 });`.

In `buildCourse()` werden Stämme und Baumkronen in jeweils einem Instanzpuffer gezeichnet. Die Hilfsfunktion liefert auch die Geometrie für die Bergflanken.

```js
    // Gemeinsam genutzte Ringgeometrie für Nadelkronen und Bergflanken.
    // Der letzte Sektor jedes Rings greift auf den ersten Vertex zurück.
    function smoothRings(sides, rings, sample){
      const positions=[],colors=[],indices=[];
      for(let j=0;j<rings;j++){
        for(let i=0;i<sides;i++){
          const a=i*2*Math.PI/sides;
          const [x,y,z,c]=sample(j,a);
          // Gemeinsamer Scheitel statt eines Rings aus deckungsgleichen Punkten.
          if(j===rings-1&&i===0){
            const [bx,by,bz]=sample(j,Math.PI);
            if(Math.hypot(x-bx,y-by,z-bz)<.00001){
              const tip=positions.length/3;
              positions.push(x,y,z);
              colors.push(c.r,c.g,c.b);
              for(let k=0;k<sides;k++)indices.push(tip-sides+k,tip,tip-sides+(k+1)%sides);
              break;
            }
          }
          positions.push(x,y,z);
          colors.push(c.r,c.g,c.b);
          if(j===0)continue;
          const lo=(j-1)*sides+i,next=(j-1)*sides+(i+1)%sides;
          indices.push(lo,lo+sides,next, next,lo+sides,next+sides);
        }
      }
      const g=new THREE.BufferGeometry();
      g.setAttribute('position',new THREE.Float32BufferAttribute(positions,3));
      g.setAttribute('color',new THREE.Float32BufferAttribute(colors,3));
      g.setIndex(indices);
      g.computeVertexNormals();
      return g;
    }

    if(course===0||course===3){
      const winter=course===3;
      // Innenkante, abgerundeter Zweigrand und schneebedeckte Oberseite.
      const profile=[
        [1.73,.26,0],[1.68,2.25,.04],[1.86,2.46,.21],[2.12,2.35,.85],
        [3.58,1.27,.23],[3.19,2.05,.08],[3.42,2.15,.84],[4.92,1.02,.29],
        [4.67,1.61,.12],[4.86,1.69,.88],[6.22,.71,.26],[6.08,1.15,.22],
        [6.25,1.18,.88],[7.63,.43,.84],[8.46,.075,.98],[8.56,0,1]
      ];
      const shade=new THREE.Color(winter?0x133846:0x10252b);
      const sunlit=new THREE.Color(winter?0xc1dce9:0x336356);
      const crown=smoothRings(16,profile.length,(j,a)=>{
        const [h,r,light]=profile[j];
        const wave=.061*Math.cos(5*a+j*.24)+.045*Math.sin(3*a-j*.32);
        const radius=r*(1+wave);
        const c=shade.clone().lerp(sunlit,light).multiplyScalar(.91+wave);
        return [radius*Math.cos(a),h+r*wave*.65,radius*Math.sin(a),c];
      });
      const cap=Math.ceil(SAMPLE_COUNT/14);
      const trunks=new THREE.InstancedMesh(
        new THREE.CylinderGeometry(.27,.42,3.2,12).translate(0,1.6,0),
        new THREE.MeshStandardMaterial({color:0x564239,roughness:.9,flatShading:false}),cap);
      const firs=new THREE.InstancedMesh(crown,new THREE.MeshStandardMaterial({
        vertexColors:true,side:THREE.DoubleSide,roughness:.91,flatShading:false
      }),cap);
      const tree=new THREE.Object3D();
      let n=0;
      for(let i=0;i<SAMPLE_COUNT;i+=14){
        const s=trackSamples[i],side=(i/14)%2===0?1:-1;
        tree.position.copy(s.pos).addScaledVector(s.normal,side*(19+(i*7)%14));
        if(Math.abs(tree.position.x-10)<34&&Math.abs(tree.position.z+21)<12)continue;
        tree.rotation.y=i*1.713;
        tree.scale.setScalar((winter?1.6:.85)+((i*13)%5)*.12);
        tree.updateMatrix();
        trunks.setMatrixAt(n,tree.matrix);
        firs.setMatrixAt(n++,tree.matrix);
      }
      trunks.count=firs.count=n;
      world.add(trunks,firs);
    }
```

### 12. Bergflanken und Felsformationen

Ersetze **Zeilen 2046–2075** einschließlich der ersten und letzten Zeile. Der Block beginnt mit `function ridge(seed){`.

Der Block endet direkt vor der Schleife mit den 15 Felsbrücken. Das letzte `if` öffnet deren bestehenden Abschnitt.

```js
      function ridge(seed){
        const levels=ice?11:13;
        const tint=(ice?[0x455973,0x597596,0x7892ad,0xb7d2ec,0xf6faff,0xe6f4ff]:
          [0x5d3229,0x874230,0xae5733,0x98401e,0x622b21,0xc26c41,0x9f4d2a,0xd58455,0xad5729,0xc76839,0xf0af6c]
        ).map(hex=>new THREE.Color(hex));
        // Gleiche Zufallsfolge wie V18, damit alle Standorte erhalten bleiben.
        const variation=Array.from({length:11*(2*(ice?6:11)+1)},rand);
        return smoothRings(18,levels+1,(j,a)=>{
          const t=ice?Math.sin(j/levels*Math.PI*.5):j/levels;
          const k=Math.round(a*18/(2*Math.PI));
          const noise=variation[(18*j+k)%variation.length]-.5;
          const wave=Math.cos(a*3+seed+t)*.088+Math.sin(a*5+seed*.5-t)*.046;
          // Enge Höhenringe runden die Kuppe ab. Die Flanken laufen ungleich aus.
          const shoulder=(.94+.08*Math.cos(seed+4*t))*(1-.18*t);
          const flank=ice?Math.sqrt(1-t)*shoulder:1-.25*t+.041*Math.sin(j*1.8);
          const radius=(.9+wave+noise*.034)*flank;
          const shift=Math.sin(2*a+seed)*.054+.024*Math.cos(3*a+seed);
          const bend=ice?Math.sin(Math.PI*t)*.14:0;
          const y=t-.5+(j===0?0:shift*(ice?1-t:1));
          const u=THREE.MathUtils.clamp(t+shift+(ice ? .065 : .025)*noise,0,1)*(tint.length-1);
          const lo=Math.min(tint.length-2,Math.floor(u));
          const c=tint[lo].clone().lerp(tint[lo+1],u-lo).multiplyScalar(.9+wave*.57);
          return [radius*Math.cos(a)+t*.13+bend*Math.cos(seed),y,
                  radius*Math.sin(a)-t*.1+bend*Math.sin(seed),c];
        });
      }
      const cliffMat=new THREE.MeshLambertMaterial({
        vertexColors:true,side:THREE.DoubleSide,flatShading:false
      });
      const cliffs=[1,3,5].map(seed=>{
        const mesh=new THREE.InstancedMesh(ridge(seed),cliffMat,82);
        mesh.count=0;
        world.add(mesh);
        return mesh;
      });
      const cliff=new THREE.Object3D();
      for(let i=0;i<244;i++){
        const r=10+rand()*23,[p,a]=at(rand(),(rand()<.5?-1:1)*(r+14+rand()**3*160));
        if(!clear(p,r+13))continue;
        const h=ice?15+rand()*70:12+Math.floor(rand()*6)*9;
        cliff.position.set(p.x,h*.5-1,p.z);
        cliff.scale.set(r,h,r);
        cliff.rotation.y=a;
        cliff.updateMatrix();
        const batch=cliffs[i%3];
        batch.setMatrixAt(batch.count++,cliff.matrix);
      }
      if(!ice){
        const rock=new THREE.CylinderGeometry(.76,1,1,16);
        const mats=[0xad4f30,0x913820,0xe68846].map(color=>
          new THREE.MeshStandardMaterial({color,flatShading:false}));
```

### 13. Untergrund, Driftwinkel und Reifenpartikel

Ersetze **Zeilen 3359–3503** einschließlich der ersten und letzten Zeile. Der Block beginnt mit `const haze=(()=>{`.

Die Geschwindigkeit wird von m/s in km/h umgerechnet. Der tatsächliche Driftwinkel ist der Betrag von `physics.slide`. Erst jenseits der 1,4 m breiten Randsteine entsteht auf Schnee oder Sand eine eigene Fahne. Die Deckkraft ist auch nach der Rauschmodulation im Shader auf 0,22 begrenzt.

```js
    // Fahrzeuggeschwindigkeit in m/s, Gierwinkel zwischen Karosserie und Bewegung in rad.
    function tiresMoving(){
      return gameState==='racing'&&physics.speed*3.6>35&&physics.railTime<=0&&playerWheels.length>=4;
    }
    function drifting(){
      const driftSlip=Math.abs(physics.slide);
      return driftSlip>.25;
    }
    function rearTerrain(p){
      // 0 = versiegelt (einschließlich Curb), 1 = Schnee, 2 = Sand.
      if(course!==2&&course!==3)return 0;
      const s=trackSamples[lastSampleIdx];
      const offset=(p.x-s.pos.x)*s.normal.x+(p.z-s.pos.z)*s.normal.z;
      return Math.abs(offset)>TRACK_HALF_WIDTH+1.4?(course===3?1:2):0;
    }
    const haze=(()=>{
      const count=256,geom=new THREE.InstancedBufferGeometry();
      geom.copy(new THREE.PlaneGeometry(1,1));
      const attribute=(name,size)=>{
        const attr=new THREE.InstancedBufferAttribute(new Float32Array(count*size),size);
        geom.setAttribute(name,attr.setUsage(THREE.DynamicDrawUsage));
        return attr;
      };
      const center=attribute('cloud',4),shape=attribute('form',4);
      const uniforms={grade:{value:new THREE.Vector3()},field:{value:smokeField()},tint:{value:new THREE.Color()}};
      const material=new THREE.ShaderMaterial({
        uniforms,transparent:true,depthWrite:false,depthTest:true,toneMapped:false,
        vertexShader:`
          uniform vec3 grade;
          attribute vec4 cloud;
          attribute vec4 form;
          varying vec2 coord;
          varying vec4 mist;
          varying float height;
          varying float debris;
          void main(){
            float c=cos(form.z),s=sin(form.z);
            coord=mat2(c,s,-s,c)*position.xy;
            vec2 d=position.xy*vec2(cloud.w*1.24,cloud.w);
            vec4 p=viewMatrix*vec4(cloud.xyz+vec3(0.,dot(vec3(1.,cloud.xz),grade),0.),1.);
            p.xy+=d;
            height=cloud.y+viewMatrix[1].x*d.x+viewMatrix[1].y*d.y;
            debris=floor(form.w);
            mist=vec4(form.x,form.y*smoothstep(1.05,3.8,-p.z),fract(form.w),position.y);
            gl_Position=projectionMatrix*p;
          }`,
        fragmentShader:`
          uniform sampler2D field;
          uniform vec3 tint;
          varying vec2 coord;
          varying vec4 mist;
          varying float height;
          varying float debris;
          void main(){
            vec2 seed=vec2(mist.z,fract(mist.z*9.67));
            vec2 st=coord*.86+seed;
            vec3 swirl=texture2D(field,st+vec2(.07,-.19)*mist.x).rgb;
            vec2 flow=swirl.gb-.5;
            vec3 fine=texture2D(field,st*2.15+flow*.47+vec2(-.18,.32)*mist.x).rgb;
            float radius=length(coord+flow*.126+(fine.rg-.5)*.045);
            float body=1.-smoothstep(.055,.432,radius);
            float density=smoothstep(.15,.80,swirl.r*.54+fine.b*.32+fine.g*.14);
            float a=body*mist.y*(.18+1.12*density)*smoothstep(.026,.13,height);
            vec3 base=debris>1.5?vec3(.69,.41,.19):debris>.5?vec3(.83,.93,1.):tint;
            vec3 light=base*(.81+.27*fine.r+.29*mist.w);
            gl_FragColor=vec4(light,min(a,.22));
            #include <colorspace_fragment>
          }`
      });
      const mesh=new THREE.Mesh(geom,material);
      mesh.frustumCulled=false;mesh.visible=false;mesh.renderOrder=4;scene.add(mesh);
      const pool=Array.from({length:count},()=>({age:2,life:1,point:new THREE.Vector3(),v:new THREE.Vector3()}));
      const current=[new THREE.Vector3(),new THREE.Vector3()],prior=current.map(p=>p.clone());
      const palette=[0xfff1e4,0xd1d7ec,0xf6e8df,0xe6edf2,0xe7eaf0];
      const surface=[-1,-1],residue=[0,0];
      let cursor=0;
      function clear(){
        surface.fill(-1);
        residue.fill(0);
        for(const p of pool)p.age=p.life;
        mesh.visible=false;
      }
      function puff(origin,side,level,age,wisp,kind){
        const p=pool[cursor];cursor=(cursor+1)%count;
        const roll=Math.random,body=playerCar.rotation.y,courseAngle=body-physics.slide;
        const forward=physics.speed*(wisp?.31:.49)*(.86+.28*roll());
        const lateral=(1+roll()*1.35)*side+Math.sin(physics.slide)*physics.speed*.13;
        p.point.copy(origin);
        p.point.y=.115+.055*roll();p.age=age;
        p.v.set(Math.cos(courseAngle)*forward+Math.sin(body)*lateral,
                .46+.62*roll()+(wisp?.47:.09),
                -Math.sin(courseAngle)*forward+Math.cos(body)*lateral);
        // Advance births between frames to avoid gaps on slower displays.
        p.point.addScaledVector(p.v,(1-Math.exp(-5.7*age))/5.7);
        p.kind=kind;
        p.life=(.72+.44*roll())*(wisp?1.14:1)*(kind ? .87 : 1);
        p.alpha=Math.min(.22,(.07+.145*level)*(wisp ? .49 : 1)*(.78+.36*roll()));
        p.size=(.58+.33*roll())*(.7+.36*level)*(wisp?1.18:1);
        p.seed=.999*roll();
        p.twist=(roll()-.5)*2.8;
      }
      const at=new THREE.Vector3();
      function emit(dt,load){
        if(!tiresMoving()){
          surface.fill(-1);
          return;
        }
        const q=physics,drift=drifting();
        const driftPower=THREE.MathUtils.smoothstep(Math.abs(q.slide),.25,.44);
        const speedPower=THREE.MathUtils.smoothstep(q.speed,35/3.6,42);
        for(let i=0;i<2;i++){
          const pos=playerWheels[i+2].getWorldPosition(current[i]);
          const kind=rearTerrain(pos);
          if(kind===0&&!drift){
            surface[i]=-1;
            continue;
          }
          pos.y=.08;
          const side=Math.sign((pos.x-playerCar.position.x)*Math.sin(playerCar.rotation.y)
                              +(pos.z-playerCar.position.z)*Math.cos(playerCar.rotation.y))||1;
          const level=kind ? .24+.55*speedPower : (.32+.68*driftPower)*(.78+.22*load);
          const interval=1/(21+Math.min(38,q.speed*.79)+level*9);
          // Kein Streifen über eine Fahrbahnkante oder einen Positionssprung hinweg.
          if(surface[i]!==kind||pos.distanceToSquared(prior[i])>36){
            surface[i]=kind;
            residue[i]=0;
            puff(pos,side,level,0,false,kind);
          }else{
            residue[i]+=dt;
            while(residue[i]>=interval){
              residue[i]-=interval;
              const fraction=1-residue[i]/Math.max(.0001,dt);
              at.lerpVectors(prior[i],pos,Math.max(0,fraction));
              puff(at,side,level,residue[i],false,kind);
              if(Math.random()<.2*level)puff(at,side,level,residue[i],true,kind);
            }
          }
          prior[i].copy(pos);
        }
      }
      function update(dt,load){
        let n=0;
        for(const p of pool){
          if(p.age>=p.life)continue;
          p.age+=dt;
          p.v.x*=Math.exp(-dt*5.7);p.v.z*=Math.exp(-dt*5.7);
          p.point.addScaledVector(p.v,dt);
          p.point.x+=dt*(.40+.40*Math.sin(p.seed*39+p.age*6));
          p.point.z+=dt*.48*Math.cos(p.seed*71+p.age*4.2);
        }
        emit(dt,load);
        for(const p of pool){
          if(p.age>=p.life)continue;
          const t=p.age/p.life,expand=Math.sqrt(p.age+.008)-.0894;
          const width=p.size*(.52+expand*3.35+p.age*.58);
          const opacity=p.alpha*(1-t)*(1-t)*Math.min(1,.52+p.age*28);
          center.setXYZW(n,p.point.x,p.point.y+expand*.39,p.point.z,width);
          shape.setXYZW(n,t,opacity,p.seed*6.28+p.twist*expand,p.kind+p.seed);
          n++;
        }
        mesh.visible=n>0;
        if(!n)return;
        uniforms.tint.value.setHex(palette[course]);
        geom.instanceCount=n;
        center.needsUpdate=shape.needsUpdate=true;
      }
      return {clear,update,mesh};
    })();
```

### 14. Anzeige beim Start zurücksetzen

Ersetze **Zeile 4025** unter `sector=0;distance=0;lastRank=4;messageUntil=0;` in `startCountdown()`.

```js
      previousGate=0;
      overpassPending=false;
      clearSplit();
      cue.textContent='';
```

### 15. Gang, Drehzahl und Nitrostatus

Ersetze in **Zeile 4114** nur den Ausschnitt `const timeValEl = document.getElementById('time-val');`.

```js
    const timeValEl = document.getElementById('time-val');

    const tacho=el('tacho-card'),nitroButton=el('touch-nitro');
    function syncMeters(){
      const gear=physics.gearIndex;
      gearValEl.textContent=gear<0?'R':gear===0?'N':selected===6?'D':String(gear);
      rpmNumEl.textContent=selected===6?'EV':(physics.rpm/1000).toFixed(1).replace('.',',')+'k';
      const revs=THREE.MathUtils.clamp((physics.rpm-1000)/8000,.05,1);
      const charge=THREE.MathUtils.clamp(physics.nitro,0,100);
      rpmFillEl.style.width=Math.round(revs*100)+'%';
      nitroFillEl.style.width=(charge>1?Math.round(charge):0)+'%';
      tacho.classList.toggle('is-redline',physics.rpm>7500);
      tacho.classList.toggle('has-nitro',charge>1);
      // Gleiche Freigabe wie im Antrieb. Ein gedrückter Knopf bleibt bedienbar.
      const unlocked=charge>1&&!physics.boostLocked;
      const ready=gameState==='racing'&&unlocked&&physics.speed>5&&!input.backward&&!input.nitro;
      nitroButton.classList.toggle('is-ready',ready);
      nitroButton.classList.toggle('is-empty',charge<=1);
      nitroButton.classList.toggle('is-locked',physics.boostLocked&&charge>1);
    }
```

### 16. Randabstand der Karte

Ersetze in **Zeile 4129** nur den Ausschnitt `mapScale = Math.min(126 / mapSpanX, 102 / mapSpanZ);`.

```js
    mapScale = Math.min(118 / mapSpanX, 94 / mapSpanZ);
```

### 17. Minimap mit gepuffertem Streckenverlauf und Spieler-Ring

Ersetze **Zeilen 4209–4243** einschließlich der ersten und letzten Zeile. Der Block beginnt mit `function drawMinimap() {`.

```js
    // Nur die vier Marker werden pro Bild neu gezeichnet.
    const mapLayer=document.createElement('canvas');
    mapLayer.width=280;
    mapLayer.height=232;
    let mappedSamples=null;
    function drawMinimap(){
      if(mappedSamples!==trackSamples){
        mappedSamples=trackSamples;
        const ctx=mapLayer.getContext('2d');
        ctx.setTransform(2,0,0,2,0,0);
        ctx.clearRect(0,0,140,116);
        ctx.beginPath();
        trackSamples.forEach((s,i)=>{
          if(course===4&&i%4)return;
          const [x,y]=toMapXY(s.pos.x,s.pos.z);
          if(i===0)ctx.moveTo(x,y);
          else ctx.lineTo(x,y);
        });
        ctx.closePath();
        ctx.lineJoin='round';
        ctx.lineWidth=6.8;
        ctx.strokeStyle='rgba(5,15,32,.65)';
        ctx.stroke();
        ctx.lineWidth=3.4;
        ctx.strokeStyle='rgba(225,242,255,.94)';
        ctx.stroke();
        if(course===4)markMoscow(ctx,toMapXY,3.4);
      }
      mctx.setTransform(2,0,0,2,0,0);
      mctx.clearRect(0,0,140,116);
      mctx.drawImage(mapLayer,0,0,140,116);
      for(const ai of aiCars){
        const [x,y]=toMapXY(ai.group.position.x,ai.group.position.z);
        mctx.beginPath();
        mctx.arc(x,y,3.7,0,Math.PI*2);
        mctx.fillStyle='#'+ai.color.toString(16).padStart(6,'0');
        mctx.fill();
        mctx.strokeStyle='#112038';
        mctx.lineWidth=1.3;
        mctx.stroke();
      }
      const [x,y]=toMapXY(playerCar.position.x,playerCar.position.z);
      mctx.save();
      mctx.beginPath();
      mctx.arc(x,y,7.3,0,Math.PI*2);
      mctx.fillStyle='#08223f';
      mctx.fill();
      mctx.shadowBlur=8;
      mctx.shadowColor='#12e6ff';
      mctx.lineWidth=2.2;
      mctx.strokeStyle='#66f2ff';
      mctx.stroke();
      mctx.beginPath();
      mctx.arc(x,y,4.35,0,Math.PI*2);
      mctx.fillStyle='#fff';
      mctx.fill();
      mctx.restore();
    }
```

### 18. Reifenspuren pro Hinterrad

Ersetze **Zeilen 4348–4413** einschließlich der ersten und letzten Zeile. Der Block beginnt mit `function skidTrails(){`.

Beide Hinterräder beginnen nach Untergrundwechsel, Rücksetzung oder Fahrpause jeweils eine neue Spur. Die bisherige Höhenkorrektur für Moskau bleibt aktiv.

```js
    function skidTrails(){
      const count=1400,positions=new THREE.BufferAttribute(new Float32Array(count*12),3);
      const data=new THREE.BufferAttribute(new Float32Array(count*12),3);
      const g=new THREE.BufferGeometry(),indices=[];
      positions.setUsage(THREE.DynamicDrawUsage);data.setUsage(THREE.DynamicDrawUsage);
      for(let j=0;j<count*4;j+=4)indices.push(j,j+1,j+2,j+2,j+1,j+3);
      g.setIndex(indices);g.setAttribute('position',positions);g.setAttribute('tread',data);
      const mat=new THREE.ShaderMaterial({
        uniforms:{now:{value:0}},transparent:true,side:THREE.DoubleSide,depthWrite:false,
        polygonOffset:true,polygonOffsetFactor:-1,polygonOffsetUnits:-2,
        vertexShader:`
          attribute vec3 tread;uniform float now;varying vec2 mark;
          void main(){
            float age=max(0.,now-tread.z);
            vec4 p=modelViewMatrix*vec4(position,1.);
            mark=vec2(tread.x,tread.y*(1.-smoothstep(15.,26.,age))*(1.-smoothstep(65.,175.,-p.z)));
            gl_Position=projectionMatrix*p;
          }`,
        fragmentShader:`
          varying vec2 mark;
          void main(){
            float w=abs(mark.x);
            float detail=.77+.13*cos(w*26.)+.10*cos(w*15.);
            gl_FragColor=vec4(.003,.004,.006,mark.y*(1.-smoothstep(.72,1.,w))*detail);
          }`
      });
      mat.forceSinglePass=true;
      const mesh=new THREE.Mesh(g,mat);mesh.frustumCulled=false;mesh.renderOrder=-2;scene.add(mesh);
      const v=()=>new THREE.Vector3(),old=[v(),v()],current=[v(),v()],last=[v(),v()],right=v();
      const linked=[false,false],prev=[0,0];
      let cursor=0,size=0,end=-1;
      function clear(){
        linked.fill(false);
        size=cursor=0;
        mesh.visible=false;
        g.setDrawRange(0,0);
      }
      function update(time){
        mat.uniforms.now.value=time;
        const brake=input.backward&&!physics.reverse;
        if(!tiresMoving()||(!brake&&!drifting())){
          linked.fill(false);
          if(size&&time-end>26)clear();
          return;
        }
        const braking=brake ? .22+.28*THREE.MathUtils.smoothstep(physics.speed,35/3.6,44):0;
        const sliding=drifting() ? .24+.48*THREE.MathUtils.smoothstep(Math.abs(physics.slide),.25,.44):0;
        const strength=Math.max(braking,sliding);
        const sample=trackSamples[lastSampleIdx],s=sample.t*MOSCOW_LENGTH;
        right.set(Math.sin(playerCar.rotation.y),0,Math.cos(playerCar.rotation.y))
          .multiplyScalar(selected===6 ? .167 : .143);
        let dirty=false;
        for(let i=0;i<2;i++){
          const p=playerWheels[i+2].getWorldPosition(current[i]);
          if(rearTerrain(p)!==0){
            linked[i]=false;
            continue;
          }
          const along=(p.x-sample.pos.x)*sample.tangent.x+(p.z-sample.pos.z)*sample.tangent.z;
          p.y=.042+(course===4?moscowHeight(s+along):0);
          const gap=old[i].distanceToSquared(p);
          if(linked[i]&&gap<.16*.16)continue;
          if(linked[i]&&gap<36){
            const start=cursor*4;
            for(let k=0;k<4;k++){
              const side=k%2?1:-1,point=k<2?old[i]:p,d=k<2?last[i]:right;
              positions.setXYZ(start+k,point.x+d.x*side,point.y,point.z+d.z*side);
              data.setXYZ(start+k,side,k<2?prev[i]:strength,time);
            }
            positions.addUpdateRange(start*3,12);
            data.addUpdateRange(start*3,12);
            size=Math.min(count,size+1);
            cursor=(cursor+1)%count;
            dirty=true;
          }
          old[i].copy(p);
          last[i].copy(right);
          prev[i]=strength;
          linked[i]=true;
        }
        if(dirty){
          positions.needsUpdate=data.needsUpdate=true;
          g.setDrawRange(0,size*6);
          mesh.visible=true;
          end=time;
        }
      }
      clear();
      return {clear,update};
    }
```

### 19. Sektor beim Überfahren der Messstelle

Ersetze in **Zeile 4755** nur den Ausschnitt `if(distance>playerLap-1+(sector+1)*0.25 && sector<3){sector++;flash('SEKTOR '+sector+'   /   '+formatTime(raceTime-currentLapStart))}`.

```js
        if(distance>playerLap-1+(sector+1)*0.25&&sector<3){
          sector++;
          showSplit(sector);
        }
```

### 20. Anzeige nach der Drehzahlberechnung aktualisieren

Ersetze **Zeilen 4808–4812** einschließlich der ersten und letzten Zeile. Der Block beginnt mit `const gearStr = targetGear === -1 ? 'R' : (targetGear === 0 ? 'N' : String(targetGear));`.

```js
      syncMeters();
```

### 21. Bestzeiten und Sektoranzeige

Ersetze in **Zeile 5235** nur den Ausschnitt `function flash(t){el('cue').textContent=t;messageUntil=raceTime+1.4}`.

Der erste Durchlauf eines Sektors setzt die Referenz. Grün steht für eine Bestzeit, Rot für eine langsamere und Cyan für eine auf die Hundertstel gleiche Zeit. Der Vergleich gilt für dasselbe Fahrzeug auf derselben Strecke. Bei gesperrtem Browserspeicher gilt der Rekord innerhalb der geöffneten Sitzung.

```js
    // Bestzeit für genau diesen Abschnitt, getrennt nach Strecke und Fahrzeug.
    const sectorRecords=new Map();
    const cue=el('cue');
    let previousGate=0,overpassPending=false;
    function clearSplit(){
      if(!cue.dataset.sector)return;
      delete cue.dataset.sector;
      delete cue.dataset.pace;
      cue.removeAttribute('aria-label');
    }
    function flash(t){
      clearSplit();
      cue.textContent=t;
      messageUntil=raceTime+1.4;
    }
    function showSplit(n){
      const start=n===1?currentLapStart:previousGate;
      previousGate=raceTime;
      const ticks=Math.max(1,Math.round((raceTime-start)*100));
      const key='sunset-gt19-sector-'+course+'-'+selected+'-'+n;
      const record=sectorRecords.get(key)||Number(read(key))||Infinity;
      const pace=ticks<record?'best':ticks>record?'slow':'tie';
      if(pace==='best'){
        sectorRecords.set(key,ticks);
        try{localStorage.setItem(key,String(ticks))}catch{}
      }
      const seconds=String(Math.floor(ticks/100)%60).padStart(2,'0');
      const time=Math.floor(ticks/6000)+':'+seconds+'.'+String(ticks%100).padStart(2,'0');
      const description={best:'Bestzeit',slow:'langsamer',tie:'zeitgleich'}[pace];
      cue.dataset.sector='SEKTOR '+n;
      cue.dataset.pace=pace;
      cue.setAttribute('aria-label','Sektor '+n+', '+time+', '+description);
      cue.textContent=time;
      messageUntil=raceTime+2.2;
    }
```

### 22. Überholen, Windschatten und normale Meldungen

Ersetze **Zeilen 5246–5248** einschließlich der ersten und letzten Zeile. Der Block beginnt mit `if(rank<lastRank&&raceTime>2){flash('ÜBERHOLT   +15 NITRO');physics.nitro=Math.min(100,physics.nitro+15)}`.

Eine gleichzeitig ausgelöste Überholmeldung wartet, bis das Sektor-Badge verschwunden ist. Das Nitro wird sofort gutgeschrieben.

```js
      if(rank<lastRank&&raceTime>2){
        physics.nitro=Math.min(100,physics.nitro+15);
        overpassPending=true;
      }
      lastRank=rank;
      if(overpassPending&&(!cue.dataset.sector||raceTime>messageUntil)){
        overpassPending=false;
        flash('ÜBERHOLT   +15 NITRO');
      }
      if(raceTime>messageUntil){
        clearSplit();
        const text=f.dot(trackSamples[lastSampleIdx].tangent)<-.3?'FALSCHE RICHTUNG':
          boost?'NITRO':drafting?'WINDSCHATTEN':'';
        if(cue.textContent!==text)cue.textContent=text;
      }
```

## Anhang · Vollständiges CSS von V19

Dieser Anhang enthält die fünf Style-Blöcke in ihrer tatsächlichen Reihenfolge. Er dient als vollständige CSS-Quelle. Beim Einbau nach den Schritten oben ist er schon enthalten. Das Import-Mapping zwischen den ursprünglichen Blöcken muss im HTML bestehen bleiben.

```css

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
      -webkit-tap-highlight-color: transparent;
      user-select: none;
      -webkit-user-select: none;
    }
    html, body {
      width: 100%;
      height: 100%;
      overflow: hidden;
      touch-action: none;
      background: #1b3b6f;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      color: #f8fafc;
    }
    #canvas-container {
      width: 100%;
      height: 100%;
      display: block;
    }

    /* Start- & Ladebildschirm */
    #overlay-screen {
      position: fixed;
      inset: 0;
      z-index: 200;
      background: radial-gradient(circle at center, rgba(24, 14, 18, 0.90), rgba(8, 11, 18, 0.97));
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      gap: 14px;
      padding: 24px;
      text-align: center;
      transition: opacity 0.4s ease;
    }
    #overlay-screen.hidden {
      opacity: 0;
      pointer-events: none;
    }
    .game-title {
      font-size: clamp(24px, 6vw, 46px);
      font-weight: 900;
      letter-spacing: 2px;
      text-transform: uppercase;
      background: linear-gradient(135deg, #ffffff 20%, #ff2a2a 65%, #f59e0b 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
    }
    .game-sub {
      font-size: 12px;
      color: #cbd5e1;
      letter-spacing: 1.2px;
      text-transform: uppercase;
      max-width: 460px;
      line-height: 1.5;
    }
    .spinner {
      width: 44px;
      height: 44px;
      border: 4px solid rgba(255, 255, 255, 0.14);
      border-top-color: #ef4444;
      border-radius: 50%;
      animation: spin 0.75s linear infinite;
    }
    @keyframes spin { to { transform: rotate(360deg); } }

    .start-settings {
      width: min(300px, 86vw);
      background: rgba(255, 255, 255, 0.07);
      border: 1px solid rgba(255, 255, 255, 0.16);
      border-radius: 14px;
      padding: 12px 16px;
      display: none;
      flex-direction: column;
      gap: 8px;
      margin-top: 4px;
    }
    .slider-head {
      display: flex;
      justify-content: space-between;
      align-items: center;
      font-size: 12px;
      font-weight: 700;
      color: #e2e8f0;
    }
    .slider-val {
      color: #facc15;
      font-variant-numeric: tabular-nums;
    }
    input[type="range"].sens-range {
      width: 100%;
      accent-color: #ef4444;
      height: 6px;
      cursor: pointer;
    }

    .primary-btn {
      margin-top: 6px;
      padding: 14px 36px;
      font-size: 15px;
      font-weight: 800;
      letter-spacing: 1.5px;
      text-transform: uppercase;
      color: #fff;
      background: linear-gradient(135deg, #dc2626, #991b1b);
      border: 2px solid #f87171;
      border-radius: 999px;
      box-shadow: 0 10px 30px rgba(220, 38, 38, 0.55);
      cursor: pointer;
      display: none;
    }
    .primary-btn:active { transform: scale(0.95); }

    /* F1 Startampel */
    #countdown-box {
      position: fixed;
      top: 46%;
      left: 50%;
      transform: translate(-50%, -50%);
      z-index: 150;
      pointer-events: none;
      display: none;
      flex-direction: column;
      align-items: center;
      gap: 12px;
    }
    .lights-bar {
      display: flex;
      gap: 12px;
      background: rgba(10, 12, 18, 0.9);
      padding: 12px 18px;
      border-radius: 14px;
      border: 2px solid rgba(255, 255, 255, 0.18);
      box-shadow: 0 12px 32px rgba(0, 0, 0, 0.65);
    }
    .f1-light {
      width: 26px;
      height: 26px;
      border-radius: 50%;
      background: #22252e;
      border: 2px solid #3f4452;
      transition: background 0.1s, box-shadow 0.1s;
    }
    .f1-light.red {
      background: #ff1e1e;
      border-color: #ff8888;
      box-shadow: 0 0 22px #ff1e1e;
    }
    .f1-light.green {
      background: #22c55e;
      border-color: #86efac;
      box-shadow: 0 0 24px #22c55e;
    }
    #countdown-text {
      font-size: 42px;
      font-weight: 900;
      letter-spacing: 3px;
      text-shadow: 0 4px 20px rgba(0, 0, 0, 0.9);
    }

    /* Top HUD */
    #top-bar {
      position: absolute;
      top: 10px;
      left: 10px;
      right: 10px;
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      gap: 8px;
      pointer-events: none;
      z-index: 30;
    }
    .glass {
      pointer-events: auto;
      background: rgba(12, 16, 26, 0.78);
      backdrop-filter: blur(10px);
      -webkit-backdrop-filter: blur(10px);
      border: 1px solid rgba(255, 255, 255, 0.18);
      border-radius: 12px;
      padding: 8px 10px;
      box-shadow: 0 6px 20px rgba(0, 0, 0, 0.35);
    }

    #left-hud {
      display: flex;
      flex-direction: column;
      gap: 6px;
      max-width: 62vw;
    }

    #race-stats {
      display: flex;
      align-items: center;
      gap: 11px;
    }
    .stat-block {
      display: flex;
      flex-direction: column;
    }
    .stat-label {
      font-size: 9px;
      text-transform: uppercase;
      letter-spacing: 0.7px;
      color: #94a3b8;
    }
    .stat-val {
      font-size: 16px;
      font-weight: 800;
      font-variant-numeric: tabular-nums;
      line-height: 1.1;
    }
    #pos-val { color: #facc15; }

    .mini-btns {
      display: flex;
      flex-wrap: wrap;
      gap: 5px;
    }
    .mini-btn {
      padding: 6px 8px;
      font-size: 10px;
      font-weight: 700;
      color: #fff;
      background: rgba(255, 255, 255, 0.12);
      border: 1px solid rgba(255, 255, 255, 0.22);
      border-radius: 8px;
      cursor: pointer;
    }
    .mini-btn.active {
      background: #dc2626;
      border-color: #f87171;
    }

    /* Aufklappbares Einstellungs-Panel */
    #settings-drawer {
      display: none;
      flex-direction: column;
      gap: 10px;
      width: min(230px, 60vw);
      margin-top: 2px;
    }
    #settings-drawer.open {
      display: flex;
    }
    .color-row {
      display: flex;
      gap: 8px;
      align-items: center;
    }
    .color-btn {
      width: 22px;
      height: 22px;
      border-radius: 50%;
      border: 2px solid rgba(255, 255, 255, 0.28);
      cursor: pointer;
    }
    .color-btn.active {
      border-color: #fff;
      transform: scale(1.15);
    }

    #right-hud {
      display: flex;
      flex-direction: column;
      align-items: flex-end;
      gap: 6px;
      pointer-events: none;
    }
    #tacho-card {
      min-width: 112px;
      text-align: right;
    }
    #speed-val {
      font-size: 28px;
      font-weight: 900;
      font-variant-numeric: tabular-nums;
      line-height: 1;
    }
    #speed-sub {
      font-size: 9px;
      color: #cbd5e1;
      letter-spacing: 0.6px;
      margin-top: 2px;
    }
    .bar-bg {
      width: 100%;
      height: 5px;
      background: rgba(255, 255, 255, 0.16);
      border-radius: 3px;
      margin-top: 4px;
      overflow: hidden;
    }
    #rpm-fill {
      width: 12%;
      height: 100%;
      background: linear-gradient(90deg, #22c55e, #eab308 72%, #ef4444 94%);
    }
    #nitro-fill {
      width: 100%;
      height: 100%;
      background: linear-gradient(90deg, #06b6d4, #3b82f6, #a855f7);
    }
    #minimap-wrap {
      padding: 4px;
      border-radius: 10px;
    }
    #minimap {
      display: block;
      width: 92px;
      height: 76px;
    }

    #drift-badge {
      position: fixed;
      top: 90px;
      left: 50%;
      transform: translateX(-50%) scale(0.9);
      padding: 5px 14px;
      border-radius: 999px;
      background: rgba(245, 158, 11, 0.94);
      color: #09090b;
      font-size: 11px;
      font-weight: 900;
      letter-spacing: 1px;
      opacity: 0;
      pointer-events: none;
      transition: opacity 0.15s, transform 0.15s;
      z-index: 25;
    }
    #drift-badge.show {
      opacity: 1;
      transform: translateX(-50%) scale(1);
    }

    #finish-overlay {
      position: fixed;
      inset: 0;
      z-index: 180;
      background: rgba(8, 10, 16, 0.86);
      backdrop-filter: blur(8px);
      display: none;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      gap: 14px;
      text-align: center;
      padding: 24px;
    }
    #finish-rank {
      font-size: 52px;
      font-weight: 900;
      color: #facc15;
    }
    #finish-details {
      font-size: 15px;
      color: #cbd5e1;
      line-height: 1.7;
    }

    /* UNTERE STEUERUNG: ANALOGER JOYSTICK (LINKS) + PEDALE (RECHTS) */
    #touch-controls {
      position: absolute;
      bottom: 16px;
      left: 14px;
      right: 14px;
      display: flex;
      justify-content: space-between;
      align-items: flex-end;
      pointer-events: none;
      z-index: 25;
    }

    #joystick-zone {
      pointer-events: auto;
      position: relative;
      width: clamp(114px, 30vw, 138px);
      height: clamp(114px, 30vw, 138px);
      border-radius: 50%;
      background: radial-gradient(circle at center, rgba(24, 30, 44, 0.80), rgba(10, 13, 22, 0.72));
      backdrop-filter: blur(8px);
      -webkit-backdrop-filter: blur(8px);
      border: 2px solid rgba(255, 255, 255, 0.28);
      box-shadow: 0 10px 26px rgba(0, 0, 0, 0.45), inset 0 0 18px rgba(255, 255, 255, 0.06);
      display: flex;
      align-items: center;
      justify-content: center;
      touch-action: none;
    }
    #joystick-zone::before {
      content: "";
      position: absolute;
      width: 72%;
      height: 4px;
      border-radius: 2px;
      background: rgba(255, 255, 255, 0.16);
      pointer-events: none;
    }
    #joystick-zone::after {
      content: "";
      position: absolute;
      width: 2px;
      height: 18px;
      border-radius: 1px;
      background: rgba(255, 255, 255, 0.26);
      pointer-events: none;
    }
    .joy-mark {
      position: absolute;
      font-size: 11px;
      font-weight: 800;
      color: rgba(255, 255, 255, 0.4);
      pointer-events: none;
    }
    .joy-mark.left { left: 10px; }
    .joy-mark.right { right: 10px; }

    #joystick-knob {
      position: relative;
      z-index: 2;
      width: 48px;
      height: 48px;
      border-radius: 50%;
      background: radial-gradient(circle at 32% 32%, #f87171, #dc2626 60%, #7f1d1d);
      border: 2px solid rgba(255, 255, 255, 0.88);
      box-shadow: 0 6px 16px rgba(0, 0, 0, 0.6), 0 0 14px rgba(220, 38, 38, 0.45);
      transform: translate(0px, 0px);
      transition: box-shadow 0.1s;
      pointer-events: none;
    }
    #joystick-zone.active {
      border-color: rgba(248, 113, 113, 0.85);
    }
    #joystick-zone.active #joystick-knob {
      box-shadow: 0 6px 20px rgba(0, 0, 0, 0.7), 0 0 22px rgba(239, 68, 68, 0.85);
    }

    .pedal-cluster {
      display: flex;
      flex-direction: column;
      align-items: flex-end;
      gap: 10px;
      pointer-events: none;
    }
    .pedal-row {
      display: flex;
      gap: 10px;
      align-items: flex-end;
      pointer-events: auto;
    }
    .touch-btn {
      pointer-events: auto;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      background: rgba(16, 20, 30, 0.78);
      backdrop-filter: blur(8px);
      -webkit-backdrop-filter: blur(8px);
      border: 2px solid rgba(255, 255, 255, 0.28);
      color: #fff;
      font-weight: 800;
      box-shadow: 0 8px 22px rgba(0, 0, 0, 0.45);
      transition: transform 0.05s ease, background 0.05s ease;
    }
    .nitro-btn {
      width: 72px;
      height: 44px;
      border-radius: 999px;
      font-size: 11px;
      letter-spacing: 0.8px;
      border-color: rgba(56, 189, 248, 0.8);
      background: rgba(14, 116, 144, 0.72);
    }
    .brake-btn {
      width: 62px;
      height: 76px;
      border-radius: 14px;
      font-size: 11px;
      border-color: rgba(239, 68, 68, 0.65);
    }
    .gas-btn {
      width: 70px;
      height: 100px;
      border-radius: 14px;
      font-size: 13px;
      border-color: rgba(34, 197, 94, 0.7);
    }
    .touch-btn.pressed {
      transform: scale(0.92);
      border-color: #fff;
      background: rgba(220, 38, 38, 0.92);
    }
    .gas-btn.pressed { background: rgba(22, 163, 74, 0.94); }
    .nitro-btn.pressed {
      background: linear-gradient(135deg, #06b6d4, #6366f1);
      box-shadow: 0 0 24px rgba(56, 189, 248, 0.95);
    }

body{font-family:Arial,sans-serif;background:#100d1c}
.lobby :is(#top-bar,#touch-controls,#meter){display:none}
.glass,.mini-btn{border-radius:5px!important;background:#100d20c9!important}
#halt:not([hidden]){display:flex;position:fixed;inset:0;align-items:center;justify-content:center;z-index:500}
#resume{display:block}
#meter{position:fixed;top:0;width:100%;height:4px;background:#1a1222;z-index:50}
#meter i{display:block;background:#ff4d31;width:0;height:100%}
#cue{position:fixed;top:23%;left:50%;transform:translateX(-50%);font:italic 900 clamp(12px,1.5vw,24px) Arial;text-shadow:0 2px 6px #000;z-index:15;white-space:nowrap}
#streak{position:fixed;inset:0;pointer-events:none;z-index:11;opacity:0;transition:.25s;box-shadow:inset 0 0 12vw #00ceff;background:repeating-conic-gradient(#93eaff66 0deg,transparent .4deg,transparent 7deg);mask-image:radial-gradient(ellipse,transparent 48%,black)}
.boost #streak{opacity:.10}
@media(pointer:fine){#touch-controls{display:none}}
@media(max-height:550px){#minimap-wrap{transform:scale(.73);transform-origin:top right}}
@media(max-aspect-ratio:19/20){#cue{top:32%}}
@media(max-height:440px){#minimap-wrap{transform:scale(.62)}.pedal-cluster{transform:scale(.85);transform-origin:bottom right}#cue{top:29%}}
#sources{margin:auto;max-width:min(440px,93vw);padding:24px;color:white;background:#141125;border:1px solid #ffffff44;border-radius:12px;line-height:1.55;touch-action:pan-y}
#sources::backdrop{background:#020210b8}
#sources a{color:#ff9974}
#sources p{font-size:13px;margin:12px 0}
#sources{overflow:auto;max-height:90dvh}
#btn-settings{width:39px;height:39px;display:grid;place-items:center;pointer-events:auto;background:#111322de;border:1px solid #ffffff50;border-radius:10px;color:white;cursor:pointer;font:24px Arial}
#btn-settings:disabled{opacity:.45}
#halt:not([hidden]){background:#050613aa;backdrop-filter:blur(5px);padding:10px}
#panel{width:min(380px,95vw);background:#12121ef7;border-radius:14px;padding:20px;box-shadow:0 12px 70px #0008;border:1px solid #ffffff24;overflow:auto;max-height:96dvh;touch-action:pan-y}
#panel h2{font:italic 900 22px Arial;letter-spacing:-.4px;margin:0 0 15px}
#panel #settings-drawer{display:flex;width:100%;margin:0;padding:0 0 16px;border:0;background:transparent!important;box-shadow:none}
#panel .mini-btns{display:grid;grid-template-columns:1fr 1fr;gap:8px}
#panel button:not(.color-btn){font:700 13px Arial;color:white;border:1px solid #ffffff2a;border-radius:7px;min-height:42px;padding:7px;cursor:pointer}
#panel #resume{display:block;width:100%;background:#ff4026;transform:none;margin-top:12px;box-shadow:none}
#panel #garageBtn{color:#ffb291}
#panel .color-row{gap:15px}
#panel .color-btn{width:29px;height:29px}
@media(max-height:460px) and (orientation:landscape){
#panel{width:min(640px,95vw);display:grid;grid-template-columns:1fr 1.15fr;gap:12px 22px;padding:15px}
#panel h2{grid-column:1/-1;margin:0}
#panel #resume{grid-column:1/-1;margin:0}
#panel #settings-drawer{padding:0}
}


@media(orientation:landscape) and (max-height:440px){#right-hud{flex-direction:row-reverse;align-items:flex-start}#minimap-wrap{transform:none;padding:3px}#minimap{width:63px;height:52px}}


#settings-drawer>div:first-child{display:grid;grid-template-columns:1fr;gap:0}
input[type="range"].sens-range{display:block;touch-action:none;margin:0}
/* Garage */
:root{--ink:#172022;--graphite:#182021;--paper:#edf0ee;--sage:#bce4d1;--edge:#ffffff26;--muted:#aab8b7}
#overlay-screen,#panel,#finish-overlay,#sources{font-family:Inter,"Helvetica Neue",Arial,sans-serif;font-style:normal;font-variant-numeric:tabular-nums}
#overlay-screen{display:grid;grid-template-columns:clamp(298px,32vw,460px) minmax(0,1fr);grid-template-rows:100%;padding:0;gap:0;align-items:stretch;justify-content:normal;text-align:left;background:none;color:white;transition:opacity .15s,visibility .15s;isolation:isolate}
#overlay-screen.hidden{visibility:hidden}
#config{display:flex;flex-direction:column;justify-content:space-between;overflow:auto;gap:16px;background:var(--graphite);padding:clamp(24px,6.2vh,76px) clamp(22px,3vw,48px);touch-action:pan-y}
#config>*{flex-shrink:0}
.wordmark{display:flex;align-items:center;gap:12px;color:#fafbf8;font-size:clamp(17px,1.52vw,25px);font-weight:600;letter-spacing:-.04em}
.wordmark svg{color:var(--sage)}
#route{position:relative;display:flex;align-items:center;justify-content:space-between;gap:5px;border-block:1px solid var(--edge);padding:clamp(15px,3.8vh,40px) 0}
#route:focus-within,#options label:focus-within{border-color:var(--sage)}
.caption{display:block;color:var(--muted);font-size:10px;font-weight:600;text-transform:uppercase;letter-spacing:.14em}
#overlay-screen select{appearance:none;display:block;font:500 clamp(14px,1.14vw,17px) Arial;border:none;background:none;outline:0;cursor:pointer;color:#f5f8f6;padding:7px 15px 7px 0;width:100%;border-radius:0}
#overlay-screen option{background:var(--graphite);color:#fff}
#overlay-screen #track{position:absolute;inset:0;opacity:0;height:100%;width:100%;z-index:2}
.track-title{display:flex;align-items:center;gap:12px;margin:9px 0 6px}
#banner{font:500 clamp(19px,1.9vw,29px)/1.12 Arial;letter-spacing:-.04em;white-space:nowrap}
.down{display:inline-block;width:7px;height:7px;transform:rotate(45deg);border-right:1.55px solid currentColor;border-bottom:1.55px solid currentColor;color:var(--muted);pointer-events:none;margin:-3px 4px 0 0}
#record{font:400 12px/1.35 Arial;color:#bfccca;letter-spacing:0}
#routeMap{width:32%;height:auto;max-width:118px}
#options{display:grid;grid-template-columns:1fr 1fr;gap:clamp(14px,1.9vw,28px)}
#options label{min-width:0;position:relative;border-bottom:1px solid #ffffff3d}
#options .down{position:absolute;bottom:14px;right:1px}
#loader-spinner{border-color:#18202130;border-top-color:#233a33;width:28px;height:28px}
#start-settings{display:none;position:static;width:auto;gap:clamp(8px,2.4vh,30px);margin:0;grid-template-columns:100%;padding:0}
#start-settings>div{min-width:0}
#config .slider-head,#panel .slider-head{font:500 14px/1.35 Arial;color:#f5f8f6;margin:0!important;letter-spacing:0}
#config .slider-val,#panel .slider-val{color:var(--sage);font-size:13px;font-weight:500}
#config input.sens-range,#panel input.sens-range{appearance:none;width:100%;height:28px;padding:0;cursor:pointer;background:transparent;outline-offset:1px}
.sens-range::-webkit-slider-runnable-track{height:3px;background:linear-gradient(to right,var(--sage) 0 var(--fill),#ffffff36 var(--fill) 100%);border-radius:3px}
.sens-range::-webkit-slider-thumb{appearance:none;background:var(--paper);height:14px;width:14px;border:0;border-radius:50%;margin-top:-5.5px}
.sens-range::-moz-range-track{height:3px;background:#ffffff36}
.sens-range::-moz-range-progress{height:3px;background:var(--sage)}
.sens-range::-moz-range-thumb{background:var(--paper);height:14px;width:14px;border:0;border-radius:50%}
#overlay-screen button,#panel button,#finish-overlay button,#closeSources{cursor:pointer;transition:background .16s ease,color .16s ease}
#overlay-screen #btn-start-race,#panel #resume,#finish-overlay .primary-btn,#closeSources{
  background:var(--sage);color:#142824;font:600 15px Arial;letter-spacing:0;text-transform:none;
  padding:0 20px;min-height:clamp(46px,7.4vh,60px);box-shadow:none;border:0;border-radius:7px;transform:none;margin:0}
#overlay-screen #btn-start-race{width:100%;align-items:center;justify-content:space-between}
#overlay-screen #btn-start-race:hover,#panel #resume:hover,#finish-overlay .primary-btn:hover,#closeSources:hover{background:#d6f6e8}
#studio{position:relative;min-width:0;display:grid;grid-template-rows:auto minmax(0,1fr) auto auto;color:var(--ink);padding:clamp(24px,6.2vh,76px) 5.8% clamp(18px,4.2vh,58px);background:var(--paper)}
.ready #studio{background:transparent}
#studio .naming,#studio #garage,#studio #tips,#studio #rotate{display:none}
.ready #studio .naming{display:block;min-width:0;padding-right:42px}
#studio #make{color:#536562;font-size:clamp(10px,.82vw,13px);letter-spacing:.21em;margin-bottom:8px;line-height:1.2}
#studio #vehicle{margin:0;font:500 clamp(30px,min(4.5vw,7.6vh),78px)/1.06 Arial;letter-spacing:-.056em;transform:none;color:#172222}
#studio #performance{font:400 clamp(13px,1.12vw,18px)/1.42 Arial;color:#445652;letter-spacing:.008em;margin-top:8px;white-space:normal}
#studio #credits{background:none;position:absolute;top:clamp(18px,5vh,66px);right:4%;border:0;width:42px;height:42px;display:grid;place-items:center;color:#455654;border-radius:50%;padding:0}
.ready #studio #rotate{display:block;position:static;min-height:0;touch-action:none;cursor:grab;margin-inline:-5%}
.ready #studio #rotate:active{cursor:grabbing}
.ready #studio #garage{display:flex;align-items:center;justify-content:center;position:static;gap:26px;background:none;border:0;box-shadow:none;padding:0}
#studio #garage button{display:grid;place-items:center;background:transparent;height:48px;width:48px;border-radius:50%;border:1px solid #20373059;color:#172222}
#studio #garage button:hover,#studio #credits:hover{background:#ffffff87}
#studio #garage button:active{background:#1b2926;color:#fff}
#chooser{text-align:center}
#num{color:#526260;font-size:13px;letter-spacing:.1em}
#num strong{color:var(--ink)}
#pages{display:flex;gap:4px;margin-top:9px}
#pages i{width:13px;height:2px;background:#18202134}
#pages i.selected{background:#1b3931}
.ready #studio #tips{display:flex;justify-content:space-between;position:static;margin-top:clamp(12px,3.8vh,54px);color:#465854;letter-spacing:0;font:400 12px/1.4 Arial}
#loading{position:absolute;inset:35% 5%;display:flex;gap:15px;align-items:center;justify-content:center;flex-direction:column;color:#465652;font-size:14px}
.ready #loading{display:none}
#sources{background:var(--graphite);border:1px solid var(--edge);color:var(--paper);border-radius:12px}
#sources a,#finish-rank{color:var(--sage)}
#sources h2{letter-spacing:-.03em}
#sources #closeSources{min-height:40px}
#halt:not([hidden]),#finish-overlay{background:#0b1416ad;backdrop-filter:blur(12px)}
#panel{background:var(--graphite);border:1px solid var(--edge);border-radius:13px;padding:26px}
#panel h2,#finish-rank{font:500 28px/1.12 Arial;letter-spacing:-.04em;text-transform:none;transform:none}
#panel #settings-drawer{gap:15px;background:none!important}
#panel .mini-btns .mini-btn,#finish-overlay .back{background:#273332!important;font:500 14px Arial;border:1px solid var(--edge);color:#f3f6f5;min-height:44px;border-radius:7px!important}
#panel .mini-btns .mini-btn:hover,#finish-overlay .back:hover{background:#344744!important}
#panel #resume{min-height:46px;margin-top:16px}
#panel .color-row{margin:10px 0 4px 4px;gap:15px}
#panel .color-btn.active{outline:2px solid var(--sage);outline-offset:3px;transform:none;border-color:transparent}
#finish-rank{font-size:clamp(36px,6vw,76px);color:var(--paper)}
#finish-overlay .game-sub{letter-spacing:.16em;color:var(--sage);font-size:12px}
#finish-overlay #finish-details{color:#e0e6e5;margin-bottom:12px}
#finish-overlay button{width:min(290px,86vw)}
@media(pointer:coarse),(max-width:960px){#studio #tips span{display:none}.ready #studio #tips{justify-content:center}}
@media(max-height:650px),(max-aspect-ratio:19/20){
  #config{gap:9px;padding:clamp(14px,3.6vh,24px) clamp(18px,2.6vw,30px)}
  #route{padding:10px 0}.track-title{margin:5px 0 3px}
  #config #start-settings{grid-template-columns:1fr 1fr;gap:clamp(14px,1.9vw,28px)}
  #config .slider-head,#config .slider-val{font-size:12px}
  #studio{padding-block:clamp(12px,4vh,26px)}
  #studio #credits{top:8px}
  #studio #make{margin-bottom:4px}
  #studio #performance{margin-top:4px;font-size:12px}
  #studio #vehicle{font-size:clamp(22px,min(4vw,7.6vh),38px)}
  #studio #garage button{width:40px;height:40px}
  #overlay-screen #btn-start-race{min-height:42px;font-size:14px}
  #config .wordmark{font-size:17px}
  .wordmark svg{width:29px;height:22px}
}
@media(min-aspect-ratio:19/20) and (max-width:850px){
  #overlay-screen{grid-template-columns:clamp(244px,36vw,300px) minmax(0,1fr)}
  #config{padding-inline:16px}
  #config #start-settings{gap:12px}
  #config .slider-head,#config .slider-val{font-size:11.5px}
  #config #banner{font-size:18px}
}
@media(max-height:500px){
  .ready #studio #tips{display:none}
  #panel{gap:9px 22px;padding:14px 18px}
  #panel h2{font-size:22px}#panel #resume{margin-top:0;min-height:40px}
  #panel #settings-drawer{gap:5px}
  #panel .color-row{margin-block:6px}
}
@media(max-height:350px){
  #config{gap:5px;padding-block:9px}
  #route{padding:6px 0}
  #config .wordmark{font-size:15px}
  #config #record{font-size:10px}
  #config .caption{font-size:9px}
  #config select{font-size:13px}
  #config #routeMap{width:27%}
  #overlay-screen #btn-start-race{min-height:36px}
}
@media(max-aspect-ratio:19/20){
  #overlay-screen{grid-template-columns:100%;grid-template-rows:minmax(0,1fr) clamp(300px,43vh,428px)}
  #studio{grid-row:1;padding:20px 6vw 15px}
  #studio #credits{top:12px;right:3%}
  #config{grid-row:2;padding:clamp(12px,2vh,24px) 6vw;gap:6px}
  #config .wordmark{display:none}
  #config #route{border-top:none;padding-top:0}
  #config #banner{font-size:22px}
  #config #routeMap{width:25%;max-width:110px}
  #studio #vehicle{font-size:clamp(26px,7vw,46px)}
  .ready #studio #tips{display:none}
  #config #start-settings,#config #options{gap:7vw}
  #config #btn-start-race{min-height:46px}
}
@media(max-aspect-ratio:19/20) and (max-height:680px){
  #overlay-screen{grid-template-rows:minmax(0,1fr) 260px}
  #config{padding-block:10px}
  #config #route{padding-bottom:6px}
  #config #banner,#studio #vehicle{font-size:19px}
  #studio{padding-block:10px}
  #studio #garage button{width:36px;height:36px}
}
#district:not([hidden]){position:absolute;top:13px;left:50%;transform:translateX(-50%);background:rgba(19,31,34,.80);color:#fff;z-index:16;display:grid;justify-items:center;gap:3px;padding:8px 18px;font:600 14px/1.1 Arial;border-radius:6px;pointer-events:none}
#district b{color:#c6e8df;font:500 11px/1.08 Arial;font-variant-numeric:tabular-nums}
@media (max-width:760px){#district:not([hidden]){top:12px;padding:7px 10px;font-size:12px}}
@media (max-width:610px){#district:not([hidden]){top:76px;font-size:11px}}
@media (max-width:610px) and (max-height:460px){#district:not([hidden]){display:none}}

#panel h2{display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap}
#fpsReading{font:500 11px/1.3 Arial;letter-spacing:0;color:#a8cabe;font-variant-numeric:tabular-nums}


/* Sunset Circuit · GT 19. Dieser Block steht hinter den bisherigen Regeln. */
:root {
  --gt-font: "Arial", "Helvetica Neue", Roboto, sans-serif;
  --gt-cyan: #62efff;
  --gt-frost: #ecf5ff;
  --gt-line: rgba(255,255,255,.16);
  --gt-glass: linear-gradient(135deg, rgba(14,18,32,.72), rgba(8,10,20,.48));
  --gt-boost: linear-gradient(106deg,#0ee7f7 0%,#018df9 39%,#435bff 67%,#914bff 100%);
  --gt-gap: clamp(6px,1vw,12px);
  --gt-edge: clamp(12px,1.9vw,26px);
  --gt-top: max(13px,env(safe-area-inset-top,0px));
  --gt-left: max(var(--gt-edge),calc(env(safe-area-inset-left,0px) + 6px));
  --gt-right: max(var(--gt-edge),calc(env(safe-area-inset-right,0px) + 6px));
  --gt-bottom: max(15px,calc(env(safe-area-inset-bottom,0px) + 7px));
  --gt-stat-h: clamp(49px,6.1vw,61px);
  --gt-dash-h: clamp(88px,10.75vw,110px);
  --gt-dash-w: clamp(178px,21.5vw,222px);
  --gt-digits: clamp(37px,4.7vw,50px);
}
#top-bar, #cue, #district, #touch-controls {
  font-family: var(--gt-font);
  font-variant-numeric: tabular-nums lining-nums;
  -webkit-font-smoothing: antialiased;
  text-rendering: geometricPrecision;
}
#top-bar {
  position: fixed;
  inset: var(--gt-top) var(--gt-right) auto var(--gt-left);
  align-items: flex-start;
  pointer-events: none;
  gap: var(--gt-gap);
}
#top-bar :is(#race-stats,#btn-settings,#tacho-card),
#cue:not(:empty), #district:not([hidden]), #countdown-box .lights-bar {
  background: var(--gt-glass) !important;
  border: 1px solid rgba(255,255,255,.065);
  border-top-color: var(--gt-line);
  border-left-color: var(--gt-line);
  border-radius: 4px 4px 13px 4px !important;
  box-shadow: 0 6px 18px #02061740, inset 0 1px 0 #ffffff08;
  backdrop-filter: blur(10px);
  -webkit-backdrop-filter: blur(10px);
  color: var(--gt-frost);
}
#top-bar :is(#race-stats,#minimap-wrap,#tacho-card), #touch-controls :is(svg,span,small) {pointer-events:none}
#meter {height:3px; background:#0b152a55; pointer-events:none}
#meter i {background:linear-gradient(90deg,#4079ff,#56efff); box-shadow:0 0 7px #00cfff9c}
#meter::after {
  content:""; position:absolute; inset:0;
  background:repeating-linear-gradient(90deg,transparent 0 calc(25% - 2px),#121e32 0 25%);
}
#left-hud {max-width:none; flex-flow:row nowrap; align-items:flex-start; gap:var(--gt-gap)}
#race-stats {
  display:grid; height:var(--gt-stat-h);
  grid-template-columns:1fr .95fr 1.51fr;
  width:clamp(207px,26vw,267px); gap:0; padding:0;
}
#race-stats .stat-block {
  align-items:center; justify-content:center; gap:3px;
  min-width:0; position:relative;
}
#race-stats .stat-block + .stat-block::before {
  content:""; position:absolute; left:0; height:88%; width:1px;
  transform:skewX(-11deg); background:var(--gt-line);
}
#race-stats .stat-label {
  color:#d5dfef; font:700 clamp(9px,1.04vw,11px)/1 var(--gt-font);
  letter-spacing:.12em;
}
#race-stats .stat-val {
  color:white; font:italic 900 clamp(18px,2.2vw,24px)/1 var(--gt-font);
  font-variant-numeric:tabular-nums; letter-spacing:-.03em;
  text-shadow:0 2px 3px #020a1e5c; white-space:nowrap;
}
#race-stats #pos-val {color:var(--gt-cyan)}
#race-stats #time-val {font-style:normal; font-size:clamp(16px,1.96vw,21px)}
#top-bar #btn-settings {
  order:-1; width:var(--gt-stat-h); height:var(--gt-stat-h); padding:0;
  flex:none; pointer-events:auto; touch-action:manipulation;
  transition:transform 90ms,box-shadow 100ms;
}
#btn-settings svg {width:52%;height:52%;pointer-events:none}
#top-bar #btn-settings:is(:active,.active) {
  color:var(--gt-cyan);transform:scale(.94);box-shadow:0 0 16px #2ce3ff61;
}
#btn-settings:focus-visible, .touch-btn:focus-visible {outline:2px solid #fff;outline-offset:3px}

/* Rechts oben. Die Karte und der Tacho teilen sich eine Oberkante. */
#right-hud {flex-flow:row-reverse nowrap; gap:var(--gt-gap);align-items:flex-start}
#top-bar #tacho-card {
  display:grid; align-content:center; gap:6px; flex:none;
  width:var(--gt-dash-w);height:var(--gt-dash-h);min-width:0;
  padding:8px clamp(11px,1.4vw,16px) 7px;
  border-radius:4px 4px 0 4px !important;
  clip-path:polygon(0 0,100% 0,100% calc(100% - 13px),calc(100% - 13px) 100%,0 100%);
}
.gt-readout {
  display:grid; align-items:center;
  grid-template-columns: minmax(30px,21%) minmax(0,1fr) max-content;
  gap:6px;line-height:1;
}
.gt-gear {
  display:grid; place-items:center;
  height:calc(var(--gt-digits)*.91); transform:skewX(-10deg);
  border:1px solid #76eaff61; border-left:3px solid var(--gt-cyan);
  border-radius:3px; background:linear-gradient(120deg,#19d9fa47,#1f6ccb16);
  box-shadow:inset 4px 0 11px #36d8ff1c;
}
#gear-val {
  transform:skewX(5deg); font:900 calc(var(--gt-digits)*.72)/1 var(--gt-font);
  color:#beffff;text-shadow:0 0 12px #2dc1ff80;
}
#speed-val {
  text-align:right; font:italic 900 var(--gt-digits)/1 var(--gt-font);
  font-variant-numeric:tabular-nums; letter-spacing:-.052em;
  padding-right:2px; color:#fff; text-shadow:0 2px 8px #01081752;
}
#speed-sub {
  margin:2px 0 0; text-align:right; display:grid; gap:5px;
  color:#fcfdff; font:800 clamp(10px,1.25vw,13px)/1 var(--gt-font);
  letter-spacing:.055em;
}
.gt-revs {
  white-space:nowrap; color:#ccdaef; font-size:clamp(8px,.92vw,10px);
  letter-spacing:0;font-weight:600;
}
#rpm-num {color:#fff;font-variant-numeric:tabular-nums}
#tacho-card .bar-bg {
  position:relative; margin:0; border-radius:1px;
  background:#e1eeff30; transform:skewX(-18deg); overflow:hidden;
}
.gt-rpm {height:clamp(8px,1vw,10px)}
#rpm-fill {background:linear-gradient(90deg,#72e6ff,#e6fcff 54%,#fff 79%,#ffd486)}
.gt-rpm::after {
  content:""; position:absolute; inset:0;
  background:repeating-linear-gradient(90deg,transparent 0 calc(5% - 1.6px),#151e30 0 5%);
}
#tacho-card.is-redline .gt-rpm {
  background:#ff284a42;box-shadow:0 0 11px #ff204caa;
}
#tacho-card.is-redline #rpm-fill {
  background:linear-gradient(90deg,#ff714a,#ff2345 64%,#ff163d);
  animation:gt-shift .5s ease-in-out infinite alternate;
}
#tacho-card.is-redline #rpm-num {color:#ff8490}
@keyframes gt-shift {from{opacity:.68}to{opacity:1}}
.gt-charge {display:flex;align-items:center;gap:4px;height:10px}
.gt-charge svg {width:12px; height:13px; flex:none;color:var(--gt-cyan)}
.gt-fuel {height:5px;flex:1}
#nitro-fill {background:var(--gt-boost)}
#tacho-card.has-nitro .gt-fuel {box-shadow:0 0 8px #268cff80,0 0 13px #733aff36}
#tacho-card.has-nitro #nitro-fill {box-shadow:1px 0 8px #836bff}
#tacho-card:not(.has-nitro) .gt-charge svg {color:#8592a7}
#top-bar #minimap-wrap {
  flex:none; height:var(--gt-dash-h);padding:3px;
  width:calc(var(--gt-dash-h)*1.17);
  transform:none; border-radius:5px 5px 12px 5px !important;
  background:rgba(10,14,26,.38) !important;
  backdrop-filter:blur(6px);-webkit-backdrop-filter:blur(6px);
  border:1px solid #e8f4ff24;box-shadow:0 4px 14px #0810261c;
}
#minimap {width:100%;height:100%;object-fit:contain}

/* Sektorzeiten, Positionsmeldungen und Moskauer Streckenabschnitte. */
#cue:empty, .lobby #cue, .lobby #district {display:none}
#cue:not(:empty) {
  top:max(24%,calc(var(--gt-top) + 64px)); z-index:28;
  padding:8px 14px; letter-spacing:.09em;
  font:italic 800 clamp(11px,1.4vw,16px)/1.15 var(--gt-font);
  font-variant-numeric:tabular-nums;
  text-shadow:0 2px 4px #01061659; pointer-events:none;
}
#cue[data-sector]:not(:empty) {
  display:flex;gap:11px;align-items:center;
  font-size:clamp(17px,2.1vw,24px);letter-spacing:-.015em;
  padding:8px 15px;border-left:3px solid currentColor;
}
#cue[data-sector]::before {
  content:attr(data-sector);color:#eaf1fc;letter-spacing:.1em;
  font:700 clamp(10px,1.13vw,13px)/1 var(--gt-font);
  padding:3px 11px 3px 0;border-right:1px solid #ffffff47;
}
#cue[data-pace="best"]:not(:empty) {color:#5dffb4}
#cue[data-pace="slow"]:not(:empty) {color:#ff7184}
#cue[data-pace="tie"]:not(:empty) {color:var(--gt-cyan)}
#district:not([hidden]) {
  top:var(--gt-top);padding:8px 13px;gap:4px;
  font:700 clamp(11px,1.3vw,15px)/1 var(--gt-font);
}
#district b {color:#bcecff;font-weight:600;font-size:10px}
#countdown-box .lights-bar {padding:10px 16px}
#countdown-text {font:italic 900 46px/1 var(--gt-font)}
#halt #panel {
  background:linear-gradient(135deg,#101728f5,#080e1cec);border:1px solid var(--gt-line);
  border-radius:5px 5px 19px 5px;backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);
}
#halt #panel .mini-btns .mini-btn {border-color:var(--gt-line);background:#d6e0ff14!important}
#panel #resume,#finish-overlay #btn-restart-race {color:#052334;background:var(--gt-cyan)}
#finish-overlay #finish-rank {font-style:italic;font-weight:900;color:var(--gt-cyan)}

/* Brems- und Gaspedal. Die originale Pointer-Capture-Logik nutzt .pressed. */
#touch-controls {
  position:fixed;left:var(--gt-left);right:var(--gt-right);bottom:var(--gt-bottom);
  --pad-w:clamp(74px,9vw,100px);
  --pad-h:clamp(96px,25vh,138px);
  --joy:clamp(110px,32vh,148px);
}
.pedal-cluster {transform:none;gap:12px;align-items:flex-end}
.pedal-row {gap:12px;align-items:flex-end;pointer-events:none}
#touch-controls .touch-btn {
  position:relative;isolation:isolate;touch-action:none;overflow:hidden;
  appearance:none;-webkit-appearance:none;pointer-events:auto;
  padding:0; font:italic 900 clamp(13px,1.55vw,17px)/1 var(--gt-font);
  text-transform:uppercase;letter-spacing:.035em;text-shadow:0 1px 5px #010818b3;
  color:#fff; border:1px solid #ffffff42; border-top-color:#ffffff69;
  backdrop-filter:blur(7px);-webkit-backdrop-filter:blur(7px);
  transition:transform 75ms ease-out,box-shadow 110ms,background-color 110ms;
  -webkit-touch-callout:none;
}
#touch-controls .pedal-row .touch-btn {
  width:var(--pad-w);height:var(--pad-h);
  justify-content:flex-end;gap:6px;padding:12px 4px 15px;
  border-radius:9px 9px 16px 9px;
  border-bottom:3px solid rgb(var(--tone));
  background-color:rgba(15,20,32,.42);
  background-image:linear-gradient(180deg,#ffffff15,transparent 40%,rgba(var(--tone),.13));
  box-shadow:inset 0 -7px 16px rgba(var(--tone),.11),0 6px 16px #0003;
}
.pedal-row .touch-btn::before {
  content:""; position:absolute;inset:9px 10px 8px;z-index:-1;
  background:repeating-linear-gradient(0deg,#06091450 0 2px,#ffffff20 2px 3px,transparent 3px 7px);
  mask-image:linear-gradient(#000 14%,#0004 80%);
  -webkit-mask-image:linear-gradient(#000 14%,#0004 80%);
}
#touch-controls #touch-brake {
  --tone:255,64,90;height:calc(var(--pad-h)*.82);font-size:clamp(11px,1.32vw,15px);
}
#touch-brake small {font-size:.84em;color:#ffbcc6;font-style:normal;letter-spacing:.12em}
#touch-controls #touch-gas {--tone:26,237,157}
#touch-gas svg {color:#81ffd0;width:29px;height:23px;margin:auto}
#touch-controls .pedal-row .touch-btn:is(.pressed,.active,:active) {
  transform:scale(.94); background-color:rgba(var(--tone),.48);
  border-color:rgb(var(--tone));
  box-shadow:0 0 10px rgba(var(--tone),.7),0 0 28px rgba(var(--tone),.48),
             inset 0 0 26px rgba(var(--tone),.37);
}
#touch-controls #touch-nitro {
  width:calc(var(--pad-w)*1.54);height:clamp(45px,11vh,56px);
  flex-direction:row;gap:6px;border-radius:6px 6px 15px 6px;
  background:var(--gt-boost);font-style:italic;
  box-shadow:0 3px 12px #263eff63,inset 0 1px 0 #ffffff3d;
}
#touch-nitro svg {width:17px;height:21px;filter:drop-shadow(0 1px 3px #267be6)}
#touch-controls #touch-nitro.is-ready {animation:gt-ready 1.9s ease-in-out infinite}
@keyframes gt-ready {
  0%,100% {box-shadow:0 3px 12px #0abfff66,inset 0 1px 0 #ffffff3d}
  50% {box-shadow:0 0 16px #0dccff99,0 0 24px #5d38ff77,inset 0 1px 0 #ffffff69}
}
#touch-controls #touch-nitro:is(.pressed,.active,:active), .boost #touch-controls #touch-nitro {
  transform:scale(.94);animation:none;filter:brightness(1.23);
  box-shadow:0 0 12px #39eaff,0 0 26px #5357ffb0;
}
#touch-controls #touch-nitro:is(.is-empty,.is-locked) {
  opacity:.58;filter:grayscale(.86);animation:none;box-shadow:none;
}
#joystick-zone {
  width:var(--joy);height:var(--joy);border:1px solid #ffffff4d;
  background:radial-gradient(circle,#1724383d 30%,#0b11249c);
  backdrop-filter:blur(5px);-webkit-backdrop-filter:blur(5px);
  box-shadow:0 4px 16px #02071940,inset 0 0 0 5px #ffffff0a;
}
#joystick-zone::before {height:2px;background:#d6f1ff40}
#joystick-zone::after {width:82%;height:82%;border-radius:50%;border:1px dashed #d6f1ff42;background:none}
#joystick-knob {
  width:36%;height:36%;background:linear-gradient(145deg,#d9e8ef,#66839e);
  border:2px solid #f3fbff;box-shadow:0 3px 10px #060e2273;
}
#joystick-knob::after {
  content:"";position:absolute;inset:13%;border-radius:50%;
  background:linear-gradient(140deg,#42566d,#1a2636);
  box-shadow:inset 0 2px 4px #0004;
}
.joy-mark {color:#f2fbffcf;font-size:12px}
#joystick-zone.active {border-color:var(--gt-cyan)}
#joystick-zone.active #joystick-knob {border-color:var(--gt-cyan);box-shadow:0 0 15px #1adfff8f}

@media (any-pointer:coarse) {
  body:not(.lobby) #touch-controls {display:flex}
}
@media (min-width:781px) {
  #district:not([hidden]) {left:47%}
}
@media (max-width:780px) {
  :root {--gt-edge:10px;--gt-dash-w:170px;--gt-dash-h:83px;--gt-digits:35px;--gt-stat-h:46px}
  #race-stats {width:193px}
  #top-bar #tacho-card {gap:5px}
  #district:not([hidden]) {
    left:var(--gt-left);transform:none;top:calc(var(--gt-top) + 54px);
    display:flex;align-items:center;gap:8px;
  }
  .moscow #cue:not(:empty) {top:max(30%,calc(var(--gt-top) + 91px))}
}
@media (max-width:620px) {
  :root {--gt-dash-w:156px;--gt-dash-h:78px;--gt-digits:32px;--gt-stat-h:44px}
  #race-stats {width:175px}
  #race-stats #time-val {font-size:14px}
  #right-hud {flex-direction:column;align-items:flex-end}
  #top-bar #tacho-card {padding:7px 10px}
  #top-bar #minimap-wrap {height:66px;width:78px}
  .gt-readout {gap:5px}
  #speed-sub {font-size:9px}
  #district:not([hidden]) {
    top:calc(var(--gt-top) + 52px);left:var(--gt-left);transform:none;
    padding:6px 9px;display:flex;gap:7px;letter-spacing:0;font-size:10px;
  }
  .moscow #cue:not(:empty) {top:max(25%,calc(var(--gt-top) + 86px))}
}
@media (max-width:480px) {
  :root {--gt-left:max(8px,env(safe-area-inset-left,0px));--gt-right:max(8px,env(safe-area-inset-right,0px))}
  #left-hud {flex-direction:column;align-items:flex-start}
  #btn-settings {order:1 !important}
  #race-stats {width:clamp(153px,46vw,183px)}
  #race-stats .stat-val {font-size:16px}
  #race-stats .stat-label {font-size:8px;letter-spacing:.075em}
  #race-stats #time-val {font-size:13px}
  #district:not([hidden]) {
    display:grid;left:calc(var(--gt-left) + 52px);top:calc(var(--gt-top) + 57px);
    padding:7px 9px;gap:4px;
  }
  #cue:not(:empty),.moscow #cue:not(:empty) {top:max(26%,calc(var(--gt-top) + 158px))}
  #touch-controls {--joy:clamp(108px,31vw,130px);--pad-h:104px}
}
@media (max-width:340px) {
  :root {--gt-dash-w:144px;--gt-digits:29px}
  #race-stats {width:148px}
  #top-bar #tacho-card {padding-inline:7px}
  #touch-controls {--pad-w:67px;--joy:103px}
}
@media (max-height:374px) and (orientation:landscape) {
  :root {--gt-top:max(8px,env(safe-area-inset-top,0px));--gt-bottom:max(9px,env(safe-area-inset-bottom,0px))}
  #touch-controls {--pad-h:86px;--pad-w:70px;--joy:106px}
  .pedal-cluster {gap:8px}
  #touch-controls .pedal-row .touch-btn {padding-bottom:10px}
  #touch-controls #touch-nitro {height:43px}
  #cue[data-sector]:not(:empty) {padding:6px 10px;gap:7px}
  #top-bar #minimap-wrap {height:68px;width:80px}
}
@media (max-height:325px) and (orientation:landscape) {
  #right-hud {flex-direction:row-reverse;align-items:flex-start}
  #top-bar #minimap-wrap {height:59px;width:69px}
  #race-stats {width:160px}
  #district:not([hidden]) {top:calc(var(--gt-top) + 50px);left:var(--gt-left);transform:none}
  .moscow #cue:not(:empty) {top:90px}
}
@media (max-width:480px) and (max-height:325px) and (orientation:landscape) {
  #right-hud {flex-direction:column;align-items:flex-end}
  #top-bar #minimap-wrap {height:48px;width:58px}
  #cue:not(:empty),.moscow #cue:not(:empty) {top:96px}
  #district:not([hidden]) {left:calc(var(--gt-left) + 52px)}
  #touch-controls {--pad-w:64px;--pad-h:75px;--joy:91px}
}
@media (prefers-reduced-motion:reduce) {
  #tacho-card.is-redline #rpm-fill,#touch-controls #touch-nitro.is-ready {animation:none}
}
```
