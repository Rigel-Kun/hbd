import json

import streamlit as st
import streamlit.components.v1 as components

# =====================================================================
#  EDIT THIS PART
# =====================================================================
HER_NAME = "Ally"          
YOUR_NAME = "Your Star"    


MEMORIES = [
    {"title": "Our first interaction", "text": "The first time we talked was about music sa server ng Quad. We were talking about Keshi and nag recommend ako Malcolm Todd songs. Chase Atlantic pala favorite mo, ahhhhh. W taste."},
    {"title": "Our song", "text": "This one song na ikaw talaga naaalala ko when I hear it, Na Para Bang by Mariah Deborah. I thought it was like just one of those songs na it's fine, I guess, but it grew on me because of you."},
    {"title": "The apartment we won't share", "text": "I remember us planning to live together, adopt a dog, and just be happy together. I know it won't happen, but I still want to say that I love you and I will always love you."},
    {"title": "Your personal alarm clock and timer", "text": "That time na sabi mo mag set ako time for the pressure cooker, and I did, but the apps were bugging, like IG, so di ko agad nasabi. HAHAHHAHA, my bad, baby. I also remind you of your school schedules tas other important documents na need isubmit or gawin. Ano? Pwede na ba maging AI assistant? Kidding!!"},
    {"title": "Your laugh", "text": "Whenever you laugh when I make jokes, it makes me so, so happy. I love hearing you laugh. That's why I keep making jokes, even if you call them corny, haha."},
    {"title": "What I wish you", "text": "I hope that you will be happy always. I pray that you'll get through all your problems that I can't help you with. I hope you pass your exams, defend your thesis, and finally graduate. I will always be proud of you, baby love, and I will be always supporting you."},
]

FINAL_MESSAGES = [
    "No pressure to reply. I just wanted you to have something nice for your birthday.",
    "Oh, and regarding my jokes sa server, like makulit ka, that's why we called, I actually valued our time together, and I enjoyed every moment of it.",
    "I just made those jokes to hide the fact that I'm still not fine and what we had ended.",
    "Oh, and regarding me, I guess you say na I got cold?? I was just affected nung sinabi mo na yung relationship natin is not like katulad senyo ni Jela? I forgot the spelling, but I was hurt, and I felt like I was not enough for you, and you were right naman, wala naman tayo e. I was actually planning to court you on your birthday, but heyyy, happy birthday, I guess... and yes i do miss you alot, everytime and i would like to apologize for everything that ive done",
    "This would be my last gift to you. I just want you to be happy, and even though it hurts, I won't bother you anymore cuz I'm sure you are annoyed at me na. I hope you have a great birthday, my baby love, and I hope you find someone who will love you more than I do and will treat you better than I did. I love you, Ally. Happy birthday.",
]


YOUTUBE_VIDEO_ID = "2VgO27zxBh0"
MUSIC_CREDIT = "Music: Happy Birthday (Sad Piano Version) by Myuu"
LOOP_SECONDS = 37   
# =====================================================================

st.set_page_config(page_title=f"Happy Birthday, {HER_NAME}", page_icon="🎂", layout="centered")

st.markdown(
    """
    <style>
      #MainMenu, header, footer {visibility: hidden;}
      .block-container {padding: 0 !important; max-width: 100% !important;}
      .stApp {background: #07081a;}
      iframe {border: none; width: 100% !important; height: 100vh !important; height: 100dvh !important;}
      [data-testid="stVerticalBlock"] {gap: 0 !important;}
    </style>
    """,
    unsafe_allow_html=True,
)

