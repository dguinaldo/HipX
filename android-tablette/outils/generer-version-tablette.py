"""Construit android-tablette/www/index.html à partir de ecurie-clairiere.html."""
import re, sys
src, dst = sys.argv[1], sys.argv[2]
t = open(src, encoding='utf8').read()

def rep(a, b, n=1):
    global t
    c = t.count(a)
    assert c == n, (c, a[:80])
    t = t.replace(a, b)

def rep_re(pat, b):
    global t
    t2, c = re.subn(pat, b, t, flags=re.S)
    assert c == 1, (c, pat[:80])
    t = t2

# ---------- En-tête de document autonome ----------
rep('<title>Écurie de la Clairière</title>\n<meta name="claude:viewport-fit-sides" content="cover">\n'
    '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700&family=Figtree:wght@400;500;600&display=swap">\n',
'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover">
<meta name="theme-color" content="#16241c">
<meta name="mobile-web-app-capable" content="yes">
<title>Écurie de la Clairière</title>
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" href="icons/icon-192.png">
<style>
@font-face{font-family:"Bricolage Grotesque";src:url(fonts/bricolage.woff2) format("woff2");font-weight:200 800;font-display:swap}
@font-face{font-family:"Figtree";src:url(fonts/figtree.woff2) format("woff2");font-weight:300 900;font-display:swap}
</style>
''')
rep('</script>\n', '</script>\n</body>\n</html>\n')
rep('</style>\n\n<div id="app">', '</style>\n</head>\n<body>\n<div id="app">')

# ---------- CSS tactile pour tablette ----------
rep('html,body{height:100%}',
    'html,body{height:100%;margin:0;overscroll-behavior:none}\n'
    '*{-webkit-tap-highlight-color:transparent}\n'
    'body,button{-webkit-touch-callout:none;-webkit-user-select:none;user-select:none}')
rep('font-size:15px;line-height:1.45;overflow:hidden}', 'font-size:17px;line-height:1.45;overflow:hidden;position:fixed;inset:0}')
rep('button{font:inherit;color:inherit;cursor:pointer}',
    'button{font:inherit;color:inherit;cursor:pointer;touch-action:manipulation;min-height:48px}\n'
    'button:active{transform:scale(.96)}')
rep('.trail b{font-family:var(--display);font-weight:700;font-size:15px;display:block}',
    '.trail b{font-family:var(--display);font-weight:700;font-size:18px;display:block}')
rep('.bar{position:relative;height:6px;', '.bar{position:relative;height:8px;')
rep('.tally strong{font-family:var(--display);font-size:17px}', '.tally strong{font-family:var(--display);font-size:22px}')
rep('.ghost{background:transparent;border:1px solid var(--line);border-radius:8px;padding:6px 10px;font-size:13px}',
    '.ghost{background:transparent;border:1px solid var(--line);border-radius:12px;padding:10px 18px;font-size:16px}')

# Commandes de balade : allures directes à gauche, grand bouton Saut à droite
rep_re(r'\.key\{width:58px.*?\.gait span\.on\{[^}]*\}',
'''.gait{display:flex;gap:6px;padding:6px;border-radius:18px}
.gait button{min-width:96px;min-height:72px;border:0;border-radius:13px;background:transparent;color:var(--paper);font-family:var(--display);font-weight:700;font-size:19px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;padding:6px 10px}
.gait button small{font-family:var(--body);font-weight:500;font-size:12px;color:var(--muted)}
.gait button.on{background:var(--paper);color:var(--ink)}
.gait button.on small{color:var(--ink)}
.key{display:grid;place-items:center;border:0}
.key.jump{width:132px;height:132px;border-radius:50%;background:var(--butter);color:var(--ink);font-family:var(--display);font-weight:700;font-size:24px;box-shadow:0 6px 0 rgba(0,0,0,.25)}
.key.jump:active{transform:translateY(4px);box-shadow:0 2px 0 rgba(0,0,0,.25)}
.pausebtn{min-width:64px;font-family:var(--display);font-weight:700;font-size:17px;padding:10px 20px;border-radius:14px;background:var(--paper);color:var(--ink);border:0}''')
rep('.controls{position:absolute;left:0;right:0;bottom:0;display:flex;justify-content:space-between;align-items:flex-end;gap:12px;\n  padding-block:14px;padding-bottom:calc(14px + env(safe-area-inset-bottom,0px));',
    '.controls{position:absolute;left:0;right:0;bottom:0;display:flex;justify-content:space-between;align-items:flex-end;gap:16px;\n  padding-block:20px;padding-bottom:calc(20px + env(safe-area-inset-bottom,0px));')
rep('.controls>*{pointer-events:auto}', '.controls>*{pointer-events:auto}\n.controls{padding-left:max(24px,env(safe-area-inset-left,0px))!important;padding-right:max(24px,env(safe-area-inset-right,0px))!important}')
rep('.toast{position:absolute;z-index:5;left:50%;top:22%;transform:translate(-50%,-8px);max-width:min(440px,calc(100% - 32px));',
    '.toast{position:absolute;z-index:5;left:50%;top:18%;transform:translate(-50%,-8px);max-width:min(560px,calc(100% - 32px));font-size:18px;')
rep('padding:9px 16px;border-radius:999px;font-weight:600;', 'padding:12px 22px;border-radius:999px;font-weight:600;')

# Panneaux plus larges, cibles plus grandes
rep('.sheet{width:min(430px,100%);', '.sheet{width:min(560px,100%);')
rep('border-radius:16px;padding:24px;', 'border-radius:20px;padding:28px;')
rep('.sheet h1{font-family:var(--display);font-weight:700;font-size:clamp(30px,6vw,40px);', '.sheet h1{font-family:var(--display);font-weight:700;font-size:clamp(32px,5vw,46px);')
rep('.ride{display:grid;grid-template-columns:34px 1fr auto;gap:12px;align-items:center;text-align:left;background:transparent;border:1px solid var(--line);border-radius:10px;padding:10px 12px}',
    '.ride{display:grid;grid-template-columns:44px 1fr auto;gap:14px;align-items:center;text-align:left;background:transparent;border:1px solid var(--line);border-radius:14px;padding:12px 16px;min-height:76px}')
rep('.ride i{width:34px;height:34px;', '.ride i{width:44px;height:44px;')
rep('.ride b{font-family:var(--display);font-weight:700;font-size:16px;display:block}', '.ride b{font-family:var(--display);font-weight:700;font-size:19px;display:block}')
rep('.coat{display:flex;align-items:center;gap:8px;background:transparent;border:1px solid var(--line);border-radius:999px;padding:5px 12px 5px 6px;font-size:13px}',
    '.coat{display:flex;align-items:center;gap:10px;background:transparent;border:1px solid var(--line);border-radius:999px;padding:8px 18px 8px 8px;font-size:16px;min-height:56px}')
rep('.coat i{width:22px;height:22px;', '.coat i{width:36px;height:36px;')
rep('.go{background:var(--butter);color:var(--ink);border:0;border-radius:10px;padding:13px 18px;font-family:var(--display);font-weight:700;font-size:17px}',
    '.go{background:var(--butter);color:var(--ink);border:0;border-radius:14px;padding:16px 22px;font-family:var(--display);font-weight:700;font-size:20px;min-height:64px}')
rep('.row .go,.row .ghost{flex:1 1 150px;padding-block:12px;font-size:15px}', '.row .go,.row .ghost{flex:1 1 180px;padding-block:14px;font-size:18px;min-height:64px}')
rep('.help{font-size:13px}', '.help{font-size:15px}')
rep('.stats strong{font-family:var(--display);font-size:22px;', '.stats strong{font-family:var(--display);font-size:28px;')
rep('.book li span:last-child{color:var(--muted);font-size:13px}', '.book li span:last-child{color:var(--muted);font-size:15px}')

# Écurie : barre de soins à gauche, réserves à droite, destinations en haut à droite
rep_re(r'\.tools\{position:absolute;left:0;right:0;bottom:0;.*?\.toolrow \.go\{[^}]*\}|\.tools\{position:absolute;left:0;right:0;bottom:0;.*?\.go\.alt\{background:var\(--paper\)\}',
'''.tools{position:absolute;inset:0;pointer-events:none}
.tools>*{pointer-events:auto}
.rail{position:absolute;bottom:calc(20px + env(safe-area-inset-bottom,0px));display:flex;flex-direction:column;gap:10px}
.rail.left{left:max(20px,env(safe-area-inset-left,0px))}
.rail.right{right:max(20px,env(safe-area-inset-right,0px))}
.tool{position:relative;width:112px;min-height:84px;background:var(--panel);border:2px solid var(--line);border-radius:18px;padding:8px 6px;font-size:14px;font-weight:600;backdrop-filter:blur(6px);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;line-height:1.15}
.tool svg{width:34px;height:34px;flex:none}
.tool[aria-pressed="true"]{background:var(--paper);color:var(--ink);border-color:var(--butter)}
.tool .n{position:absolute;top:-8px;right:-8px;min-width:30px;height:30px;border-radius:15px;background:var(--butter);color:var(--ink);font-family:var(--display);font-size:16px;display:grid;place-items:center;padding:0 6px;font-variant-numeric:tabular-nums}
.tool .n.zero{background:var(--chestnut);color:var(--paper)}
.hintline{position:absolute;left:50%;transform:translateX(-50%);bottom:calc(18px + env(safe-area-inset-bottom,0px));font-size:16px;padding:10px 18px;margin:0;max-width:min(620px,calc(100% - 300px));text-align:center}
.dest{position:absolute;top:calc(14px + env(safe-area-inset-top,0px));right:max(20px,env(safe-area-inset-right,0px));display:flex;gap:10px}
.dest .go{padding:14px 22px;font-size:19px}
.go.alt{background:var(--paper)}''')
rep('.care{flex:1 1 260px;max-width:400px;min-width:0}', '.care{flex:0 1 420px;max-width:420px;min-width:0}')
rep('.care input{', '.care input{min-height:44px;font-size:24px!important;')
rep('.need small{display:flex;justify-content:space-between;font-size:11px;', '.need small{display:flex;justify-content:space-between;font-size:12px;')

# Petits écrans et portrait
rep_re(r'@media \(max-width:520px\)\{\.sep\{display:none\}.*?\n', '')
rep('@media (prefers-reduced-motion:reduce){.toast{transition:none}}',
'''@media (prefers-reduced-motion:reduce){.toast{transition:none}}
@media (max-height:640px){.needs{grid-template-columns:repeat(3,1fr);gap:6px 12px}.care input{font-size:20px!important;min-height:36px;margin-bottom:6px}.hud{padding-block:8px}.tool{min-height:62px;width:96px;font-size:13px}.tool svg{width:28px;height:28px}.gait button{min-height:60px;min-width:84px}.key.jump{width:110px;height:110px}.rail{gap:6px}}
.rotate{position:absolute;inset:0;z-index:20;background:var(--ink);display:none;flex-direction:column;align-items:center;justify-content:center;gap:18px;text-align:center;padding:24px}
.rotate b{font-family:var(--display);font-size:30px}
.rotate svg{width:96px;height:96px}
@media (orientation:portrait){.rotate{display:flex}}''')

# ---------- HTML ----------
rep('''      <button class="ghost" id="btnSound" aria-pressed="true">Son : oui</button>
      <button class="ghost" id="btnQuit">Rentrer</button>''',
'''      <button class="pausebtn" id="btnPause" aria-label="Mettre en pause">Pause</button>''')
rep('''    <div class="pad">
      <button class="key" id="btnSlow" aria-label="Ralentir">◀</button>
      <button class="key" id="btnFast" aria-label="Accélérer">▶</button>
      <div class="plate gait" id="gait"><span>Arrêt</span><span class="on">Pas</span><span>Trot</span><span>Galop</span></div>
    </div>''',
'''    <div class="plate gait" id="gait" role="group" aria-label="Allure">
      <button data-gait="0" aria-pressed="false">Arrêt<small>halte</small></button>
      <button data-gait="1" aria-pressed="true" class="on">Pas<small>observer</small></button>
      <button data-gait="2" aria-pressed="false">Trot<small>oxers</small></button>
      <button data-gait="3" aria-pressed="false">Galop<small>rivière</small></button>
    </div>''')

I = {
 'main':  '<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M16 27s-10-6.2-10-13a5.5 5.5 0 0 1 10-3.2A5.5 5.5 0 0 1 26 14c0 6.8-10 13-10 13z" fill="#e8607a"/></svg>',
 'brosse':'<svg viewBox="0 0 32 32" aria-hidden="true"><rect x="5" y="9" width="22" height="9" rx="3" fill="#a0612f"/><path d="M7 18h18v6H7z" fill="#e8d9a0"/><path d="M10 18v6M14 18v6M18 18v6M22 18v6" stroke="#b9a36a" stroke-width="1.5"/></svg>',
 'sabots':'<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M9 26V15a7 7 0 0 1 14 0v11h-4V15a3 3 0 0 0-6 0v11z" fill="#9aa0a0"/><circle cx="11" cy="20" r="1.3" fill="#3a3a36"/><circle cx="21" cy="20" r="1.3" fill="#3a3a36"/></svg>',
 'box':   '<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M21 4 13 20" stroke="#a0612f" stroke-width="3" stroke-linecap="round"/><path d="M8 18l10 5M8 18l-1 8M12 20l-1 8M16 22l-1 8" stroke="#c8ccd0" stroke-width="2.5" stroke-linecap="round"/></svg>',
 'hay':   '<svg viewBox="0 0 32 32" aria-hidden="true"><rect x="4" y="10" width="24" height="15" rx="3" fill="#d8b84e"/><path d="M11 10v15M21 10v15" stroke="#8a6a2c" stroke-width="2"/><path d="M4 20h24" stroke="#c19f3a" stroke-width="3"/></svg>',
 'water': '<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M16 4s9 10 9 16a9 9 0 0 1-18 0c0-6 9-16 9-16z" fill="#4f93c4"/><path d="M12 21a4 4 0 0 0 4 4" stroke="#bfe0f4" stroke-width="2" fill="none" stroke-linecap="round"/></svg>',
 'apple': '<svg viewBox="0 0 32 32" aria-hidden="true"><circle cx="16" cy="19" r="9" fill="#d6342c"/><path d="M16 10V5" stroke="#5b4634" stroke-width="2.5" stroke-linecap="round"/><path d="M17 8c3-3 6-2 7-1-2 2-5 3-7 1z" fill="#6fa24e"/></svg>',
 'carrot':'<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M8 26 21 11l3 3z" fill="#ee7b22"/><path d="M22 11c0-4 2-6 4-7M23 12c3-1 5 0 6 1M21 10c-1-3 0-5 1-6" stroke="#4f9a3a" stroke-width="2.5" stroke-linecap="round" fill="none"/></svg>',
}
rep_re(r'  <div class="tools" id="tools">.*?\n  </div>\n\n  <div class="hud" id="farmHud"',
f'''  <div class="tools" id="tools">
    <div class="rail left" role="toolbar" aria-label="Soins">
      <button class="tool" data-tool="main" id="tool-main">{I['main']}Caresser</button>
      <button class="tool" data-tool="brosse" id="tool-brosse">{I['brosse']}Brosser</button>
      <button class="tool" data-tool="sabots" id="tool-sabots">{I['sabots']}Sabots</button>
      <button class="tool" data-tool="box" id="tool-box">{I['box']}Box</button>
    </div>
    <div class="rail right" aria-label="Réserves">
      <button class="tool act" id="btnHay">{I['hay']}Foin<b class="n">0</b></button>
      <button class="tool act" id="btnWater">{I['water']}Eau</button>
      <button class="tool act" id="btnApple">{I['apple']}Pomme<b class="n">0</b></button>
      <button class="tool act" id="btnCarrot">{I['carrot']}Carotte<b class="n">0</b></button>
    </div>
    <div class="dest"><button class="go alt" id="btnFarm">La ferme</button><button class="go alt" id="btnShow">Concours</button><button class="go" id="btnRide">Balade</button></div>
    <p class="plate hintline" id="hint"></p>
  </div>

  <div class="hud" id="farmHud"''')
rep_re(r'  <div class="tools" id="farmTools" hidden>.*?\n  </div>\n',
'''  <div class="tools" id="farmTools" hidden>
    <div class="dest"><button class="go" id="btnFarmBack">Retour à l'écurie</button></div>
    <p class="plate hintline">Touchez les œufs, les carottes mûres et les bottes de foin pour les ramasser.</p>
  </div>
''')
rep('''<p class="help hint-keys"><kbd>→</kbd> accélérer &nbsp; <kbd>←</kbd> ralentir &nbsp; <kbd>Espace</kbd> sauter les troncs et cueillir les pommes</p>''',
    '''<p class="help">Choisissez l'allure en bas à gauche. Touchez l'écran ou le bouton Saut pour franchir les troncs et cueillir les pommes.</p>''')
rep('''  <div class="toast" id="toast" role="status"></div>''',
'''  <div class="toast" id="toast" role="status"></div>

  <div class="overlay" id="pause" hidden>
    <div class="sheet">
      <p class="label" id="pauseWhere">En selle</p>
      <h1>Pause</h1>
      <button class="go" id="btnResume">Reprendre</button>
      <div class="row">
        <button class="ghost" id="btnSound" aria-pressed="true">Son : oui</button>
        <button class="ghost" id="btnQuit">Rentrer à l'écurie</button>
      </div>
    </div>
  </div>

  <div class="rotate" aria-live="polite">
    <svg viewBox="0 0 96 96" aria-hidden="true"><rect x="30" y="14" width="36" height="60" rx="6" fill="none" stroke="#f4efe2" stroke-width="4"/><path d="M14 64a34 34 0 0 0 30 22" fill="none" stroke="#f2c94c" stroke-width="4" stroke-linecap="round"/><path d="M40 80l5 6-7 3" fill="none" stroke="#f2c94c" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>
    <b>Tournez la tablette</b>
    <p>L'écurie se joue à l'horizontale.</p>
  </div>''')

# ---------- JS ----------
rep("function toMenu(){ S.mode='menu';", "function toMenu(){ $('toast').classList.remove('show'); S.mode='menu';")
rep("$('btnShow').onclick=()=>{ $('stHud').hidden=true;", "$('btnShow').onclick=()=>{ $('toast').classList.remove('show'); $('stHud').hidden=true;")
# Retour haptique
rep('/* ---------- Logique ---------- */',
    '/* ---------- Logique ---------- */\nfunction buzz(ms){ try{ if (S.sound && navigator.vibrate) navigator.vibrate(ms); }catch(e){} }')
rep("function setLevel(l){ if (S.mode!=='ride') return; S.level=Math.max(0,Math.min(3,l)); [...$('gait').children].forEach((e,i)=>e.classList.toggle('on',i===S.level)); }",
    "function setLevel(l){ if (S.mode!=='ride') return; S.level=Math.max(0,Math.min(3,l)); [...$('gait').children].forEach((e,i)=>{ e.classList.toggle('on',i===S.level); e.setAttribute('aria-pressed',i===S.level); }); }")
rep("function jump(){ if (S.mode==='ride' && S.y===0){ S.vy=540; S.y=.01; tap(.25,300); } }",
    "function jump(){ if (S.mode==='ride' && !S.paused && S.y===0){ S.vy=540; S.y=.01; tap(.25,300); buzz(12); } }")
rep("toast('Le cheval enjambe le tronc et repasse au pas.'); }", "toast('Le cheval enjambe le tronc et repasse au pas.'); buzz(50); }")
rep("A.got=true; S.got++; chime(); hud(); }", "A.got=true; S.got++; chime(); buzz(20); hud(); }")
rep("S.pts+=4; tap(.5,180);", "S.pts+=4; tap(.5,180); buzz([40,40,60]);")
rep("hud(); toast('Suivez le sentier. Passez au pas dans les clairières pour observer.', 4200);",
    "hud(); toast('Touchez l\\'écran pour sauter. Au pas dans les clairières, on observe.', 4200);")
rep("toast('Le chrono démarre à la ligne de départ. Bon parcours !',3600);",
    "toast('Touchez l\\'écran pour sauter. Le chrono démarre à la ligne de départ.',3600);")

# Compteurs dans les badges des boutons
rep("  $('btnApple').textContent='Pomme ('+P.apples+')'; $('btnCarrot').textContent='Carotte ('+P.carrots+')'; $('btnHay').textContent='Donner du foin ('+P.hay+')';",
    "  for (const [id,v] of [['btnApple',P.apples],['btnCarrot',P.carrots],['btnHay',P.hay]]){ const n=$(id).querySelector('.n'); n.textContent=v; n.classList.toggle('zero',!v); }")

# Zones tactiles agrandies pour le doigt
rep("Math.hypot(sp.x-ST.px,sp.y-ST.py)<26)", "Math.hypot(sp.x-ST.px,sp.y-ST.py)<TOUCH.brush)")
rep("Math.hypot(z[0]-ST.px,z[1]-ST.py)<46)", "Math.hypot(z[0]-ST.px,z[1]-ST.py)<TOUCH.hoof)")
rep("Math.hypot(d.x-ST.px,d.y-ST.py)<38)", "Math.hypot(d.x-ST.px,d.y-ST.py)<TOUCH.dung)")
rep("  let bestD=34, hit=null;", "  let bestD=TOUCH.farm, hit=null;")
rep("const SPOTS=[", "const TOUCH={brush:40,hoof:64,dung:56,farm:58};\nconst SPOTS=[")
rep("ST.hoof[i]--; puff(z[0],z[1],'dust',5); tap(.3,900);", "ST.hoof[i]--; puff(z[0],z[1],'dust',5); tap(.3,900); buzz(25);")
rep("ST.dung.splice(i,1); tap(.25,400);", "ST.dung.splice(i,1); tap(.25,400); buzz(25);")
rep("if (sp.a<=0){ ST.spots.splice(i,1); ch=true; } } }", "if (sp.a<=0){ ST.spots.splice(i,1); ch=true; buzz(8); } } }")
rep("puff(pos[0],pos[1],'dust',4); chime(); farmHud(); save();", "puff(pos[0],pos[1],'dust',4); chime(); buzz(20); farmHud(); save();")
# Un seul doigt pour brosser, capture du pointeur, toucher l'écran pour sauter
rep("cv.addEventListener('pointerdown',e=>{ if (S.mode==='farm'){ audio(); loc(e); return farmTap(); } if (S.mode!=='stable') return; audio(); ST.down=true; loc(e); tapAt(); });",
    "cv.addEventListener('pointerdown',e=>{ e.preventDefault();\n"
    "  if (S.mode==='ride'){ if (e.isPrimary || S.y===0) jump(); return; }\n"
    "  if (!e.isPrimary) return;\n"
    "  if (S.mode==='farm'){ audio(); loc(e); return farmTap(); } if (S.mode!=='stable') return;\n"
    "  audio(); try{ cv.setPointerCapture(e.pointerId); }catch(x){} ST.down=true; loc(e); tapAt(); });")
rep("cv.addEventListener('pointermove',e=>{ if (S.mode!=='stable' || !ST.down) return; loc(e); rub(); });",
    "cv.addEventListener('pointermove',e=>{ if (S.mode!=='stable' || !ST.down || !e.isPrimary) return;\n"
    "  const ev=e.getCoalescedEvents?e.getCoalescedEvents():[e]; for (const c of (ev.length?ev:[e])){ loc(c); rub(); } });")
rep("addEventListener('pointerup',()=>ST.down=false); addEventListener('pointercancel',()=>ST.down=false);",
    "addEventListener('pointerup',()=>ST.down=false); addEventListener('pointercancel',()=>ST.down=false);\n"
    "addEventListener('contextmenu',e=>e.preventDefault());\n"
    "document.querySelectorAll('.tool,.go,.ghost,.ride,.coat,.pausebtn').forEach(b=>b.addEventListener('pointerdown',()=>buzz(6)));")
rep("document.querySelectorAll('[data-tool]').forEach(b=>b.onclick=()=>setTool(b.dataset.tool));",
    "document.querySelectorAll('[data-tool]').forEach(b=>b.addEventListener('pointerdown',e=>{ e.preventDefault(); setTool(b.dataset.tool); }));")

# Entrées : allures directes, pause, retour Android, mise en arrière-plan
rep("$('btnFast').onclick=()=>setLevel(S.level+1); $('btnSlow').onclick=()=>setLevel(S.level-1);",
'''$('gait').querySelectorAll('button').forEach(b=>b.addEventListener('pointerdown',e=>{ e.preventDefault(); e.stopPropagation(); setLevel(+b.dataset.gait); buzz(8); }));
function pause(on){
  if (S.mode!=='ride') return; S.paused=on; $('pause').hidden=!on; $('controls').hidden=on;
  $('pauseWhere').textContent = S.show ? 'Concours · '+LV.name : S.ride.name; $('btnQuit').textContent = S.show ? 'Abandonner le parcours' : 'Rentrer à l\\'écurie';
  try{ if (AC) on ? AC.suspend() : AC.resume(); }catch(e){}
}
$('btnPause').onclick=()=>pause(true); $('btnResume').onclick=()=>pause(false);
document.addEventListener('visibilitychange',()=>{ if (document.hidden){ if (S.mode==='ride' && !S.paused) pause(true); else try{ AC&&AC.suspend(); }catch(e){} } else if (S.mode!=='ride') try{ AC&&AC.resume(); }catch(e){} });
function back(){
  if (S.mode==='ride'){ pause(!S.paused); return true; }
  if (S.mode==='stable'){ if (!$('showMenu').hidden){ toStable(); return true; } return false; }
  toStable(); return true;
}
try{ const App=window.Capacitor&&window.Capacitor.Plugins&&window.Capacitor.Plugins.App;
  if (App) App.addListener('backButton',()=>{ if (!back()) App.minimizeApp ? App.minimizeApp() : App.exitApp(); }); }catch(e){}''')
rep("$('btnQuit').onclick=()=>{ afterRide(", "$('btnQuit').onclick=()=>{ S.paused=false; $('pause').hidden=true; afterRide(")
rep("    else if (k===' '||k==='arrowup'||k==='z'||k==='w'){ jump(); e.preventDefault(); }",
    "    else if (k===' '||k==='arrowup'||k==='z'||k==='w'){ jump(); e.preventDefault(); }\n    else if (k==='escape'||k==='p'){ pause(!S.paused); e.preventDefault(); }")
rep("  if (S.mode==='ride'){\n    if (k==='arrowright'", "  if (S.mode==='ride' && S.paused){ if (k==='escape'||k==='p') pause(false); return; }\n  if (S.mode==='ride'){\n    if (k==='arrowright'")

# Mise en page de la scène d'écurie : plus de barre d'outils en bas
rep("const th=(S.mode==='farm'?$('farmTools'):$('tools')).offsetHeight||150; ST.oy=H-th-66*ST.ss;",
    "const th=Math.max(84,($('hint').offsetHeight||50)+34); ST.oy=H-th-56*ST.ss;")
rep("  if (W>0){ ctx.setTransform(dpr,0,0,dpr,0,0); if (S.mode==='stable')",
    "  if (W>0){ ctx.setTransform(dpr,0,0,dpr,0,0); if (S.paused){ render(); } else if (S.mode==='stable')")

# Écran toujours allumé (navigateur) et service worker hors ligne
rep("S.coat=COATS[P.coat]||COATS[0]; buildPal(); buildMenu(); toStable(); requestAnimationFrame(frame);",
'''S.coat=COATS[P.coat]||COATS[0]; buildPal(); buildMenu(); toStable(); requestAnimationFrame(frame);
let wake=null; async function keepAwake(){ try{ if ('wakeLock' in navigator && !document.hidden) wake=await navigator.wakeLock.request('screen'); }catch(e){} }
document.addEventListener('pointerdown',()=>{ if (!wake) keepAwake(); },{once:true});
document.addEventListener('visibilitychange',()=>{ if (!document.hidden && wake) keepAwake(); });
if ('serviceWorker' in navigator && !window.Capacitor && /^https?:$/.test(location.protocol)) navigator.serviceWorker.register('sw.js').catch(()=>{});''')

open(dst, 'w', encoding='utf8').write(t)
print('ok', len(t))
