import sys, hashlib
p = 'encore_record_label_tycoon.html'
s = open(p, encoding='utf-8').read()
def rep(old, new, label):
    global s
    n = s.count(old)
    if n != 1:
        print('FAIL', label, n)
        sys.exit(1)
    s = s.replace(old, new)
    print('OK', label)

old_modal = 'function modal(t,cs){$("#mt").textContent=t;const b=$("#mb");b.innerHTML="";cs.forEach(c=>{const x=document.createElement("button");x.textContent=c[0];x.className=/^(Close|Back|Keep going)/.test(c[0])?"sec":"";x.onclick=()=>{$("#modal").hidden=true;c[1]()};b.appendChild(x)});$("#modal").hidden=false}'
new_modal = 'const modalQ=[];function openModal(t,cs){$("#mt").textContent=t;const b=$("#mb");b.innerHTML="";cs.forEach(c=>{const x=document.createElement("button");x.textContent=c[0];x.className=/^(Close|Back|Keep going)/.test(c[0])?"sec":"";x.onclick=()=>{$("#modal").hidden=true;try{c[1]()}finally{nextModal()}};b.appendChild(x)});$("#modal").hidden=false}function nextModal(){if(!$("#modal").hidden||!modalQ.length)return;const q=modalQ.shift();openModal(q[0],q[1])}function modal(t,cs){if(!$("#modal").hidden||modalQ.length){modalQ.push([t,cs]);return}openModal(t,cs)}'
rep(old_modal, new_modal, 'modal queue')

old_art = 'artMenu=function(a){enrich(a);const p=a.personality;const old=modal;_artMenuEncore(a);const mc=$("#mt");if(mc&&$("#modal").hidden===false){mc.textContent+="\\n\\nPERSONALITY: "+p+"\\nAmbition "+a.ambition+" · Loyalty "+a.loyalty+" · Relationship "+a.relationship+"\\nCreative preference: "+a.pref+"\\nScandal risk: "+a.scandalRisk+"/100";}};'
new_art = 'artMenu=function(a){enrich(a);const p=a.personality;_artMenuEncore(a);const extra="\\n\\nPERSONALITY: "+p+"\\nAmbition "+a.ambition+" · Loyalty "+a.loyalty+" · Relationship "+a.relationship+"\\nCreative preference: "+a.pref+"\\nScandal risk: "+a.scandalRisk+"/100";if(modalQ.length)modalQ[modalQ.length-1][0]+=extra;else{const mc=$("#mt");if(mc&&$("#modal").hidden===false)mc.textContent+=extra}};'
rep(old_art, new_art, 'artMenu queue text')

rep('if($("#modal").hidden&&Math.random()<.16){const candidates=', 'if(Math.random()<.16){const candidates=', 'PR crisis not skipped')

rep('window.addEventListener("beforeunload",saveGame);', 'const _endEncore=end;end=function(c){modalQ.length=0;$("#modal").hidden=true;_endEncore(c);};\nwindow.addEventListener("beforeunload",saveGame);', 'end clears queue')

