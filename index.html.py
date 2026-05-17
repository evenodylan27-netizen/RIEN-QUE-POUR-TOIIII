<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Dylan & Leyre 💕</title>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,600;1,300;1,400;1,600&family=Nunito:wght@300;400;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css"/>
<style>
:root{
  --bg:#07030a;--bg2:#10060f;--bg3:#180a15;
  --rose:#e8a0b4;--rose-deep:#c4617e;--heart:#e8334a;
  --gold:#d4a847;--cream:#f5e8ec;--text:#f0dde3;--muted:#a07888;
}
*{margin:0;padding:0;box-sizing:border-box;}
html{scroll-behavior:smooth;}
body{background:var(--bg);color:var(--text);font-family:'Nunito',sans-serif;font-weight:300;overflow-x:hidden;}

/* ——— FALLING HEARTS CANVAS ——— */
#hearts-canvas{position:fixed;top:0;left:0;width:100%;height:100%;pointer-events:none;z-index:1;}

/* ——— PASSWORD SCREEN ——— */
#pw-screen{
  position:fixed;inset:0;
  background:radial-gradient(ellipse at 40% 40%,#1e0b17 0%,#07030a 70%);
  display:flex;flex-direction:column;align-items:center;justify-content:center;
  z-index:1000;transition:opacity 1s ease,visibility 1s;
}
#pw-screen.hidden{opacity:0;visibility:hidden;pointer-events:none;}
.pw-lock{font-size:3.5rem;margin-bottom:1.5rem;animation:pw-pulse 2.5s ease-in-out infinite;}
@keyframes pw-pulse{0%,100%{transform:scale(1);}50%{transform:scale(1.12);}}
.pw-title{font-family:'Cormorant Garamond',serif;font-size:clamp(1.8rem,4vw,2.8rem);font-weight:300;color:var(--cream);letter-spacing:.08em;margin-bottom:.4rem;text-align:center;}
.pw-sub{color:var(--muted);font-size:.85rem;letter-spacing:.22em;margin-bottom:2.2rem;text-align:center;text-transform:uppercase;}
.pw-input{
  background:rgba(255,255,255,.04);border:1px solid rgba(232,160,180,.3);
  border-radius:50px;padding:.85rem 1.8rem;color:var(--cream);
  font-family:'Nunito',sans-serif;font-size:1.1rem;letter-spacing:.25em;
  text-align:center;outline:none;width:270px;transition:border-color .3s;display:block;margin:0 auto 1rem;
}
.pw-input:focus{border-color:var(--rose);}
.pw-input::placeholder{color:var(--muted);letter-spacing:.12em;font-size:.88rem;}
.pw-btn{
  background:linear-gradient(135deg,var(--rose-deep),var(--heart));border:none;
  border-radius:50px;padding:.85rem 2.8rem;color:#fff;
  font-family:'Nunito',sans-serif;font-size:1rem;letter-spacing:.08em;
  cursor:pointer;transition:transform .2s,box-shadow .2s;display:block;margin:0 auto;
}
.pw-btn:hover{transform:scale(1.06);box-shadow:0 10px 35px rgba(200,96,120,.45);}
.pw-err{color:#ff7090;font-size:.83rem;text-align:center;margin-top:.9rem;opacity:0;transition:opacity .3s;min-height:1.2rem;}
.pw-err.show{opacity:1;}
.pw-deco{display:flex;gap:.6rem;margin-top:2.2rem;font-size:1.3rem;animation:float-deco 3s ease-in-out infinite;}
@keyframes float-deco{0%,100%{transform:translateY(0);}50%{transform:translateY(-10px);}}
.pw-star-wrap{position:absolute;inset:0;overflow:hidden;pointer-events:none;}
.pw-star{position:absolute;width:2px;height:2px;background:var(--rose);border-radius:50%;opacity:.4;animation:twinkle var(--d,4s) ease-in-out infinite var(--delay,0s);}
@keyframes twinkle{0%,100%{opacity:.1;transform:scale(1);}50%{opacity:.6;transform:scale(1.5);}}

/* ——— MAIN ——— */
#main{display:none;}
#main.on{display:block;}
.z2{position:relative;z-index:2;}

/* ——— NAV ——— */
nav{
  position:fixed;top:0;left:0;right:0;z-index:100;
  background:rgba(7,3,10,.85);backdrop-filter:blur(20px);
  border-bottom:1px solid rgba(232,160,180,.1);
  padding:.7rem 2rem;display:flex;align-items:center;justify-content:space-between;
}
.nav-logo{font-family:'Cormorant Garamond',serif;font-size:1.15rem;color:var(--rose);letter-spacing:.08em;}
.nav-links{display:flex;gap:1.2rem;list-style:none;flex-wrap:wrap;justify-content:flex-end;}
.nav-links a{color:var(--muted);text-decoration:none;font-size:.7rem;letter-spacing:.14em;text-transform:uppercase;transition:color .3s;}
.nav-links a:hover{color:var(--rose);}

/* ——— SECTIONS ——— */
.sec{padding:100px 2rem 80px;max-width:1100px;margin:0 auto;position:relative;z-index:2;}
.sec-alt{background:var(--bg2);}
.sec-alt .sec{max-width:1100px;margin:0 auto;}
.sec-wrap{width:100%;}
.stitle{font-family:'Cormorant Garamond',serif;font-size:clamp(2rem,5vw,3rem);font-weight:300;color:var(--cream);text-align:center;margin-bottom:.5rem;letter-spacing:.05em;}
.sdiv{display:flex;align-items:center;justify-content:center;gap:1rem;margin-bottom:3rem;color:var(--rose);font-size:.75rem;letter-spacing:.22em;}
.sdiv::before,.sdiv::after{content:'';flex:1;max-width:80px;height:1px;}
.sdiv::before{background:linear-gradient(to right,transparent,var(--rose));}
.sdiv::after{background:linear-gradient(to left,transparent,var(--rose));}

/* ——— HERO ——— */
#hero{min-height:100vh;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:120px 2rem 80px;}
.hero-d{font-size:.78rem;letter-spacing:.32em;color:var(--gold);text-transform:uppercase;margin-bottom:1.5rem;animation:fade-in 1.5s ease both;}
@keyframes fade-in{from{opacity:0;transform:translateY(20px);}to{opacity:1;transform:translateY(0);}}
.hero-title{font-family:'Cormorant Garamond',serif;font-size:clamp(3.5rem,11vw,8rem);font-weight:300;line-height:1;margin-bottom:1.2rem;animation:fade-in 1.5s .3s ease both;}
.hero-title .nd{color:var(--rose);}
.hero-title .sep{color:var(--gold);font-size:.45em;vertical-align:middle;margin:0 .2em;}
.hero-title .nl{color:var(--cream);}
.hero-sub{font-family:'Cormorant Garamond',serif;font-style:italic;font-size:1.35rem;color:var(--muted);margin-bottom:3rem;animation:fade-in 1.5s .6s ease both;}
.hero-scroll{color:var(--rose);font-size:1.6rem;animation:bounce 2s ease-in-out infinite;}
@keyframes bounce{0%,100%{transform:translateY(0);}50%{transform:translateY(12px);}}

/* ——— COMPAT ——— */
.compat-box{
  background:rgba(255,255,255,.025);border:1px solid rgba(232,160,180,.14);
  border-radius:24px;padding:2.5rem;max-width:520px;margin:0 auto;text-align:center;
}
.compat-row{display:flex;gap:1rem;align-items:center;justify-content:center;margin-bottom:1.5rem;flex-wrap:wrap;}
.ci{
  background:rgba(255,255,255,.05);border:1px solid rgba(232,160,180,.25);
  border-radius:50px;padding:.75rem 1.3rem;color:var(--cream);
  font-family:'Nunito',sans-serif;font-size:1rem;text-align:center;
  outline:none;width:150px;transition:border-color .3s;
}
.ci:focus{border-color:var(--rose);}
.c-heart-sep{color:var(--heart);font-size:1.6rem;}
.cbtn{
  background:linear-gradient(135deg,var(--rose-deep),var(--heart));border:none;
  border-radius:50px;padding:.75rem 2.2rem;color:#fff;
  font-family:'Nunito',sans-serif;font-size:.9rem;cursor:pointer;
  margin-bottom:1.5rem;transition:transform .2s;
}
.cbtn:hover{transform:scale(1.05);}
.c-res{display:none;}
.c-pct{font-family:'Cormorant Garamond',serif;font-size:4rem;color:var(--rose);line-height:1;}
.c-bar-w{background:rgba(255,255,255,.08);border-radius:50px;height:10px;margin:1rem 0;overflow:hidden;}
.c-bar{height:100%;border-radius:50px;background:linear-gradient(90deg,var(--rose-deep),var(--heart),var(--gold));width:0;transition:width 1.6s ease;}
.c-msg{font-family:'Cormorant Garamond',serif;font-style:italic;font-size:1rem;color:var(--muted);margin-top:.5rem;}

/* ——— WHEEL ——— */
.wheel-wrap{display:flex;flex-direction:column;align-items:center;gap:2rem;}
.wheel-pointer{font-size:2.2rem;margin-bottom:-.5rem;filter:drop-shadow(0 0 6px rgba(232,160,180,.6));}
#wheelCanvas{border-radius:50%;box-shadow:0 0 60px rgba(232,160,180,.12);}
.spin-btn{
  background:linear-gradient(135deg,var(--rose-deep),var(--heart));border:none;
  border-radius:50px;padding:.9rem 2.8rem;color:#fff;
  font-family:'Cormorant Garamond',serif;font-size:1.25rem;letter-spacing:.1em;
  cursor:pointer;transition:transform .2s,box-shadow .2s;
}
.spin-btn:hover{transform:scale(1.05);box-shadow:0 10px 35px rgba(200,96,120,.45);}
.spin-res{font-family:'Cormorant Garamond',serif;font-size:2rem;color:var(--gold);text-align:center;min-height:3rem;font-style:italic;}

/* ——— POEM ——— */
.poem-wrap{
  max-width:700px;margin:0 auto;
  background:rgba(255,255,255,.018);
  border-left:2px solid var(--rose);
  padding:2.5rem 3rem;border-radius:0 20px 20px 0;
}
.poem-wrap p{font-family:'Cormorant Garamond',serif;font-size:1.15rem;line-height:2.1;color:var(--text);font-style:italic;margin-bottom:1.8rem;}
.poem-wrap p:last-child{margin-bottom:0;}

/* ——— MUSIC ——— */
.music-card{
  max-width:580px;margin:0 auto;
  background:rgba(255,255,255,.025);border:1px solid rgba(232,160,180,.14);
  border-radius:24px;padding:2rem;text-align:center;
  box-shadow:0 0 80px rgba(232,160,180,.06);
}
.music-card iframe{width:100%;height:315px;border-radius:14px;border:none;}
.music-note{margin-top:1.2rem;font-family:'Cormorant Garamond',serif;font-style:italic;color:var(--muted);font-size:1rem;}

/* ——— PHOTO ALBUM ——— */
.album-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(290px,1fr));gap:1.5rem;}
.ph-card{border-radius:18px;overflow:hidden;background:rgba(255,255,255,.025);border:1px solid rgba(232,160,180,.1);transition:transform .3s,box-shadow .3s;}
.ph-card:hover{transform:translateY(-6px);box-shadow:0 20px 50px rgba(232,160,180,.1);}
.ph-img{width:100%;height:230px;display:flex;align-items:center;justify-content:center;font-size:3.5rem;position:relative;}
.ph-cap{padding:1rem 1.3rem;font-family:'Cormorant Garamond',serif;font-style:italic;font-size:1rem;color:var(--muted);line-height:1.55;}

