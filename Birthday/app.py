import os
import io
import json
import math
import random
import base64
import html
from datetime import datetime, date
from zoneinfo import ZoneInfo
import streamlit as st
import streamlit.components.v1 as components
from PIL import Image, ImageOps

# ================== SETTINGS (edit these) ==================
HER_NAME = "Kitttzzz"
BIRTHDAY = date(2026, 12, 30)
PREVIEW_MODE = True     # True = you see the full page now. Set to False before sending her the link.
SHOW_GATE = True        # True = she taps a gift to open the page first
SENDER = "ΛDΛЯSH"       # Signs the final message. Use "" for no signature.
MUSIC_FILE = "music.mp3"   # Optional: put this file next to app.py to show a music player
SPOTIFY_EMBED = ""      # Optional, e.g. "https://open.spotify.com/embed/playlist/XXXXXXXX"
HUG_CAPTION = "Friends forever 💛"
BIRTH_DATE = None   # e.g. date(2004, 5, 17) to show a live "time shining" counter. None = hidden
SCRATCH_TEXT = "Thank you for being such a good friend. Never stop smiling 💛"
FORECAST = [
    "2027 forecast: 94% chance of laughing at your own joke before finishing it.",
    "2027 forecast: a very good surprise is coming. Keep your phone charged.",
    "2027 forecast: you will win at least one argument about what to eat.",
    "2027 forecast: someone will say 'you were right', screenshot it.",
    "2027 forecast: your smile will fix someone's bad day. Again.",
]
VOICE_FILE = "voice.mp3"   # your voice note, put it next to app.py (also works with voice.m4a / voice.wav if renamed here)

LETTER = """Dear Kirti,

Happy Birthday!

Hi Kittz sorry for everyhting you have gone through coz of me, I can only say sorry for that.
Enjoy you day and the year to the fullest girl.

Always rooting for you,
"""



MEMORIES = [
    ("School gate", "Walking out of school from our usual spot. Somehow the best part of the day."),
    ("The chit era", "Whole conversations on pieces of paper, passed across the class. Texting never felt this fun."),
    ("Class time", "Hours in the same class, laughing about things only we understood."),
    ("Now", "Years later, still glad we can talk. Thank you for that."),
]
# Memory 1 uses image_1, memory 2 uses image_2, and so on.
# Extra images (image_5, image_6 ...) go into the 3D carousel.

APPRECIATIONS = [
    "Your smile can fix a bad day for everyone around you.",
    "You make people feel noticed, even in a crowded room.",
    "You're someone I could talk to for hours, and that hasn't changed.",
    "I hope this year gives you every reason to smile.",
]

# Small notes inside sealed envelopes. Edit freely (keep them light and warm).
OPEN_WHEN = [
    ("Open when you need a smile", "Think of the chit-passing days. Somewhere in the world, there is still a classroom that remembers how funny you were."),
    ("Open when the day feels heavy", "You have handled every hard day so far. This one is no different. Take a slow breath, you've got this."),
    ("Open on your birthday morning", "Today is yours. Eat the cake, ignore the to-do list, and smile a lot. You deserve a really good year."),
]

WISH_TEXT = f"Make a wish, {HER_NAME} ✨ May it come true this year."

FINAL_MESSAGE = (
    "Happy Birthday, Kirti! Thank you for all the memories, from the school gate to now. "
    "Wishing you a year full of laughter and good things. 🎂"
)
# ===========================================================

st.set_page_config(page_title=f"Happy Birthday {HER_NAME}!", page_icon="🎂",
                   layout="centered", initial_sidebar_state="collapsed")

STYLE = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;0,700;1,500&family=Poppins:wght@300;400;500&display=swap');