PAGE = r"""
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1">
<link href="https://fonts.googleapis.com/css2?family=Dancing+Script:wght@500;700&family=Playfair+Display:ital,wght@0,500;1,400&display=swap" rel="stylesheet" media="print" onload="this.media='all'">
<style>
  :root { --pink:#ffb3d1; --gold:#ffe29a; --ink:#f7ecff; }
  * { box-sizing:border-box; -webkit-tap-highlight-color:transparent; }
  html, body { margin:0; height:100%; overflow:hidden; color:var(--ink); touch-action:manipulation;
    font-family:'Playfair Display', Georgia, serif;
    background:radial-gradient(ellipse at 50% 110%, #3a1f5e 0%, #0e1030 55%, #07081a 100%); }
  #sky { position:absolute; inset:0; width:100%; height:100%; }

  .scene { position:absolute; inset:0; display:flex; flex-direction:column; align-items:center;
    justify-content:center; text-align:center; padding:16px; opacity:0; pointer-events:none;
    transition:opacity 1s ease; z-index:2; perspective:900px; }
  .scene.active { opacity:1; pointer-events:auto; }

  .script { font-family:'Dancing Script','Segoe Script','Brush Script MT',cursive; }
  .hint { font-size:15px; letter-spacing:2px; opacity:.8; margin-top:26px; animation:pulse 2s ease-in-out infinite; }
  @keyframes pulse { 0%,100%{opacity:.35} 50%{opacity:.95} }
  .btn { margin-top:16px; background:rgba(255,255,255,.08); border:1px solid rgba(255,255,255,.35); color:var(--ink);
    padding:10px 22px; border-radius:999px; cursor:pointer; font-family:inherit; font-size:15px;
    backdrop-filter:blur(6px); transition:all .25s; }
  .btn:hover { background:rgba(255,179,209,.25); transform:translateY(-2px); }

  /* ---------------- 3D cake ---------------- */
  #cakewrap { perspective:800px; }
  #cake3d { position:relative; width:200px; height:260px; transform-style:preserve-3d; cursor:pointer;
    transition:transform .08s linear; }
  #cake3d.spin { animation:spinaway 2.2s cubic-bezier(.6,0,.3,1) forwards; }
  @keyframes spinaway { 0%{transform:rotateY(0) translateZ(0)} 60%{transform:rotateY(360deg) translateZ(120px)}
    100%{transform:rotateY(540deg) translateZ(-500px) translateY(-60px); opacity:0} }
  .layer { position:absolute; transform-style:preserve-3d; }
  .glow { left:50%; top:0; width:320px; height:320px; margin:-60px 0 0 -160px; transform:translateZ(-60px);
    background:radial-gradient(circle, rgba(255,190,90,.42), transparent 65%); transition:opacity .8s; }
  .shadow { left:50%; bottom:-34px; width:230px; height:36px; margin-left:-115px; transform:translateZ(-20px);
    background:radial-gradient(ellipse, rgba(0,0,0,.55), transparent 70%); }
  .tier1 { bottom:0; left:0; width:200px; height:74px; border-radius:16px; transform:translateZ(30px);
    background:linear-gradient(180deg,#ffd0e2,#ff9ec4); box-shadow:0 10px 34px rgba(255,120,170,.4); }
  .tier1b { bottom:0; left:0; width:200px; height:74px; border-radius:16px; transform:translateZ(-30px);
    background:#e87fa8; }
  .tier2 { bottom:66px; left:32px; width:136px; height:58px; border-radius:13px; transform:translateZ(60px);
    background:linear-gradient(180deg,#fff0f6,#ffc4da); }
  .tier2b { bottom:66px; left:32px; width:136px; height:58px; border-radius:13px; transform:translateZ(-10px);
    background:#f3a9c5; }
  .drip { bottom:110px; left:32px; width:136px; height:14px; transform:translateZ(62px);
    background:radial-gradient(circle at 10px 0,#fff 9px,transparent 10px) 0 0/26px 14px repeat-x; }
  .candle { bottom:118px; left:50%; width:16px; height:62px; margin-left:-8px; border-radius:4px; transform:translateZ(75px);
    background:repeating-linear-gradient(135deg,#fff 0 7px,#9fd8ff 7px 14px); }
  .wick { bottom:178px; left:50%; width:2px; height:10px; margin-left:-1px; background:#3a2a2a; transform:translateZ(76px); }
  .flame { bottom:186px; left:50%; width:20px; height:38px; margin-left:-10px; transform:translateZ(78px);
    background:radial-gradient(ellipse at 50% 70%,#fff6c9 0%,#ffc23d 45%,#ff7a18 100%);
    border-radius:50% 50% 50% 50% / 62% 62% 38% 38%; transform-origin:50% 100%;
    animation:flicker .18s infinite alternate; filter:drop-shadow(0 0 14px #ffb347); transition:opacity .4s; }
  @keyframes flicker { from{scale:1 1; rotate:-2deg} to{scale:.94 1.07; rotate:2deg} }
  .out .flame { opacity:0; } .out .glow { opacity:0; }
  .smoke { bottom:206px; left:50%; width:6px; height:6px; margin-left:-3px; border-radius:50%;
    background:rgba(255,255,255,.4); opacity:0; transform:translateZ(80px); }
  .out .smoke { animation:rise 2s ease-out forwards; } .out .smoke.b { animation-delay:.4s; }
  @keyframes rise { 0%{opacity:.6;translate:0 0;scale:1} 100%{opacity:0;translate:14px -80px;scale:5} }

  /* ---------------- 3D constellation ---------------- */
  #consbox { position:relative; width:min(96vw, 520px); height:min(52vh, 440px); }
  #cons { width:100%; height:100%; display:block; touch-action:none; cursor:grab; }
  #cons.drag { cursor:grabbing; }
  .card { margin-top:12px; width:min(88vw, 420px); min-height:96px; padding:16px 20px; border-radius:18px;
    background:rgba(255,255,255,.08); border:1px solid rgba(255,255,255,.22); backdrop-filter:blur(10px);
    box-shadow:0 14px 44px rgba(0,0,0,.4); transform-style:preserve-3d; will-change:transform; }
  .card.flip { animation:flipin .75s cubic-bezier(.2,.8,.2,1); }
  @keyframes flipin { from{opacity:0; rotate:x -85deg; translate:0 30px} to{opacity:1; rotate:x 0deg; translate:0 0} }
  .card .t { font-size:13px; letter-spacing:2px; text-transform:uppercase; color:var(--gold); margin-bottom:6px; }
  .card .b { font-size:17px; line-height:1.55; }
  .counter { margin-top:10px; font-size:13px; letter-spacing:2px; opacity:.7; }
  .fade { opacity:0; transition:opacity 1.5s; } .fade.show { opacity:.95; }

  /* ---------------- wish ---------------- */
  .notepad { position:relative; width:min(84vw, 360px); background:#f3ead7; border-radius:3px; transform:rotate(-1.3deg);
    box-shadow:0 10px 26px rgba(0,0,0,.5), 0 1px 0 rgba(255,255,255,.4) inset; transition:transform .3s; }
  .notepad:focus-within { transform:rotate(0deg) scale(1.02); }
  .notepad::before { content:''; position:absolute; top:-11px; left:50%; width:74px; height:22px; margin-left:-37px;
    background:rgba(222,205,160,.78); transform:rotate(-3deg); box-shadow:0 1px 3px rgba(0,0,0,.2); }
  textarea { display:block; width:100%; height:118px; padding:20px 20px 14px; resize:none; border:none; outline:none;
    background:transparent; color:#2c2a35; font-family:'Dancing Script','Segoe Script','Brush Script MT',cursive;
    font-weight:500; font-size:23px; line-height:1.3; }
  textarea::placeholder { color:rgba(44,42,53,.45); }
  .lantern { position:absolute; left:50%; bottom:22%; width:84px; margin-left:-42px; z-index:5;
    animation:lift 7s ease-in forwards; perspective:400px; }
  .lantern .shell { width:84px; height:104px; border-radius:42px 42px 18px 18px;
    background:linear-gradient(180deg,#ffd27a,#ff9a3c); box-shadow:0 0 40px 14px rgba(255,170,60,.55);
    display:flex; align-items:center; justify-content:center; padding:8px; font-size:12px; line-height:1.2; text-align:center;
    color:#4a2300; font-family:'Dancing Script',cursive; font-weight:700; overflow:hidden;
    animation:lsway 3s ease-in-out infinite alternate; }
  @keyframes lsway { from{rotate:y -25deg} to{rotate:y 25deg} }
  @keyframes lift { 0%{transform:translateY(0) scale(1);opacity:1} 100%{transform:translateY(-95vh) translateX(26px) scale(.35);opacity:0} }

  /* ---------------- final ---------------- */
  #finalwrap { transform-style:preserve-3d; will-change:transform; }
  #bigtitle { font-size:clamp(40px, 11vw, 64px); margin:0 0 18px; line-height:1.1;
    background:linear-gradient(90deg,#ffd1e8,#ffe9a8,#ffd1e8); -webkit-background-clip:text;
    -webkit-text-fill-color:transparent; opacity:0; scale:.85; transition:all 1.8s ease; filter:drop-shadow(0 6px 18px rgba(255,150,200,.45)); }
  #bigtitle.show { opacity:1; scale:1; }
  .line { font-size:18px; line-height:1.6; margin:6px 0; min-height:30px; max-width:520px; }
  .cursor::after { content:'|'; margin-left:2px; animation:blink .8s infinite; }
  @keyframes blink { 50%{opacity:0} }
  #sign { margin-top:18px; font-size:30px; color:#ffcfe6; opacity:0; transition:opacity 1.6s; }
  #sign.show { opacity:1; }
  #s-final { justify-content:flex-start; overflow-y:auto; padding:28px 16px 48px; }
  #finalwrap { margin:auto 0; }
  @media (max-width:480px){ .line { font-size:16px; line-height:1.5; } }

  /* ---------------- music ---------------- */
  #music { position:absolute; top:12px; right:12px; z-index:20; display:none; font-size:13px; padding:7px 14px; margin:0; }
  #music.nudge { animation:pulse 1.4s infinite; }
  #ytbox { position:absolute; left:0; bottom:0; z-index:-1; width:200px; height:113px; opacity:0; pointer-events:none; overflow:hidden; }
  #songlink { position:absolute; left:12px; bottom:12px; z-index:21; display:none; font-size:12px; }
  #songlink a { color:var(--gold); }

  /* ---------------- fx ---------------- */
  .heart { position:absolute; bottom:-30px; z-index:1; color:#ff8fb8; pointer-events:none; animation:floatup linear forwards;
    text-shadow:0 0 10px rgba(255,120,170,.7); }
  @keyframes floatup { to { transform:translateY(-115vh) translateX(var(--dx)) rotate(var(--rot)); opacity:0; } }
  .conf { position:absolute; top:-12px; z-index:6; width:8px; height:14px; pointer-events:none; animation:fall linear forwards; }
  @keyframes fall { to { transform:translateY(112vh) translateX(var(--dx)) rotate(var(--rot)); opacity:.9; } }
  .spark { position:absolute; z-index:9; pointer-events:none; width:7px; height:7px; border-radius:50%;
    background:var(--gold); box-shadow:0 0 10px 3px rgba(255,226,154,.8); animation:spark .8s ease-out forwards; }
  @keyframes spark { to { transform:translateY(18px) scale(0); opacity:0; } }
</style>
</head>
<body>
<canvas id="sky"></canvas>

<button class="btn" id="music">&#9834; pause</button>
<div id="ytbox"><div id="ytp"></div></div>
<div id="songlink"><a id="songa" target="_blank" rel="noopener">&#9834; open the song</a></div>

<!-- 1. cake -->
<div class="scene active" id="s-cake">
  <div id="cakewrap">
    <div id="cake3d">
      <div class="layer glow"></div><div class="layer shadow"></div>
      <div class="layer tier1b"></div><div class="layer tier1"></div>
      <div class="layer tier2b"></div><div class="layer tier2"></div><div class="layer drip"></div>
      <div class="layer candle"></div><div class="layer wick"></div><div class="layer flame"></div>
      <div class="layer smoke"></div><div class="layer smoke b"></div>
    </div>
  </div>
  <div class="hint" id="hint1">tilt me around &middot; tap the candle and make a wish</div>
</div>

<!-- 2. 3D constellation -->
<div class="scene" id="s-stars">
  <div class="script" style="font-size:30px;margin-bottom:2px" id="starhead">Every star is a memory</div>
  <div style="font-size:12px;letter-spacing:2px;opacity:.6;margin-bottom:4px">drag to turn the sky &middot; tap a star</div>
  <div id="consbox"><canvas id="cons"></canvas></div>
  <div class="card" id="card"><div class="t">&#10022;</div><div class="b">Tap a glowing star</div></div>
  <div class="counter" id="counter"></div>
  <button class="btn fade" id="to-wish" style="display:none">one more thing &rarr;</button>
</div>

<!-- 3. wish -->
<div class="scene" id="s-wish">
  <div class="script" style="font-size:32px;margin-bottom:14px">Make a birthday wish</div>
  <div class="notepad"><textarea id="wish" placeholder="Type your wish... it stays between you and the sky. oh and no di ko to makikita"></textarea></div>
  <button class="btn" id="send-wish">send it to the sky</button>
</div>

<!-- 4. final -->
<div class="scene" id="s-final">
  <div id="finalwrap">
    <h1 id="bigtitle" class="script"></h1>
    <div id="lines"></div>
    <div id="sign" class="script"></div>
    <button class="btn fade" id="replay" onclick="location.reload()">replay</button>
  </div>
</div>

<script>
const NAME = __NAME__, FROM = __FROM__, MEMORIES = __MEMORIES__, FINAL = __FINAL__;
const VIDEO_ID = __VIDEO__, CREDIT = __CREDIT__, LOOP_END = __LOOP__;
const sleep = ms => new Promise(r => setTimeout(r, ms));
const $ = id => document.getElementById(id);
function show(id){ document.querySelectorAll('.scene').forEach(s => s.classList.remove('active')); $(id).classList.add('active'); }

/* ---------- pointer / tilt state (-1..1) ---------- */
let mx = 0, my = 0, smx = 0, smy = 0;
addEventListener('pointermove', e => { mx = (e.clientX/innerWidth)*2 - 1; my = (e.clientY/innerHeight)*2 - 1; });
addEventListener('deviceorientation', e => {
  if (e.gamma == null) return; mx = Math.max(-1, Math.min(1, e.gamma/30)); my = Math.max(-1, Math.min(1, (e.beta-45)/30)); });

/* ---------- parallax starfield (3 depth layers) ---------- */
const cv = $('sky'), ctx = cv.getContext('2d'); let layers = [], shoot = null;
function resize(){ cv.width = innerWidth; cv.height = innerHeight;
  layers = [0.015, 0.04, 0.09].map((depth, li) => ({depth,
    pts: Array.from({length: 60 - li*10}, () => ({x:Math.random()*cv.width, y:Math.random()*cv.height,
      r:(li+1)*0.55 + Math.random()*0.6, p:Math.random()*6.28, s:Math.random()*.02+.005}))})); }
addEventListener('resize', resize); resize();
function drawSky(){
  ctx.clearRect(0,0,cv.width,cv.height);
  for (const L of layers){
    const ox = -smx*L.depth*cv.width*0.6, oy = -smy*L.depth*cv.height*0.6;
    for (const s of L.pts){ s.p += s.s; ctx.globalAlpha = .3 + .7*Math.abs(Math.sin(s.p)); ctx.fillStyle = '#fff';
      const x = ((s.x + ox) % cv.width + cv.width) % cv.width, y = ((s.y + oy) % cv.height + cv.height) % cv.height;
      ctx.beginPath(); ctx.arc(x, y, s.r, 0, 6.28); ctx.fill(); } }
  if (!shoot && Math.random() < .004) shoot = {x:Math.random()*cv.width*.7, y:Math.random()*cv.height*.3, l:0};
  if (shoot){ shoot.x += 9; shoot.y += 4; shoot.l++; ctx.globalAlpha = 1 - shoot.l/40; ctx.strokeStyle = '#fff'; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(shoot.x, shoot.y); ctx.lineTo(shoot.x-60, shoot.y-27); ctx.stroke(); if (shoot.l > 40) shoot = null; }
  ctx.globalAlpha = 1;
}

/* ---------- sparkle trail ---------- */
let lastSpark = 0;
function sparkle(e){ const now = Date.now(); if (now - lastSpark < 45) return; lastSpark = now;
  const d = document.createElement('div'); d.className = 'spark'; d.style.left = e.clientX + 'px'; d.style.top = e.clientY + 'px';
  document.body.appendChild(d); setTimeout(() => d.remove(), 800); }
addEventListener('pointermove', sparkle); addEventListener('pointerdown', sparkle);

/* ---------- fx ---------- */
function heart(){ const h = document.createElement('div'); h.className = 'heart'; h.textContent = Math.random() < .5 ? '\u2665' : '\u2726';
  h.style.left = Math.random()*100 + 'vw'; h.style.fontSize = (12 + Math.random()*22) + 'px';
  h.style.setProperty('--dx', (Math.random()*80-40) + 'px'); h.style.setProperty('--rot', (Math.random()*60-30) + 'deg');
  h.style.animationDuration = (5 + Math.random()*5) + 's'; document.body.appendChild(h); setTimeout(() => h.remove(), 11000); }
function confetti(n = 70){ const cols = ['#ffb3d1','#ffe29a','#b9e3ff','#d6b8ff','#ffffff'];
  for (let i = 0; i < n; i++){ const c = document.createElement('div'); c.className = 'conf';
    c.style.left = Math.random()*100 + 'vw'; c.style.background = cols[i % cols.length];
    c.style.setProperty('--dx', (Math.random()*160-80) + 'px'); c.style.setProperty('--rot', (Math.random()*720) + 'deg');
    c.style.animationDuration = (2.5 + Math.random()*2.5) + 's'; c.style.animationDelay = (Math.random()*.8) + 's';
    document.body.appendChild(c); setTimeout(() => c.remove(), 6500); } }
async function type(el, text, speed = 42){ el.classList.add('cursor');
  for (const ch of text){ el.textContent += ch; await sleep(speed + Math.random()*30); } el.classList.remove('cursor'); }

/* ---------- music (YouTube IFrame API) ---------- */
let yt = null, ytReady = false, wantPlay = false, playing = false;
$('songa').href = 'https://www.youtube.com/watch?v=' + VIDEO_ID;
(function(){ const s = document.createElement('script'); s.src = 'https://www.youtube.com/iframe_api'; document.head.appendChild(s); })();
window.onYouTubeIframeAPIReady = function(){
  yt = new YT.Player('ytp', { width:'200', height:'113', videoId: VIDEO_ID,
    playerVars:{ playsinline:1, controls:0, start:0, rel:0, modestbranding:1, disablekb:1 },
    events:{
      onReady: () => { ytReady = true; if (wantPlay) startMusic();
        // loop the first LOOP_END seconds
        setInterval(() => { try { if (yt.getPlayerState() === 1 && yt.getCurrentTime() >= LOOP_END) yt.seekTo(0, true); } catch(e){} }, 200); },
      onStateChange: e => { if (e.data === 0){ try { yt.seekTo(0, true); yt.playVideo(); } catch(_){} } playing = (e.data === 1); $('music').innerHTML = playing ? '&#9834; pause' : '&#9834; play'; },
      onError: () => { $('music').style.display = 'none'; $('songlink').style.display = 'block'; }
    } });
};
function startMusic(){
  wantPlay = true; if (!ytReady) return;
  try { yt.setVolume(0); yt.playVideo(); } catch(e){}
  let v = 0; const f = setInterval(() => { v += 4; try { yt.setVolume(Math.min(v, 75)); } catch(e){} if (v >= 75) clearInterval(f); }, 200);
  $('music').style.display = 'block';
  setTimeout(() => { try { if (yt.getPlayerState() !== 1 && yt.getPlayerState() !== 3){ $('music').innerHTML = '&#9834; tap to play the song'; $('music').classList.add('nudge'); } } catch(e){} }, 2800);
}
$('music').addEventListener('click', () => { $('music').classList.remove('nudge');
  if (!ytReady) return; try { if (yt.getPlayerState() === 1) yt.pauseVideo(); else { yt.setVolume(75); yt.playVideo(); } } catch(e){} });

/* ---------- scene 1: 3D cake ---------- */
let blown = false;
$('cake3d').addEventListener('click', async () => {
  if (blown) return; blown = true;
  $('cake3d').classList.add('out'); $('hint1').style.display = 'none';
  startMusic();
  await sleep(1800); $('cake3d').classList.add('spin');
  await sleep(1900); show('s-stars'); setTimeout(() => ready3d(), 100);
});

/* ---------- scene 2: true 3D constellation (hand-rolled projection) ---------- */
const cc = $('cons'), c3 = cc.getContext('2d');
let CW = 300, CH = 300, DPR = 1;
function size3d(){ DPR = Math.min(devicePixelRatio || 1, 2); const r = cc.getBoundingClientRect();
  CW = r.width || 300; CH = r.height || 300; cc.width = CW*DPR; cc.height = CH*DPR; c3.setTransform(DPR,0,0,DPR,0,0); }
addEventListener('resize', () => { if ($('s-stars').classList.contains('active')) size3d(); });

function hpRaw(t){ return [16*Math.pow(Math.sin(t),3), -(13*Math.cos(t) - 5*Math.cos(2*t) - 2*Math.cos(3*t) - Math.cos(4*t))]; }
const HB = (() => { let a = [1e9,1e9,-1e9,-1e9];
  for (let k = 0; k < 400; k++){ const [x,y] = hpRaw(k/400*6.2832); a = [Math.min(a[0],x), Math.min(a[1],y), Math.max(a[2],x), Math.max(a[3],y)]; } return a; })();
function hp3(t, wob){ const [x,y] = hpRaw(t);
  const nx = ((x-HB[0])/(HB[2]-HB[0]))*2 - 1, ny = ((y-HB[1])/(HB[3]-HB[1]))*2 - 1;
  return [nx*1.05, ny*0.95, Math.sin(t*2 + 0.6)*0.38*wob]; }

const N = MEMORIES.length;
const starsMem = MEMORIES.map((m, i) => { const t = Math.PI + i*2*Math.PI/N; const [x,y,z] = hp3(t, 1);
  return {x, y, z, m, seen:false, sx:0, sy:0, sz:0, ph:Math.random()*6.28}; });
const outline = Array.from({length:200}, (_, k) => { const [x,y,z] = hp3(Math.PI + k/200*6.2832, 1); return {x,y,z, sx:0, sy:0, sz:0}; });
const dust = Array.from({length:150}, () => { const r = 1.2 + Math.random()*1.4, a = Math.random()*6.28, b = Math.acos(2*Math.random()-1);
  return {x:r*Math.sin(b)*Math.cos(a), y:r*Math.cos(b)*0.9, z:r*Math.sin(b)*Math.sin(a), sx:0, sy:0, sz:0, p:Math.random()*6.28}; });

let yaw = 0.3, pitch = -0.1, zoom = 1, tYaw = null, tPitch = null, tZoom = 1, auto = true, dragging = false, heartReveal = 0, revealing = false;
let found = 0, seenOrder = [], focusTimer = null, camShiftX = 0, camShiftY = 0;
function angDiff(a, b){ let d = b - a; while (d > Math.PI) d -= 6.2832; while (d < -Math.PI) d += 6.2832; return d; }

function project(p){
  const cy = Math.cos(yaw), sy = Math.sin(yaw), cp = Math.cos(pitch), sp = Math.sin(pitch);
  let x = p.x*cy + p.z*sy, z = -p.x*sy + p.z*cy, y = p.y*cp - z*sp; z = p.y*sp + z*cp;
  const D = 3.4, f = Math.min(CW, CH)*0.5*zoom, k = f/(D - z);
  p.sx = CW/2 + x*k + camShiftX; p.sy = CH/2 + y*k + camShiftY; p.sz = z; p.k = k;
}

function draw3d(time){
  c3.clearRect(0,0,CW,CH);
  if (tYaw !== null){ yaw += angDiff(yaw, tYaw)*0.08; pitch += (tPitch - pitch)*0.08; }
  else if (auto && !dragging){ yaw += 0.0035; pitch += (-0.1 - pitch)*0.02; }
  zoom += (tZoom - zoom)*0.07;
  if (revealing && heartReveal < 1) heartReveal = Math.min(1, heartReveal + 0.006);

  for (const d of dust) project(d);
  for (const o of outline) project(o);
  for (const s of starsMem) project(s);

  // dust
  for (const d of dust){ d.p += 0.02; const a = Math.max(0, Math.min(1, (d.sz + 2)/4))*(0.25 + 0.5*Math.abs(Math.sin(d.p)));
    c3.globalAlpha = a; c3.fillStyle = '#cfd8ff'; c3.beginPath(); c3.arc(d.sx, d.sy, Math.max(0.5, d.k*0.012), 0, 6.28); c3.fill(); }
  c3.globalAlpha = 1;

  // heart outline (revealed at the end)
  if (heartReveal > 0){
    c3.lineWidth = 2.2; c3.lineCap = 'round'; c3.shadowColor = '#ff8fb8'; c3.shadowBlur = 12;
    const upTo = Math.floor(outline.length*heartReveal);
    for (let i = 1; i <= upTo; i++){ const a = outline[i-1], b = outline[i % outline.length];
      const depthA = Math.max(0.25, Math.min(1, (a.sz + 1.6)/2.6));
      c3.strokeStyle = 'rgba(255,' + (150 + Math.floor(70*i/outline.length)) + ',' + (190 - Math.floor(40*i/outline.length)) + ',' + depthA + ')';
      c3.beginPath(); c3.moveTo(a.sx, a.sy); c3.lineTo(b.sx, b.sy); c3.stroke(); }
    c3.shadowBlur = 0;
  }

  // constellation lines between stars she has opened, in the order she found them
  if (seenOrder.length > 1 && heartReveal < 1){
    c3.lineWidth = 1; c3.strokeStyle = 'rgba(255,226,154,.45)';
    c3.beginPath(); seenOrder.forEach((s, i) => { if (i) c3.lineTo(s.sx, s.sy); else c3.moveTo(s.sx, s.sy); }); c3.stroke();
  }

  // memory stars (back to front)
  const order = starsMem.slice().sort((a, b) => a.sz - b.sz);
  for (const s of order){
    s.ph += 0.05; const front = Math.max(0.45, Math.min(1.25, (s.sz + 2)/2.4));
    const base = (s.seen ? 9 : 7 + Math.sin(s.ph)*2) * front * (0.8 + zoom*0.2);
    const g = c3.createRadialGradient(s.sx, s.sy, 0, s.sx, s.sy, base*3.4);
    g.addColorStop(0, s.seen ? 'rgba(255,226,154,1)' : 'rgba(255,255,255,1)');
    g.addColorStop(0.35, s.seen ? 'rgba(255,226,154,.55)' : 'rgba(190,210,255,.5)'); g.addColorStop(1, 'rgba(255,255,255,0)');
    c3.fillStyle = g; c3.beginPath(); c3.arc(s.sx, s.sy, base*3.4, 0, 6.28); c3.fill();
    if (!s.seen){ const ring = (time/900 + s.ph) % 1; c3.globalAlpha = (1 - ring)*0.6; c3.strokeStyle = '#fff'; c3.lineWidth = 1;
      c3.beginPath(); c3.arc(s.sx, s.sy, base*(1.2 + ring*2.2), 0, 6.28); c3.stroke(); c3.globalAlpha = 1; }
  }
}

// drag to rotate / tap to pick a star
let pDown = null;
cc.addEventListener('pointerdown', e => { pDown = {x:e.clientX, y:e.clientY, moved:false, lx:e.clientX, ly:e.clientY}; dragging = true; cc.classList.add('drag');
  tYaw = null; tPitch = null; clearTimeout(focusTimer); try { cc.setPointerCapture(e.pointerId); } catch(_){} });
cc.addEventListener('pointermove', e => { if (!pDown) return;
  if (Math.hypot(e.clientX - pDown.x, e.clientY - pDown.y) > 6) pDown.moved = true;
  yaw += (e.clientX - pDown.lx)*0.008; pitch = Math.max(-1.1, Math.min(1.1, pitch + (e.clientY - pDown.ly)*0.008));
  pDown.lx = e.clientX; pDown.ly = e.clientY; });
cc.addEventListener('pointerup', e => { const d = pDown; pDown = null; dragging = false; cc.classList.remove('drag');
  if (!d || d.moved) return;
  const r = cc.getBoundingClientRect(), px = e.clientX - r.left, py = e.clientY - r.top;
  let best = null, bd = 34;
  for (const s of starsMem){ const dist = Math.hypot(s.sx - px, s.sy - py); if (dist < bd){ bd = dist; best = s; } }
  if (best) focusStar(best); });

function focusStar(s){
  // rotate so this star faces the camera, then fly in
  const a = Math.atan2(-s.x, s.z);
  const zc = -s.x*Math.sin(a) + s.z*Math.cos(a);
  tYaw = a; tPitch = Math.max(-0.9, Math.min(0.9, Math.atan2(s.y, zc)*0.9)); tZoom = 1.75;
  clearTimeout(focusTimer);
  focusTimer = setTimeout(() => { tYaw = null; tZoom = revealing ? 0.9 : 1; }, 3600);
  openMemory(s);
}
async function openMemory(s){
  const card = $('card'); card.classList.remove('flip'); void card.offsetWidth;
  card.innerHTML = '<div class="t"></div><div class="b"></div>';
  card.querySelector('.t').textContent = s.m.title; card.querySelector('.b').textContent = s.m.text; card.classList.add('flip');
  if (!s.seen){ s.seen = true; found++; seenOrder.push(s); $('counter').textContent = found + ' / ' + N; if (found === N) allFound(); }
}
async function allFound(){
  await sleep(3800);
  $('starhead').textContent = 'They were always a heart';
  tYaw = null; tZoom = 0.9; revealing = true; confetti(35);
  await sleep(5200);
  $('to-wish').style.display = 'inline-block'; await sleep(50); $('to-wish').classList.add('show');
}
$('to-wish').addEventListener('click', () => show('s-wish'));

let loopOn = false;
function ready3d(){
  size3d(); $('counter').textContent = '0 / ' + N;
  if (!loopOn){ loopOn = true; requestAnimationFrame(function loop(t){ draw3d(t); requestAnimationFrame(loop); }); }
}

/* ---------- scene 3: wish ---------- */
let wished = false;
$('send-wish').addEventListener('click', async () => {
  if (wished) return; wished = true;
  const txt = $('wish').value.trim();
  const l = document.createElement('div'); l.className = 'lantern'; l.innerHTML = '<div class="shell"></div>';
  l.querySelector('.shell').textContent = txt.slice(0, 60);
  document.body.appendChild(l);
  $('s-wish').classList.remove('active');
  await sleep(5500); finale();
});

/* ---------- scene 4: finale ---------- */
async function finale(){
  show('s-final'); confetti(90); setInterval(heart, 650);
  let follow = true;
  ['wheel','touchstart','pointerdown'].forEach(ev => $('s-final').addEventListener(ev, () => { follow = false; }, {passive:true}));
  setInterval(() => { if (follow) $('s-final').scrollTop = $('s-final').scrollHeight; }, 300);
  const t = $('bigtitle'); t.textContent = 'Happy birthday, ' + NAME; await sleep(60); t.classList.add('show'); await sleep(2400);
  for (const m of FINAL){ const d = document.createElement('div'); d.className = 'line'; $('lines').appendChild(d); await type(d, m); await sleep(900); }
  $('sign').textContent = '\u2014 ' + FROM; $('sign').classList.add('show'); await sleep(1500);
  $('replay').style.display = 'inline-block'; await sleep(50); $('replay').classList.add('show');
}

/* ---------- master loop: sky parallax + 3D tilt on cake, card, title ---------- */
(function tick(){
  smx += (mx - smx)*0.08; smy += (my - smy)*0.08;
  drawSky();
  if (!blown){ const t = Date.now()/1000;
    $('cake3d').style.transform = 'rotateY(' + (smx*28 + Math.sin(t)*6) + 'deg) rotateX(' + (-smy*16 - 6) + 'deg)'; }
  if ($('s-stars').classList.contains('active'))
    $('card').style.transform = 'perspective(700px) rotateY(' + (smx*9) + 'deg) rotateX(' + (-smy*7) + 'deg)';
  if ($('s-final').classList.contains('active'))
    $('finalwrap').style.transform = 'perspective(800px) rotateY(' + (smx*12) + 'deg) rotateX(' + (-smy*9) + 'deg)';
  requestAnimationFrame(tick);
})();
</script>
</body>
</html>
"""

html = (
    PAGE.replace("__NAME__", json.dumps(HER_NAME))
    .replace("__FROM__", json.dumps(YOUR_NAME))
    .replace("__MEMORIES__", json.dumps(MEMORIES))
    .replace("__FINAL__", json.dumps(FINAL_MESSAGES))
    .replace("__VIDEO__", json.dumps(YOUTUBE_VIDEO_ID))
    .replace("__CREDIT__", json.dumps(MUSIC_CREDIT))
    .replace("__LOOP__", json.dumps(LOOP_SECONDS))
)

components.html(html, height=780, scrolling=False)