/* ——— CE QUI ME MANQUE ——— */
.manque-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:1.2rem;}
.mq-item{
  background:rgba(255,255,255,.025);border:1px solid rgba(232,160,180,.1);
  border-radius:18px;padding:1.5rem;display:flex;align-items:flex-start;gap:1rem;
  opacity:0;transform:translateY(24px);transition:opacity .5s,transform .5s;
}
.mq-item.on{opacity:1;transform:translateY(0);}
.mq-icon{font-size:1.9rem;flex-shrink:0;}
.mq-text{font-family:'Cormorant Garamond',serif;font-style:italic;font-size:1.05rem;color:var(--text);line-height:1.55;}

/* ——— SOUVENIRS ——— */
.sov-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:1.5rem;}
.sov-card{cursor:pointer;perspective:1000px;height:310px;}
.sov-inner{position:relative;width:100%;height:100%;transform-style:preserve-3d;transition:transform .7s ease;}
.sov-card.fl .sov-inner{transform:rotateY(180deg);}
.sov-f,.sov-b{position:absolute;inset:0;border-radius:18px;backface-visibility:hidden;display:flex;flex-direction:column;align-items:center;justify-content:center;overflow:hidden;}
.sov-f{background:rgba(255,255,255,.025);border:1px solid rgba(232,160,180,.14);}
.sov-f .sph{width:100%;height:68%;display:flex;align-items:center;justify-content:center;font-size:3.5rem;}
.sov-f .hint{font-size:.78rem;color:var(--muted);padding:.7rem;text-align:center;letter-spacing:.09em;}
.sov-b{background:linear-gradient(135deg,#1a0a15,#280e1e);border:1px solid rgba(232,160,180,.28);transform:rotateY(180deg);padding:1.5rem;text-align:center;}
.sov-b .mem-text{font-family:'Cormorant Garamond',serif;font-style:italic;font-size:1.05rem;color:var(--cream);line-height:1.65;}
.sov-b .mem-date{font-size:.72rem;color:var(--gold);letter-spacing:.2em;margin-top:1rem;text-transform:uppercase;}

/* ——— GAMES ——— */
.g-tabs{display:flex;gap:1rem;justify-content:center;margin-bottom:2.5rem;flex-wrap:wrap;}
.g-tab{padding:.62rem 1.6rem;border-radius:50px;border:1px solid rgba(232,160,180,.22);background:transparent;color:var(--muted);cursor:pointer;font-family:'Nunito',sans-serif;font-size:.88rem;letter-spacing:.05em;transition:all .3s;}
.g-tab.on,.g-tab:hover{background:linear-gradient(135deg,var(--rose-deep),var(--heart));border-color:transparent;color:#fff;}
.g-panel{display:none;}
.g-panel.on{display:block;}

/* Memory */
.mem-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:.8rem;max-width:500px;margin:0 auto;}
.mc{aspect-ratio:1;cursor:pointer;border-radius:14px;perspective:600px;}
.mc-inner{width:100%;height:100%;position:relative;transform-style:preserve-3d;transition:transform .4s;}
.mc.fl .mc-inner{transform:rotateY(180deg);}
.mc-f,.mc-b{position:absolute;inset:0;border-radius:14px;backface-visibility:hidden;display:flex;align-items:center;justify-content:center;}
.mc-f{background:linear-gradient(135deg,#1e0b18,#280d20);border:1px solid rgba(232,160,180,.18);font-size:1.6rem;color:var(--rose);}
.mc-b{background:rgba(255,255,255,.04);border:1px solid rgba(232,160,180,.14);transform:rotateY(180deg);font-size:2.2rem;}
.mc.matched .mc-b{background:rgba(200,96,120,.14);border-color:var(--rose);}
.mem-stats,.mem-win{text-align:center;color:var(--muted);font-size:.9rem;margin-bottom:1rem;}
.mem-win{font-family:'Cormorant Garamond',serif;font-size:1.5rem;color:var(--gold);display:none;margin-top:1rem;}

/* Quiz */
.quiz-box{max-width:520px;margin:0 auto;}
.q-prog{text-align:center;color:var(--muted);font-size:.83rem;margin-bottom:1.5rem;letter-spacing:.1em;}
.q-quest{font-family:'Cormorant Garamond',serif;font-size:1.35rem;color:var(--cream);margin-bottom:1.8rem;text-align:center;font-style:italic;}
.q-opts{display:flex;flex-direction:column;gap:.8rem;}
.q-opt{background:rgba(255,255,255,.04);border:1px solid rgba(232,160,180,.18);border-radius:14px;padding:.95rem 1.3rem;cursor:pointer;font-size:.95rem;color:var(--text);transition:all .3s;text-align:left;}
.q-opt:hover{border-color:var(--rose);background:rgba(232,160,180,.07);}
.q-opt.correct{border-color:#4caf50;background:rgba(76,175,80,.14);}
.q-opt.wrong{border-color:#f44336;background:rgba(244,67,54,.14);}
.q-score{text-align:center;font-family:'Cormorant Garamond',serif;font-size:1.6rem;color:var(--gold);display:none;}

/* Catch */
.catch-wrap{text-align:center;}
#catchCanvas{background:rgba(255,255,255,.02);border:1px solid rgba(232,160,180,.14);border-radius:18px;cursor:crosshair;display:block;margin:0 auto;max-width:100%;}
.catch-score{font-family:'Cormorant Garamond',serif;font-size:1.5rem;color:var(--rose);margin:1rem 0;}
.g-btn{background:linear-gradient(135deg,var(--rose-deep),var(--heart));border:none;border-radius:50px;padding:.72rem 2rem;color:#fff;font-family:'Nunito',sans-serif;cursor:pointer;font-size:.88rem;margin:.4rem;transition:transform .2s;}
.g-btn:hover{transform:scale(1.05);}
.rst-btn{display:inline-block;margin:1rem auto;padding:.6rem 1.5rem;border-radius:50px;background:rgba(232,160,180,.1);border:1px solid var(--rose);color:var(--rose);cursor:pointer;font-family:'Nunito',sans-serif;font-size:.83rem;}

/* ——— MAP ——— */
#map{height:460px;border-radius:22px;overflow:hidden;border:1px solid rgba(232,160,180,.1);}
.map-legend{display:flex;gap:2rem;justify-content:center;margin-top:1.5rem;flex-wrap:wrap;}
.ml-item{display:flex;align-items:center;gap:.6rem;font-size:.88rem;color:var(--muted);}
.ml-dot{width:12px;height:12px;border-radius:50%;}

/* ——— TIMELINE ——— */
.tl{position:relative;padding:1rem 0;}
.tl::before{content:'';position:absolute;left:50%;transform:translateX(-50%);top:0;bottom:0;width:1px;background:linear-gradient(to bottom,transparent,var(--rose) 15%,var(--rose) 85%,transparent);}
.tl-item{display:flex;margin-bottom:3rem;position:relative;}
.tl-item:nth-child(odd){flex-direction:row-reverse;}
.tl-content{width:44%;background:rgba(255,255,255,.025);border:1px solid rgba(232,160,180,.1);border-radius:18px;padding:1.5rem;transition:border-color .3s;}
.tl-content:hover{border-color:rgba(232,160,180,.3);}
.tl-item:nth-child(odd) .tl-content{margin-right:6%;text-align:right;}
.tl-item:nth-child(even) .tl-content{margin-left:6%;}
.tl-dot{position:absolute;left:50%;transform:translateX(-50%);width:14px;height:14px;border-radius:50%;background:var(--rose);border:2px solid var(--bg);top:1.3rem;z-index:3;box-shadow:0 0 18px rgba(232,160,180,.6);}
.tl-emoji{font-size:1.6rem;margin-bottom:.5rem;display:block;}
.tl-date{font-size:.72rem;color:var(--gold);letter-spacing:.18em;text-transform:uppercase;margin-bottom:.3rem;}
.tl-event{font-family:'Cormorant Garamond',serif;font-size:1.2rem;color:var(--cream);margin-bottom:.3rem;}
.tl-desc{font-size:.83rem;color:var(--muted);font-style:italic;}

/* ——— FOOTER ——— */
footer{text-align:center;padding:3rem 2rem;color:var(--muted);font-family:'Cormorant Garamond',serif;font-style:italic;font-size:1.1rem;position:relative;z-index:2;}

/* ——— RESPONSIVE ——— */
@media(max-width:768px){
  .tl::before{left:18px;}
  .tl-item,.tl-item:nth-child(odd){flex-direction:column;padding-left:48px;}
  .tl-content,.tl-item:nth-child(odd) .tl-content{width:100%;margin:0;text-align:left;}
  .tl-dot{left:18px;}
  .poem-wrap{padding:2rem 1.5rem;}
  nav{padding:.7rem 1rem;}
  .nav-links{display:none;}
}
</style>
</head>
<body>

<!-- GLOBAL FALLING HEARTS -->
<canvas id="hearts-canvas"></canvas>

<!-- ════════════════════ PASSWORD ════════════════════ -->
<div id="pw-screen">
  <div class="pw-star-wrap" id="pw-stars"></div>
  <div class="pw-lock">🔐</div>
  <h1 class="pw-title">Pour toi, Leyre</h1>
  <p class="pw-sub">Entre notre date de rencontre</p>
  <input type="text" class="pw-input" id="pw-inp" placeholder="JJ / MM / AAAA" maxlength="10" autocomplete="off">
  <button class="pw-btn" onclick="checkPw()">Entrer &nbsp;❤️</button>
  <p class="pw-err" id="pw-err">Ce n'est pas notre date... essaie encore 💭</p>
  <div class="pw-deco">💕&nbsp;💖&nbsp;💝&nbsp;💗&nbsp;💓</div>
</div>

<!-- ════════════════════ MAIN SITE ════════════════════ -->
<div id="main">

<!-- NAV -->
<nav>
  <span class="nav-logo">Dylan &amp; Leyre 💕</span>
  <ul class="nav-links">
    <li><a href="#compat">Compatibilité</a></li>
    <li><a href="#roue">Roue</a></li>
    <li><a href="#poeme">Poème</a></li>
    <li><a href="#musique">Musique</a></li>
    <li><a href="#photos">Photos</a></li>
    <li><a href="#manque">Tu me manques</a></li>
    <li><a href="#souvenirs">Souvenirs</a></li>
    <li><a href="#jeux">Jeux</a></li>
    <li><a href="#carte">Carte</a></li>
    <li><a href="#timeline">Timeline</a></li>
  </ul>
</nav>

<!-- ——— HERO ——— -->
<section id="hero" class="z2">
  <p class="hero-d">Depuis le 05 Septembre 2025</p>
  <h1 class="hero-title">
    <span class="nd">Dylan</span>
    <span class="sep">❤</span>
    <span class="nl">Leyre</span>
  </h1>
  <p class="hero-sub">Une histoire qui a changé ma vie pour toujours</p>
  <div class="hero-scroll">↓</div>
</section>

<!-- ——— COMPAT ——— -->
<section id="compat" class="sec z2">
  <h2 class="stitle">Calculateur de Compatibilité</h2>
  <div class="sdiv">✦&nbsp;notre amour&nbsp;✦</div>
  <div class="compat-box">
    <div class="compat-row">
      <input type="text" class="ci" id="c1" placeholder="Ton prénom">
      <span class="c-heart-sep">💝</span>
      <input type="text" class="ci" id="c2" placeholder="Mon prénom">
    </div>
    <button class="cbtn" onclick="calcCompat()">Calculer notre amour ✨</button>
    <div class="c-res" id="c-res">
      <div class="c-pct" id="c-pct">—</div>
      <div class="c-bar-w"><div class="c-bar" id="c-bar"></div></div>
      <div class="c-msg" id="c-msg"></div>
    </div>
  </div>
</section>

<!-- ——— WHEEL ——— -->
<div class="sec-wrap sec-alt">
<section id="roue" class="sec">
  <h2 class="stitle">La Prochaine Fois qu'on se Voit</h2>
  <div class="sdiv">✦&nbsp;tourne la roue&nbsp;✦</div>
  <div class="wheel-wrap">
    <div>
      <div class="wheel-pointer" style="text-align:center;">▼</div>
      <canvas id="wheelCanvas" width="320" height="320"></canvas>
    </div>
    <button class="spin-btn" onclick="spin()">Tourner la roue &nbsp;🎡</button>
    <div class="spin-res" id="spin-res"></div>
  </div>
</section>
</div>

<!-- ——— POEM ——— -->
<section id="poeme" class="sec z2">
  <h2 class="stitle">Mon Poème pour toi</h2>
  <div class="sdiv">✦&nbsp;pour Leyre&nbsp;✦</div>
  <div class="poem-wrap">
    <p>À l'amour, j'étais complètement fermé,<br>Aimer pour moi, c'était compliqué.<br>Mais sous l'éclat de tes yeux, mes verrous ont cédé,<br>Et mon cœur, hier de pierre, s'est enfin mis à battre l'été.<br>J'écrivais ma vie seule, le cœur en apnée,<br>Mais avec toi, la plus belle page vient de commencer.</p>
    <p>Au début, je pensais que c'était de la magie,<br>J'ai compris que c'est l'âme agit.<br>Un souffle invisible qui dessine nos vies,<br>Et transforme l'instant en un paradis.</p>
    <p>Pour m'envoler, je n'avais pas besoin d'ailes,<br>J'avais juste besoin d'elle.<br>Car au creux de sa main, l'horizon s'abandonne,<br>Et dans le secret de sa voix, tout l'univers résonne.<br>De son regard qui déchire mes voiles,<br>Et de son souffle qui me porte, léger, vers les étoiles.</p>
    <p>Je sais, à tes soupirs, que tu es amoureuse.<br>Ma destination ? La paix de ton âme heureuse.<br>C'est là que je veux vivre, loin des foules rageuses,<br>Dans l'éclat de tes yeux, mes seules nuits précieuses.<br>J'ai trouvé la demeure la plus harmonieuse.</p>
    <p>Toi qui fleuris si haute, à la fois fière et rieuse,<br>Ton regard est un amour, une source généreuse,<br>Je contemple ton âme, si pure et merveilleuse,<br>Sous l'œil attentif d'une mère veilleuse.</p>
    <p>Ton âme était pour moi un monde sans échange,<br>Un souffle de mystère au milieu des louanges,<br>Un astre singulier que rien ne dérange.<br>Je te voyais d'abord comme une énigme étrange,<br>Mais j'ai compris ce qu'est être ange.</p>
    <p>Tu es cette lumière, cette force infinie,<br>Qui redonne à mes jours leur juste symphonie.<br>Tu es ce rayon d'or qui nourrit mon envie,<br>Dans tes bras je respire... je suis enfin en vie.</p>
    <p>On m'a dit que l'amour c'était un jeu dangereux,<br>Mais je crois, au fond, que c'est un jeu d'ange heureux.<br>Dans le silence d'une rencontre, enfin inattendue,<br>Tu as posé tes mots... et mon âme s'est rendue.</p>
  </div>
</section>

<!-- ——— MUSIC ——— -->
<div class="sec-wrap sec-alt">
<section id="musique" class="sec">
  <h2 class="stitle">Notre Musique</h2>
  <div class="sdiv">✦&nbsp;La Isla Bonita&nbsp;✦</div>
  <div class="music-card">
    <iframe src="https://www.youtube.com/embed/zpzdgmqIHOQ?rel=0&color=white" allow="accelerometer;autoplay;clipboard-write;encrypted-media;gyroscope;picture-in-picture" allowfullscreen></iframe>
    <p class="music-note">♪ &nbsp;La Isla Bonita — Madonna&nbsp; ♪</p>
  </div>
</section>
</div>

<!-- ——— PHOTO ALBUM ——— -->
<section id="photos" class="sec z2">
  <h2 class="stitle">Album Photo</h2>
  <div class="sdiv">✦&nbsp;nos moments&nbsp;✦</div>
  <div class="album-grid">
    <div class="ph-card">
      <div class="ph-img" style="background:linear-gradient(135deg,#1c0812,#3d0e22);">📸</div>
      <p class="ph-cap">Notre première rencontre — le plus beau des hasards ❤️</p>
    </div>
    <div class="ph-card">
      <div class="ph-img" style="background:linear-gradient(135deg,#05101f,#0e2a45);">🌊</div>
      <p class="ph-cap">Saint Pabu & Erquy — notre premier vrai rendez-vous au bord de la mer</p>
    </div>
    <div class="ph-card">
      <div class="ph-img" style="background:linear-gradient(135deg,#0c1805,#1e3d0e);">🏖️</div>
      <p class="ph-cap">Sable d'Or — du sable entre nos doigts et du soleil dans les yeux</p>
    </div>
    <div class="ph-card">
      <div class="ph-img" style="background:linear-gradient(135deg,#1c0c05,#3d200e);">🌹</div>
      <p class="ph-cap">Notre mise en couple — le jour où tout a officiellement commencé</p>
    </div>
    <div class="ph-card">
      <div class="ph-img" style="background:linear-gradient(135deg,#1c0508,#3d0e10);">🇪🇸</div>
      <p class="ph-cap">Grenade (octobre 2025) — première fois dans ta ville, dans ton monde</p>
    </div>
    <div class="ph-card">
      <div class="ph-img" style="background:linear-gradient(135deg,#0f051c,#2a0e3d);">✈️</div>
      <p class="ph-cap">France & Grenade (janvier & avril 2026) — on ne compte plus les allers-retours du cœur</p>
    </div>
  </div>
  <p style="text-align:center;margin-top:1.5rem;color:var(--muted);font-size:.82rem;font-style:italic;">✨ Remplace les emojis par tes vraies photos dans le code (src="...") ✨</p>
</section>

<!-- ——— CE QUI ME MANQUE ——— -->
<div class="sec-wrap sec-alt">
<section id="manque" class="sec">
  <h2 class="stitle">Ce qui me manque chez toi</h2>
  <div class="sdiv">✦&nbsp;chaque jour sans toi&nbsp;✦</div>
  <div class="manque-grid" id="mq-grid">
    <div class="mq-item"><span class="mq-icon">😊</span><span class="mq-text">Ton sourire qui illumine même les journées les plus grises</span></div>
    <div class="mq-item"><span class="mq-icon">🌺</span><span class="mq-text">Ton parfum qui reste dans mes rêves longtemps après ton départ</span></div>
    <div class="mq-item"><span class="mq-icon">🤗</span><span class="mq-text">La chaleur de tes bras où je me sens enfin complètement chez moi</span></div>
    <div class="mq-item"><span class="mq-icon">👁️</span><span class="mq-text">Tes yeux qui me regardent comme si j'étais tout ce dont tu avais besoin</span></div>
    <div class="mq-item"><span class="mq-icon">🗣️</span><span class="mq-text">Ta voix, le soir, quand on parle de tout et de rien pendant des heures</span></div>
    <div class="mq-item"><span class="mq-icon">😂</span><span class="mq-text">Ton rire — le son le plus beau que j'aie jamais entendu de ma vie</span></div>
    <div class="mq-item"><span class="mq-icon">🤝</span><span class="mq-text">Ta main dans la mienne en marchant, si naturellement, si parfaitement</span></div>
    <div class="mq-item"><span class="mq-icon">☀️</span><span class="mq-text">La façon dont tu m'apportes de la lumière sans même le savoir</span></div>
  </div>
</section>
</div>

<!-- ——— SOUVENIRS ENVELOPPES ——— -->
<section id="souvenirs" class="sec z2">
  <h2 class="stitle">Souvenirs Enveloppes</h2>
  <div class="sdiv">✦&nbsp;clique pour ouvrir&nbsp;✦</div>
  <p style="text-align:center;color:var(--muted);margin-bottom:2rem;font-style:italic;">Clique sur une photo pour voir le souvenir ❤️</p>
  <div class="sov-grid">
    <div class="sov-card" onclick="this.classList.toggle('fl')">
      <div class="sov-inner">
        <div class="sov-f">
          <div class="sph" style="background:linear-gradient(135deg,#150820,#2a103d);">🌊</div>
          <p class="hint">📩 Clique pour ouvrir ce souvenir</p>
        </div>
        <div class="sov-b">
          <p class="mem-text">Ce jour sur la plage de Saint Pabu, le vent dans tes cheveux... j'ai su que j'allais tomber amoureux de toi. Pour toujours. 🌊</p>
          <p class="mem-date">Bretagne • 2025</p>
        </div>
      </div>
    </div>
    <div class="sov-card" onclick="this.classList.toggle('fl')">
      <div class="sov-inner">
        <div class="sov-f">
          <div class="sph" style="background:linear-gradient(135deg,#1c0a05,#3d200e);">🍊</div>
          <p class="hint">📩 Clique pour ouvrir ce souvenir</p>
        </div>
        <div class="sov-b">
          <p class="mem-text">Grenade en octobre — te voir dans ta ville, voir qui tu es vraiment. Les orangers, le soleil andalou... tu étais encore plus belle. 🌅</p>
          <p class="mem-date">Granada • Octobre 2025</p>
        </div>
      </div>
    </div>
    <div class="sov-card" onclick="this.classList.toggle('fl')">
      <div class="sov-inner">
        <div class="sov-f">
          <div class="sph" style="background:linear-gradient(135deg,#05111c,#0e2a40);">❄️</div>
          <p class="hint">📩 Clique pour ouvrir ce souvenir</p>
        </div>
        <div class="sov-b">
          <p class="mem-text">Janvier en France — le froid dehors mais tellement de chaleur entre nous. Chaque moment avec toi est un cadeau que je chéris pour toujours. ❄️🔥</p>
          <p class="mem-date">France • Janvier 2026</p>
        </div>
      </div>
    </div>
    <div class="sov-card" onclick="this.classList.toggle('fl')">
      <div class="sov-inner">
        <div class="sov-f">
          <div class="sph" style="background:linear-gradient(135deg,#0c1905,#1e3d0e);">🌸</div>
          <p class="hint">📩 Clique pour ouvrir ce souvenir</p>
        </div>
        <div class="sov-b">
          <p class="mem-text">Avril en France — les fleurs qui éclosent, comme notre amour qui grandit à chaque saison. Tu es ma saison préférée, Leyre. 🌸</p>
          <p class="mem-date">France • Avril 2026</p>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- ——— JEUX ——— -->
<div class="sec-wrap sec-alt">
<section id="jeux" class="sec">
  <h2 class="stitle">Jeux pour toi 🎮</h2>
  <div class="sdiv">✦&nbsp;joue avec moi&nbsp;✦</div>
  <div class="g-tabs">
    <button class="g-tab on" onclick="switchG(event,'memory')">🃏 Memory</button>
    <button class="g-tab" onclick="switchG(event,'quiz')">💬 Quiz</button>
    <button class="g-tab" onclick="switchG(event,'catch')">💝 Attrape les cœurs</button>
  </div>

  <!-- MEMORY -->
  <div class="g-panel on" id="g-memory">
    <div class="mem-stats" id="mem-stats">Essais : <span id="mem-tries">0</span> &nbsp;|&nbsp; Paires : <span id="mem-found">0</span>/8</div>
    <div class="mem-grid" id="mem-grid"></div>
    <div class="mem-win" id="mem-win">🎉 Bravo ! Tout trouvé en <span id="mem-final">0</span> essais ! 💖</div>
    <div style="text-align:center;margin-top:1rem;"><button class="rst-btn" onclick="initMemory()">↺ Rejouer</button></div>
  </div>

  <!-- QUIZ -->
  <div class="g-panel" id="g-quiz">
    <div class="quiz-box">
      <div class="q-prog" id="q-prog">Question 1/5</div>
      <div class="q-quest" id="q-quest"></div>
      <div class="q-opts" id="q-opts"></div>
      <div class="q-score" id="q-score"></div>
    </div>
  </div>

  <!-- CATCH -->
  <div class="g-panel" id="g-catch">
    <div class="catch-wrap">
      <div class="catch-score">Score : <span id="c-score">0</span> ❤️</div>
      <canvas id="catchCanvas" width="500" height="360"></canvas>
      <br>
      <button class="g-btn" onclick="startCatch()">▶ Jouer</button>
      <button class="g-btn" onclick="stopCatch()">■ Arrêter</button>
    </div>
  </div>
</section>
</div>

<!-- ——— MAP ——— -->
<section id="carte" class="sec z2">
  <h2 class="stitle">Nos Villes du Cœur</h2>
  <div class="sdiv">✦&nbsp;Bretagne &amp; Granada&nbsp;✦</div>
  <div id="map"></div>
  <div class="map-legend">
    <div class="ml-item"><div class="ml-dot" style="background:#e8334a;"></div>Bretagne — notre commencement</div>
    <div class="ml-item"><div class="ml-dot" style="background:#d4a847;"></div>Granada — ton monde, notre monde</div>
  </div>
</section>

<!-- ——— TIMELINE ——— -->
<div class="sec-wrap sec-alt">
<section id="timeline" class="sec">
  <h2 class="stitle">Notre Histoire</h2>
  <div class="sdiv">✦&nbsp;chaque étape de nous&nbsp;✦</div>
  <div class="tl">
    <div class="tl-item">
      <div class="tl-content">
        <span class="tl-emoji">💫</span>
        <div class="tl-date">Septembre 2025</div>
        <div class="tl-event">Notre rencontre</div>
        <div class="tl-desc">Le destin a bien fait les choses...</div>
      </div>
      <div class="tl-dot"></div>
    </div>
    <div class="tl-item">
      <div class="tl-content">
        <span class="tl-emoji">🌊</span>
        <div class="tl-date">Bretagne 2025</div>
        <div class="tl-event">1er date — Saint Pabu / Erquy</div>
        <div class="tl-desc">Le premier regard, la première magie</div>
      </div>
      <div class="tl-dot"></div>
    </div>
    <div class="tl-item">
      <div class="tl-content">
        <span class="tl-emoji">🏖️</span>
        <div class="tl-date">Bretagne 2025</div>
        <div class="tl-event">Sable d'Or</div>
        <div class="tl-desc">Du sable doré et des souvenirs plein les yeux</div>
      </div>
      <div class="tl-dot"></div>
    </div>
    <div class="tl-item">
      <div class="tl-content">
        <span class="tl-emoji">💑</span>
        <div class="tl-date">2025</div>
        <div class="tl-event">Mise en couple</div>
        <div class="tl-desc">On est officiellement Dylan &amp; Leyre ❤️</div>
      </div>
      <div class="tl-dot"></div>
    </div>
    <div class="tl-item">
      <div class="tl-content">
        <span class="tl-emoji">🇪🇸</span>
        <div class="tl-date">Octobre 2025</div>
        <div class="tl-event">1ère fois à Grenade</div>
        <div class="tl-desc">Je découvre ton monde, ta ville, ton soleil andalou</div>
      </div>
      <div class="tl-dot"></div>
    </div>
    <div class="tl-item">
      <div class="tl-content">
        <span class="tl-emoji">🌙</span>
        <div class="tl-date">Janvier 2026</div>
        <div class="tl-event">2ème fois à Grenade</div>
        <div class="tl-desc">Granada devient un peu ma ville aussi</div>
      </div>
      <div class="tl-dot"></div>
    </div>
    <div class="tl-item">
      <div class="tl-content">
        <span class="tl-emoji">🇫🇷</span>
        <div class="tl-date">Janvier 2026</div>
        <div class="tl-event">France — ensemble</div>
        <div class="tl-desc">Tu traverses les frontières pour moi</div>
      </div>
      <div class="tl-dot"></div>
    </div>
    <div class="tl-item">
      <div class="tl-content">
        <span class="tl-emoji">🌸</span>
        <div class="tl-date">Avril 2026</div>
        <div class="tl-event">France — le retour du printemps</div>
        <div class="tl-desc">Chaque saison est plus belle avec toi</div>
      </div>
      <div class="tl-dot"></div>
    </div>
    <div class="tl-item">
      <div class="tl-content">
        <span class="tl-emoji">☀️</span>
        <div class="tl-date">Mai 2026</div>
        <div class="tl-event">Grenade — aujourd'hui</div>
        <div class="tl-desc">Et ce n'est que le début de notre histoire... 💖</div>
      </div>
      <div class="tl-dot"></div>
    </div>
  </div>
</section>
</div>

<footer class="z2">
  <p>Fait avec tout mon amour, pour toi Leyre 💕</p>
  <p style="margin-top:.5rem;font-size:.82rem;color:rgba(160,120,136,.4);letter-spacing:.1em;">Dylan · 2026</p>
</footer>

</div><!-- /main -->

<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
<script>
/* ═══════════════ FALLING HEARTS ═══════════════ */
const HC=document.getElementById('hearts-canvas');
const hx=HC.getContext('2d');
let hs=[];
function rsz(){HC.width=innerWidth;HC.height=innerHeight;}
rsz();addEventListener('resize',rsz);
function newH(){
  return{x:Math.random()*innerWidth,y:-24,
    sz:Math.random()*13+6,sp:Math.random()*1.1+.35,
    op:Math.random()*.55+.18,sw:Math.random()*2.8-1.4,
    ang:Math.random()*Math.PI*2,spd:Math.random()*.025+.008,
    sym:['❤','♥','💕','💗'][Math.floor(Math.random()*4)]};
}
function animH(){
  hx.clearRect(0,0,HC.width,HC.height);
  if(hs.length<55&&Math.random()<.07)hs.push(newH());
  hs=hs.filter(h=>{
    h.ang+=h.spd;h.x+=Math.sin(h.ang)*h.sw;h.y+=h.sp;
    hx.save();hx.globalAlpha=h.op;
    hx.font=`${h.sz*2}px serif`;
    hx.fillText(h.sym,h.x,h.y);
    hx.restore();
    return h.y<HC.height+30;
  });
  requestAnimationFrame(animH);
}
animH();

/* ═══════════════ PASSWORD STARS ═══════════════ */
const sw=document.getElementById('pw-stars');
for(let i=0;i<60;i++){
  const s=document.createElement('div');s.className='pw-star';
  s.style.cssText=`left:${Math.random()*100}%;top:${Math.random()*100}%;
    --d:${3+Math.random()*5}s;--delay:${Math.random()*5}s;
    opacity:${.15+Math.random()*.4};`;
  sw.appendChild(s);
}

/* ═══════════════ PASSWORD ═══════════════ */
const pwInp=document.getElementById('pw-inp');
pwInp.addEventListener('input',e=>{
  let v=e.target.value.replace(/\D/g,'');
  if(v.length>2)v=v.slice(0,2)+'/'+v.slice(2);
  if(v.length>5)v=v.slice(0,5)+'/'+v.slice(5);
  e.target.value=v.slice(0,10);
});
pwInp.addEventListener('keydown',e=>e.key==='Enter'&&checkPw());

function checkPw(){
  const v=pwInp.value.trim();
  const err=document.getElementById('pw-err');
  if(v==='05/09/2025'){
    document.getElementById('pw-screen').classList.add('hidden');
    const m=document.getElementById('main');
    m.classList.add('on');
    setTimeout(()=>{initAll();},800);
  }else{
    err.classList.add('show');
    pwInp.style.borderColor='#ff7090';
    setTimeout(()=>{err.classList.remove('show');pwInp.style.borderColor='';},3000);
  }
}

function initAll(){
  initWheel();initMemory();initQuiz();initMap();initMqObs();
}

/* ═══════════════ COMPAT ═══════════════ */
function calcCompat(){
  const a=document.getElementById('c1').value.trim().toUpperCase();
  const b=document.getElementById('c2').value.trim().toUpperCase();
  if(!a||!b)return;
  const isOk=(a==='DYLAN'&&b==='LEYRE')||(a==='LEYRE'&&b==='DYLAN');
  const pct=isOk?100:0;
  const res=document.getElementById('c-res');
  res.style.display='block';
  document.getElementById('c-pct').textContent=pct+'%';
  document.getElementById('c-pct').style.color=pct===100?'var(--gold)':'var(--muted)';
  setTimeout(()=>document.getElementById('c-bar').style.width=pct+'%',80);
  document.getElementById('c-msg').textContent=pct===100
    ?'💫 Un amour parfait — vous êtes faits l\'un pour l\'autre pour toujours 💫'
    :'😢 Compatibilité nulle... Il n\'y a qu\'un seul Dylan pour une seule Leyre !';
}

/* ═══════════════ WHEEL ═══════════════ */
const SEGS=['Bisous 💋','Câlin 🤗','Fleur 🌹','Cinéma 🎬','Restaurant 🍽️'];
const SEGC=['#c4617e','#d4786a','#d4a847','#8a4a8e','#4a7e8e'];
let wAngle=0,wSpin=false,wCtx,wCnv;

function initWheel(){
  wCnv=document.getElementById('wheelCanvas');
  wCtx=wCnv.getContext('2d');
  drawWheel();
}
function drawWheel(){
  const cx=160,cy=160,r=148,sa=(Math.PI*2)/SEGS.length;
  wCtx.clearRect(0,0,320,320);
  SEGS.forEach((s,i)=>{
    const st=wAngle+i*sa,en=st+sa;
    wCtx.beginPath();wCtx.moveTo(cx,cy);
    wCtx.arc(cx,cy,r,st,en);wCtx.closePath();
    wCtx.fillStyle=SEGC[i];wCtx.fill();
    wCtx.strokeStyle='#07030a';wCtx.lineWidth=2;wCtx.stroke();
    wCtx.save();wCtx.translate(cx,cy);wCtx.rotate(st+sa/2);
    wCtx.textAlign='right';wCtx.fillStyle='#fff';
    wCtx.font='bold 13px Nunito,sans-serif';
    wCtx.fillText(s,r-14,5);wCtx.restore();
  });
  wCtx.beginPath();wCtx.arc(cx,cy,22,0,Math.PI*2);
  wCtx.fillStyle='#07030a';wCtx.fill();
  wCtx.strokeStyle='#e8a0b4';wCtx.lineWidth=2;wCtx.stroke();
}
function spin(){
  if(wSpin)return;wSpin=true;
  document.getElementById('spin-res').textContent='';
  const tot=Math.PI*2*(8+Math.random()*10),dur=4500;
  const t0=performance.now(),a0=wAngle;
  function step(now){
    const el=now-t0,p=Math.min(el/dur,1),e=1-Math.pow(1-p,4);
    wAngle=a0+tot*e;drawWheel();
    if(p<1){requestAnimationFrame(step);}
    else{
      wSpin=false;
      const norm=((wAngle%(Math.PI*2))+(Math.PI*2))%(Math.PI*2);
      const sa2=(Math.PI*2)/SEGS.length;
      const ptr=(Math.PI*2*3/4);
      const adj=((ptr-norm)%(Math.PI*2)+(Math.PI*2))%(Math.PI*2);
      const idx=Math.floor(adj/sa2)%SEGS.length;
      document.getElementById('spin-res').textContent='✨ La prochaine fois : '+SEGS[idx]+' ✨';
    }
  }
  requestAnimationFrame(step);
}

/* ═══════════════ MEMORY ═══════════════ */
const EMOJIS=['❤️','💋','🌹','💫','🦋','🌙','🎀','✨'];
let mFlipped=[],mMatched=0,mTries=0,mCanFlip=true;
function initMemory(){
  mMatched=0;mTries=0;mFlipped=[];mCanFlip=true;
  document.getElementById('mem-tries').textContent='0';
  document.getElementById('mem-found').textContent='0';
  document.getElementById('mem-win').style.display='none';
  const pairs=[...EMOJIS,...EMOJIS].sort(()=>Math.random()-.5);
  const g=document.getElementById('mem-grid');g.innerHTML='';
  pairs.forEach((em,i)=>{
    const c=document.createElement('div');c.className='mc';c.dataset.em=em;
    c.innerHTML=`<div class="mc-inner"><div class="mc-f">💝</div><div class="mc-b">${em}</div></div>`;
    c.addEventListener('click',()=>flipMem(c));g.appendChild(c);
  });
}
function flipMem(c){
  if(!mCanFlip||c.classList.contains('fl')||c.classList.contains('matched'))return;
  c.classList.add('fl');mFlipped.push(c);
  if(mFlipped.length===2){
    mCanFlip=false;mTries++;
    document.getElementById('mem-tries').textContent=mTries;
    if(mFlipped[0].dataset.em===mFlipped[1].dataset.em){
      mFlipped.forEach(x=>x.classList.add('matched'));
      mMatched++;document.getElementById('mem-found').textContent=mMatched;
      mFlipped=[];mCanFlip=true;
      if(mMatched===8){document.getElementById('mem-final').textContent=mTries;document.getElementById('mem-win').style.display='block';}
    }else{
      setTimeout(()=>{mFlipped.forEach(x=>x.classList.remove('fl'));mFlipped=[];mCanFlip=true;},900);
    }
  }
}

/* ═══════════════ QUIZ ═══════════════ */
const QS=[
  {q:'Quelle est la date de notre rencontre ?',a:'05/09/2025',o:['05/09/2024','05/09/2025','14/02/2025','01/06/2025']},
  {q:'Où avons-nous eu notre premier rendez-vous ?',a:'Saint Pabu / Erquy',o:['Paris','Saint Pabu / Erquy','Barcelone','Madrid']},
  {q:'Dans quelle ville en Espagne vis-tu ?',a:'Granada',o:['Madrid','Séville','Barcelone','Granada']},
  {q:'Quelle est notre chanson préférée ?',a:'La Isla Bonita',o:['Malagueña','La Isla Bonita','Bésame Mucho','Volare']},
  {q:'Combien je t\'aime, Leyre ?',a:'Plus que tout au monde 💖',o:['Un peu','Beaucoup','Enormément','Plus que tout au monde 💖']}
];
let qI=0,qScore=0,qDone=false;
function initQuiz(){qI=0;qScore=0;qDone=false;document.getElementById('q-score').style.display='none';loadQ();}
function loadQ(){
  if(qI>=QS.length){
    document.getElementById('q-quest').textContent='';
    document.getElementById('q-opts').innerHTML='';
    const s=document.getElementById('q-score');s.style.display='block';
    s.innerHTML=`Score : ${qScore}/${QS.length} 🌟<br><button class="rst-btn" style="margin-top:1rem" onclick="initQuiz()">↺ Rejouer</button>`;
    return;
  }
  const q=QS[qI];
  document.getElementById('q-prog').textContent=`Question ${qI+1}/${QS.length}`;
  document.getElementById('q-quest').textContent=q.q;
  const c=document.getElementById('q-opts');c.innerHTML='';
  [...q.o].sort(()=>Math.random()-.5).forEach(opt=>{
    const b=document.createElement('button');b.className='q-opt';b.textContent=opt;
    b.onclick=()=>ansQ(b,opt,q.a);c.appendChild(b);
  });
  qDone=false;
}
function ansQ(btn,ch,cor){
  if(qDone)return;qDone=true;
  if(ch===cor){btn.classList.add('correct');qScore++;}
  else{btn.classList.add('wrong');document.querySelectorAll('.q-opt').forEach(b=>{if(b.textContent===cor)b.classList.add('correct');});}
  setTimeout(()=>{qI++;loadQ();},1200);
}

/* ═══════════════ CATCH HEARTS ═══════════════ */
let cCtx,cCnv,cRunning=false,cScore=0,cHs=[],cAnim;
function startCatch(){
  cCnv=document.getElementById('catchCanvas');cCtx=cCnv.getContext('2d');
  cScore=0;cHs=[];cRunning=true;
  document.getElementById('c-score').textContent='0';
  cCnv.onclick=catchClick;cLoop();
}
function stopCatch(){cRunning=false;if(cAnim)cancelAnimationFrame(cAnim);}
function cLoop(){
  if(!cRunning)return;
  cCtx.clearRect(0,0,500,360);
  if(Math.random()<.045)cHs.push({x:Math.random()*460+20,y:-20,sz:Math.random()*16+13,sp:Math.random()*1.4+.7,sw:Math.random()*2-1,ang:0});
  cHs=cHs.filter(h=>{
    h.ang+=.03;h.x+=Math.sin(h.ang)*h.sw;h.y+=h.sp;
    cCtx.font=`${h.sz*2}px serif`;cCtx.globalAlpha=.9;cCtx.fillText('❤️',h.x,h.y);cCtx.globalAlpha=1;
    return h.y<390;
  });
  cAnim=requestAnimationFrame(cLoop);
}
function catchClick(e){
  const r=cCnv.getBoundingClientRect();
  const mx=e.clientX-r.left,my=e.clientY-r.top;
  let hit=false;
  cHs=cHs.filter(h=>{
    if(!hit&&Math.hypot(h.x-mx,h.y-my)<h.sz*1.6){
      cScore++;document.getElementById('c-score').textContent=cScore;hit=true;return false;
    }return true;
  });
}

/* ═══════════════ GAME TABS ═══════════════ */
function switchG(ev,name){
  document.querySelectorAll('.g-tab').forEach(t=>t.classList.remove('on'));
  document.querySelectorAll('.g-panel').forEach(p=>p.classList.remove('on'));
  ev.target.classList.add('on');
  document.getElementById('g-'+name).classList.add('on');
  if(name==='quiz')initQuiz();
}

/* ═══════════════ MAP ═══════════════ */
function initMap(){
  const map=L.map('map',{scrollWheelZoom:false}).setView([46,-2],5);
  L.tileLayer('https://{s}.basemaps.cartocdn.com/dark_all/{z}/{x}/{y}{r}.png',{
    attribution:'&copy; OpenStreetMap &copy; CARTO',maxZoom:19
  }).addTo(map);
  const rI=L.divIcon({html:'<div style="font-size:26px;line-height:1;filter:drop-shadow(0 2px 6px rgba(232,51,74,.7))">❤️</div>',className:'',iconSize:[30,30],iconAnchor:[15,15]});
  const gI=L.divIcon({html:'<div style="font-size:26px;line-height:1;filter:drop-shadow(0 2px 6px rgba(212,168,71,.7))">⭐</div>',className:'',iconSize:[30,30],iconAnchor:[15,15]});
  L.marker([48.47,-4.48],{icon:rI}).addTo(map).bindPopup('<b style="color:#e8334a;">Saint Pabu</b><br>Notre 1er rendez-vous 🌊');
  L.marker([48.63,-2.46],{icon:rI}).addTo(map).bindPopup('<b style="color:#e8334a;">Erquy / Sable d\'Or</b><br>Des plages dorées et des souvenirs 🏖️');
  L.marker([37.177,-3.598],{icon:gI}).addTo(map).bindPopup('<b style="color:#d4a847;">Granada</b><br>Ton univers, notre paradis 🇪🇸');
  L.polyline([[48.5,-3],[37.177,-3.598]],{color:'#e8a0b4',weight:1.5,opacity:.35,dashArray:'8,8'}).addTo(map);
}

/* ═══════════════ MANQUE OBSERVER ═══════════════ */
function initMqObs(){
  const items=document.querySelectorAll('.mq-item');
  const obs=new IntersectionObserver(entries=>{
    entries.forEach((en,i)=>{if(en.isIntersecting)setTimeout(()=>en.target.classList.add('on'),i*140);});
  },{threshold:.15});
  items.forEach(it=>obs.observe(it));
}
</script>
</body>
</html>



CHRONO
<div class="container">

    <div class="timer">

        <div class="box">
            <div id="days" class="number">0</div>
            <div class="label">Jours</div>
        </div>

        <div class="box">
            <div id="hours" class="number">0</div>
            <div class="label">Heures</div>
        </div>

        <div class="box">
            <div id="minutes" class="number">0</div>
            <div class="label">Minutes</div>
        </div>

        <div class="box">
            <div id="seconds" class="number">0</div>
            <div class="label">Secondes</div>
        </div>

    </div>

</div>