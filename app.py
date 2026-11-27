# -*- coding: utf-8 -*-
"""
TRON Rave & Cyberpunk DJ Workstation
-------------------------------------
Streamlit solo sirve la página. Todo el motor de audio (Web Audio API),
la grabación (MediaRecorder) y la interfaz viven en un único componente
HTML/CSS/JS para que tocar en vivo no provoque recargas ni latencia.

Ejecutar:  streamlit run app.py
"""
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="TRON Rave & Cyberpunk DJ Workstation",
    page_icon="🎛️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Ajustes mínimos del contenedor de Streamlit para que el componente ocupe todo el ancho
st.markdown(
    """
    <style>
      .stApp { background: #050505; }
      header[data-testid="stHeader"] { background: transparent; height: 0; }
      .block-container { padding: 0.4rem 0.6rem 0 0.6rem !important; max-width: 100% !important; }
      #MainMenu, footer { visibility: hidden; }
      iframe { border: none; }
    </style>
    """,
    unsafe_allow_html=True,
)

HTML = r"""
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Orbitron:wght@500;700;900&family=Rajdhani:wght@500;600;700&display=swap" rel="stylesheet">
<style>
@property --hue { syntax: '<number>'; inherits: true; initial-value: 0; }
@keyframes hueflow { to { --hue: 360; } }
@keyframes blink { 50% { opacity: .15; } }
@keyframes ringspin { to { transform: rotate(360deg); } }

* { box-sizing: border-box; margin: 0; padding: 0; }
html { background: #050505; }
body {
  --neon-primary: #FFE600;
  --neon-secondary: #FFB000;
  --dim: color-mix(in srgb, var(--neon-primary) 34%, transparent);
  --faint: color-mix(in srgb, var(--neon-primary) 8%, transparent);
  --glow: 0 0 4px var(--neon-primary), 0 0 16px color-mix(in srgb, var(--neon-primary) 45%, transparent);
  --glow-soft: 0 0 12px color-mix(in srgb, var(--neon-primary) 18%, transparent);
  --ink: #050505;
  background: #050505;
  background-image:
    linear-gradient(var(--faint) 1px, transparent 1px),
    linear-gradient(90deg, var(--faint) 1px, transparent 1px);
  background-size: 48px 48px;
  color: #d9d9d9;
  font-family: 'Rajdhani', 'Segoe UI', sans-serif;
  font-size: 14px;
  padding: 8px;
  user-select: none;
  -webkit-user-select: none;
}
body[data-theme="red"]   { --neon-primary: #FF003C; --neon-secondary: #FF6A3D; }
body[data-theme="blue"]  { --neon-primary: #00F3FF; --neon-secondary: #2E7BFF; }
body[data-theme="white"] { --neon-primary: #FFFFFF; --neon-secondary: #9FC9FF; }
body[data-theme="rgb"]   {
  --neon-primary: hsl(var(--hue) 100% 55%);
  --neon-secondary: hsl(calc(var(--hue) + 140) 100% 60%);
  animation: hueflow 6s linear infinite;
}

.hidden { display: none !important; }
.mono { font-family: 'Orbitron', monospace; font-size: 11px; color: var(--neon-primary); letter-spacing: .05em; }
.hint { font-size: 12px; color: #8a8a8a; }
label { font-size: 12px; color: #a9a9a9; font-weight: 600; }
small { color: #777; }

h2 {
  font-family: 'Orbitron', sans-serif; font-weight: 700; font-size: 13px; letter-spacing: .16em;
  color: var(--neon-primary); text-shadow: 0 0 8px var(--neon-primary); white-space: nowrap;
}

/* ---------- Paneles ---------- */
.panel {
  position: relative; border: 1px solid var(--dim); background: rgba(5,5,5,.9);
  padding: 12px 14px; margin-bottom: 10px;
  box-shadow: var(--glow-soft), inset 0 0 30px color-mix(in srgb, var(--neon-primary) 5%, transparent);
}
.panel::before, .panel::after {
  content: ''; position: absolute; width: 16px; height: 16px; border: 2px solid var(--neon-primary);
  filter: drop-shadow(0 0 4px var(--neon-primary)); pointer-events: none;
}
.panel::before { top: -2px; left: -2px; border-right: none; border-bottom: none; }
.panel::after  { bottom: -2px; right: -2px; border-left: none; border-top: none; }
body[data-theme="rgb"] .panel, body[data-theme="rgb"] .topbar {
  border-image: linear-gradient(90deg,
    hsl(var(--hue) 100% 55%), hsl(calc(var(--hue) + 90) 100% 55%),
    hsl(calc(var(--hue) + 180) 100% 55%), hsl(calc(var(--hue) + 270) 100% 55%), hsl(var(--hue) 100% 55%)) 1;
}

.row { display: flex; align-items: center; flex-wrap: wrap; gap: 8px 12px; margin-bottom: 10px; }

/* ---------- Botones y controles ---------- */
.btn {
  font-family: 'Orbitron', sans-serif; font-size: 10.5px; font-weight: 700; letter-spacing: .08em;
  background: transparent; color: var(--neon-primary); border: 1px solid var(--neon-primary);
  padding: 7px 11px; cursor: pointer; text-decoration: none; display: inline-flex; align-items: center; gap: 6px;
  transition: box-shadow .15s, background .15s, color .15s; white-space: nowrap;
}
.btn:hover { box-shadow: var(--glow); }
.btn:focus-visible, input:focus-visible, select:focus-visible { outline: 2px solid var(--neon-secondary); outline-offset: 2px; }
.btn.on { background: var(--neon-primary); color: var(--ink); box-shadow: var(--glow); }
.btn.small { padding: 4px 7px; font-size: 9.5px; }
.btnrow { display: flex; gap: 6px; flex-wrap: wrap; }

select, input[type=number] {
  background: #050505; color: var(--neon-primary); border: 1px solid var(--dim);
  font-family: 'Orbitron', sans-serif; font-size: 11px; padding: 5px 6px;
}
input[type=number] { width: 62px; }

input[type=range] { -webkit-appearance: none; appearance: none; background: transparent; height: 20px; width: 130px; cursor: pointer; }
input[type=range]::-webkit-slider-runnable-track { height: 3px; background: var(--dim); box-shadow: 0 0 6px var(--faint); }
input[type=range]::-moz-range-track { height: 3px; background: var(--dim); }
input[type=range]::-webkit-slider-thumb {
  -webkit-appearance: none; width: 12px; height: 18px; margin-top: -7.5px;
  background: #050505; border: 2px solid var(--neon-primary); box-shadow: var(--glow);
}
input[type=range]::-moz-range-thumb { width: 10px; height: 16px; background: #050505; border: 2px solid var(--neon-primary); border-radius: 0; }

/* ---------- Barra superior ---------- */
.topbar {
  display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 10px 18px;
  border: 1px solid var(--dim); padding: 10px 14px; margin-bottom: 10px; background: rgba(5,5,5,.92);
  box-shadow: var(--glow-soft);
}
.logo {
  font-family: 'Orbitron', sans-serif; font-weight: 900; font-size: 24px; letter-spacing: .22em;
  color: transparent; -webkit-text-stroke: 1px var(--neon-primary);
  text-shadow: 0 0 14px color-mix(in srgb, var(--neon-primary) 60%, transparent);
}
.sub { font-size: 12px; letter-spacing: .3em; color: var(--neon-secondary); margin-top: 2px; }
.themes { display: flex; gap: 6px; align-items: center; flex-wrap: wrap; }
.theme i { width: 10px; height: 10px; display: inline-block; outline: 1px solid #050505; box-shadow: 0 0 6px currentColor; }
.theme i.rainbow { background: linear-gradient(90deg,#ff003c,#ffe600,#00ff6a,#00f3ff,#b400ff); }
.mastervol { display: flex; align-items: center; gap: 8px; }
#vu { width: 150px; height: 22px; border: 1px solid var(--dim); }

/* ---------- Grabador ---------- */
.btn.rec { font-size: 13px; padding: 10px 18px; }
.btn.rec .dot { width: 11px; height: 11px; border-radius: 50%; background: #ff2a2a; box-shadow: 0 0 8px #ff2a2a; }
.btn.rec.recording { background: rgba(255,42,42,.12); border-color: #ff2a2a; color: #ff4a4a; box-shadow: 0 0 14px #ff2a2a; }
.btn.rec.recording .dot { animation: blink .7s steps(2) infinite; }
#recTime { font-size: 15px; min-width: 88px; }
.recout { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }
.recout audio { height: 32px; filter: invert(1) hue-rotate(180deg) saturate(.4); }
.status { font-size: 12px; color: var(--neon-secondary); margin-left: auto; }

/* ---------- Loopstation ---------- */
.beats { display: flex; gap: 5px; }
.beats i { width: 16px; height: 16px; border: 1px solid var(--neon-primary); display: block; }
.beats i.on { background: var(--neon-primary); box-shadow: var(--glow); }
.beats i.on.down { background: var(--neon-secondary); border-color: var(--neon-secondary); }
.tracks { display: grid; gap: 6px; }
.track {
  display: grid; grid-template-columns: 34px 12px minmax(80px,1fr) 150px 82px 40px 40px 110px;
  align-items: center; gap: 8px; padding: 6px 8px; border: 1px solid var(--faint);
}
.track .tname { font-family: 'Orbitron'; font-size: 12px; color: var(--neon-primary); }
.track .led { width: 10px; height: 10px; border-radius: 50%; border: 1px solid var(--dim); }
.track .led.play { background: var(--neon-primary); box-shadow: var(--glow); }
.track .led.armed { background: #ffae00; animation: blink .5s steps(2) infinite; }
.track .led.rec { background: #ff2a2a; box-shadow: 0 0 8px #ff2a2a; animation: blink .35s steps(2) infinite; }
.track .tprog { height: 8px; border: 1px solid var(--dim); position: relative; overflow: hidden; }
.track .tprog i { position: absolute; inset: 0 auto 0 0; background: var(--neon-primary); box-shadow: var(--glow); width: 0; }
.track.muted .tprog i { opacity: .25; }
.track .trec.recording { background: #ff2a2a; color: #050505; border-color: #ff2a2a; box-shadow: 0 0 10px #ff2a2a; }
.track .trec.armed { border-color: #ffae00; color: #ffae00; animation: blink .5s steps(2) infinite; }

/* ---------- Decks ---------- */
.decks { display: grid; grid-template-columns: 1fr 230px 1fr; gap: 10px; }
.decks .panel { margin-bottom: 10px; }
.dhead { display: flex; align-items: center; gap: 10px; margin-bottom: 8px; }
.dtitle { flex: 1; font-size: 13px; color: #bdbdbd; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; min-width: 0; }
.dwave { width: 100%; height: 46px; display: block; border: 1px solid var(--faint); cursor: pointer; margin-bottom: 10px; }
.dbody { display: flex; gap: 14px; align-items: center; }
.platter-wrap { position: relative; width: 230px; height: 230px; flex: 0 0 auto; }
.platter-wrap::before {
  content: ''; position: absolute; inset: -6px; border-radius: 50%;
  border: 2px solid var(--neon-primary); box-shadow: var(--glow), inset 0 0 14px color-mix(in srgb, var(--neon-primary) 30%, transparent);
}
body[data-theme="rgb"] .platter-wrap::before {
  border: none; padding: 3px;
  background: conic-gradient(#ff003c,#ffe600,#00ff6a,#00f3ff,#b400ff,#ff003c);
  -webkit-mask: radial-gradient(farthest-side, transparent calc(100% - 3px), #000 calc(100% - 3px));
  mask: radial-gradient(farthest-side, transparent calc(100% - 3px), #000 calc(100% - 3px));
  animation: ringspin 3s linear infinite; filter: drop-shadow(0 0 6px #fff);
}
.platter {
  position: absolute; inset: 0; border-radius: 50%; cursor: grab; touch-action: none;
  background:
    radial-gradient(circle, #050505 0 17%, transparent 17.5%),
    repeating-radial-gradient(circle, #0d0d0d 0 2px, #050505 2px 4px);
  box-shadow: inset 0 0 40px #000;
}
.platter:active { cursor: grabbing; }
.grooves {
  position: absolute; inset: 8%; border-radius: 50%;
  background: conic-gradient(from 0deg, transparent 0 20%, color-mix(in srgb, var(--neon-primary) 14%, transparent) 25%, transparent 32% 70%, color-mix(in srgb, var(--neon-primary) 10%, transparent) 76%, transparent 82%);
}
.plabel {
  position: absolute; inset: 33%; border-radius: 50%; display: grid; place-items: center;
  border: 2px solid var(--neon-primary); box-shadow: var(--glow);
  background: radial-gradient(circle, #050505 0 10%, color-mix(in srgb, var(--neon-primary) 22%, #050505) 11%, #050505 75%);
  font-family: 'Orbitron'; font-weight: 900; font-size: 26px; color: var(--neon-primary); text-shadow: 0 0 10px var(--neon-primary);
}
.pmark { position: absolute; left: 50%; top: 3%; width: 3px; height: 26%; margin-left: -1.5px; background: var(--neon-primary); box-shadow: var(--glow); }
.dctl { flex: 1; display: flex; flex-direction: column; gap: 7px; min-width: 0; }
.dctl input[type=range] { width: 100%; }
.readout { display: flex; justify-content: space-between; gap: 8px; }

.mixer { display: flex; flex-direction: column; gap: 8px; }
#scope { width: 100%; height: 110px; border: 1px solid var(--faint); }
#xfade { width: 100%; height: 26px; }
#xfade::-webkit-slider-thumb { width: 22px; height: 26px; margin-top: -11.5px; }
.xfl { display: flex; justify-content: space-between; font-family: 'Orbitron'; font-size: 11px; color: var(--neon-primary); }

/* ---------- Pads ---------- */
.tabs { display: flex; gap: 4px; flex-wrap: wrap; }
.padgrid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; }
.pad {
  position: relative; height: 66px; border: 1px solid var(--dim); cursor: pointer; padding: 7px 9px;
  display: flex; flex-direction: column; justify-content: space-between;
  background: linear-gradient(180deg, color-mix(in srgb, var(--neon-primary) 6%, transparent), transparent);
  transition: background .35s, box-shadow .35s, color .35s; touch-action: manipulation;
}
.pad:hover { border-color: var(--neon-primary); }
.pad.hit { background: var(--neon-primary); color: var(--ink); box-shadow: var(--glow); transition: none; }
.pad.hit .k, .pad.hit .n { color: var(--ink); }
.pad .k { font-family: 'Orbitron'; font-size: 11px; color: var(--neon-primary); }
.pad .n { font-size: 14px; font-weight: 700; color: #e6e6e6; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; padding-right: 44px; }
.pad .n.custom { color: var(--neon-secondary); }
.pad .tools { position: absolute; top: 5px; right: 5px; display: flex; gap: 3px; }
.pad .tools button {
  width: 20px; height: 20px; background: #050505; color: var(--neon-primary); border: 1px solid var(--dim);
  font-size: 11px; cursor: pointer; line-height: 1;
}
.pad .tools button:hover { border-color: var(--neon-primary); }

/* ---------- Sampler ---------- */
#smpWave { width: 100%; height: 170px; display: block; border: 1px solid var(--dim); cursor: crosshair; margin-bottom: 10px; touch-action: none; }
.smpgrid { display: grid; grid-template-columns: repeat(8, 1fr); gap: 8px; margin-bottom: 8px; }
.spad {
  height: 74px; border: 1px solid var(--dim); padding: 7px; cursor: pointer; display: flex; flex-direction: column; justify-content: space-between;
  transition: background .3s, box-shadow .3s; touch-action: none;
}
.spad.empty { opacity: .35; }
.spad.held { background: var(--neon-primary); color: var(--ink); box-shadow: var(--glow); transition: none; }
.spad.held .k, .spad.held .n { color: var(--ink); }
.spad .k { font-family: 'Orbitron'; font-size: 13px; color: var(--neon-primary); }
.spad .n { font-size: 12px; color: #bbb; }

/* ---------- Arranque ---------- */
#boot {
  position: fixed; inset: 0; z-index: 50; display: grid; place-items: center;
  background: radial-gradient(circle at 50% 40%, color-mix(in srgb, var(--neon-primary) 10%, #050505), #050505 60%);
}
.bootbox { text-align: center; display: grid; gap: 14px; justify-items: center; }
.bootbox .logo { font-size: 46px; }
.btn.big { font-size: 15px; padding: 14px 26px; }

@media (max-width: 1100px) {
  .decks { grid-template-columns: 1fr; }
  .track { grid-template-columns: 30px 12px 1fr 120px 70px 36px 36px; }
  .track .tvol { display: none; }
  .smpgrid { grid-template-columns: repeat(4, 1fr); }
}
@media (max-width: 640px) {
  .dbody { flex-direction: column; }
  .padgrid { gap: 5px; }
  .pad .n { font-size: 12px; }
}
@media (prefers-reduced-motion: reduce) {
  body[data-theme="rgb"], body[data-theme="rgb"] .platter-wrap::before { animation-duration: 30s; }
}
</style>
</head>
<body data-theme="yellow">

<div id="boot">
  <div class="bootbox">
    <div class="logo">TRON RAVE</div>
    <div class="sub">Cyberpunk DJ Workstation</div>
    <button id="powerBtn" class="btn big">Encender estación</button>
    <p class="hint">El navegador necesita un clic para activar el audio.</p>
  </div>
</div>

<header class="topbar">
  <div>
    <div class="logo">TRON RAVE</div>
    <div class="sub">Cyberpunk DJ Workstation</div>
  </div>
  <div class="themes" role="group" aria-label="Tema de color">
    <label>Tema</label>
    <button class="btn small theme on" data-t="yellow"><i style="background:#FFE600"></i>Amarillo</button>
    <button class="btn small theme" data-t="red"><i style="background:#FF003C"></i>Rojo</button>
    <button class="btn small theme" data-t="blue"><i style="background:#00F3FF"></i>Azul</button>
    <button class="btn small theme" data-t="white"><i style="background:#FFFFFF"></i>Blanco</button>
    <button class="btn small theme" data-t="rgb"><i class="rainbow"></i>RGBIC</button>
  </div>
  <div class="mastervol">
    <label for="masterVol">Master</label>
    <input type="range" id="masterVol" min="0" max="1.2" step="0.01" value="0.9">
    <canvas id="vu"></canvas>
  </div>
</header>

<!-- A. Master Recorder + Loopstation -->
<section class="panel" id="station">
  <div class="row">
    <h2>Master Recorder</h2>
    <button id="recBtn" class="btn rec"><span class="dot"></span><span class="lab">Grabar</span></button>
    <span id="recTime" class="mono">00:00.0</span>
    <div id="recOut" class="recout hidden">
      <audio id="recPreview" controls></audio>
      <a id="dlWav" class="btn" download="tron-session.wav">Descargar WAV</a>
      <button id="dlMp3" class="btn">Descargar MP3</button>
    </div>
    <span id="status" class="status">Listo.</span>
  </div>
  <div class="row">
    <h2>Loopstation</h2>
    <button id="playT" class="btn">▶ Iniciar</button>
    <label for="bpmR">BPM</label>
    <input type="range" id="bpmR" min="120" max="150" step="1" value="128">
    <input type="number" id="bpmN" min="120" max="150" value="128">
    <label for="bars">Compases</label>
    <select id="bars"><option value="1">1</option><option value="2" selected>2</option><option value="4">4</option></select>
    <button id="metroBtn" class="btn">Metrónomo</button>
    <div class="beats" id="beats"><i></i><i></i><i></i><i></i></div>
    <span id="barInfo" class="mono"></span>
  </div>
  <div class="tracks" id="tracks"></div>
</section>

<!-- B. Decks -->
<section class="decks">
  <div class="panel deck" id="deckA"></div>
  <div class="panel mixer">
    <h2>Mixer</h2>
    <canvas id="scope"></canvas>
    <label for="xfade">Crossfader</label>
    <input type="range" id="xfade" min="0" max="1" step="0.001" value="0.5">
    <div class="xfl"><span>A</span><span>B</span></div>
    <div class="btnrow" style="justify-content:space-between">
      <button class="btn small" id="xA">A</button>
      <button class="btn small" id="xC">Centro</button>
      <button class="btn small" id="xB">B</button>
    </div>
    <p class="hint">Arrastra el vinilo para hacer scratch: tocarlo lo detiene, moverlo lo frena o acelera. Doble clic en un slider lo devuelve al centro.</p>
  </div>
  <div class="panel deck" id="deckB"></div>
</section>

<!-- C. Soundpad -->
<section class="panel" id="padsec">
  <div class="row">
    <h2>Soundpad</h2>
    <div class="tabs" id="banks"></div>
    <label for="padVol">Volumen</label>
    <input type="range" id="padVol" min="0" max="1.3" step="0.01" value="0.85">
    <span class="hint">Teclas: 1 2 3 4 / Q W E R / A S D F / Z X C V. El botón ⤒ de cada pad carga tu propio sonido.</span>
  </div>
  <div class="padgrid" id="padgrid"></div>
  <input type="file" id="padFile" accept="audio/*,.mp3,.wav,.ogg" hidden>
</section>

<!-- D. Sampler -->
<section class="panel" id="smpsec">
  <div class="row">
    <h2>Sampler Chop &amp; Slice</h2>
    <button class="btn" id="smpLoad">Cargar canción</button>
    <input type="file" id="smpFile" accept="audio/*,.mp3,.wav,.ogg" hidden>
    <span id="smpName" class="dtitle">Carga un tema disco o funk para cortarlo.</span>
  </div>
  <div class="row">
    <button class="btn" id="smpPlay">▶ Escuchar</button>
    <button class="btn" id="smpMark">Marcar corte (M)</button>
    <button class="btn" id="smpAuto">8 cortes iguales</button>
    <button class="btn" id="smpOnset">Detectar golpes</button>
    <button class="btn" id="smpClear">Borrar cortes</button>
    <label for="smpZoom">Zoom</label><input type="range" id="smpZoom" min="0" max="6" step="0.01" value="0">
    <label for="smpPos">Posición</label><input type="range" id="smpPos" min="0" max="1" step="0.0005" value="0">
  </div>
  <canvas id="smpWave"></canvas>
  <div class="smpgrid" id="smpgrid"></div>
  <div class="row">
    <label for="smpMode">Modo</label>
    <select id="smpMode">
      <option value="oneshot">One-shot</option>
      <option value="gate">Gate (mientras mantienes)</option>
      <option value="loop">Loop (mientras mantienes)</option>
    </select>
    <button class="btn on" id="smpChoke">Choke</button>
    <label for="smpPitch">Tono</label><input type="range" id="smpPitch" min="-12" max="12" step="1" value="0">
    <span id="smpPitchV" class="mono">0 st</span>
    <label for="smpVol">Volumen</label><input type="range" id="smpVol" min="0" max="1.3" step="0.01" value="0.9">
  </div>
  <p class="hint">Clic en la onda añade un corte, arrástralo para moverlo, clic derecho o Shift+clic lo borra. "Detectar golpes" y "8 cortes iguales" trabajan sobre la zona visible: haz zoom a la frase que quieras choppear. Teclas Y U I O H J K L disparan los cortes.</p>
</section>

<script src="https://cdnjs.cloudflare.com/ajax/libs/lamejs/1.2.1/lame.min.js" async></script>
<script>
(() => {
'use strict';
const $ = s => document.querySelector(s);
const $$ = s => [...document.querySelectorAll(s)];
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const status = m => { $('#status').textContent = m; };
const RPS = 33.333 / 60;                 // vueltas por segundo de un vinilo a 33⅓
const PAD_KEYS = ['1','2','3','4','q','w','e','r','a','s','d','f','z','x','c','v'];
const SMP_KEYS = ['y','u','i','o','h','j','k','l'];
const dpr = Math.min(2, window.devicePixelRatio || 1);

let ctx = null, master, limiter, analyser, liveBus, loopBus, padBus, smpBus, metroBus, recDest, capNode;
let primary = '#FFE600';

/* ======================================================================
   TEMAS: solo CSS, no toca el grafo de audio
   ====================================================================== */
$$('.theme').forEach(b => b.addEventListener('click', () => {
  document.body.dataset.theme = b.dataset.t;
  $$('.theme').forEach(x => x.classList.toggle('on', x === b));
}));

/* ======================================================================
   SÍNTESIS (funciona igual en AudioContext y OfflineAudioContext)
   ====================================================================== */
const mtof = m => 440 * Math.pow(2, (m - 69) / 12);
const NOTE = ['C','C#','D','D#','E','F','F#','G','G#','A','A#','B'];
const nn = m => NOTE[m % 12] + (Math.floor(m / 12) - 1);
const NB = new WeakMap();
function noiseBuf(c) {
  let b = NB.get(c);
  if (!b) {
    b = c.createBuffer(1, c.sampleRate * 2, c.sampleRate);
    const d = b.getChannelData(0);
    for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1;
    NB.set(c, b);
  }
  return b;
}
function nsrc(c, t, dur) {
  const s = c.createBufferSource(); s.buffer = noiseBuf(c); s.loop = true;
  s.start(t, Math.random() * 1.5); s.stop(t + dur + 0.05); return s;
}
const CURVES = {};
function shaper(c, k) {
  if (!CURVES[k]) {
    const n = 1024, a = new Float32Array(n);
    for (let i = 0; i < n; i++) { const x = i * 2 / n - 1; a[i] = (1 + k) * x / (1 + k * Math.abs(x)); }
    CURVES[k] = a;
  }
  const w = c.createWaveShaper(); w.curve = CURVES[k]; w.oversample = '2x'; return w;
}
function eg(c, t, peak, a, d) {
  const g = c.createGain();
  g.gain.setValueAtTime(0.0001, t);
  g.gain.exponentialRampToValueAtTime(Math.max(peak, 0.0002), t + a);
  g.gain.exponentialRampToValueAtTime(0.0001, t + a + d);
  return g;
}
function filt(c, type, f, q = 1) { const b = c.createBiquadFilter(); b.type = type; b.frequency.value = f; b.Q.value = q; return b; }
function osc(c, type, f, t, dur) {
  const o = c.createOscillator(); o.type = type; o.frequency.setValueAtTime(f, t);
  o.start(t); o.stop(t + dur + 0.06); return o;
}

const V = {
  kick(c, o, t, p = {}) {
    const f0 = p.f0 ?? 160, f1 = p.f1 ?? 42, d = p.d ?? 0.55, v = p.v ?? 1;
    const os = osc(c, 'sine', f0, t, d);
    os.frequency.exponentialRampToValueAtTime(f1, t + (p.pd ?? 0.09));
    const g = eg(c, t, v, 0.003, d);
    if (p.drive) os.connect(shaper(c, p.drive)).connect(g); else os.connect(g);
    g.connect(o);
    nsrc(c, t, 0.02).connect(filt(c, 'highpass', 3000)).connect(eg(c, t, 0.35 * v, 0.001, 0.015)).connect(o);
  },
  snare(c, o, t, p = {}) {
    const v = p.v ?? 0.9, d = p.d ?? 0.2, f = p.f ?? 190;
    const tn = osc(c, 'triangle', f, t, 0.15);
    tn.frequency.exponentialRampToValueAtTime(f * 0.6, t + 0.1);
    tn.connect(eg(c, t, v * 0.6, 0.002, 0.1)).connect(o);
    nsrc(c, t, d).connect(filt(c, 'highpass', 1200)).connect(eg(c, t, v * 0.7, 0.002, d)).connect(o);
  },
  clap(c, o, t, p = {}) {
    const v = p.v ?? 0.8, g = c.createGain(), gg = g.gain;
    gg.setValueAtTime(0.0001, t);
    [0, 0.011, 0.022].forEach(x => { gg.setValueAtTime(v, t + x); gg.exponentialRampToValueAtTime(0.05, t + x + 0.009); });
    gg.setValueAtTime(v * 0.8, t + 0.031);
    gg.exponentialRampToValueAtTime(0.0001, t + 0.031 + (p.d ?? 0.22));
    nsrc(c, t, 0.4).connect(filt(c, 'bandpass', 1400, 1.1)).connect(g).connect(o);
  },
  hat(c, o, t, p = {}) {
    const d = p.d ?? 0.05;
    nsrc(c, t, d).connect(filt(c, 'highpass', p.hp ?? 7500)).connect(eg(c, t, p.v ?? 0.4, 0.001, d)).connect(o);
  },
  metal(c, o, t, p = {}) {
    const f = p.f ?? 40, d = p.d ?? 0.3, bpf = p.bp ?? 10000;
    const bp = filt(c, 'bandpass', bpf, 0.8), hp = filt(c, 'highpass', bpf * 0.65);
    bp.connect(hp).connect(eg(c, t, p.v ?? 0.3, 0.001, d)).connect(o);
    [2, 3, 4.16, 5.43, 6.79, 8.21].forEach(r => osc(c, 'square', f * r, t, d).connect(bp));
  },
  crash(c, o, t, p = {}) {
    nsrc(c, t, 1.7).connect(filt(c, 'highpass', 4500)).connect(eg(c, t, p.v ?? 0.35, 0.001, 1.6)).connect(o);
    V.metal(c, o, t, { f: 60, d: 1.2, v: 0.1, bp: 9000 });
  },
  tom(c, o, t, p = {}) {
    const f = p.f ?? 120, d = p.d ?? 0.38;
    const x = osc(c, 'sine', f, t, d); x.frequency.exponentialRampToValueAtTime(f * 0.55, t + d);
    x.connect(eg(c, t, p.v ?? 0.8, 0.002, d)).connect(o);
  },
  rim(c, o, t) {
    osc(c, 'square', 1700, t, 0.04).connect(eg(c, t, 0.25, 0.001, 0.03)).connect(o);
    osc(c, 'triangle', 420, t, 0.06).connect(filt(c, 'highpass', 600)).connect(eg(c, t, 0.45, 0.001, 0.05)).connect(o);
  },
  shaker(c, o, t) {
    nsrc(c, t, 0.12).connect(filt(c, 'bandpass', 6500, 1)).connect(eg(c, t, 0.25, 0.02, 0.06)).connect(o);
  },
  laser(c, o, t, p = {}) {
    const a = p.a ?? 2400, b = p.b ?? 150, d = p.d ?? 0.28, v = p.v ?? 0.25, reps = p.echo ? 4 : 1;
    for (let r = 0; r < reps; r++) {
      const tt = t + r * 0.14, vv = v * Math.pow(0.45, r);
      const x = osc(c, p.type ?? 'sawtooth', a, tt, d);
      x.frequency.exponentialRampToValueAtTime(b, tt + d);
      x.connect(filt(c, 'lowpass', 7000)).connect(eg(c, tt, vv, 0.003, d)).connect(o);
    }
  },
  slash(c, o, t, p = {}) {
    const bp = filt(c, 'bandpass', 9000, 6);
    bp.frequency.setValueAtTime(9000, t); bp.frequency.exponentialRampToValueAtTime(600, t + 0.22);
    nsrc(c, t, 0.32).connect(bp).connect(eg(c, t, p.v ?? 0.9, 0.004, 0.26)).connect(o);
    V.metal(c, o, t + 0.02, { f: 210, bp: 12000, d: 0.25, v: 0.06 });
  },
  metalhit(c, o, t, p = {}) {
    V.metal(c, o, t, { f: p.f ?? 70, bp: p.bp ?? 2800, d: p.d ?? 0.6, v: 0.35 });
    osc(c, 'triangle', (p.f ?? 70) * 9.3, t, 0.4).connect(eg(c, t, 0.15, 0.001, 0.35)).connect(o);
  },
  impact(c, o, t) {
    V.kick(c, o, t, { f0: 220, f1: 30, d: 1.3, drive: 4, v: 1, pd: 0.25 });
    nsrc(c, t, 0.8).connect(filt(c, 'lowpass', 1500)).connect(eg(c, t, 0.6, 0.001, 0.7)).connect(o);
    V.metal(c, o, t, { f: 90, bp: 2500, d: 0.9, v: 0.15 });
  },
  riser(c, o, t, p = {}) {
    const d = p.d ?? 1.6;
    const bp = filt(c, 'bandpass', 300, 3);
    bp.frequency.setValueAtTime(300, t); bp.frequency.exponentialRampToValueAtTime(9000, t + d);
    const g = c.createGain();
    g.gain.setValueAtTime(0.001, t); g.gain.exponentialRampToValueAtTime(0.5, t + d); g.gain.exponentialRampToValueAtTime(0.0001, t + d + 0.06);
    nsrc(c, t, d + 0.1).connect(bp).connect(g).connect(o);
    const s = osc(c, 'sawtooth', 100, t, d + 0.1); s.frequency.exponentialRampToValueAtTime(1200, t + d);
    const g2 = c.createGain();
    g2.gain.setValueAtTime(0.001, t); g2.gain.exponentialRampToValueAtTime(0.08, t + d); g2.gain.exponentialRampToValueAtTime(0.0001, t + d + 0.06);
    s.connect(g2).connect(o);
  },
  downer(c, o, t, p = {}) {
    const d = p.d ?? 1.2;
    const bp = filt(c, 'bandpass', 9000, 3);
    bp.frequency.setValueAtTime(9000, t); bp.frequency.exponentialRampToValueAtTime(200, t + d);
    nsrc(c, t, d).connect(bp).connect(eg(c, t, 0.6, 0.01, d)).connect(o);
  },
  siren(c, o, t, p = {}) {
    const d = p.d ?? 1.2;
    const x = osc(c, 'sawtooth', 700, t, d);
    const lfo = osc(c, 'sine', p.r ?? 5, t, d), lg = c.createGain(); lg.gain.value = 320;
    lfo.connect(lg).connect(x.frequency);
    x.connect(filt(c, 'lowpass', 3000)).connect(eg(c, t, 0.16, 0.05, d)).connect(o);
  },
  glitch(c, o, t, p = {}) {
    for (let i = 0; i < 10; i++) {
      const tt = t + i * 0.028;
      osc(c, 'square', 200 + Math.random() * 3000, tt, 0.02).connect(eg(c, tt, p.v ?? 0.15, 0.001, 0.02)).connect(o);
    }
  },
  swoosh(c, o, t) {
    const bp = filt(c, 'bandpass', 400, 2);
    bp.frequency.setValueAtTime(400, t); bp.frequency.exponentialRampToValueAtTime(3500, t + 0.3); bp.frequency.exponentialRampToValueAtTime(400, t + 0.6);
    nsrc(c, t, 0.65).connect(bp).connect(eg(c, t, 0.6, 0.25, 0.35)).connect(o);
  },
  alarm(c, o, t) {
    for (let i = 0; i < 4; i++) {
      const tt = t + i * 0.13;
      osc(c, 'square', i % 2 ? 660 : 880, tt, 0.11).connect(filt(c, 'lowpass', 2500)).connect(eg(c, tt, 0.15, 0.003, 0.1)).connect(o);
    }
  },
  sub(c, o, t, p = {}) {
    const m = p.m ?? 33, d = p.d ?? 1.1, v = p.v ?? 0.9, f = mtof(m);
    const x = osc(c, 'sine', p.g ? mtof(m + p.g) : f, t, d);
    if (p.g) x.frequency.exponentialRampToValueAtTime(f, t + (p.gt ?? 0.14));
    x.connect(shaper(c, p.drive ?? 1.5)).connect(filt(c, 'lowpass', p.lp ?? 1200)).connect(eg(c, t, v, 0.004, d)).connect(o);
  },
  pluck(c, o, t, p = {}) {
    const f = mtof(p.m ?? 69), d = p.d ?? 0.45, v = p.v ?? 0.25;
    const lp = filt(c, 'lowpass', p.cut ?? 4500, p.q ?? 3);
    lp.frequency.setValueAtTime(p.cut ?? 4500, t); lp.frequency.exponentialRampToValueAtTime(p.cutEnd ?? 260, t + d * 0.8);
    lp.connect(eg(c, t, v, 0.003, d)).connect(o);
    osc(c, 'sawtooth', f, t, d).connect(lp);
    osc(c, 'square', f * 1.005, t, d).connect(lp);
  },
  bell(c, o, t, p = {}) {
    const f = mtof(p.m ?? 72), d = p.d ?? 1.4;
    const car = osc(c, 'sine', f, t, d), mod = osc(c, 'sine', f * (p.r ?? 3.5), t, d), mg = c.createGain();
    mg.gain.setValueAtTime(f * (p.i ?? 2.5), t); mg.gain.exponentialRampToValueAtTime(1, t + d);
    mod.connect(mg).connect(car.frequency);
    car.connect(eg(c, t, p.v ?? 0.22, 0.002, d)).connect(o);
  },
  lead(c, o, t, p = {}) {
    const f = mtof(p.m ?? 69), dur = p.dur ?? 0.55, v = p.v ?? 0.14;
    const lp = filt(c, 'lowpass', 1200, 4);
    lp.frequency.setValueAtTime(1200, t); lp.frequency.exponentialRampToValueAtTime(p.cut ?? 3200, t + 0.08);
    const g = c.createGain();
    g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(v, t + 0.02);
    g.gain.setValueAtTime(v, t + dur); g.gain.exponentialRampToValueAtTime(0.0001, t + dur + 0.3);
    lp.connect(g).connect(o);
    [-14, -7, 0, 7, 14].forEach(dc => { const x = osc(c, 'sawtooth', f, t, dur + 0.35); x.detune.value = dc; x.connect(lp); });
  },
  arp(c, o, t, p = {}) {
    const step = 60 / (p.bpm ?? 128) / 4, ch = p.ch;
    [0,1,2,3,2,1,0,1,2,3,2,1,0,1,2,3].forEach((idx, i) =>
      V.pluck(c, o, t + i * step, { m: ch[idx % ch.length] + (i >= 8 ? 12 : 0), d: step * 1.6, v: 0.18, cut: 3800, cutEnd: 420 }));
  },
  stab(c, o, t, p = {}) {
    const d = p.d ?? 0.28;
    const lp = filt(c, 'lowpass', p.lp ?? 3200, 2);
    lp.frequency.setValueAtTime(p.lp ?? 3200, t); lp.frequency.exponentialRampToValueAtTime(400, t + d);
    lp.connect(eg(c, t, p.v ?? 0.2, 0.003, d)).connect(o);
    p.ch.forEach(m => { const x = osc(c, 'sawtooth', mtof(m), t, d); x.detune.value = (Math.random() - 0.5) * 14; x.connect(lp); });
  },
  bass(c, o, t, p = {}) {
    const d = p.d ?? 0.15, f = mtof(p.m ?? 33);
    const lp = filt(c, 'lowpass', 1400, 6);
    lp.frequency.setValueAtTime(1400, t); lp.frequency.exponentialRampToValueAtTime(180, t + d);
    lp.connect(eg(c, t, p.v ?? 0.35, 0.003, d)).connect(o);
    osc(c, 'sawtooth', f, t, d).connect(lp);
    osc(c, 'square', f / 2, t, d).connect(lp);
  },
  wob(c, o, t, p = {}) {
    const dur = p.dur ?? 1, f = mtof(p.m ?? 28), v = p.v ?? 0.4;
    const lp = filt(c, 'lowpass', p.base ?? 700, 9);
    const lfo = osc(c, 'sine', p.rate ?? 4, t, dur), lg = c.createGain(); lg.gain.value = p.depth ?? 1100;
    lfo.connect(lg).connect(lp.frequency);
    const g = c.createGain();
    g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(v, t + 0.01);
    g.gain.setValueAtTime(v, t + dur - 0.02); g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
    lp.connect(shaper(c, 6)).connect(g).connect(o);
    osc(c, 'sawtooth', f, t, dur).connect(lp);
    osc(c, 'square', f * 1.01, t, dur).connect(lp);
    osc(c, 'sine', f, t, dur).connect(g);
  },
};

/* ---------- Bancos del Soundpad ---------- */
const E_MIN = [28, 31, 33, 35, 36, 38, 40, 43];
const A_PENTA = [57, 60, 62, 64, 67, 69, 72, 74];
const CHORDS = [['Am', [57,60,64]], ['F', [53,57,60]], ['C', [60,64,67]], ['G', [55,59,62]],
                ['Dm', [50,53,57]], ['Em', [52,55,59]], ['Fmaj7', [53,57,60,64]], ['E', [52,56,59]]];
const LEADS = [69, 72, 76, 79, 81, 84, 74, 77];

const BANKS = [
  { name: 'Drums', pads: [
    ['Kick pesado', (c,o,t) => V.kick(c,o,t,{f0:170,f1:40,d:0.7,drive:2})],
    ['Kick punch',  (c,o,t) => V.kick(c,o,t,{f0:220,f1:55,d:0.35})],
    ['Kick distorsión', (c,o,t) => V.kick(c,o,t,{f0:180,f1:45,d:0.6,drive:12,v:0.8})],
    ['Kick largo',  (c,o,t) => V.kick(c,o,t,{f0:120,f1:36,d:1.4,pd:0.2})],
    ['Snare',       (c,o,t) => V.snare(c,o,t)],
    ['Snare seco',  (c,o,t) => V.snare(c,o,t,{f:230,d:0.1})],
    ['Snare ancho', (c,o,t) => V.snare(c,o,t,{f:160,d:0.38})],
    ['Clap',        (c,o,t) => V.clap(c,o,t)],
    ['Hat cerrado', (c,o,t) => V.hat(c,o,t)],
    ['Hat abierto', (c,o,t) => V.hat(c,o,t,{d:0.32,v:0.5})],
    ['Ride',        (c,o,t) => V.metal(c,o,t,{f:48,d:0.7,v:0.2,bp:9000})],
    ['Crash',       (c,o,t) => V.crash(c,o,t)],
    ['Tom grave',   (c,o,t) => V.tom(c,o,t,{f:110})],
    ['Tom agudo',   (c,o,t) => V.tom(c,o,t,{f:190})],
    ['Rim',         (c,o,t) => V.rim(c,o,t)],
    ['Shaker',      (c,o,t) => V.shaker(c,o,t)],
  ]},
  { name: 'Slash / FX', pads: [
    ['Láser alto',  (c,o,t) => V.laser(c,o,t,{a:3200,b:200,d:0.22})],
    ['Láser eco',   (c,o,t) => V.laser(c,o,t,{a:2600,b:300,d:0.18,echo:true})],
    ['Láser grave', (c,o,t) => V.laser(c,o,t,{a:900,b:60,d:0.4,type:'square',v:0.2})],
    ['Disparo',     (c,o,t) => V.laser(c,o,t,{a:1800,b:400,d:0.1,type:'square',v:0.2})],
    ['Slash',       (c,o,t) => V.slash(c,o,t)],
    ['Doble slash', (c,o,t) => { V.slash(c,o,t); V.slash(c,o,t+0.12,{v:0.7}); }],
    ['Golpe metálico', (c,o,t) => V.metalhit(c,o,t)],
    ['Campana metal',  (c,o,t) => V.metalhit(c,o,t,{f:130,bp:4500,d:1})],
    ['Impacto',     (c,o,t) => V.impact(c,o,t)],
    ['Subida',      (c,o,t) => V.riser(c,o,t)],
    ['Caída',       (c,o,t) => V.downer(c,o,t)],
    ['Zap',         (c,o,t) => V.laser(c,o,t,{a:3000,b:40,d:0.14,type:'square',v:0.2})],
    ['Sirena',      (c,o,t) => V.siren(c,o,t)],
    ['Glitch',      (c,o,t) => V.glitch(c,o,t)],
    ['Swoosh',      (c,o,t) => V.swoosh(c,o,t)],
    ['Alarma',      (c,o,t) => V.alarm(c,o,t)],
  ]},
  { name: '808', pads: [
    ...E_MIN.map(m => ['808 ' + nn(m), (c,o,t) => V.sub(c,o,t,{m,d:1.2})]),
    ...E_MIN.slice(0,4).map(m => ['Glide ' + nn(m), (c,o,t) => V.sub(c,o,t,{m,d:1.3,g:12})]),
    ...E_MIN.slice(0,4).map(m => ['Distor ' + nn(m), (c,o,t) => V.sub(c,o,t,{m,d:1.8,drive:8,lp:2200,v:0.7})]),
  ]},
  { name: 'Melodías', pads: [
    ...A_PENTA.map(m => ['Pluck ' + nn(m), (c,o,t) => V.pluck(c,o,t,{m})]),
    ...A_PENTA.map(m => ['Campana ' + nn(m + 12), (c,o,t) => V.bell(c,o,t,{m:m+12})]),
  ]},
  { name: 'Synthwave', pads: [
    ...CHORDS.map(([n, ch]) => ['Arpegio ' + n, (c,o,t) => V.arp(c,o,t,{ch, bpm:T.bpm})]),
    ...LEADS.map(m => ['Lead ' + nn(m), (c,o,t) => V.lead(c,o,t,{m})]),
  ]},
];
const bankCustom = BANKS.map(() => Array(16).fill(null));
let curBank = 0;

/* ======================================================================
   UTILIDADES DE AUDIO
   ====================================================================== */
function reverseBuffer(b) {
  const r = ctx.createBuffer(b.numberOfChannels, b.length, b.sampleRate);
  for (let ch = 0; ch < b.numberOfChannels; ch++) {
    const s = b.getChannelData(ch), d = r.getChannelData(ch), n = s.length;
    for (let i = 0; i < n; i++) d[i] = s[n - 1 - i];
  }
  return r;
}
function playBuf(buf, out, t, vol = 1) {
  const s = ctx.createBufferSource(); s.buffer = buf;
  const g = ctx.createGain(); g.gain.value = vol;
  s.connect(g).connect(out); s.start(t);
  s.onended = () => g.disconnect();
}
async function decodeFile(file) {
  const ab = await file.arrayBuffer();
  return await ctx.decodeAudioData(ab);
}
// min/max por columna para dibujar ondas; usa salto de muestras en vistas muy largas
function peaks(buf, t0, t1, cols) {
  const d = buf.getChannelData(0), sr = buf.sampleRate, out = new Float32Array(cols * 2);
  const s0 = Math.floor(t0 * sr), s1 = Math.min(d.length, Math.floor(t1 * sr));
  const per = Math.max(1, (s1 - s0) / cols), stride = Math.max(1, Math.floor(per / 600));
  for (let x = 0; x < cols; x++) {
    let mn = 0, mx = 0;
    const a = Math.floor(s0 + x * per), b = Math.min(s1, Math.floor(s0 + (x + 1) * per));
    for (let i = a; i < b; i += stride) { const v = d[i]; if (v < mn) mn = v; if (v > mx) mx = v; }
    out[x * 2] = mn; out[x * 2 + 1] = mx;
  }
  return out;
}
function fitCanvas(cv) {
  const r = cv.getBoundingClientRect();
  const w = Math.max(10, Math.round(r.width * dpr)), h = Math.max(10, Math.round(r.height * dpr));
  if (cv.width !== w || cv.height !== h) { cv.width = w; cv.height = h; return true; }
  return false;
}
function drawPeaks(g, pk, w, h, color) {
  const cols = pk.length / 2, mid = h / 2;
  g.fillStyle = color;
  for (let x = 0; x < cols; x++) {
    const y0 = mid - pk[x * 2 + 1] * mid * 0.95, y1 = mid - pk[x * 2] * mid * 0.95;
    g.fillRect(x, y0, 1, Math.max(1, y1 - y0));
  }
}
const fmt = s => { s = Math.max(0, s); const m = Math.floor(s / 60); return m + ':' + (s % 60).toFixed(1).padStart(4, '0'); };

/* ======================================================================
   DECKS
   ====================================================================== */
function deckHTML(id) {
  return `
  <div class="dhead">
    <h2>Deck ${id}</h2>
    <span class="dtitle">Sin pista: carga un audio</span>
    <button class="btn small dload">Cargar audio</button>
    <input type="file" class="dfile" accept="audio/*,.mp3,.wav,.ogg" hidden>
  </div>
  <canvas class="dwave" title="Clic para saltar a ese punto"></canvas>
  <div class="dbody">
    <div class="platter-wrap"><div class="platter"><div class="grooves"></div><div class="plabel">${id}</div><div class="pmark"></div></div></div>
    <div class="dctl">
      <div class="readout"><span class="dtime mono">0:00.0 / 0:00.0</span><span class="dpitchv mono">+0.0%</span></div>
      <div class="btnrow"><button class="btn dplay">▶ Play</button><button class="btn dbrake">Freno</button></div>
      <div class="btnrow"><button class="btn small dnudge" data-b="-0.08">◀ Frenar</button><button class="btn small dnudge" data-b="0.08">Acelerar ▶</button></div>
      <label>Pitch / Tempo</label><input type="range" class="dpitch" min="-16" max="16" step="0.1" value="0">
      <label>Filtro <small>Low-Pass ◀ ▶ High-Pass</small></label><input type="range" class="dfilt" min="-100" max="100" step="1" value="0">
      <label>Volumen</label><input type="range" class="dvol" min="0" max="1.2" step="0.01" value="0.9">
    </div>
  </div>`;
}

class Deck {
  constructor(id) {
    this.id = id; this.el = $('#deck' + id); this.el.innerHTML = deckHTML(id);
    this.buf = null; this.rev = null; this.pos = 0; this.rate = 0; this.dir = 1; this.src = null; this.last = 0;
    this.playing = false; this.pitch = 1; this.bend = 0; this.grab = false; this.angle = 0; this.vel = 0;
    this.lastMove = 0; this.brake = null; this.pk = null; this.pkW = 0;
    this.platter = this.q('.platter'); this.wave = this.q('.dwave'); this.wg = this.wave.getContext('2d');
    this.bindUI();
  }
  q(s) { return this.el.querySelector(s); }
  get dur() { return this.buf ? this.buf.duration : 0; }
  get target() { return this.pitch + this.bend; }
  init() {
    this.vol = ctx.createGain(); this.vol.gain.value = parseFloat(this.q('.dvol').value);
    this.filter = ctx.createBiquadFilter(); this.filter.type = 'lowpass'; this.filter.frequency.value = 22000; this.filter.Q.value = 0.7;
    this.xf = ctx.createGain();
    this.vol.connect(this.filter); this.filter.connect(this.xf); this.xf.connect(liveBus);
    this.setFilter(parseFloat(this.q('.dfilt').value));
    this.last = ctx.currentTime;
  }
  integrate() {
    const now = ctx.currentTime;
    if (this.rate) this.pos += this.rate * (now - this.last);
    this.last = now;
    this.pos = clamp(this.pos, 0, this.dur);
  }
  stopSrc() {
    if (!this.src) return;
    const { s, g } = this.src, now = ctx.currentTime; this.src = null;
    g.gain.cancelScheduledValues(now); g.gain.setValueAtTime(g.gain.value, now); g.gain.linearRampToValueAtTime(0, now + 0.008);
    try { s.stop(now + 0.012); } catch (e) {}
    setTimeout(() => { try { s.disconnect(); g.disconnect(); } catch (e) {} }, 120);
  }
  // r > 0 avanza, r < 0 retrocede (usa el buffer invertido), |r| ~ 0 = disco quieto
  applyRate(r) {
    if (!ctx || !this.buf) return;
    this.integrate();
    const mag = Math.abs(r), dir = r >= 0 ? 1 : -1;
    const remaining = dir > 0 ? this.dur - this.pos : this.pos;
    if (mag < 0.015 || remaining < 0.01) { this.stopSrc(); this.rate = 0; return; }
    const now = ctx.currentTime;
    if (!this.src || dir !== this.dir) {
      this.stopSrc(); this.dir = dir;
      const s = ctx.createBufferSource(); s.buffer = dir > 0 ? this.buf : this.rev; s.playbackRate.value = mag;
      const g = ctx.createGain(); g.gain.setValueAtTime(0, now); g.gain.linearRampToValueAtTime(1, now + 0.006);
      s.connect(g); g.connect(this.vol);
      s.start(now, dir > 0 ? this.pos : this.dur - this.pos);
      this.src = { s, g };
    } else {
      this.src.s.playbackRate.setTargetAtTime(mag, now, 0.01);
    }
    this.rate = r;
  }
  seek(t) {
    if (!this.buf) return;
    const r = this.rate; this.integrate(); this.stopSrc(); this.rate = 0;
    this.pos = clamp(t, 0, this.dur); this.applyRate(r);
  }
  setFilter(v) {
    if (!this.filter) return;
    const f = this.filter, now = ctx.currentTime;
    if (Math.abs(v) < 2) { f.type = 'lowpass'; f.frequency.setTargetAtTime(22000, now, 0.02); f.Q.value = 0.7; }
    else if (v < 0) { f.type = 'lowpass'; f.frequency.setTargetAtTime(20000 * Math.pow(10, v / 100 * 2.7), now, 0.02); f.Q.value = 4; }
    else { f.type = 'highpass'; f.frequency.setTargetAtTime(20 * Math.pow(10, v / 100 * 2.7), now, 0.02); f.Q.value = 4; }
  }
  togglePlay() {
    if (!this.buf) { status(`Deck ${this.id}: carga un audio primero.`); return; }
    this.brake = null;
    this.playing = !this.playing;
    if (this.playing && this.pos >= this.dur - 0.02) this.pos = 0;
    this.applyRate(this.playing ? this.target : 0);
    this.updPlay();
  }
  updPlay() {
    const b = this.q('.dplay'); b.textContent = this.playing ? '❚❚ Pausa' : '▶ Play'; b.classList.toggle('on', this.playing);
  }
  async load(file) {
    if (!ctx) return;
    status(`Deck ${this.id}: decodificando ${file.name}…`);
    try {
      const buf = await decodeFile(file);
      this.stopSrc(); this.rate = 0; this.playing = false; this.brake = null; this.updPlay();
      this.buf = buf; this.rev = reverseBuffer(buf); this.pos = 0; this.pkW = 0;
      this.q('.dtitle').textContent = file.name;
      status(`Deck ${this.id}: ${file.name} cargado (${fmt(buf.duration)}).`);
    } catch (e) { status(`Deck ${this.id}: no se pudo leer ese archivo. Prueba con MP3, WAV u OGG.`); }
  }
  bindUI() {
    const file = this.q('.dfile');
    this.q('.dload').onclick = () => file.click();
    file.onchange = () => { if (file.files[0]) this.load(file.files[0]); file.value = ''; };
    this.q('.dplay').onclick = () => this.togglePlay();
    this.q('.dbrake').onclick = () => {
      if (!this.playing || !ctx) return;
      this.brake = { t: ctx.currentTime, len: 0.9, from: this.target };
    };
    this.q('.dnudge') && $$(`#deck${this.id} .dnudge`).forEach(b => {
      const on = () => { this.bend = parseFloat(b.dataset.b); if (this.playing && !this.grab) this.applyRate(this.target); };
      const off = () => { this.bend = 0; if (this.playing && !this.grab) this.applyRate(this.target); };
      b.addEventListener('pointerdown', on); b.addEventListener('pointerup', off); b.addEventListener('pointerleave', off);
    });
    const pitch = this.q('.dpitch');
    const setPitch = () => {
      this.pitch = 1 + parseFloat(pitch.value) / 100;
      this.q('.dpitchv').textContent = (pitch.value >= 0 ? '+' : '') + parseFloat(pitch.value).toFixed(1) + '%';
      if (this.playing && !this.grab && !this.brake) this.applyRate(this.target);
    };
    pitch.oninput = setPitch; pitch.ondblclick = () => { pitch.value = 0; setPitch(); };
    const fl = this.q('.dfilt');
    fl.oninput = () => this.setFilter(parseFloat(fl.value));
    fl.ondblclick = () => { fl.value = 0; this.setFilter(0); };
    const vol = this.q('.dvol');
    vol.oninput = () => { if (this.vol) this.vol.gain.setTargetAtTime(parseFloat(vol.value), ctx.currentTime, 0.02); };
    this.wave.addEventListener('pointerdown', e => {
      if (!this.buf) return;
      const r = this.wave.getBoundingClientRect();
      this.seek((e.clientX - r.left) / r.width * this.dur);
    });
    // Scratch: tocar el disco lo detiene; la velocidad angular del arrastre fija la velocidad de reproducción
    const pl = this.platter;
    pl.addEventListener('pointerdown', e => {
      e.preventDefault(); pl.setPointerCapture(e.pointerId);
      const r = pl.getBoundingClientRect(); this.cx = r.left + r.width / 2; this.cy = r.top + r.height / 2;
      this.la = Math.atan2(e.clientY - this.cy, e.clientX - this.cx);
      this.lt = this.lastMove = performance.now(); this.vel = 0; this.grab = true; this.brake = null;
      this.applyRate(0);
    });
    pl.addEventListener('pointermove', e => {
      if (!this.grab) return;
      const a = Math.atan2(e.clientY - this.cy, e.clientX - this.cx);
      let d = a - this.la; if (d > Math.PI) d -= 2 * Math.PI; if (d < -Math.PI) d += 2 * Math.PI;
      const now = performance.now(), dt = Math.max(4, now - this.lt) / 1000;
      this.angle += d;
      const r = clamp((d / (2 * Math.PI)) / dt / RPS, -4, 4);
      this.vel = this.vel * 0.45 + r * 0.55;
      this.applyRate(this.vel);
      this.la = a; this.lt = now; this.lastMove = now;
    });
    const release = () => {
      if (!this.grab) return; this.grab = false;
      this.applyRate(this.playing ? this.target : 0);
    };
    pl.addEventListener('pointerup', release); pl.addEventListener('pointercancel', release);
  }
  tick(dt) {
    if (ctx && this.buf) {
      this.integrate();
      if (this.rate > 0 && this.pos >= this.dur - 0.005) { this.stopSrc(); this.rate = 0; if (!this.grab) { this.playing = false; this.updPlay(); } }
      if (this.rate < 0 && this.pos <= 0.005) { this.stopSrc(); this.rate = 0; }
      if (this.brake) {
        const p = (ctx.currentTime - this.brake.t) / this.brake.len;
        if (p >= 1) { this.brake = null; this.playing = false; this.applyRate(0); this.updPlay(); }
        else this.applyRate(this.brake.from * (1 - p) * (1 - p));
      }
      if (this.grab && performance.now() - this.lastMove > 45) { this.vel *= 0.5; this.applyRate(this.vel); }
    }
    if (!this.grab) this.angle += this.rate * RPS * 2 * Math.PI * dt;
    this.platter.style.transform = `rotate(${this.angle}rad)`;
    this.draw();
  }
  draw() {
    const cv = this.wave, g = this.wg;
    const resized = fitCanvas(cv);
    const w = cv.width, h = cv.height;
    g.clearRect(0, 0, w, h);
    if (!this.buf) {
      g.fillStyle = primary; g.globalAlpha = 0.25; g.fillRect(0, h / 2, w, 1); g.globalAlpha = 1; return;
    }
    if (resized || this.pkW !== w) { this.pk = peaks(this.buf, 0, this.dur, w); this.pkW = w; }
    g.globalAlpha = 0.85; drawPeaks(g, this.pk, w, h, primary); g.globalAlpha = 1;
    const x = this.pos / this.dur * w;
    g.fillStyle = 'rgba(5,5,5,.55)'; g.fillRect(0, 0, x, h);
    g.fillStyle = '#fff'; g.fillRect(x - 1, 0, 2 * dpr, h);
    this.q('.dtime').textContent = fmt(this.pos) + ' / ' + fmt(this.dur);
  }
}
const decks = [new Deck('A'), new Deck('B')];

function applyXfade() {
  if (!ctx) return;
  const x = parseFloat($('#xfade').value), now = ctx.currentTime;
  decks[0].xf.gain.setTargetAtTime(Math.cos(x * Math.PI / 2), now, 0.01);
  decks[1].xf.gain.setTargetAtTime(Math.sin(x * Math.PI / 2), now, 0.01);
}
$('#xfade').addEventListener('input', applyXfade);
$('#xfade').addEventListener('dblclick', () => { $('#xfade').value = 0.5; applyXfade(); });
$('#xA').onclick = () => { $('#xfade').value = 0; applyXfade(); };
$('#xC').onclick = () => { $('#xfade').value = 0.5; applyXfade(); };
$('#xB').onclick = () => { $('#xfade').value = 1; applyXfade(); };
$('#masterVol').addEventListener('input', e => { if (master) master.gain.setTargetAtTime(parseFloat(e.target.value), ctx.currentTime, 0.02); });

/* ======================================================================
   SOUNDPAD
   ====================================================================== */
let padEls = [], pendingPad = -1;
function buildBanks() {
  const wrap = $('#banks'); wrap.innerHTML = '';
  BANKS.forEach((b, i) => {
    const bt = document.createElement('button');
    bt.className = 'btn small' + (i === curBank ? ' on' : ''); bt.textContent = b.name;
    bt.onclick = () => { curBank = i; buildBanks(); buildPads(); };
    wrap.appendChild(bt);
  });
}
function buildPads() {
  const grid = $('#padgrid'); grid.innerHTML = ''; padEls = [];
  BANKS[curBank].pads.forEach((p, i) => {
    const cu = bankCustom[curBank][i];
    const el = document.createElement('div'); el.className = 'pad';
    el.innerHTML = `<span class="k">${PAD_KEYS[i].toUpperCase()}</span>
      <span class="n ${cu ? 'custom' : ''}" title="${cu ? cu.name : p[0]}">${cu ? cu.name : p[0]}</span>
      <span class="tools"><button class="up" title="Reemplazar con tu archivo">⤒</button>${cu ? '<button class="rs" title="Volver al sonido original">↺</button>' : ''}</span>`;
    el.addEventListener('pointerdown', e => { if (e.target.closest('.tools')) return; triggerPad(i); });
    el.querySelector('.up').onclick = e => { e.stopPropagation(); pendingPad = i; $('#padFile').click(); };
    const rs = el.querySelector('.rs');
    if (rs) rs.onclick = e => { e.stopPropagation(); bankCustom[curBank][i] = null; buildPads(); };
    grid.appendChild(el); padEls.push(el);
  });
}
$('#padFile').onchange = async e => {
  const f = e.target.files[0]; e.target.value = '';
  if (!f || pendingPad < 0 || !ctx) return;
  try {
    const buf = await decodeFile(f);
    bankCustom[curBank][pendingPad] = { buf, name: f.name.replace(/\.[^.]+$/, '') };
    buildPads(); status(`Pad ${PAD_KEYS[pendingPad].toUpperCase()}: ${f.name} asignado.`);
  } catch (err) { status('No se pudo leer ese archivo de audio.'); }
};
function flash(el) { if (!el) return; el.classList.remove('hit'); void el.offsetWidth; el.classList.add('hit'); setTimeout(() => el.classList.remove('hit'), 90); }
function triggerPad(i) {
  if (!ctx) return;
  const t = ctx.currentTime + 0.003, cu = bankCustom[curBank][i];
  if (cu) playBuf(cu.buf, padBus, t); else BANKS[curBank].pads[i][1](ctx, padBus, t);
  flash(padEls[i]);
}
$('#padVol').addEventListener('input', e => { if (padBus) padBus.gain.setTargetAtTime(parseFloat(e.target.value), ctx.currentTime, 0.02); });

/* ======================================================================
   LOOPSTATION
   ====================================================================== */
const T = { bpm: 128, bars: 2, running: false, t0: 0, nextBeat: 0, beatIdx: 0, metro: false };
const beatDur = () => 60 / T.bpm, barDur = () => 4 * beatDur(), loopDur = () => T.bars * barDur();
const GENRES = [['', '— base —'], ['rave', 'Rave'], ['techno', 'Techno oscuro (Blade)'], ['cyber', 'Cyberpunk'], ['dub', 'Dubstep']];

const PAT = {
  rave(c, o, t, s, bar) {
    if (s % 4 === 0) V.kick(c, o, t, { f0: 175, f1: 44, d: 0.45, drive: 3, v: 0.95 });
    if (s === 4 || s === 12) V.clap(c, o, t, { v: 0.6 });
    if (s % 4 === 2) V.hat(c, o, t, { d: 0.2, v: 0.4 }); else if (s % 2) V.hat(c, o, t, { d: 0.04, v: 0.2 });
    if ([0, 3, 6, 10, 13].includes(s)) V.stab(c, o, t, { ch: bar % 2 ? [53, 57, 60, 64] : [57, 60, 64, 67], v: 0.16 });
  },
  techno(c, o, t, s, bar) {
    if (s % 4 === 0) { V.kick(c, o, t, { f0: 150, f1: 38, d: 0.6, drive: 5, v: 1 }); V.metal(c, o, t, { f: 50, d: 0.4, v: 0.06, bp: 9000 }); }
    if (s % 4 === 2) { V.hat(c, o, t, { d: 0.18, v: 0.35 }); V.sub(c, o, t, { m: 33, d: 0.18, v: 0.45, drive: 4 }); }
    if (s % 2 === 1) V.hat(c, o, t, { d: 0.03, v: 0.14, hp: 9000 });
    if (s === 4 || s === 12) V.clap(c, o, t, { v: 0.4 });
    if (s === 14 && bar % 2) V.metal(c, o, t, { f: 120, d: 0.25, v: 0.2, bp: 3500 });
    if (s === 10 && bar % 2) V.stab(c, o, t, { ch: [45, 48, 52], v: 0.14, lp: 1200 });
  },
  cyber(c, o, t, s, bar, u) {
    if ([0, 7, 10].includes(s)) V.kick(c, o, t, { f0: 190, f1: 48, d: 0.4, drive: 2 });
    if (s === 4 || s === 12) V.snare(c, o, t, { f: 200, d: 0.22, v: 0.8 });
    if (s % 2 === 0) V.hat(c, o, t, { d: 0.035, v: 0.22 });
    const bl = [33,33,45,33,36,33,43,33,31,31,43,31,34,31,41,38];
    V.bass(c, o, t, { m: bl[s] + (bar % 2 ? -2 : 0), d: u * 0.9, v: 0.32 });
    if (s === 15 && bar % 2) V.glitch(c, o, t, { v: 0.1 });
  },
  dub(c, o, t, s, bar, u) {
    if (s === 0 || s === 10) V.kick(c, o, t, { f0: 160, f1: 40, d: 0.6, drive: 4 });
    if (s === 8) { V.snare(c, o, t, { f: 180, d: 0.35, v: 1 }); V.clap(c, o, t, { v: 0.5 }); }
    if (s % 2 === 0) V.hat(c, o, t, { d: 0.03, v: 0.16 });
    if (s === 0) V.wob(c, o, t, { m: bar % 2 ? 31 : 28, dur: u * 8, rate: 1 / (u * 2), v: 0.38 });
    if (s === 8) V.wob(c, o, t, { m: bar % 2 ? 34 : 28, dur: u * 8, rate: bar % 2 ? 1 / (u * 4 / 3) : 1 / (u * 4), v: 0.38 });
  },
};

// Renderiza una base rítmica a un AudioBuffer exacto del largo del loop; las colas se pliegan al inicio
async function renderBase(genre) {
  const sr = ctx.sampleRate, L = Math.round(loopDur() * sr), tail = Math.round(2 * sr);
  const oc = new OfflineAudioContext(2, L + tail, sr);
  const out = oc.createGain(); out.gain.value = 0.8; out.connect(oc.destination);
  const u = beatDur() / 4;
  for (let bar = 0; bar < T.bars; bar++)
    for (let s = 0; s < 16; s++) PAT[genre](oc, out, (bar * 16 + s) * u, s, bar, u);
  const r = await oc.startRendering();
  const b = ctx.createBuffer(2, L, sr);
  for (let ch = 0; ch < 2; ch++) {
    const src = r.getChannelData(ch), dst = b.getChannelData(ch);
    dst.set(src.subarray(0, L));
    for (let i = 0; i < tail; i++) dst[i % L] += src[L + i];
  }
  return b;
}
async function resampleLoop(buf, rate) {
  const sr = ctx.sampleRate, L = Math.round(loopDur() * sr);
  const oc = new OfflineAudioContext(2, L, sr);
  const s = oc.createBufferSource(); s.buffer = buf; s.playbackRate.value = rate; s.loop = true;
  s.connect(oc.destination); s.start(0);
  return await oc.startRendering();
}

const tracks = [];
function buildTracks() {
  const wrap = $('#tracks');
  for (let i = 0; i < 4; i++) {
    const el = document.createElement('div'); el.className = 'track';
    el.innerHTML = `<span class="tname">L${i + 1}</span><span class="led"></span><div class="tprog"><i></i></div>
      <select class="tbase" aria-label="Base rítmica">${GENRES.map(([v, n]) => `<option value="${v}">${n}</option>`).join('')}</select>
      <button class="btn small trec">Grabar</button>
      <button class="btn small tmute" title="Silenciar">M</button>
      <button class="btn small tclr" title="Borrar pista">✕</button>
      <input type="range" class="tvol" min="0" max="1.3" step="0.01" value="0.9" aria-label="Volumen">`;
    wrap.appendChild(el);
    const tr = { i, el, buf: null, kind: null, genre: '', srcBpm: T.bpm, src: null, gain: null, vol: 0.9, muted: false,
                 armed: false, capturing: false, dubbing: false };
    tracks.push(tr);
    el.querySelector('.trec').onclick = () => onTrackRec(tr);
    el.querySelector('.tmute').onclick = () => { tr.muted = !tr.muted; setTrackGain(tr); refreshTrack(tr); };
    el.querySelector('.tclr').onclick = () => clearTrack(tr);
    el.querySelector('.tvol').oninput = e => { tr.vol = parseFloat(e.target.value); setTrackGain(tr); };
    el.querySelector('.tbase').onchange = e => setBase(tr, e.target.value);
  }
}
function setTrackGain(tr) { if (tr.gain) tr.gain.gain.setTargetAtTime(tr.muted ? 0 : tr.vol, ctx.currentTime, 0.01); }
function refreshTrack(tr) {
  const b = tr.el.querySelector('.trec');
  b.textContent = tr.capturing ? (tr.dubbing ? 'Parar dub' : 'Grabando') : tr.armed ? 'Esperando' : tr.buf ? 'Overdub' : 'Grabar';
  b.classList.toggle('recording', tr.capturing); b.classList.toggle('armed', tr.armed);
  tr.el.querySelector('.tmute').classList.toggle('on', tr.muted);
  tr.el.classList.toggle('muted', tr.muted);
  const led = tr.el.querySelector('.led');
  led.className = 'led' + (tr.capturing ? ' rec' : tr.armed ? ' armed' : (tr.buf && T.running && !tr.muted) ? ' play' : '');
  $('#bars').disabled = tracks.some(t => t.buf);
}
const loopOffset = when => { const L = loopDur(); return (((when - T.t0) % L) + L) % L; };
function startTrack(tr, when) {
  stopTrack(tr);
  if (!T.running || !tr.buf) return;
  when = Math.max(when ?? 0, ctx.currentTime + 0.02);
  const s = ctx.createBufferSource(); s.buffer = tr.buf; s.loop = true;
  s.connect(tr.gain); s.start(when, loopOffset(when) % tr.buf.duration);
  tr.src = s;
}
function stopTrack(tr) {
  if (!tr.src) return;
  const s = tr.src; tr.src = null;
  try { s.stop(); } catch (e) {} setTimeout(() => { try { s.disconnect(); } catch (e) {} }, 50);
}
function startTransport() {
  T.t0 = ctx.currentTime + 0.1; T.nextBeat = T.t0; T.beatIdx = 0; T.running = true;
  tracks.forEach(tr => startTrack(tr, T.t0));
  $('#playT').textContent = '■ Detener'; $('#playT').classList.add('on');
  tracks.forEach(refreshTrack);
}
function stopTransport() {
  T.running = false;
  if (cap) { const c = cap; cap = null; commitCap(c); }
  tracks.forEach(tr => { stopTrack(tr); tr.armed = false; tr.capturing = false; tr.dubbing = false; refreshTrack(tr); });
  $('#playT').textContent = '▶ Iniciar'; $('#playT').classList.remove('on');
}
$('#playT').onclick = () => { if (!ctx) return; T.running ? stopTransport() : startTransport(); };
$('#metroBtn').onclick = () => { T.metro = !T.metro; $('#metroBtn').classList.toggle('on', T.metro); };
$('#bars').onchange = e => {
  if (tracks.some(t => t.buf)) { e.target.value = T.bars; status('Borra las pistas para cambiar el largo del loop.'); return; }
  T.bars = parseInt(e.target.value, 10);
};

async function setBase(tr, genre) {
  if (!ctx) return;
  if (!genre) return;
  if (tr.capturing || tr.armed) { status('Termina la grabación de esa pista antes de cambiar la base.'); return; }
  status('Generando base ' + GENRES.find(g => g[0] === genre)[1] + '…');
  tr.buf = await renderBase(genre); tr.kind = 'base'; tr.genre = genre; tr.srcBpm = T.bpm;
  if (!T.running) startTransport(); else startTrack(tr);
  refreshTrack(tr); status('Base lista en L' + (tr.i + 1) + '.');
}
function clearTrack(tr) {
  if (cap && cap.ti === tr.i) cap = null;
  stopTrack(tr); tr.buf = null; tr.kind = null; tr.genre = ''; tr.armed = tr.capturing = tr.dubbing = false;
  tr.el.querySelector('.tbase').value = ''; refreshTrack(tr);
}

/* ---- Captura sincronizada al compás (ScriptProcessor sobre el bus en vivo) ---- */
let cap = null; const capDone = [];
const newCap = (ti, start, len) => ({ ti, start, len, L: new Float32Array(len), R: new Float32Array(len) });
function onCapture(e) {
  if (!cap) return;
  const ib = e.inputBuffer, inL = ib.getChannelData(0), inR = ib.numberOfChannels > 1 ? ib.getChannelData(1) : inL;
  const N = inL.length, sr = ctx.sampleRate;
  const tIn = (e.playbackTime || ctx.currentTime) - N / sr;
  let c = cap, off = Math.round((tIn - c.start) * sr);
  for (let i = 0; i < N; i++) {
    const j = off + i;
    if (j < 0) continue;
    if (j < c.len) { c.L[j] = inL[i]; c.R[j] = inR[i]; continue; }
    capDone.push(c);
    if (tracks[c.ti].dubbing) { c = cap = newCap(c.ti, c.start + c.len / sr, c.len); off = Math.round((tIn - c.start) * sr); i--; }
    else { cap = null; break; }
  }
  if (capDone.length) setTimeout(flushCaps, 0);
}
function flushCaps() { while (capDone.length) commitCap(capDone.shift()); }
function commitCap(c) {
  const tr = tracks[c.ti], sr = ctx.sampleRate, L = c.len;
  const phase = Math.round(loopOffset(c.start) * sr) % L;
  const nb = ctx.createBuffer(2, L, sr);
  const old = tr.buf && tr.buf.length === L ? tr.buf : null;
  for (let ch = 0; ch < 2; ch++) {
    const dst = nb.getChannelData(ch), src = ch ? c.R : c.L;
    if (old) dst.set(old.getChannelData(ch));
    for (let j = 0; j < L; j++) dst[(j + phase) % L] += src[j];
  }
  tr.buf = nb; tr.kind = 'rec'; tr.srcBpm = T.bpm; tr.el.querySelector('.tbase').value = '';
  tr.capturing = !!(cap && cap.ti === tr.i);
  if (!tr.capturing) tr.dubbing = false;
  startTrack(tr); refreshTrack(tr);
}
function onTrackRec(tr) {
  if (!ctx) return;
  if (tr.capturing) {                       // detener (overdub o primera toma)
    tr.dubbing = false; tr.capturing = false;
    if (cap && cap.ti === tr.i) { const c = cap; cap = null; commitCap(c); }
    refreshTrack(tr); return;
  }
  if (tr.armed) { tr.armed = false; refreshTrack(tr); return; }
  const busy = tracks.find(t => t !== tr && (t.armed || t.capturing));
  if (busy) { status(`Termina primero la grabación de L${busy.i + 1}.`); return; }
  tr.armed = true; tr.wantDub = !!tr.buf;
  if (!T.running) startTransport();
  status(`L${tr.i + 1}: entra al próximo compás. Toca pads, sampler o decks.`);
  refreshTrack(tr);
}

/* ---- Cambio de BPM: las bases se regeneran, las capas grabadas se re-muestrean ---- */
let bpmTimer = null;
function setBpm(v) {
  v = clamp(Math.round(v) || 128, 120, 150);
  $('#bpmR').value = v; $('#bpmN').value = v;
  clearTimeout(bpmTimer);
  bpmTimer = setTimeout(() => applyBpm(v), 300);
}
async function applyBpm(v) {
  if (v === T.bpm) return;
  T.bpm = v;
  if (!ctx) return;
  if (cap) cap = null;
  tracks.forEach(t => { t.armed = t.capturing = t.dubbing = false; });
  for (const tr of tracks) {
    if (!tr.buf) continue;
    if (tr.kind === 'base') tr.buf = await renderBase(tr.genre);
    else tr.buf = await resampleLoop(tr.buf, v / tr.srcBpm);
    tr.srcBpm = v;
  }
  if (T.running) { tracks.forEach(stopTrack); startTransport(); }
  tracks.forEach(refreshTrack);
  status(`Tempo: ${v} BPM.`);
}
$('#bpmR').addEventListener('input', e => setBpm(parseFloat(e.target.value)));
$('#bpmN').addEventListener('change', e => setBpm(parseFloat(e.target.value)));

/* ---- Reloj: metrónomo y arranque de capturas en cada compás ---- */
function scheduler() {
  if (!ctx || !T.running) return;
  while (T.nextBeat < ctx.currentTime + 0.12) {
    const t = T.nextBeat, b = T.beatIdx;
    if (T.metro) {
      const o = ctx.createOscillator(), g = ctx.createGain();
      o.frequency.value = b % 4 === 0 ? 1600 : 1000;
      g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(0.6, t + 0.002); g.gain.exponentialRampToValueAtTime(0.0001, t + 0.05);
      o.connect(g).connect(metroBus); o.start(t); o.stop(t + 0.06);
    }
    if (b % 4 === 0 && !cap) {
      const tr = tracks.find(x => x.armed);
      if (tr) {
        tr.armed = false; tr.capturing = true; tr.dubbing = !!tr.wantDub;
        cap = newCap(tr.i, t, Math.round(loopDur() * ctx.sampleRate));
        setTimeout(() => refreshTrack(tr), Math.max(0, (t - ctx.currentTime) * 1000));
      }
    }
    T.nextBeat += beatDur(); T.beatIdx++;
  }
}

/* ======================================================================
   MASTER RECORDER (MediaRecorder → decodificación → WAV / MP3)
   ====================================================================== */
let mr = null, mrChunks = [], recT0 = 0, lastRec = null, wavURL = null;
function recToggle() {
  if (!ctx) return;
  if (mr && mr.state === 'recording') { mr.stop(); return; }
  if (typeof MediaRecorder === 'undefined') { status('Este navegador no permite grabar audio.'); return; }
  mrChunks = [];
  const mime = ['audio/webm;codecs=opus', 'audio/webm', 'audio/ogg;codecs=opus', 'audio/mp4'].find(m => MediaRecorder.isTypeSupported(m)) || '';
  mr = new MediaRecorder(recDest.stream, mime ? { mimeType: mime, audioBitsPerSecond: 256000 } : undefined);
  mr.ondataavailable = e => { if (e.data && e.data.size) mrChunks.push(e.data); };
  mr.onstop = onRecStop;
  mr.start(250); recT0 = performance.now();
  $('#recBtn').classList.add('recording'); $('#recBtn .lab').textContent = 'Detener';
  status('Grabando la salida master…');
}
async function onRecStop() {
  $('#recBtn').classList.remove('recording'); $('#recBtn .lab').textContent = 'Grabar';
  const blob = new Blob(mrChunks, { type: mr.mimeType || 'audio/webm' });
  status('Procesando la grabación…');
  const stamp = new Date().toISOString().slice(0, 16).replace(/[:T]/g, '-');
  try {
    const buf = await ctx.decodeAudioData(await blob.arrayBuffer());
    lastRec = buf;
    if (wavURL) URL.revokeObjectURL(wavURL);
    wavURL = URL.createObjectURL(encodeWAV(buf));
    $('#recPreview').src = wavURL;
    $('#dlWav').href = wavURL; $('#dlWav').download = `tron-session-${stamp}.wav`; $('#dlWav').textContent = 'Descargar WAV';
    $('#dlMp3').classList.remove('hidden');
    status(`Grabación lista: ${fmt(buf.duration)}.`);
  } catch (e) {
    // Si el navegador no puede decodificar su propio formato, se ofrece el archivo original
    const url = URL.createObjectURL(blob), ext = (blob.type.split('/')[1] || 'webm').split(';')[0];
    $('#recPreview').src = url; $('#dlWav').href = url; $('#dlWav').download = `tron-session-${stamp}.${ext}`;
    $('#dlWav').textContent = 'Descargar ' + ext.toUpperCase(); $('#dlMp3').classList.add('hidden');
    status('Grabación lista en formato ' + ext.toUpperCase() + '.');
  }
  $('#recOut').classList.remove('hidden');
}
function encodeWAV(buf) {
  const ch = Math.min(2, buf.numberOfChannels), sr = buf.sampleRate, n = buf.length;
  const L = buf.getChannelData(0), R = ch > 1 ? buf.getChannelData(1) : L;
  const ab = new ArrayBuffer(44 + n * 4), v = new DataView(ab);
  const ws = (o, s) => { for (let i = 0; i < s.length; i++) v.setUint8(o + i, s.charCodeAt(i)); };
  ws(0, 'RIFF'); v.setUint32(4, 36 + n * 4, true); ws(8, 'WAVE'); ws(12, 'fmt ');
  v.setUint32(16, 16, true); v.setUint16(20, 1, true); v.setUint16(22, 2, true); v.setUint32(24, sr, true);
  v.setUint32(28, sr * 4, true); v.setUint16(32, 4, true); v.setUint16(34, 16, true); ws(36, 'data'); v.setUint32(40, n * 4, true);
  let o = 44;
  for (let i = 0; i < n; i++) {
    v.setInt16(o, clamp(L[i], -1, 1) * 0x7fff, true); v.setInt16(o + 2, clamp(R[i], -1, 1) * 0x7fff, true); o += 4;
  }
  return new Blob([ab], { type: 'audio/wav' });
}
async function exportMP3() {
  if (!lastRec) return;
  if (typeof lamejs === 'undefined') { status('El codificador MP3 no cargó (sin conexión). Usa la descarga WAV.'); return; }
  const btn = $('#dlMp3'); btn.disabled = true;
  const sr = lastRec.sampleRate, n = lastRec.length;
  const L = lastRec.getChannelData(0), R = lastRec.numberOfChannels > 1 ? lastRec.getChannelData(1) : L;
  const enc = new lamejs.Mp3Encoder(2, sr, 192), out = [], blk = 1152;
  const toI16 = (a, s, e) => { const r = new Int16Array(e - s); for (let i = s; i < e; i++) r[i - s] = clamp(a[i], -1, 1) * 0x7fff; return r; };
  for (let i = 0; i < n; i += blk) {
    const e = Math.min(n, i + blk);
    const m = enc.encodeBuffer(toI16(L, i, e), toI16(R, i, e)); if (m.length) out.push(m);
    if ((i / blk) % 300 === 0) { btn.textContent = `MP3 ${Math.round(i / n * 100)}%`; await new Promise(r => setTimeout(r, 0)); }
  }
  const fin = enc.flush(); if (fin.length) out.push(fin);
  const url = URL.createObjectURL(new Blob(out, { type: 'audio/mpeg' }));
  const a = document.createElement('a'); a.href = url; a.download = $('#dlWav').download.replace(/\.\w+$/, '.mp3');
  document.body.appendChild(a); a.click(); a.remove();
  btn.textContent = 'Descargar MP3'; btn.disabled = false; status('MP3 exportado.');
}
$('#recBtn').onclick = recToggle;
$('#dlMp3').onclick = exportMP3;

/* ======================================================================
   SAMPLER CHOP & SLICE
   ====================================================================== */
const S = { buf: null, name: '', markers: [], v0: 0, v1: 1, pk: null, pkKey: '', voices: [], prev: null,
            mode: 'oneshot', choke: true, pitch: 0, drag: -1 };
const smpCv = $('#smpWave'), smpG = smpCv.getContext('2d');
let smpEls = [];
function buildSmpPads() {
  const grid = $('#smpgrid'); grid.innerHTML = ''; smpEls = [];
  SMP_KEYS.forEach((k, i) => {
    const el = document.createElement('div'); el.className = 'spad empty';
    el.innerHTML = `<span class="k">${k.toUpperCase()}</span><span class="n">Corte ${i + 1}</span>`;
    el.addEventListener('pointerdown', e => { e.preventDefault(); el.setPointerCapture(e.pointerId); smpDown(i); });
    el.addEventListener('pointerup', () => smpUp(i));
    el.addEventListener('pointercancel', () => smpUp(i));
    grid.appendChild(el); smpEls.push(el);
  });
}
function slices() {
  if (!S.buf) return [];
  const m = [...S.markers].sort((a, b) => a - b);
  return m.map((t, i) => [t, i + 1 < m.length ? m[i + 1] : S.buf.duration]).slice(0, 8);
}
function refreshSmpPads() {
  const sl = slices();
  smpEls.forEach((el, i) => {
    el.classList.toggle('empty', !sl[i]);
    el.querySelector('.n').textContent = sl[i] ? `${fmt(sl[i][0])}  (${(sl[i][1] - sl[i][0]).toFixed(2)} s)` : `Corte ${i + 1}`;
  });
}
function setView() {
  if (!S.buf) return;
  const z = Math.pow(2, parseFloat($('#smpZoom').value) * 1.0), d = S.buf.duration, span = d / z;
  S.v0 = parseFloat($('#smpPos').value) * (d - span); S.v1 = S.v0 + span;
}
$('#smpZoom').oninput = setView; $('#smpPos').oninput = setView;
$('#smpLoad').onclick = () => $('#smpFile').click();
$('#smpFile').onchange = async e => {
  const f = e.target.files[0]; e.target.value = '';
  if (!f || !ctx) return;
  status('Sampler: decodificando ' + f.name + '…');
  try {
    S.buf = await decodeFile(f); S.name = f.name; S.markers = []; stopPreview();
    $('#smpZoom').value = 0; $('#smpPos').value = 0; setView();
    $('#smpName').textContent = `${f.name} (${fmt(S.buf.duration)})`;
    refreshSmpPads(); status('Sampler listo: marca los cortes sobre la onda.');
  } catch (err) { status('Sampler: no se pudo leer ese archivo.'); }
};
function addMarker(t) {
  if (!S.buf) return;
  t = clamp(t, 0, S.buf.duration - 0.01);
  if (S.markers.some(m => Math.abs(m - t) < 0.02)) return;
  if (S.markers.length >= 16) { status('Máximo 16 cortes.'); return; }
  S.markers.push(t); S.markers.sort((a, b) => a - b); refreshSmpPads();
}
const xToT = x => S.v0 + x / smpCv.getBoundingClientRect().width * (S.v1 - S.v0);
const tToPx = (t, w) => (t - S.v0) / (S.v1 - S.v0) * w;
function nearestMarker(px, maxPx) {
  const w = smpCv.getBoundingClientRect().width; let best = -1, bd = maxPx;
  S.markers.forEach((m, i) => { const d = Math.abs(tToPx(m, w) - px); if (d < bd) { bd = d; best = i; } });
  return best;
}
smpCv.addEventListener('contextmenu', e => e.preventDefault());
smpCv.addEventListener('pointerdown', e => {
  if (!S.buf) return;
  const x = e.clientX - smpCv.getBoundingClientRect().left;
  if (e.button === 2 || e.shiftKey) {
    const i = nearestMarker(x, 14); if (i >= 0) { S.markers.splice(i, 1); refreshSmpPads(); } return;
  }
  const i = nearestMarker(x, 7);
  if (i >= 0) { S.drag = i; smpCv.setPointerCapture(e.pointerId); return; }
  addMarker(xToT(x));
});
smpCv.addEventListener('pointermove', e => {
  if (S.drag < 0) return;
  const x = e.clientX - smpCv.getBoundingClientRect().left;
  S.markers[S.drag] = clamp(xToT(x), 0, S.buf.duration - 0.01);
});
smpCv.addEventListener('pointerup', () => {
  if (S.drag < 0) return; S.drag = -1; S.markers.sort((a, b) => a - b); refreshSmpPads();
});
$('#smpAuto').onclick = () => {
  if (!S.buf) return;
  S.markers = []; const span = S.v1 - S.v0;
  for (let i = 0; i < 8; i++) S.markers.push(S.v0 + i * span / 8);
  refreshSmpPads();
};
$('#smpOnset').onclick = () => {
  if (!S.buf) return;
  const d = S.buf.getChannelData(0), sr = S.buf.sampleRate, hop = 512;
  const a = Math.floor(S.v0 * sr), b = Math.floor(S.v1 * sr), E = [];
  for (let i = a; i + hop < b; i += hop) { let s = 0; for (let j = 0; j < hop; j++) { const x = d[i + j]; s += x * x; } E.push(Math.sqrt(s / hop)); }
  const F = E.map((e, i) => Math.max(0, e - (E[i - 1] || 0)));
  const cand = [];
  for (let i = 1; i < F.length - 1; i++) if (F[i] > F[i - 1] && F[i] >= F[i + 1] && F[i] > 0.005) cand.push([F[i], i]);
  cand.sort((x, y) => y[0] - x[0]);
  const gap = Math.round(0.12 * sr / hop), pick = [];
  for (const [, i] of cand) { if (pick.every(p => Math.abs(p - i) > gap)) pick.push(i); if (pick.length >= 8) break; }
  if (!pick.length) { status('No se encontraron golpes claros en la zona visible.'); return; }
  S.markers = pick.map(i => S.v0 + i * hop / sr).sort((x, y) => x - y);
  refreshSmpPads(); status(`${S.markers.length} golpes detectados.`);
};
$('#smpClear').onclick = () => { S.markers = []; refreshSmpPads(); };
$('#smpMode').onchange = e => { S.mode = e.target.value; };
$('#smpChoke').onclick = () => { S.choke = !S.choke; $('#smpChoke').classList.toggle('on', S.choke); };
$('#smpPitch').oninput = e => { S.pitch = parseInt(e.target.value, 10); $('#smpPitchV').textContent = (S.pitch > 0 ? '+' : '') + S.pitch + ' st'; };
$('#smpVol').oninput = e => { if (smpBus) smpBus.gain.setTargetAtTime(parseFloat(e.target.value), ctx.currentTime, 0.02); };

function stopVoice(v) {
  const now = ctx.currentTime;
  v.g.gain.cancelScheduledValues(now); v.g.gain.setValueAtTime(v.g.gain.value, now); v.g.gain.linearRampToValueAtTime(0, now + 0.012);
  try { v.src.stop(now + 0.02); } catch (e) {}
}
function smpDown(i) {
  if (!ctx || !S.buf) return;
  const sl = slices()[i];
  if (!sl) { flash(smpEls[i]); return; }
  if (S.choke) S.voices.forEach(stopVoice);
  const [s0, s1] = sl, rate = Math.pow(2, S.pitch / 12), now = ctx.currentTime + 0.002, len = s1 - s0;
  const src = ctx.createBufferSource(); src.buffer = S.buf; src.playbackRate.value = rate;
  const g = ctx.createGain(); g.gain.setValueAtTime(0, now); g.gain.linearRampToValueAtTime(1, now + 0.004);
  src.connect(g).connect(smpBus);
  const loop = S.mode === 'loop';
  if (loop) { src.loop = true; src.loopStart = s0; src.loopEnd = s1; src.start(now, s0); }
  else {
    src.start(now, s0, len);
    const end = now + len / rate; g.gain.setValueAtTime(1, Math.max(now + 0.005, end - 0.008)); g.gain.linearRampToValueAtTime(0, end);
  }
  const v = { src, g, i, s0, s1, t: now, rate, loop };
  S.voices.push(v);
  src.onended = () => { S.voices = S.voices.filter(x => x !== v); g.disconnect(); if (!S.voices.some(x => x.i === i)) smpEls[i].classList.remove('held'); };
  smpEls[i].classList.add('held');
  if (S.mode === 'oneshot') setTimeout(() => { if (!S.voices.some(x => x.i === i)) smpEls[i].classList.remove('held'); }, 120);
}
function smpUp(i) {
  if (!ctx) return;
  if (S.mode !== 'oneshot') S.voices.filter(v => v.i === i).forEach(stopVoice);
  if (S.mode === 'oneshot') setTimeout(() => smpEls[i].classList.remove('held'), 80); else smpEls[i].classList.remove('held');
}
function stopPreview() {
  if (S.prev) { try { S.prev.src.stop(); } catch (e) {} S.prev = null; }
  $('#smpPlay').textContent = '▶ Escuchar'; $('#smpPlay').classList.remove('on');
}
$('#smpPlay').onclick = () => {
  if (!ctx || !S.buf) return;
  if (S.prev) { stopPreview(); return; }
  const src = ctx.createBufferSource(); src.buffer = S.buf; src.connect(smpBus);
  const from = S.v0, now = ctx.currentTime;
  src.start(now, from); S.prev = { src, from, t: now };
  src.onended = () => { if (S.prev && S.prev.src === src) stopPreview(); };
  $('#smpPlay').textContent = '■ Parar'; $('#smpPlay').classList.add('on');
};
const markFromPreview = () => { if (S.prev) addMarker(S.prev.from + (ctx.currentTime - S.prev.t)); else status('Pulsa "Escuchar" y marca los cortes al vuelo con M.'); };
$('#smpMark').onclick = markFromPreview;

function drawSampler() {
  const resized = fitCanvas(smpCv), w = smpCv.width, h = smpCv.height, g = smpG;
  g.clearRect(0, 0, w, h);
  g.strokeStyle = primary; g.globalAlpha = 0.08; g.lineWidth = 1;
  for (let x = 0; x < w; x += 40 * dpr) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, h); g.stroke(); }
  g.globalAlpha = 1;
  if (!S.buf) {
    g.fillStyle = primary; g.globalAlpha = 0.5; g.font = `${13 * dpr}px Rajdhani, sans-serif`; g.textAlign = 'center';
    g.fillText('Carga una canción para ver su forma de onda', w / 2, h / 2); g.globalAlpha = 1; g.textAlign = 'left'; return;
  }
  const key = `${w}|${S.v0.toFixed(4)}|${S.v1.toFixed(4)}`;
  if (resized || key !== S.pkKey) { S.pk = peaks(S.buf, S.v0, S.v1, w); S.pkKey = key; }
  // regiones de corte
  slices().forEach(([a, b], i) => {
    const x0 = tToPx(a, w), x1 = tToPx(b, w);
    if (x1 < 0 || x0 > w) return;
    g.fillStyle = primary; g.globalAlpha = i % 2 ? 0.07 : 0.14; g.fillRect(x0, 0, x1 - x0, h);
    g.globalAlpha = 1; g.font = `700 ${11 * dpr}px Orbitron, sans-serif`; g.fillText(SMP_KEYS[i].toUpperCase(), x0 + 5 * dpr, 14 * dpr);
  });
  drawPeaks(g, S.pk, w, h, primary);
  // marcadores
  S.markers.forEach(m => {
    const x = tToPx(m, w); if (x < 0 || x > w) return;
    g.fillStyle = '#fff'; g.fillRect(x - dpr / 2, 0, dpr, h);
    g.beginPath(); g.moveTo(x - 5 * dpr, h); g.lineTo(x + 5 * dpr, h); g.lineTo(x, h - 8 * dpr); g.fill();
  });
  // cabezales
  const now = ctx ? ctx.currentTime : 0;
  const head = t => { const x = tToPx(t, w); if (x >= 0 && x <= w) { g.fillStyle = '#fff'; g.shadowColor = primary; g.shadowBlur = 10; g.fillRect(x - dpr, 0, 2 * dpr, h); g.shadowBlur = 0; } };
  S.voices.forEach(v => {
    const el = (now - v.t) * v.rate, len = v.s1 - v.s0;
    if (el >= 0) head(v.loop ? v.s0 + (el % len) : v.s0 + el);
  });
  if (S.prev) head(S.prev.from + (now - S.prev.t));
  // vista general mínima
  g.fillStyle = primary; g.globalAlpha = 0.4;
  g.fillRect(S.v0 / S.buf.duration * w, h - 3 * dpr, Math.max(2, (S.v1 - S.v0) / S.buf.duration * w), 3 * dpr);
  g.globalAlpha = 1;
}

/* ======================================================================
   TECLADO
   ====================================================================== */
document.addEventListener('keydown', e => {
  const tg = e.target;
  if ((tg.tagName === 'INPUT' && tg.type !== 'range') || tg.tagName === 'SELECT' || e.ctrlKey || e.metaKey || e.altKey) return;
  if (e.repeat) { if (PAD_KEYS.includes(e.key.toLowerCase()) || SMP_KEYS.includes(e.key.toLowerCase())) e.preventDefault(); return; }
  const k = e.key.toLowerCase();
  let i = PAD_KEYS.indexOf(k);
  if (i >= 0) { e.preventDefault(); triggerPad(i); return; }
  i = SMP_KEYS.indexOf(k);
  if (i >= 0) { e.preventDefault(); smpDown(i); return; }
  if (k === 'm') { e.preventDefault(); markFromPreview(); }
});
document.addEventListener('keyup', e => {
  const i = SMP_KEYS.indexOf(e.key.toLowerCase());
  if (i >= 0) smpUp(i);
});

/* ======================================================================
   VISUALES GLOBALES
   ====================================================================== */
const scope = $('#scope'), sg = scope.getContext('2d'), vu = $('#vu'), vg = vu.getContext('2d');
let tdata = null, vuLevel = 0;
function drawMeters() {
  fitCanvas(scope); fitCanvas(vu);
  const w = scope.width, h = scope.height;
  sg.clearRect(0, 0, w, h);
  sg.strokeStyle = primary; sg.globalAlpha = 0.15; sg.beginPath(); sg.moveTo(0, h / 2); sg.lineTo(w, h / 2); sg.stroke(); sg.globalAlpha = 1;
  let rms = 0;
  if (analyser) {
    if (!tdata) tdata = new Float32Array(analyser.fftSize);
    analyser.getFloatTimeDomainData(tdata);
    sg.lineWidth = 1.5 * dpr; sg.shadowColor = primary; sg.shadowBlur = 8; sg.beginPath();
    for (let i = 0; i < tdata.length; i++) {
      const x = i / tdata.length * w, y = h / 2 - tdata[i] * h * 0.45;
      i ? sg.lineTo(x, y) : sg.moveTo(x, y); rms += tdata[i] * tdata[i];
    }
    sg.stroke(); sg.shadowBlur = 0;
    rms = Math.sqrt(rms / tdata.length);
  }
  vuLevel = Math.max(rms * 2.6, vuLevel * 0.9);
  const vw = vu.width, vh = vu.height, segs = 20;
  vg.clearRect(0, 0, vw, vh);
  for (let s = 0; s < segs; s++) {
    const on = s / segs < vuLevel;
    vg.fillStyle = s > segs * 0.85 ? '#ff2a2a' : primary; vg.globalAlpha = on ? 1 : 0.12;
    vg.fillRect(s * vw / segs + 1, 3, vw / segs - 2, vh - 6);
  }
  vg.globalAlpha = 1;
}
function drawTransport() {
  const leds = $$('#beats i');
  if (ctx && T.running && ctx.currentTime >= T.t0) {
    const el = ctx.currentTime - T.t0, beat = Math.floor(el / beatDur()), b4 = beat % 4;
    leds.forEach((l, i) => { l.classList.toggle('on', i === b4); l.classList.toggle('down', i === 0); });
    const L = loopDur(), ph = (el % L) / L;
    $('#barInfo').textContent = `Compás ${Math.floor(el / barDur()) % T.bars + 1}/${T.bars}  Loop ${L.toFixed(2)} s`;
    tracks.forEach(tr => { tr.el.querySelector('.tprog i').style.width = (tr.buf ? ph * 100 : 0) + '%'; });
  } else {
    leds.forEach(l => l.classList.remove('on'));
    $('#barInfo').textContent = `Loop ${loopDur().toFixed(2)} s`;
    tracks.forEach(tr => { tr.el.querySelector('.tprog i').style.width = '0%'; });
  }
  if (mr && mr.state === 'recording') {
    const s = (performance.now() - recT0) / 1000, m = Math.floor(s / 60);
    $('#recTime').textContent = String(m).padStart(2, '0') + ':' + (s % 60).toFixed(1).padStart(4, '0');
  }
}
let lastFrame = performance.now(), ledTick = 0;
function frame(now) {
  const dt = Math.min(0.1, (now - lastFrame) / 1000); lastFrame = now;
  primary = getComputedStyle(document.body).getPropertyValue('--neon-primary').trim() || '#FFE600';
  decks.forEach(d => d.tick(dt));
  drawMeters(); drawSampler(); drawTransport();
  if (++ledTick % 15 === 0) tracks.forEach(refreshTrack);
  requestAnimationFrame(frame);
}

/* ======================================================================
   ARRANQUE
   ====================================================================== */
async function initAudio() {
  ctx = new (window.AudioContext || window.webkitAudioContext)({ latencyHint: 'interactive' });
  master = ctx.createGain(); master.gain.value = parseFloat($('#masterVol').value);
  limiter = ctx.createDynamicsCompressor();
  limiter.threshold.value = -3; limiter.knee.value = 0; limiter.ratio.value = 20; limiter.attack.value = 0.002; limiter.release.value = 0.12;
  analyser = ctx.createAnalyser(); analyser.fftSize = 2048;
  recDest = ctx.createMediaStreamDestination();
  master.connect(limiter); limiter.connect(analyser); analyser.connect(ctx.destination); limiter.connect(recDest);

  liveBus = ctx.createGain(); liveBus.connect(master);          // decks + pads + sampler (lo que se puede grabar en loops)
  loopBus = ctx.createGain(); loopBus.connect(master);          // loops (no vuelven a la captura: sin realimentación)
  padBus = ctx.createGain(); padBus.gain.value = parseFloat($('#padVol').value); padBus.connect(liveBus);
  smpBus = ctx.createGain(); smpBus.gain.value = parseFloat($('#smpVol').value); smpBus.connect(liveBus);
  metroBus = ctx.createGain(); metroBus.gain.value = 0.35; metroBus.connect(ctx.destination); // el clic no se graba

  capNode = ctx.createScriptProcessor(2048, 2, 2);
  const sink = ctx.createGain(); sink.gain.value = 0;
  liveBus.connect(capNode); capNode.connect(sink); sink.connect(ctx.destination);
  capNode.onaudioprocess = onCapture;

  decks.forEach(d => d.init());
  tracks.forEach(tr => { tr.gain = ctx.createGain(); tr.gain.connect(loopBus); setTrackGain(tr); });
  applyXfade();
  setInterval(scheduler, 25);
  await ctx.resume();
}

buildBanks(); buildPads(); buildTracks(); buildSmpPads(); tracks.forEach(refreshTrack);
requestAnimationFrame(frame);
$('#powerBtn').onclick = async () => {
  try {
    await initAudio();
    $('#boot').classList.add('hidden');
    status('Estación encendida. Toca los pads o carga audio en los decks.');
    window.focus();
  } catch (e) {
    $('#powerBtn').textContent = 'Error al iniciar audio';
    console.error(e);
  }
};
})();
</script>
</body>
</html>
"""

components.html(HTML, height=1400, scrolling=True)