CSS = (
'.visual-stage{margin:0 12px 8px;border:1px solid rgba(255,255,255,.09);border-radius:16px;overflow:hidden;background:linear-gradient(160deg,#1b1a2e,#12111d);color:#fff;box-shadow:0 10px 26px rgba(20,16,40,.28);position:relative}'
'.scene-top{display:flex;justify-content:space-between;align-items:center;padding:8px 12px;background:linear-gradient(90deg,rgba(255,255,255,.09),rgba(255,255,255,0));font-size:10px;letter-spacing:1.4px;text-transform:uppercase;color:#d8d5e6}'
'.scene-top span{display:flex;align-items:center;gap:6px}'
'.scene-top span:before{content:"";width:6px;height:6px;border-radius:50%;background:#3ddc97;box-shadow:0 0 8px #3ddc97;animation:live 1.6s ease-in-out infinite}'
'.scene-top b{color:#fff;font-size:12px;letter-spacing:.3px}'
'@keyframes live{50%{opacity:.35}}'
'.pixel-room{height:128px;position:relative;overflow:hidden;background:radial-gradient(120% 95% at 50% 15%,#3f3c70 0%,#2b2a4a 45%,#1d1c31 72%,#151422 100%)}'
'.pixel-room:before{content:"";position:absolute;inset:0;background:repeating-linear-gradient(90deg,rgba(255,255,255,.04) 0 2px,transparent 2px 26px),radial-gradient(55% 75% at 50% 100%,rgba(224,36,94,.16),transparent 70%),linear-gradient(180deg,transparent 0 66%,rgba(0,0,0,.32) 66%)}'
'.pixel-room:after{content:"♪   ♫   ♪   ♫";position:absolute;left:37%;top:10px;font-size:11px;letter-spacing:7px;color:rgba(255,255,255,.32);animation:notes 4s ease-in-out infinite;pointer-events:none}'
'@keyframes notes{0%,100%{transform:translateY(2px);opacity:.35}50%{transform:translateY(-4px);opacity:.8}}'
'.room-window{position:absolute;left:12px;top:12px;width:50px;height:40px;border:3px solid #6d7194;border-radius:3px;background:linear-gradient(160deg,#2b3a67 0%,#6d5b9e 45%,#e58c6a 78%,#f5c27a 100%);box-shadow:inset 0 0 0 2px rgba(23,24,39,.9),0 0 16px rgba(245,194,122,.25)}'
'.room-window:before{content:"";position:absolute;left:0;right:0;top:45%;height:2px;background:rgba(23,24,39,.85)}'
'.room-window:after{content:"";position:absolute;left:50%;top:0;height:100%;width:2px;margin-left:-1px;background:rgba(23,24,39,.85)}'
'.room-sign{position:absolute;right:12px;top:12px;z-index:2;padding:4px 8px;border:2px solid var(--scene-accent);border-radius:5px;background:rgba(18,17,30,.88);color:#fff;font-size:10px;font-weight:900;letter-spacing:1.4px;text-shadow:0 0 8px var(--scene-accent);box-shadow:0 0 10px -1px var(--scene-accent),3px 3px 0 rgba(0,0,0,.3)}'
'.room-desk{position:absolute;left:20%;bottom:20px;width:60%;height:9px;border-radius:3px;background:linear-gradient(180deg,#c48a63,#8a5a43);box-shadow:0 7px 0 #4b3340,0 12px 14px rgba(0,0,0,.35)}'
'.room-desk:before,.room-desk:after{content:"";position:absolute;bottom:-7px;width:6px;height:7px;background:#4b3340}'
'.room-desk:before{left:8%}.room-desk:after{right:8%}'
'.room-screen{position:absolute;left:44%;bottom:31px;width:34px;height:26px;border:2px solid #b5b8ca;border-radius:4px;background:linear-gradient(180deg,#183a4a,#0f2633);box-shadow:0 0 14px rgba(111,196,194,.5),0 3px 0 #202234;overflow:hidden;z-index:2}'
'.room-screen:before{content:"";position:absolute;left:4px;right:4px;bottom:4px;top:7px;background:linear-gradient(180deg,#8ff4ea,#3aa7c9);clip-path:polygon(0 60%,10% 30%,20% 70%,30% 15%,40% 55%,50% 20%,60% 65%,70% 35%,80% 75%,90% 25%,100% 60%,100% 100%,0 100%);animation:eq 1.2s ease-in-out infinite alternate;transform-origin:bottom}'
'@keyframes eq{from{transform:scaleY(.5)}to{transform:scaleY(1)}}'
'.room-speaker{position:absolute;bottom:29px;width:20px;height:32px;border-radius:4px;background:linear-gradient(180deg,#3f4358,#26283a);border:2px solid #8e91a8;box-shadow:0 4px 10px rgba(0,0,0,.4)}'
'.room-speaker:before,.room-speaker:after{content:"";position:absolute;left:50%;border-radius:50%;transform:translateX(-50%);background:radial-gradient(circle at 35% 35%,#6f7394,#151624 70%);border:1px solid #5d607d}'
'.room-speaker:before{top:3px;width:10px;height:10px}'
'.room-speaker:after{bottom:3px;width:11px;height:11px;animation:thump .9s ease-in-out infinite alternate}'
'.room-speaker.left{left:13%}.room-speaker.right{right:12%}'
'.room-speaker.right:after{animation-delay:.3s}'
'@keyframes thump{to{transform:translateX(-50%) scale(1.12)}}'
'.room-mic{position:absolute;left:30%;bottom:28px;width:4px;height:32px;border-radius:2px;background:linear-gradient(180deg,#e2e3ee,#9ea0b8);transform:rotate(12deg);transform-origin:bottom}'
'.room-mic:before{content:"";position:absolute;top:-6px;left:-6px;width:16px;height:12px;border-radius:8px;background:radial-gradient(circle at 35% 30%,#f3dca0,#c79a4c);box-shadow:0 0 8px rgba(243,220,160,.35)}'
'.room-person{position:absolute;bottom:18px;left:50%;transform:translateX(-50%);font-size:34px;filter:drop-shadow(0 4px 4px rgba(0,0,0,.45));animation:bob 2.2s ease-in-out infinite;z-index:2}'
'.room-person:after{content:"";position:absolute;left:50%;bottom:-6px;width:30px;height:7px;margin-left:-15px;border-radius:50%;background:radial-gradient(ellipse,rgba(0,0,0,.45),transparent 70%);z-index:-1}'
'.room-person.second{left:69%;font-size:26px;animation-delay:.4s}'
'.room-floor{position:absolute;bottom:0;left:0;right:0;height:20px;background:repeating-linear-gradient(90deg,#5a4462 0 24px,#4a3752 24px 48px);border-top:1px solid rgba(255,255,255,.14);box-shadow:0 -6px 16px rgba(0,0,0,.25)}'
'@keyframes bob{50%{transform:translate(-50%,-3px)}}'
'.scene-caption{display:flex;justify-content:space-between;align-items:center;gap:8px;padding:7px 12px;background:linear-gradient(180deg,#221f36,#1c1a2d);border-top:1px solid rgba(255,255,255,.06);font-size:10px;color:#c7c5d4}'
'.scene-caption b{color:#fff;letter-spacing:.6px;white-space:nowrap}'
'.visual-shelf{display:flex;gap:9px;overflow-x:auto;padding:0 12px 10px;scrollbar-width:none}'
'.visual-shelf::-webkit-scrollbar{display:none}'
'.visual-shelf:empty{display:none}'
'.visual-card{flex:none;width:108px;border:1px solid var(--line);border-radius:12px;overflow:hidden;background:var(--card);color:var(--ink);box-shadow:0 3px 10px rgba(0,0,0,.08);transition:transform .15s ease,box-shadow .15s ease}'
'.visual-card:hover{transform:translateY(-2px);box-shadow:0 6px 16px rgba(0,0,0,.14)}'
'.visual-art{height:70px;display:grid;place-items:center;color:white;font-size:26px;font-weight:900;letter-spacing:1px;text-shadow:1px 2px 3px rgba(0,0,0,.45);position:relative;overflow:hidden}'
'.visual-art:before,.visual-art:after{content:"";position:absolute;border:2px solid rgba(255,255,255,.28);border-radius:50%;pointer-events:none}'
'.visual-art:before{width:86px;height:86px;left:-22px;top:-22px}'
'.visual-art:after{width:52px;height:52px;right:-14px;bottom:-18px}'
'.visual-meta{padding:6px 8px 7px}'
'.visual-meta b{display:block;font-size:10px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}'
'.visual-meta small{font-size:9px;color:var(--mute)}'
'.visual-card.artist .visual-art{font-size:32px}'
'.visual-card.album .visual-art{font-family:Georgia,serif;font-size:14px;line-height:1.15;text-align:center;padding:10px}'
'.visual-head{padding:0 13px 5px;font-size:10px;font-weight:800;letter-spacing:1.2px;color:var(--mute);text-transform:uppercase}'
)
lines = s.split('\n')
idx = [i for i, l in enumerate(lines) if l.startswith('.visual-stage{')]
if len(idx) != 1:
    print('FAIL css index', idx)
    sys.exit(1)
lines[idx[0]] = CSS
s = '\n'.join(lines)
b = s.encode('utf-8')
print('bytes', len(b), 'sha', hashlib.sha256(b).hexdigest())
if len(b) != 76170 or hashlib.sha256(b).hexdigest() != '6881f9e83df3a749c07361d0589ed0da424b9db46f6e544786c25ea5e2782ca7':
    print('FAIL verify')
    sys.exit(1)
open(p, 'w', encoding='utf-8').write(s)
print('WROTE OK')