/* ---------- Page ---------- */
.stApp {
    background:
        radial-gradient(circle at 15% 0%, #3b1c57 0%, transparent 45%),
        radial-gradient(circle at 90% 35%, #1f2a5c 0%, transparent 40%),
        linear-gradient(180deg, #140c22 0%, #0b0912 100%);
    background-attachment: fixed;
    font-family: 'Poppins', sans-serif;
}
header[data-testid="stHeader"] { background: transparent; }
[data-testid="stToolbar"], [data-testid="stDecoration"], #MainMenu, footer { display: none !important; }
.block-container { position: relative; z-index: 1; max-width: 760px; padding-top: 1.5rem; }

.stApp, .stApp p, .stApp li, .stApp label { color: #f1e6f5 !important; }
[data-testid="stIconMaterial"] { font-family: "Material Symbols Rounded" !important; }

/* ---------- Living background ---------- */
.aurora { position: fixed; inset: 0; overflow: hidden; pointer-events: none; z-index: -1; }
.blob { position: absolute; border-radius: 50%; filter: blur(80px); opacity: .45; animation: drift 22s ease-in-out infinite alternate; }
.b1 { width: 55vw; height: 55vw; left: -15vw; top: -10vw; background: #7a2fb5; }
.b2 { width: 50vw; height: 50vw; right: -15vw; top: 25vh; background: #c2306e; animation-duration: 28s; opacity: .30; }
.b3 { width: 45vw; height: 45vw; left: 20vw; bottom: -20vw; background: #2a4bb8; animation-duration: 34s; opacity: .35; }
@keyframes drift { from { transform: translate(0,0) scale(1); } to { transform: translate(8vw,6vh) scale(1.2); } }

.stars { position: fixed; left: 0; top: 0; width: 2px; height: 2px; border-radius: 50%;
         pointer-events: none; z-index: -1; animation: tw 4s ease-in-out infinite; }
.stars.s2 { width: 3px; height: 3px; animation-duration: 6s; animation-delay: -2s; }
@keyframes tw { 0%,100% { opacity: .2; } 50% { opacity: 1; } }

.floaters { position: fixed; inset: 0; overflow: hidden; pointer-events: none; z-index: -1; }
.fl { position: absolute; bottom: -60px; opacity: 0; animation: rise linear infinite; }
@keyframes rise {
    0%   { transform: translateY(0) translateX(0) rotate(0deg); opacity: 0; }
    10%  { opacity: .75; }
    90%  { opacity: .5; }
    100% { transform: translateY(-115vh) translateX(45px) rotate(360deg); opacity: 0; }
}

/* ---------- Hero / gate ---------- */
.party { text-align: center; font-size: 2.4rem; animation: bob 2.6s ease-in-out infinite; }
.gift { text-align: center; font-size: 6.5rem; margin-top: 1.5rem; animation: wiggle 2.4s ease-in-out infinite;
        filter: drop-shadow(0 0 28px rgba(255,111,165,.7)); }
@keyframes wiggle { 0%,100% { transform: rotate(0) scale(1); } 20% { transform: rotate(-8deg) scale(1.06); }
                    40% { transform: rotate(8deg) scale(1.06); } 60% { transform: rotate(-4deg); } 80% { transform: rotate(4deg); } }
@keyframes bob { 0%,100% { transform: translateY(0); } 50% { transform: translateY(-8px); } }
.hero {
    text-align: center; font-family: 'Playfair Display', serif; font-weight: 700;
    font-size: clamp(2.1rem, 8vw, 3.8rem); line-height: 1.15; margin-top: .4rem;
    background: linear-gradient(90deg, #ffb6d5, #ffe29a, #b07cff, #ffb6d5);
    background-size: 300% auto;
    -webkit-background-clip: text; background-clip: text; -webkit-text-fill-color: transparent;
    animation: shine 7s linear infinite;
    filter: drop-shadow(0 0 18px rgba(255,140,190,.35));
}
@keyframes shine { to { background-position: 300% center; } }
.sub { text-align: center; font-size: 1.15rem; font-weight: 300; color: #d9c4e6; margin: .6rem 0 1.4rem; animation: fadeUp 1.8s ease both; }
.hint { text-align: center; margin-top: 1rem; opacity: .7; font-size: .95rem; animation: bob 2s ease-in-out infinite; }
@keyframes fadeUp { from { opacity: 0; transform: translateY(16px); } to { opacity: 1; transform: none; } }

/* ---------- Section titles ---------- */
.sec {
    text-align: center; font-family: 'Playfair Display', serif;
    font-size: clamp(1.5rem, 5vw, 2.1rem); color: #ffb6d5;
    margin: 3.4rem 0 1.4rem; text-shadow: 0 0 18px rgba(255,140,190,.4);
}
.sec::after {
    content: ""; display: block; width: 70px; height: 2px; margin: 10px auto 0;
    background: linear-gradient(90deg, transparent, #ff6fa5, transparent);
}
.note { text-align: center; font-size: .95rem; color: #cdb8dc; margin-bottom: .8rem; }

/* ---------- Timeline ---------- */
.timeline { position: relative; padding: 14px 0; }
.timeline::before {
    content: ""; position: absolute; left: 50%; top: 0; bottom: 0; width: 2px;
    transform: translateX(-50%); opacity: .55;
    background: linear-gradient(180deg, transparent, #ff6fa5 15%, #b07cff 85%, transparent);
}
.tl-item { position: relative; display: flex; flex-direction: column; align-items: center; margin: 0 0 3.4rem; }
.tl-item::before {
    content: ""; position: absolute; top: -16px; width: 14px; height: 14px; border-radius: 50%;
    background: #ff6fa5; box-shadow: 0 0 16px 4px rgba(255,111,165,.7);
}
.polaroid {
    background: #fdf6ee; padding: 12px 12px 8px; border-radius: 6px; width: min(310px, 80%);
    box-shadow: 0 14px 34px rgba(0,0,0,.55);
    transform: rotate(var(--rot)); transition: transform .4s ease;
}
.polaroid:hover { transform: rotate(0deg) scale(1.03); }
.polaroid img {
    width: 100%; height: auto; max-height: 420px; object-fit: cover; object-position: center 25%;
    border-radius: 3px !important; box-shadow: none !important; display: block;
}
.polaroid .cap {
    font-family: 'Playfair Display', serif; font-style: italic; font-size: 1.2rem;
    text-align: center; padding: 10px 0 4px; color: #4a2a3b !important;
}
.chip {
    font-family: 'Playfair Display', serif; font-style: italic; font-size: 1.25rem;
    color: #ffb6d5 !important; background: rgba(30,16,48,.9);
    border: 1px solid rgba(255,182,213,.4); padding: .4rem 1.2rem; border-radius: 30px;
}
.tl-text {
    margin-top: 1.2rem; max-width: 520px; text-align: center; line-height: 1.7; font-size: 1.02rem;
    background: rgba(30,16,48,.88); border: 1px solid rgba(255,182,213,.28);
    border-radius: 16px; padding: 1rem 1.3rem; box-shadow: 0 6px 24px rgba(0,0,0,.4);
    color: #f6ecf8 !important;
}

/* Scroll reveal (Chrome / Edge / newer Safari; others just show normally) */
@supports (animation-timeline: view()) {
    .tl-item, .sec {
        animation: reveal linear both;
        animation-timeline: view();
        animation-range: entry 0% cover 28%;
    }
    @keyframes reveal { from { opacity: 0; transform: translateY(50px) scale(.96); } to { opacity: 1; transform: none; } }
}

/* ---------- Buttons ---------- */
div.stButton { display: flex; justify-content: center; }
.stButton > button {
    background: linear-gradient(90deg, #ff6fa5, #b07cff); border: none; border-radius: 30px;
    padding: .7rem 2rem; font-size: 1.05rem;
    box-shadow: 0 0 24px rgba(255,111,165,.5); transition: transform .2s;
}
.stButton > button:hover { transform: scale(1.06); }
.stButton > button p { color: #fff !important; font-weight: 500; }

.footer-line { text-align: center; opacity: .6; margin: 3rem 0 .4rem; font-size: .9rem; }
</style>
"""
st.markdown(STYLE, unsafe_allow_html=True)

FONTS_IMPORT = "@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&family=Poppins:wght@300;400;500&display=swap');"


# ====================== Helpers ======================
def find_image(n):
    """Finds image_1 / image1 with any letter case, any of jpg/jpeg/png/webp, even inside subfolders."""
    base = os.path.dirname(os.path.abspath(__file__))
    wanted = {f"image_{n}", f"image{n}"}
    for root, _, files in os.walk(base):
        for f in sorted(files):
            name, ext = os.path.splitext(f)
            if name.lower() in wanted and ext.lower() in (".jpg", ".jpeg", ".png", ".webp"):
                return os.path.join(root, f)
    return None


@st.cache_data(show_spinner=False)
def img_to_b64(path, max_size=700):
    """Shrinks a photo so the page loads fast, fixes sideways phone photos."""
    im = Image.open(path)
    im = ImageOps.exif_transpose(im)
    im = im.convert("RGB")
    im.thumbnail((max_size, max_size))
    buf = io.BytesIO()
    im.save(buf, format="JPEG", quality=80)
    return base64.b64encode(buf.getvalue()).decode()


def load_b64(path, max_size):
    try:
        return img_to_b64(path, max_size)
    except Exception:
        return None   # unreadable photo (for example HEIC) is simply skipped


def background_layers():
    rnd = random.Random(7)

    def shadows(n):
        return ",".join(
            f"{rnd.randint(0, 100)}vw {rnd.randint(0, 100)}vh rgba(255,255,255,{rnd.choice([.4, .6, .9])})"
            for _ in range(n)
        )

    emojis = ["✨", "💖", "🌸", "⭐", "💫", "🎈", "🦋"]
    floaters = "".join(
        f'<span class="fl" style="left:{rnd.randint(0, 96)}%;font-size:{rnd.randint(14, 30)}px;'
        f'animation-duration:{rnd.randint(14, 28)}s;animation-delay:-{rnd.randint(0, 24)}s">'
        f'{rnd.choice(emojis)}</span>'
        for _ in range(22)
    )
    return (
        '<div class="aurora"><div class="blob b1"></div><div class="blob b2"></div><div class="blob b3"></div></div>'
        f'<div class="stars" style="box-shadow:{shadows(55)}"></div>'
        f'<div class="stars s2" style="box-shadow:{shadows(35)}"></div>'
        f'<div class="floaters">{floaters}</div>'
    )


st.markdown(background_layers(), unsafe_allow_html=True)


# ---------- Page-wide effects: sparkle trail, shooting stars, tap hearts, scroll bar ----------
FX_JS = """
(function(){
try{
var P=window.parent, D=P.document;
if(P.__fx&&P.__fx.off){try{P.__fx.off();}catch(e){}}
['fx-canvas','fx-bar'].forEach(function(id){var e=D.getElementById(id);if(e)e.remove();});
var cv=D.createElement('canvas');cv.id='fx-canvas';
cv.style.cssText='position:fixed;left:0;top:0;width:100vw;height:100vh;pointer-events:none;z-index:9999';
D.body.appendChild(cv);
var bar=D.createElement('div');bar.id='fx-bar';
bar.style.cssText='position:fixed;left:0;top:0;height:4px;width:0;z-index:10000;pointer-events:none;background:linear-gradient(90deg,#ff6fa5,#ffe29a,#b07cff);box-shadow:0 0 12px #ff6fa5';
D.body.appendChild(bar);
var ctx=cv.getContext('2d'),W=0,H=0,dpr=Math.min(P.devicePixelRatio||1,2);
function size(){W=P.innerWidth;H=P.innerHeight;cv.width=W*dpr;cv.height=H*dpr;ctx.setTransform(dpr,0,0,dpr,0,0);}
size();
var parts=[],stars=[],alive=true,nextStar=P.performance.now()+2500;
var glyphs=['✨','💖','🌸','⭐','💫'];
function sparkle(x,y){if(parts.length>260)return;
 parts.push({x:x,y:y,vx:(Math.random()-.5)*1.2,vy:Math.random()*-1-.2,life:1,d:.022+Math.random()*.02,s:8+Math.random()*10,g:glyphs[(Math.random()*glyphs.length)|0],gr:.02});}
function burst(x,y){for(var i=0;i<14;i++){var a=Math.random()*6.283,v=2+Math.random()*4;
 parts.push({x:x,y:y,vx:Math.cos(a)*v,vy:Math.sin(a)*v-2,life:1,d:.014+Math.random()*.01,s:14+Math.random()*12,g:'💖',gr:.12});}}
var lx=0,ly=0;
function mv(e){var dx=e.clientX-lx,dy=e.clientY-ly;if(dx*dx+dy*dy>260){sparkle(e.clientX,e.clientY);lx=e.clientX;ly=e.clientY;}}
function dn(e){burst(e.clientX,e.clientY);}
function sc(e){try{var t=e.target,el=t.scrollingElement||t;var max=el.scrollHeight-el.clientHeight;
 if(el.clientHeight>300&&max>200){bar.style.width=Math.min(100,el.scrollTop/max*100)+'%';}}catch(x){}}
D.addEventListener('pointermove',mv,{passive:true});
D.addEventListener('pointerdown',dn,{passive:true});
D.addEventListener('scroll',sc,true);
P.addEventListener('resize',size);
P.__fx={off:function(){alive=false;D.removeEventListener('pointermove',mv);D.removeEventListener('pointerdown',dn);D.removeEventListener('scroll',sc,true);P.removeEventListener('resize',size);}};
function frame(t){
 if(!alive)return;
 try{
  ctx.clearRect(0,0,W,H);
  if(t>nextStar){stars.push({x:Math.random()*W*.8+W*.1,y:Math.random()*H*.3,vx:-9-Math.random()*5,vy:4+Math.random()*3,life:1});nextStar=t+4000+Math.random()*5000;}
  for(var i=stars.length-1;i>=0;i--){var s=stars[i];s.x+=s.vx;s.y+=s.vy;s.life-=.018;
   if(s.life<=0){stars.splice(i,1);continue;}
   var g=ctx.createLinearGradient(s.x,s.y,s.x-s.vx*6,s.y-s.vy*6);
   g.addColorStop(0,'rgba(255,255,255,'+s.life+')');g.addColorStop(1,'rgba(255,182,213,0)');
   ctx.strokeStyle=g;ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(s.x,s.y);ctx.lineTo(s.x-s.vx*6,s.y-s.vy*6);ctx.stroke();}
  for(var j=parts.length-1;j>=0;j--){var p=parts[j];p.x+=p.vx;p.y+=p.vy;p.vy+=p.gr;p.life-=p.d;
   if(p.life<=0){parts.splice(j,1);continue;}
   ctx.globalAlpha=Math.max(0,p.life);ctx.font=p.s+'px serif';ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillText(p.g,p.x,p.y);}
  ctx.globalAlpha=1;
 }catch(x){}
 P.requestAnimationFrame(frame);
}
P.requestAnimationFrame(frame);
}catch(e){}
})();
"""


def inject_fx():
    components.html("<script>" + FX_JS + "</script>", height=0)


today = datetime.now(ZoneInfo("Asia/Kolkata")).date()
safe_name = html.escape(HER_NAME)

if "entered" not in st.session_state:
    st.session_state.entered = not SHOW_GATE

# ====================== Countdown screen (before her birthday) ======================
if today < BIRTHDAY and not PREVIEW_MODE:
    st.markdown(
        '<div class="gift">🎁</div>'
        f'<div class="hero">Something special<br>is waiting, {safe_name}</div>'
        '<div class="sub">It unlocks on your birthday ✨</div>',
        unsafe_allow_html=True,
    )
    countdown_html = """
    <style>
    __FONTS__
    body{margin:0;background:transparent;font-family:'Poppins',sans-serif;color:#f1e6f5;text-align:center}
    .row{display:flex;gap:12px;justify-content:center;flex-wrap:wrap;padding-top:20px}
    .box{width:78px;padding:14px 0;border-radius:16px;background:rgba(255,255,255,.07);
         border:1px solid rgba(255,182,213,.35);box-shadow:0 0 24px rgba(255,111,165,.25)}
    .n{font-size:34px;font-weight:700;color:#ffb6d5;text-shadow:0 0 18px rgba(255,140,190,.6)}
    .l{font-size:11px;letter-spacing:2px;text-transform:uppercase;opacity:.8;margin-top:2px}
    .done{font-size:22px;color:#ffb6d5;padding:30px 10px}
    </style>
    <div class="row" id="r"></div>
    <script>
    const target = new Date("__TARGET__");
    const pad = n => String(n).padStart(2, '0');
    function tick(){
      const d = target - new Date();
      const r = document.getElementById('r');
      if (d <= 0){ r.innerHTML = '<div class="done">It is time! Refresh this page 🎉</div>'; return; }
      const s = Math.floor(d/1000);
      const parts = [[Math.floor(s/86400),'days'],[Math.floor(s%86400/3600),'hours'],[Math.floor(s%3600/60),'min'],[s%60,'sec']];
      r.innerHTML = parts.map(p => '<div class="box"><div class="n">'+pad(p[0])+'</div><div class="l">'+p[1]+'</div></div>').join('');
    }
    tick(); setInterval(tick, 1000);
    </script>
    """.replace("__FONTS__", FONTS_IMPORT).replace("__TARGET__", f"{BIRTHDAY.isoformat()}T00:00:00+05:30")
    components.html(countdown_html, height=150)
    inject_fx()
    st.stop()

# ====================== Gift gate ======================
if not st.session_state.entered:
    st.markdown(
        '<div class="gift">🎁</div>'
        f'<div class="hero">{safe_name}, this is for you</div>'
        '<div class="sub">Tap the button to open it ✨</div>',
        unsafe_allow_html=True,
    )
    if st.button("💌 Tap to open"):
        st.session_state.entered = True
        st.session_state.celebrate = True
        st.rerun()
    inject_fx()
    st.stop()

if st.session_state.pop("celebrate", False):
    st.balloons()

# ====================== Hero: particle text ======================
HERO_HTML = """
<style>
body{margin:0;background:transparent;overflow:hidden}
canvas{display:block;width:100%;height:100vh;touch-action:pan-y}
</style>
<canvas id="c"></canvas>
<script>
const WORDS=__WORDS__;
const cv=document.getElementById('c'),ctx=cv.getContext('2d');
let W=0,H=0,dpr=1,parts=[],targets=[],cur=0,sparks=[],timer=null;
const mouse={x:-999,y:-999,on:false};

function sampleWord(word){
  const off=document.createElement('canvas');off.width=W;off.height=H;
  const o=off.getContext('2d');
  const emoji=word.charCodeAt(0)>0x2000;
  let fs=Math.min(H*0.62,170);
  const fam=emoji?'"Apple Color Emoji","Segoe UI Emoji","Noto Color Emoji",sans-serif':'"Playfair Display",Georgia,serif';
  o.font='700 '+fs+'px '+fam;
  while(o.measureText(word).width>W*0.9&&fs>24){fs-=4;o.font='700 '+fs+'px '+fam;}
  o.textAlign='center';o.textBaseline='middle';o.fillStyle='#fff';o.fillText(word,W/2,H/2);
  const d=o.getImageData(0,0,W,H).data,pts=[],step=W<520?4:5;
  for(let y=0;y<H;y+=step){for(let x=0;x<W;x+=step){
    const i=(y*W+x)*4;
    if(d[i+3]>140){pts.push({x:x,y:y,c:emoji?'rgb('+d[i]+','+d[i+1]+','+d[i+2]+')':null});}
  }}
  return pts;
}
function buildTargets(){
  targets=WORDS.map(sampleWord).filter(t=>t.length>20);
  const N=Math.min(2400,Math.max.apply(null,targets.map(t=>t.length)));
  while(parts.length<N){parts.push({x:Math.random()*W,y:Math.random()*H,vx:0,vy:0,tx:W/2,ty:H/2,col:'#ffb6d5',h:Math.random()});}
  parts.length=N;
}
function assign(idx,kick){
  const pts=targets[idx].slice().sort(()=>Math.random()-.5);
  parts.forEach((p,i)=>{
    const t=pts[i%pts.length],extra=i>=pts.length;
    p.tx=t.x+(extra?(Math.random()-.5)*3:0);
    p.ty=t.y+(extra?(Math.random()-.5)*3:0);
    p.col=t.c||('hsl('+(325+(t.x/W)*55)+',95%,'+(72+p.h*10)+'%)');
    if(kick){const a=Math.random()*6.283,v=3+Math.random()*9;p.vx+=Math.cos(a)*v;p.vy+=Math.sin(a)*v;}
  });
}
function boom(x,y){
  const cols=['#ff6fa5','#ffb6d5','#b07cff','#ffe29a','#7fd6ff'];
  for(let i=0;i<50;i++){const a=Math.random()*6.283,v=1+Math.random()*5;
    sparks.push({x:x,y:y,vx:Math.cos(a)*v,vy:Math.sin(a)*v,life:1,c:cols[i%5]});}
}
function resize(){
  dpr=Math.min(devicePixelRatio||1,2);W=innerWidth;H=innerHeight;
  cv.width=W*dpr;cv.height=H*dpr;ctx.setTransform(dpr,0,0,dpr,0,0);
  buildTargets();
  if(cur>=targets.length)cur=0;
  assign(cur,false);
}
function frame(){
  ctx.clearRect(0,0,W,H);
  const R=80;
  for(let k=0;k<parts.length;k++){
    const p=parts[k];
    let ax=(p.tx-p.x)*0.055,ay=(p.ty-p.y)*0.055;
    if(mouse.on){
      const dx=p.x-mouse.x,dy=p.y-mouse.y,d2=dx*dx+dy*dy;
      if(d2<R*R){const d=Math.sqrt(d2)+.01,f=(R-d)/R*3.2;ax+=dx/d*f;ay+=dy/d*f;}
    }
    p.vx=(p.vx+ax)*0.84;p.vy=(p.vy+ay)*0.84;p.x+=p.vx;p.y+=p.vy;
    ctx.fillStyle=p.col;ctx.fillRect(p.x-1.3,p.y-1.3,2.8,2.8);
  }
  for(let i=sparks.length-1;i>=0;i--){
    const s=sparks[i];s.vy+=.06;s.x+=s.vx;s.y+=s.vy;s.life-=.02;
    if(s.life<=0){sparks.splice(i,1);continue;}
    ctx.globalAlpha=s.life;ctx.fillStyle=s.c;ctx.fillRect(s.x,s.y,3,3);
  }
  ctx.globalAlpha=1;
  requestAnimationFrame(frame);
}
function pos(e){const r=cv.getBoundingClientRect();mouse.x=e.clientX-r.left;mouse.y=e.clientY-r.top;mouse.on=true;}
cv.addEventListener('pointermove',pos);
cv.addEventListener('pointerdown',e=>{pos(e);boom(mouse.x,mouse.y);});
cv.addEventListener('pointerleave',()=>{mouse.on=false;});
cv.addEventListener('pointerup',()=>{if(e_touch())mouse.on=false;});
function e_touch(){return 'ontouchstart' in window;}
function start(){
  resize();
  addEventListener('resize',resize);
  requestAnimationFrame(frame);
  timer=setInterval(()=>{
    cur=(cur+1)%targets.length;assign(cur,true);
    boom(W*(.2+Math.random()*.6),H*(.2+Math.random()*.4));
  },3400);
}
const fontReady=(document.fonts&&document.fonts.load)
  ?Promise.race([document.fonts.load('700 100px "Playfair Display"'),new Promise(r=>setTimeout(r,1500))])
  :Promise.resolve();
fontReady.then(start,start);
</script>
""".replace("__WORDS__", json.dumps(["Happy", "Birthday", HER_NAME, "🎂"]))
components.html(HERO_HTML, height=330)
st.markdown(
    '<div class="sub">I made this little page just for you.</div>'
    '<div class="hint">scroll down ↓</div>',
    unsafe_allow_html=True,
)

if os.path.exists(MUSIC_FILE):
    st.markdown('<div class="note">🎵 Press play for some music</div>', unsafe_allow_html=True)
    st.audio(MUSIC_FILE)

# ====================== Memory timeline ======================
st.markdown('<div class="sec">📸 Some memories I love</div>', unsafe_allow_html=True)

items = []
for i, (title, text) in enumerate(MEMORIES, start=1):
    rot = -2 if i % 2 else 2
    path = find_image(i)
    b64 = load_b64(path, 800) if path else None
    if b64:
        top = (
            f'<div class="polaroid"><img src="data:image/jpeg;base64,{b64}">'
            f'<div class="cap">{html.escape(title)}</div></div>'
        )
    else:
        top = f'<div class="chip">{html.escape(title)}</div>'
    items.append(
        f'<div class="tl-item" style="--rot:{rot}deg">{top}'
        f'<div class="tl-text">{html.escape(text)}</div></div>'
    )
st.markdown('<div class="timeline">' + "".join(items) + "</div>", unsafe_allow_html=True)

# ====================== 3D photo carousel ======================
extra_paths = [find_image(n) for n in range(len(MEMORIES) + 1, 61)]
extra_b64 = [load_b64(p, 600) for p in extra_paths if p]
extra_b64 = [b for b in extra_b64 if b]

if extra_b64:
    st.markdown('<div class="sec">🌸 A few more moments</div>', unsafe_allow_html=True)
    st.markdown('<div class="note">Swipe, drag, tap the arrows, or tap a photo</div>', unsafe_allow_html=True)

    cards = "".join(
        f'<div class="card"><img src="data:image/jpeg;base64,{b}"></div>' for b in extra_b64
    )
    carousel_html = """
    <style>
    body{margin:0;background:transparent;font-family:sans-serif;overflow:hidden;color:#f1e6f5}
    .stage{position:relative;height:400px;perspective:1100px;overflow:hidden;touch-action:pan-y;user-select:none}
    .card{position:absolute;left:50%;top:50%;border-radius:18px;overflow:hidden;background:#241532;
          border:3px solid rgba(255,182,213,.55);box-shadow:0 14px 44px rgba(0,0,0,.65);cursor:pointer;
          transition:transform .8s cubic-bezier(.22,.8,.3,1),opacity .8s,filter .8s}
    .card img{width:100%;height:100%;object-fit:cover;object-position:center 30%;display:block;pointer-events:none}
    .ctrl{display:flex;align-items:center;justify-content:center;gap:22px;margin-top:6px}
    .ctrl button{width:46px;height:46px;border-radius:50%;border:none;font-size:22px;color:#fff;cursor:pointer;
                 background:linear-gradient(135deg,#ff6fa5,#b07cff);box-shadow:0 0 18px rgba(255,111,165,.5)}
    #cnt{min-width:64px;text-align:center;font-size:15px;letter-spacing:1px;color:#ffb6d5}
    </style>
    <div class="stage" id="stage">__CARDS__</div>
    <div class="ctrl"><button id="prev">&#8249;</button><div id="cnt"></div><button id="next">&#8250;</button></div>
    <script>
    const cards=[...document.querySelectorAll('.card')];
    const n=cards.length; let cur=0, timer=null, sx=null, moved=false;
    const cnt=document.getElementById('cnt');
    function render(){
      const W=document.body.clientWidth||600;
      const cw=Math.min(240,W*0.52), ch=cw*1.33, gap=Math.min(150,W*0.27);
      cards.forEach((c,i)=>{
        let d=i-cur; if(d>n/2)d-=n; if(d<-n/2)d+=n;
        const a=Math.abs(d);
        c.style.width=cw+'px'; c.style.height=ch+'px';
        if(a>3){c.style.opacity=0;c.style.pointerEvents='none';
          c.style.transform='translate(-50%,-50%) translateX('+(d*gap)+'px) scale(.4)';return;}
        c.style.opacity=1-a*0.2; c.style.pointerEvents='auto'; c.style.zIndex=10-a;
        c.style.transform='translate(-50%,-50%) translateX('+(d*gap)+'px) translateZ('+(-a*110)+'px) rotateY('+(-d*30)+'deg) scale('+(1-a*0.06)+')';
        c.style.filter=a===0?'none':'brightness(.55)';
        c.onclick=()=>{if(!moved)go(i);};
      });
      cnt.textContent=(cur+1)+' / '+n;
    }
    function go(i){cur=((i%n)+n)%n;render();restart();}
    function restart(){clearInterval(timer);timer=setInterval(()=>{cur=(cur+1)%n;render();},3200);}
    document.getElementById('prev').onclick=()=>go(cur-1);
    document.getElementById('next').onclick=()=>go(cur+1);
    document.addEventListener('pointerdown',e=>{sx=e.clientX;moved=false;});
    document.addEventListener('pointerup',e=>{
      if(sx===null)return; const dx=e.clientX-sx;
      if(Math.abs(dx)>40){moved=true;go(dx<0?cur+1:cur-1);} sx=null;
    });
    addEventListener('resize',render); render(); restart();
    </script>
    """.replace("__CARDS__", cards)
    components.html(carousel_html, height=480)

# ====================== Flip cards ======================
st.markdown('<div class="sec">💛 Things I appreciate about you</div>', unsafe_allow_html=True)
st.markdown('<div class="note">Tap a card to flip it</div>', unsafe_allow_html=True)

fronts = ["💖", "🌷", "✨", "🌟", "🎀", "🦋", "🌈", "💫"]
flip_cards = "".join(
    f'<div class="fc"><div class="in"><div class="f"><div>{fronts[i % len(fronts)]}</div><small>tap me</small></div>'
    f'<div class="b">{html.escape(t)}</div></div></div>'
    for i, t in enumerate(APPRECIATIONS)
)
flip_html = """
<style>
__FONTS__
body{margin:0;background:transparent}
.grid{display:grid;grid-template-columns:repeat(2,1fr);gap:14px;padding:6px}
.fc{perspective:900px;height:170px;cursor:pointer}
.in{position:relative;width:100%;height:100%;transition:transform .8s;transform-style:preserve-3d}
.fc.flip .in{transform:rotateY(180deg)}
.f,.b{position:absolute;inset:0;backface-visibility:hidden;-webkit-backface-visibility:hidden;border-radius:18px;
      display:flex;align-items:center;justify-content:center;text-align:center;padding:14px;box-sizing:border-box}
.f{flex-direction:column;background:linear-gradient(135deg,#ff6fa5,#b07cff);color:#fff;font-size:38px;
   box-shadow:0 8px 26px rgba(255,111,165,.35)}
.f small{font-size:12px;opacity:.9;margin-top:6px;letter-spacing:1.5px;font-family:'Poppins',sans-serif;text-transform:uppercase}
.b{transform:rotateY(180deg);background:rgba(40,22,62,.95);border:1px solid rgba(255,182,213,.5);
   color:#fff;font-family:'Poppins',sans-serif;font-size:15px;line-height:1.55;box-shadow:0 8px 26px rgba(0,0,0,.45)}
</style>
<div class="grid">__CARDS__</div>
<script>
document.querySelectorAll('.fc').forEach(c => c.onclick = () => c.classList.toggle('flip'));
</script>
""".replace("__FONTS__", FONTS_IMPORT).replace("__CARDS__", flip_cards)
rows = math.ceil(len(APPRECIATIONS) / 2)
components.html(flip_html, height=rows * 184 + 20)

# ====================== Open-when envelopes ======================
if OPEN_WHEN:
    st.markdown('<div class="sec">💌 Little letters for you</div>', unsafe_allow_html=True)
    st.markdown('<div class="note">Tap an envelope to open it</div>', unsafe_allow_html=True)
    env_html = """
    <style>
    __FONTS__
    body{margin:0;background:transparent;font-family:'Poppins',sans-serif;overflow:hidden}
    .wrap{position:relative;height:100vh}
    .grid{display:grid;grid-template-columns:repeat(2,1fr);gap:16px;padding:8px}
    .env{position:relative;height:124px;border-radius:10px;cursor:pointer;overflow:hidden;
         background:linear-gradient(135deg,#f6e7d8,#e8c9b6);box-shadow:0 10px 26px rgba(0,0,0,.5);
         display:flex;align-items:flex-end;justify-content:center;text-align:center;padding:0 12px 14px;box-sizing:border-box;
         transition:transform .3s,box-shadow .3s;color:#5a3045;font-family:'Playfair Display',serif;font-style:italic;font-size:15px;line-height:1.3}
    .env:hover{transform:translateY(-5px);box-shadow:0 16px 34px rgba(255,111,165,.4)}
    .env::before{content:"";position:absolute;top:0;left:0;right:0;height:58%;background:#e2bda6;
                 clip-path:polygon(0 0,100% 0,50% 100%)}
    .env .seal{position:absolute;top:30%;left:50%;transform:translate(-50%,-50%);font-size:24px;
               filter:drop-shadow(0 2px 4px rgba(0,0,0,.35))}
    .letter{display:none;position:absolute;inset:0;align-items:center;justify-content:center;
            background:rgba(10,6,20,.85);z-index:5}
    .letter.show{display:flex}
    .paper{width:min(90%,470px);background:#fdf6ee;color:#4a2a3b;border-radius:10px;padding:24px 22px;
           box-shadow:0 20px 50px rgba(0,0,0,.6);text-align:center;font-family:'Playfair Display',serif;
           animation:pop .55s cubic-bezier(.2,.9,.3,1.2)}
    @keyframes pop{from{opacity:0;transform:translateY(40px) scale(.85) rotate(-3deg)}to{opacity:1;transform:none}}
    .paper h3{margin:0 0 12px;font-size:21px;color:#b03a6a;font-style:italic}
    .paper p{margin:0 0 18px;font-size:17px;line-height:1.65}
    .paper button{border:none;border-radius:24px;padding:9px 22px;color:#fff;cursor:pointer;font-size:14px;
                  background:linear-gradient(90deg,#ff6fa5,#b07cff)}
    </style>
    <div class="wrap">
      <div class="grid" id="g"></div>
      <div class="letter" id="L"><div class="paper"><h3 id="LT"></h3><p id="LB"></p><button id="X">Close 💛</button></div></div>
    </div>
    <script>
    const DATA=__DATA__;
    const g=document.getElementById('g'),L=document.getElementById('L');
    DATA.forEach(d=>{
      const e=document.createElement('div');e.className='env';
      const s=document.createElement('div');s.className='seal';s.textContent='💌';
      const t=document.createElement('span');t.textContent=d[0];
      e.appendChild(s);e.appendChild(t);
      e.onclick=()=>{document.getElementById('LT').textContent=d[0];
        document.getElementById('LB').textContent=d[1];L.classList.add('show');};
      g.appendChild(e);
    });
    document.getElementById('X').onclick=()=>L.classList.remove('show');
    L.onclick=e=>{if(e.target===L)L.classList.remove('show');};
    </script>
    """.replace("__FONTS__", FONTS_IMPORT).replace("__DATA__", json.dumps([[a, b] for a, b in OPEN_WHEN]))
    env_rows = math.ceil(len(OPEN_WHEN) / 2)
    components.html(env_html, height=max(400, env_rows * 142 + 24))

# ====================== Birthday cake ======================
st.markdown('<div class="sec">🎂 Make a wish</div>', unsafe_allow_html=True)

cake_html = """
<style>
__FONTS__
body{margin:0;background:transparent;font-family:'Poppins',sans-serif;text-align:center;color:#f1e6f5;overflow:hidden}
.scene{position:relative;height:270px;display:flex;justify-content:center;align-items:flex-end;cursor:pointer}
.cake{position:relative;width:240px;height:215px}
.plate{position:absolute;bottom:0;left:-24px;right:-24px;height:16px;border-radius:50%;
       background:linear-gradient(#efe6fa,#a99bc4);box-shadow:0 8px 20px rgba(0,0,0,.5)}
.t2{position:absolute;bottom:8px;left:0;width:240px;height:78px;border-radius:14px;
    background:linear-gradient(180deg,#c79bff,#8e5bd9)}
.t1{position:absolute;bottom:84px;left:40px;width:160px;height:62px;border-radius:14px 14px 10px 10px;
    background:linear-gradient(180deg,#ffc2dc,#ff7fb0)}
.t1::before,.t2::before{content:"";position:absolute;top:0;left:0;right:0;height:16px;border-radius:14px 14px 0 0;background:#fff4fa}
.t1::after,.t2::after{content:"";position:absolute;top:14px;left:0;right:0;height:14px;
    background:radial-gradient(circle at 12px 0,#fff4fa 10px,transparent 11px) 0 0/28px 14px repeat-x}
.candles{position:absolute;bottom:146px;left:52px;width:136px;display:flex;justify-content:space-between}
.candle{position:relative;width:9px;height:36px;border-radius:3px;
        background:repeating-linear-gradient(45deg,#fff 0 6px,#ff9ec4 6px 12px)}
.flame{position:absolute;left:50%;top:-22px;width:12px;height:20px;margin-left:-6px;
       border-radius:50% 50% 50% 50%/60% 60% 40% 40%;transform-origin:50% 100%;
       background:radial-gradient(circle at 50% 70%,#fff7b0,#ffb52e 60%,#ff6a00);
       box-shadow:0 0 18px 8px rgba(255,170,40,.55);animation:fl .35s ease-in-out infinite alternate;
       transition:opacity .5s,transform .5s}
@keyframes fl{from{transform:scale(1,1) rotate(-3deg)}to{transform:scale(.9,1.12) rotate(3deg)}}
.candle.out .flame{opacity:0;transform:scale(0);animation:none}
#msg{font-family:'Playfair Display',serif;font-size:19px;color:#ffb6d5;margin:14px 8px 10px;min-height:28px}
#b{border:none;border-radius:30px;padding:11px 24px;font-size:15px;color:#fff;cursor:pointer;
   background:linear-gradient(90deg,#ff6fa5,#b07cff);box-shadow:0 0 22px rgba(255,111,165,.5)}
canvas{position:fixed;inset:0;pointer-events:none}
</style>
<div class="scene" id="scene">
  <div class="cake">
    <div class="candles">
      <div class="candle"><div class="flame"></div></div><div class="candle"><div class="flame"></div></div>
      <div class="candle"><div class="flame"></div></div><div class="candle"><div class="flame"></div></div>
      <div class="candle"><div class="flame"></div></div>
    </div>
    <div class="t1"></div><div class="t2"></div><div class="plate"></div>
  </div>
</div>
<div id="msg">Close your eyes and make a wish ✨</div>
<button id="b">Blow out the candles 🌬️</button>
<canvas id="c"></canvas>
<script>
const WISH = __WISH__;
const START = "Close your eyes and make a wish ✨";
const msg=document.getElementById('msg'), btn=document.getElementById('b');
const cv=document.getElementById('c'), ctx=cv.getContext('2d');
function size(){cv.width=innerWidth;cv.height=innerHeight} size(); addEventListener('resize',size);
let ps=[], run=false, blown=false;
function boom(){
  const cols=['#ff6fa5','#ffb6d5','#b07cff','#ffe29a','#7fd6ff','#ffffff'];
  for(let i=0;i<160;i++) ps.push({x:cv.width/2,y:cv.height*0.5,vx:(Math.random()-.5)*15,vy:-Math.random()*13-4,
    g:.28,s:Math.random()*7+4,c:cols[i%cols.length],r:Math.random()*6,vr:(Math.random()-.5)*.4,life:150+Math.random()*60});
  if(!run){run=true;loop();}
}
function loop(){
  ctx.clearRect(0,0,cv.width,cv.height);
  ps.forEach(p=>{p.vy+=p.g;p.x+=p.vx;p.y+=p.vy;p.r+=p.vr;p.life--;
    ctx.save();ctx.translate(p.x,p.y);ctx.rotate(p.r);ctx.fillStyle=p.c;
    ctx.globalAlpha=Math.max(0,Math.min(1,p.life/40));ctx.fillRect(-p.s/2,-p.s/2,p.s,p.s*.6);ctx.restore();});
  ps=ps.filter(p=>p.life>0&&p.y<cv.height+40);
  if(ps.length) requestAnimationFrame(loop); else run=false;
}
function toggle(){
  const cs=[...document.querySelectorAll('.candle')];
  if(!blown){
    cs.forEach((c,i)=>setTimeout(()=>c.classList.add('out'),i*150));
    setTimeout(boom,900);
    msg.textContent=WISH; btn.textContent="Light them again 🕯️"; blown=true;
  } else {
    cs.forEach(c=>c.classList.remove('out'));
    msg.textContent=START; btn.textContent="Blow out the candles 🌬️"; blown=false;
  }
}
btn.onclick=toggle; document.getElementById('scene').onclick=toggle;
</script>
""".replace("__FONTS__", FONTS_IMPORT).replace("__WISH__", json.dumps(WISH_TEXT))
components.html(cake_html, height=400)

# ====================== Lantern sky ======================
st.markdown('<div class="sec">🏮 Send a wish to the sky</div>', unsafe_allow_html=True)
st.markdown('<div class="note">Type a wish and watch it float away. It stays only on your screen.</div>',
            unsafe_allow_html=True)

lantern_html = """
<style>
__FONTS__
body{margin:0;background:transparent;overflow:hidden;font-family:'Poppins',sans-serif}
.sky{position:relative;height:100vh;border-radius:20px;overflow:hidden;
     background:linear-gradient(180deg,#0a0620 0%,#1b1040 55%,#3a1850 100%);
     border:1px solid rgba(255,182,213,.3);box-shadow:0 10px 40px rgba(0,0,0,.5)}
canvas{position:absolute;inset:0;width:100%;height:100%}
.bar{position:absolute;left:0;right:0;bottom:0;display:flex;gap:8px;padding:12px;box-sizing:border-box;
     background:linear-gradient(0deg,rgba(10,6,32,.95),rgba(10,6,32,0))}
.bar input{flex:1;min-width:0;border:1px solid rgba(255,182,213,.5);background:rgba(255,255,255,.1);color:#fff;
           border-radius:24px;padding:11px 16px;font-size:15px;outline:none;font-family:inherit}
.bar input::placeholder{color:#cdb8dc}
.bar button{border:none;border-radius:24px;padding:0 18px;color:#fff;font-size:14px;cursor:pointer;white-space:nowrap;
            background:linear-gradient(90deg,#ff9a3c,#ff6fa5);box-shadow:0 0 18px rgba(255,150,60,.5)}
</style>
<div class="sky"><canvas id="c"></canvas>
<div class="bar"><input id="w" maxlength="60" placeholder="Type a wish..."><button id="go">Release 🏮</button></div></div>
<script>
const cv=document.getElementById('c'),ctx=cv.getContext('2d');
let W=0,H=0,dpr=1,stars=[],lan=[];
function size(){dpr=Math.min(devicePixelRatio||1,2);W=cv.clientWidth;H=cv.clientHeight;
  cv.width=W*dpr;cv.height=H*dpr;ctx.setTransform(dpr,0,0,dpr,0,0);
  stars=[];for(let i=0;i<90;i++)stars.push({x:Math.random()*W,y:Math.random()*H*.85,r:Math.random()*1.4+.3,p:Math.random()*6});}
size();addEventListener('resize',size);
function wrap(t){const w=t.split(' '),lines=[];let l='';
  w.forEach(x=>{if((l+' '+x).trim().length>16&&l){lines.push(l);l=x;}else{l=(l+' '+x).trim();}});
  if(l)lines.push(l);return lines.slice(0,3);}
function launch(t){lan.push({x:W*(.15+Math.random()*.7),y:H-70,vy:-(.4+Math.random()*.3),ph:Math.random()*6,lines:wrap(t||'✨')});}
function drawLantern(l,t){
  const x=l.x+Math.sin(t*.0012+l.ph)*16,y=l.y;
  const fade=Math.max(0,Math.min(1,(y+40)/(H*.25)));
  ctx.globalAlpha=fade;
  const g=ctx.createRadialGradient(x,y,4,x,y,80);
  g.addColorStop(0,'rgba(255,170,60,.45)');g.addColorStop(1,'rgba(255,170,60,0)');
  ctx.fillStyle=g;ctx.beginPath();ctx.arc(x,y,80,0,6.283);ctx.fill();
  const b=ctx.createLinearGradient(x,y-20,x,y+22);
  b.addColorStop(0,'#ffd27a');b.addColorStop(1,'#ff8a3c');
  ctx.fillStyle=b;ctx.beginPath();
  ctx.moveTo(x-14,y-20);ctx.lineTo(x+14,y-20);ctx.lineTo(x+22,y+22);ctx.lineTo(x-22,y+22);ctx.closePath();ctx.fill();
  ctx.fillStyle='rgba(255,250,200,.9)';ctx.beginPath();ctx.arc(x,y+6,6+Math.sin(t*.02)*1.2,0,6.283);ctx.fill();
  ctx.fillStyle='rgba(255,236,200,'+(.95*fade)+')';ctx.font='13px Poppins, sans-serif';ctx.textAlign='center';
  l.lines.forEach((s,i)=>ctx.fillText(s,x,y+44+i*16));
  ctx.globalAlpha=1;
}
function frame(t){
  ctx.clearRect(0,0,W,H);
  stars.forEach(s=>{ctx.globalAlpha=.35+.65*Math.abs(Math.sin(t*.0012+s.p));ctx.fillStyle='#fff';
    ctx.beginPath();ctx.arc(s.x,s.y,s.r,0,6.283);ctx.fill();});
  ctx.globalAlpha=1;
  for(let i=lan.length-1;i>=0;i--){const l=lan[i];l.y+=l.vy;if(l.y<-80){lan.splice(i,1);continue;}drawLantern(l,t);}
  requestAnimationFrame(frame);
}
requestAnimationFrame(frame);
const inp=document.getElementById('w');
function send(){launch(inp.value.trim());inp.value='';}
document.getElementById('go').onclick=send;
inp.addEventListener('keydown',e=>{if(e.key==='Enter')send();});
</script>
""".replace("__FONTS__", FONTS_IMPORT)
components.html(lantern_html, height=430)

# ====================== Optional playlist ======================
if SPOTIFY_EMBED:
    st.markdown('<div class="sec">🎧 Songs for your day</div>', unsafe_allow_html=True)
    components.iframe(SPOTIFY_EMBED, height=152)

# ====================== Time shining counter (optional) ======================
if BIRTH_DATE:
    st.markdown('<div class="sec">⏳ You have been shining for</div>', unsafe_allow_html=True)
    components.html("""
    <style>__FONTS__
    body{margin:0;background:transparent;text-align:center;font-family:'Playfair Display',serif;color:#ffb6d5}
    #t{font-size:clamp(24px,7vw,38px);font-weight:700;text-shadow:0 0 22px rgba(255,140,190,.6)}
    small{font-family:Poppins,sans-serif;opacity:.7;font-size:13px}</style>
    <div id="t"></div><small>and counting ✨</small>
    <script>const b=new Date("__B__T00:00:00+05:30");
    setInterval(()=>{const s=Math.floor((new Date()-b)/1000);
    document.getElementById('t').textContent=Math.floor(s/86400).toLocaleString()+' days, '+Math.floor(s%86400/3600)+' hrs, '+Math.floor(s%3600/60)+' min, '+(s%60)+' sec';},1000);</script>
    """.replace("__FONTS__", FONTS_IMPORT).replace("__B__", BIRTH_DATE.isoformat()), height=90)

# ====================== Scratch card ======================
st.markdown('<div class="sec">🪙 Scratch to reveal</div>', unsafe_allow_html=True)
scratch_html = """
<style>__FONTS__
body{margin:0;background:transparent;font-family:'Playfair Display',serif}
#k{position:relative;width:min(92%,420px);height:170px;margin:10px auto;border-radius:20px;overflow:hidden;
 background:linear-gradient(135deg,#ffe29a,#ff9ec4);display:flex;align-items:center;justify-content:center;
 text-align:center;padding:20px;box-sizing:border-box;color:#4a2a3b;font-size:21px;font-style:italic;line-height:1.5;
 box-shadow:0 0 40px rgba(255,182,213,.4)}
canvas{position:absolute;inset:0;width:100%;height:100%;touch-action:none;cursor:crosshair}</style>
<div id="k"><span id="t"></span><canvas id="c"></canvas></div>
<script>
document.getElementById('t').textContent=__TEXT__;
const k=document.getElementById('k'),c=document.getElementById('c'),x=c.getContext('2d');
c.width=k.clientWidth;c.height=k.clientHeight;
const g=x.createLinearGradient(0,0,c.width,c.height);
g.addColorStop(0,'#b9b3c9');g.addColorStop(.5,'#ebe6f3');g.addColorStop(1,'#9d96b3');
x.fillStyle=g;x.fillRect(0,0,c.width,c.height);
x.fillStyle='#5b5470';x.font='20px sans-serif';x.textAlign='center';x.fillText('✨ scratch here ✨',c.width/2,c.height/2+7);
let down=false,done=false,n=0;
function sc(e){if(!down||done)return;const r=c.getBoundingClientRect();
 x.globalCompositeOperation='destination-out';x.beginPath();x.arc(e.clientX-r.left,e.clientY-r.top,24,0,6.283);x.fill();
 if(++n%8===0){const d=x.getImageData(0,0,c.width,c.height).data;let z=0;
  for(let i=3;i<d.length;i+=64)if(d[i]===0)z++;
  if(z/(d.length/64)>.5){done=true;c.style.transition='opacity 1s';c.style.opacity=0;}}}
c.addEventListener('pointerdown',e=>{down=true;c.setPointerCapture(e.pointerId);sc(e);});
c.addEventListener('pointermove',sc);c.addEventListener('pointerup',()=>down=false);
</script>
""".replace("__FONTS__", FONTS_IMPORT).replace("__TEXT__", json.dumps(SCRATCH_TEXT))
components.html(scratch_html, height=210)

# ====================== Music box + forecast cookie ======================
st.markdown('<div class="sec">🎼 A little music box</div>', unsafe_allow_html=True)
music_html = """
<style>__FONTS__
body{margin:0;background:transparent;text-align:center;font-family:'Playfair Display',serif;color:#ffb6d5}
button{border:none;border-radius:30px;padding:13px 26px;font-size:16px;color:#fff;cursor:pointer;
 background:linear-gradient(90deg,#ff6fa5,#b07cff);box-shadow:0 0 22px rgba(255,111,165,.5)}
#n{height:44px;font-size:30px;margin-top:10px}</style>
<button id="b">🎼 Play the music box</button><div id="n"></div>
<script>
const n=document.getElementById('n');
const N=[[392,.75],[392,.25],[440,1],[392,1],[523,1],[494,2],[392,.75],[392,.25],[440,1],[392,1],[587,1],[523,2],
[392,.75],[392,.25],[784,1],[659,1],[523,1],[494,1],[440,2],[698,.75],[698,.25],[659,1],[523,1],[587,1],[523,2]];
let ac,busy=false;
document.getElementById('b').onclick=()=>{
 if(busy)return;busy=true;ac=ac||new(window.AudioContext||window.webkitAudioContext)();
 let t=ac.currentTime+.1;const bt=.46;
 N.forEach(([f,d])=>{[1,2].forEach(m=>{const o=ac.createOscillator(),g=ac.createGain();
  o.type=m==1?'triangle':'sine';o.frequency.value=f*m;o.connect(g);g.connect(ac.destination);
  g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(m==1?.28:.07,t+.01);
  g.gain.exponentialRampToValueAtTime(.001,t+d*bt+.6);o.start(t);o.stop(t+d*bt+.7);});
  setTimeout(()=>{n.textContent=['🎵','🎶','✨','💖'][Math.random()*4|0]},(t-ac.currentTime)*1000);
  t+=d*bt;});
 setTimeout(()=>{busy=false;n.textContent='💛'},(t-ac.currentTime)*1000+800);};
</script>
""".replace("__FONTS__", FONTS_IMPORT)
components.html(music_html, height=120)

st.markdown('<div class="sec">🥠 Your 2027 forecast</div>', unsafe_allow_html=True)
fortune_html = """
<style>__FONTS__
body{margin:0;background:transparent;text-align:center;font-family:'Playfair Display',serif}
button{border:none;border-radius:30px;padding:13px 26px;font-size:16px;color:#fff;cursor:pointer;
 background:linear-gradient(90deg,#ffb347,#ff6fa5);box-shadow:0 0 22px rgba(255,150,80,.5)}
#f{margin:18px auto 0;max-width:460px;min-height:64px;font-size:20px;font-style:italic;line-height:1.5;color:#ffe9c7;
 transition:opacity .25s;opacity:0}</style>
<button id="b">🥠 Crack open a forecast</button><div id="f"></div>
<script>
const F=__F__;let i=Math.floor(Math.random()*F.length);const f=document.getElementById('f');
document.getElementById('b').onclick=()=>{f.style.opacity=0;
 setTimeout(()=>{f.textContent=F[i++%F.length];f.style.opacity=1;},250);};
</script>
""".replace("__FONTS__", FONTS_IMPORT).replace("__F__", json.dumps(FORECAST))
components.html(fortune_html, height=170)


# ====================== Friends hug animation ======================
st.markdown('<div class="sec">🤗 Friends forever</div>', unsafe_allow_html=True)

hug_html = """
<style>
__FONTS__
body{margin:0;background:transparent;text-align:center;cursor:pointer;user-select:none}
svg{width:100%;max-width:460px;display:block;margin:0 auto;overflow:visible}
#cap{font-family:'Playfair Display',serif;font-style:italic;font-size:22px;color:#ffb6d5;margin-top:4px;opacity:0;
     text-shadow:0 0 18px rgba(255,140,190,.5)}
small{display:block;font-family:Poppins,sans-serif;font-size:12px;color:#cdb8dc;opacity:.7;margin-top:6px}
</style>
<svg id="s" viewBox="0 0 400 200"></svg>
<div id="cap"></div><small>tap to replay</small>
<script>
const CAP=__CAP__;
const S=document.getElementById('s'), capEl=document.getElementById('cap');
capEl.textContent=CAP;

function person(p,boy){
  const skin='#ffd9b8', hair=boy?'#3a2418':'#6b3a1f', top=boy?'#5b8def':'#ff7fb0', leg=boy?'#2f3f6b':skin;
  const limb=(id,x1,y1,x2,y2,col)=>'<g id="'+p+id+'"><line x1="'+x1+'" y1="'+y1+'" x2="'+x2+'" y2="'+y2+
    '" stroke="'+col+'" stroke-width="6" stroke-linecap="round"/></g>';
  return '<g id="'+p+'pos"><ellipse cx="0" cy="2" rx="20" ry="4" fill="rgba(0,0,0,.35)"/>'
    +'<g id="'+p+'flip"><g id="'+p+'lean">'
    + limb('l1',0,-32,0,0,leg) + limb('l2',0,-32,0,0,leg)
    + (boy?'':'<ellipse cx="-9" cy="-68" rx="8" ry="14" fill="'+hair+'"/>')
    + limb('a2',0,-56,0,-34,boy?top:skin)
    + '<rect x="-9" y="-64" width="18" height="34" rx="8" fill="'+top+'"/>'
    + (boy?'':'<path d="M-9,-40 L9,-40 L16,-27 L-16,-27Z" fill="'+top+'"/>')
    + '<circle cx="0" cy="-76" r="14" fill="'+skin+'"/>'
    + '<path d="M-14,-76 A14,14 0 0 1 14,-76 Q4,-85 -14,-76Z" fill="'+hair+'"/>'
    + '<circle cx="5" cy="-77" r="1.9" fill="#2a1a22"/>'
    + '<path d="M3,-71 Q7,-67 11,-71" stroke="#b0504a" stroke-width="1.5" fill="none" stroke-linecap="round"/>'
    + '<circle cx="9" cy="-72" r="2.6" fill="#ff9ab0" opacity=".5"/>'
    + limb('a1',0,-56,0,-34,boy?top:skin)
    + '</g></g></g>';
}

let html='<line x1="10" y1="170" x2="390" y2="170" stroke="rgba(255,182,213,.35)" stroke-width="2" stroke-linecap="round"/>';
[[60,'🌼'],[120,'🌸'],[285,'🌷'],[340,'🌼']].forEach(f=>{
  html+='<text x="'+f[0]+'" y="172" font-size="13" text-anchor="middle">'+f[1]+'</text>';});
html+=person('b',true)+person('g',false);
for(let i=0;i<5;i++){
  html+='<text id="sp'+i+'" x="'+(170+i*15)+'" y="90" font-size="14" text-anchor="middle" opacity="0">✨</text>';}
S.innerHTML=html;

const E={};
['b','g'].forEach(p=>['pos','flip','lean','l1','l2','a1','a2'].forEach(k=>E[p+k]=document.getElementById(p+k)));
const SP=[0,1,2,3,4].map(i=>document.getElementById('sp'+i));

function pose(p,x,dir,lean,hop,l1,l2,a1,a2){
  E[p+'pos'].setAttribute('transform','translate('+x+',170)');
  E[p+'flip'].setAttribute('transform','scale('+dir+',1)');
  E[p+'lean'].setAttribute('transform','translate(0,'+hop+') rotate('+lean+')');
  E[p+'l1'].setAttribute('transform','rotate('+l1+' 0 -32)');
  E[p+'l2'].setAttribute('transform','rotate('+l2+' 0 -32)');
  E[p+'a1'].setAttribute('transform','rotate('+a1+' 0 -56)');
  E[p+'a2'].setAttribute('transform','rotate('+a2+' 0 -56)');
}
const clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
const ease=v=>v*v*(3-2*v);
const T=9, RUN=3.8;
let t0=performance.now();
document.body.onclick=()=>{t0=performance.now();};

function frame(now){
  const t=((now-t0)/1000)%T;
  const p=clamp(t/RUN,1e-6,1), e=1-(1-p)*(1-p);
  const bx=30+152*e, gx=370-152*e;
  const h=ease(clamp((t-RUN)/0.8,0,1));
  const run=clamp((1-p)*5,0,1)*(t<RUN?1:0);
  const sw=Math.sin(t*15);
  const l1=sw*35*run, l2=-sw*35*run;
  const as=sw*45*run*(1-h);
  const tt=Math.max(0,t-RUN-0.8);
  const hop=-Math.abs(sw)*3*run - (h>=1?2*Math.abs(Math.sin(tt*4)):0);
  const lean=6*run*(1-h)+10*h+(h>=1?Math.sin(tt*3)*1.5:0);
  pose('b',bx, 1,lean,hop,l1,l2, as-95*h, -as-80*h);
  pose('g',gx,-1,lean,hop,l2,l1, -as-95*h, as-80*h);

  const op=t>T-0.7?(T-t)/0.7:1;
  S.style.opacity=op;
  capEl.style.opacity=clamp((t-RUN-0.6)/0.8,0,1)*op;
  const sp=clamp((t-RUN-0.5)/0.5,0,1)*op;
  SP.forEach((el,i)=>{
    const m=(t*22+i*17)%44;
    el.setAttribute('y',100-m);
    el.setAttribute('opacity',sp*(1-m/44));
  });
  requestAnimationFrame(frame);
}
requestAnimationFrame(frame);
</script>
""".replace("__FONTS__", FONTS_IMPORT).replace("__CAP__", json.dumps(HUG_CAPTION))
components.html(hug_html, height=300)

# ====================== Personal voice note ======================
if os.path.exists(VOICE_FILE):
    st.markdown('<div class="sec">🎙️ A message for you</div>', unsafe_allow_html=True)
    st.markdown('<div class="note">Press play (headphones recommended)</div>', unsafe_allow_html=True)
    st.audio(VOICE_FILE)

# ====================== Handwritten letter ======================
if LETTER.strip():
    st.markdown('<div class="sec">✉️ A letter for you</div>', unsafe_allow_html=True)
    letter_body = html.escape(LETTER.strip()).replace("\n", "<br>")
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Caveat:wght@500;600&display=swap');
        .letter-paper{
            max-width:560px; margin:0 auto; padding:2rem 1.8rem; border-radius:6px;
            background:#fdf6ee; color:#4a2a3b !important;
            font-family:'Caveat',cursive; font-size:1.55rem; line-height:1.55;
            box-shadow:0 16px 40px rgba(0,0,0,.55); transform:rotate(-0.8deg);
            background-image:repeating-linear-gradient(transparent 0 37px, rgba(176,58,106,.12) 37px 38px);
        }
        </style>
        <div class="letter-paper">""" + letter_body + f"""<br><br>— {html.escape(SENDER)}</div>
        """,
        unsafe_allow_html=True,
    )


# ====================== Final surprise ======================
st.markdown('<div class="sec">🎁 One last thing</div>', unsafe_allow_html=True)

if "opened" not in st.session_state:
    st.session_state.opened = False

if st.button("✨ Open your final surprise ✨"):
    st.session_state.opened = True
    st.balloons()

if st.session_state.opened:
    sign = f"— {SENDER}" if SENDER else ""
    lines = math.ceil(len(FINAL_MESSAGE) / 34) + 1
    box_h = 70 + lines * 34 + (36 if sign else 0)
    final_html = """
    <style>
    __FONTS__
    body{margin:0;background:transparent}
    .box{margin:8px auto;max-width:560px;padding:26px 22px;border-radius:20px;text-align:center;
         background:linear-gradient(135deg,rgba(255,111,165,.18),rgba(176,124,255,.18));
         border:1px solid rgba(255,182,213,.5);box-shadow:0 0 40px rgba(255,111,165,.3);
         color:#fff;font-family:'Playfair Display',serif;font-size:21px;line-height:1.6;min-height:__MIN__px;box-sizing:border-box}
    .cur{display:inline-block;width:2px;background:#ffb6d5;margin-left:3px;animation:bl 1s infinite}
    @keyframes bl{50%{opacity:0}}
    .sign{margin-top:14px;font-size:17px;color:#ffb6d5;opacity:0;transition:opacity 1.5s}
    </style>
    <div class="box"><span id="t"></span><span class="cur">&nbsp;</span><div class="sign" id="s"></div></div>
    <script>
    const chars = Array.from(__TEXT__); const sign = __SIGN__; let i = 0;
    function type(){
      if (i < chars.length){ document.getElementById('t').textContent += chars[i++]; setTimeout(type, 50); }
      else { const s = document.getElementById('s'); s.textContent = sign; s.style.opacity = 1; }
    }
    type();
    </script>
    """.replace("__FONTS__", FONTS_IMPORT).replace("__MIN__", str(box_h - 20)) \
       .replace("__TEXT__", json.dumps(FINAL_MESSAGE)).replace("__SIGN__", json.dumps(sign))
    components.html(final_html, height=box_h + 30)

    fw_html = """
    <style>body{margin:0;background:transparent}
    canvas{display:block;width:100%;height:100vh;border-radius:20px;background:#05030f;cursor:pointer;
    border:1px solid rgba(255,182,213,.3)}</style><canvas id="c"></canvas>
    <script>
    const c=document.getElementById('c'),x=c.getContext('2d');let W,H,P=[],R=[];
    function sz(){W=c.width=c.clientWidth;H=c.height=c.clientHeight}sz();addEventListener('resize',sz);
    function shoot(px){R.push({x:px||W*(.15+Math.random()*.7),y:H,vy:-(7+Math.random()*3),ty:H*(.15+Math.random()*.35),h:Math.random()*360});}
    function boom(r){for(let i=0;i<70;i++){const a=i/70*6.283,v=1.5+Math.random()*3.5;
     P.push({x:r.x,y:r.y,vx:Math.cos(a)*v,vy:Math.sin(a)*v,l:1,h:r.h+Math.random()*40});}}
    c.onpointerdown=e=>shoot(e.clientX-c.getBoundingClientRect().left);
    setInterval(()=>shoot(),900);shoot();
    (function f(){x.fillStyle='rgba(5,3,15,.22)';x.fillRect(0,0,W,H);
     R=R.filter(r=>{r.y+=r.vy;x.fillStyle='#fff';x.fillRect(r.x,r.y,2,6);if(r.y<=r.ty){boom(r);return false}return true});
     P=P.filter(p=>{p.vy+=.04;p.vx*=.985;p.vy*=.985;p.x+=p.vx;p.y+=p.vy;p.l-=.011;
      x.fillStyle='hsla('+p.h+',100%,65%,'+Math.max(p.l,0)+')';x.fillRect(p.x,p.y,2.5,2.5);return p.l>0});
     requestAnimationFrame(f)})();
    </script>
    """
    st.markdown('<div class="note">Tap the sky to launch more 🎆</div>', unsafe_allow_html=True)
    components.html(fw_html, height=300)

st.markdown('<div class="footer-line">Made with 💛 just for you</div>', unsafe_allow_html=True)
inject_fx()
