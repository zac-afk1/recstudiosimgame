import io,sys
p='encore_record_label_tycoon.html'
s=open(p,encoding='utf-8').read()
orig=s

def rep(old,new,count=1):
    global s
    assert s.count(old)==count, (old[:70], s.count(old))
    s=s.replace(old,new)

# ---------- HTML: single scrolling body, panel as section, feed view ----------
scene_start=s.index('<div class="visual-stage" id="visualStage">')
scene_end=s.index('<div class="visual-head" id="shelfTitle">YOUR ROSTER</div>',scene_start)
scene=s[scene_start:scene_end]
assert scene.rstrip().endswith('</div></div>')
nav_start=s.index('<nav class="nav">')
nav_end=s.index('</nav>',nav_start)+len('</nav>')
nav=s[nav_start:nav_end]
old_region=s[scene_start:nav_end]
new_region=(
'<div class="body-scroll" id="bodyScroll">\n'
+scene.rstrip()+'\n'
'<div class="bars" id="bars"></div>\n'
'<div class="visual-head" id="shelfTitle">YOUR ROSTER</div><div class="visual-shelf" id="visualShelf"></div>\n'
'<section class="feed" id="feedView"><div class="feed-head"><span>Label feed</span><small>Latest news</small></div><div class="log" id="log"></div></section>\n'
'<section class="sheet" id="sheet" hidden><div class="sh"><div><span class="sh-kicker">Section</span><b id="stl"></b></div><button class="ib" id="sc2" aria-label="Close">✕</button></div><div class="chips" id="chips"></div><div class="panel" id="acts"></div></section>\n'
'</div>\n'
+nav
)
s=s[:scene_start]+new_region+s[nav_end:]

# ---------- JS: feed scroll, view toggle, stat tile labels ----------
rep('function say(t,c){const d=document.createElement("div");d.className="lg "+(c||"");d.textContent=t;$("#log").appendChild(d);$("#log").scrollTop=1e9}',
    'function say(t,c){const d=document.createElement("div");d.className="lg "+(c||"");d.textContent=t;$("#log").appendChild(d);const sc=$("#bodyScroll");if(sc&&$("#feedView")&&!$("#feedView").hidden)sc.scrollTop=sc.scrollHeight}')

rep('$("#sheet").hidden=!tab;if(!tab)return;$("#stl").textContent=TT[tab];',
    '$("#sheet").hidden=!tab;$("#feedView").hidden=!!tab;const sc=$("#bodyScroll");if(sc&&sc.dataset.tab!==(tab||"")){sc.dataset.tab=tab||"";if(tab){const sh=$("#sheet");sc.scrollTop=Math.max(0,sh.getBoundingClientRect().top-sc.getBoundingClientRect().top+sc.scrollTop-8)}else sc.scrollTop=0}if(!tab)return;$("#stl").textContent=TT[tab];')

rep('const av=S.arts.reduce((s,a)=>s+a.h,0)/S.arts.length,B=[["🏆",S.leg,"#8b5cf6"],["⭐",Math.max(...S.arts.map(a=>a.f)),"#e0245e"],["😊",av,"#f5b301"],["🎚️",QB()*3,"#3b82f6"]];\n$("#bars").innerHTML=B.map(b=>"<div class=b><span>"+b[0]+"</span><i><u style=\'width:"+Math.min(100,b[1])+"%;background:"+b[2]+"\'></u></i><em>"+Math.round(b[1])+"</em></div>").join("");',
    'const av=S.arts.reduce((s,a)=>s+a.h,0)/S.arts.length,B=[["🏆","Legacy",S.leg,"#8b5cf6"],["⭐","Fame",Math.max(...S.arts.map(a=>a.f)),"#e0245e"],["😊","Mood",av,"#f5b301"],["🎚️","Quality",QB()*3,"#3b82f6"]];\n$("#bars").innerHTML=B.map(b=>"<div class=b title=\'"+b[1]+"\'><span>"+b[0]+"</span><small>"+b[1]+"</small><em>"+Math.round(b[2])+"</em><i><u style=\'width:"+Math.min(100,b[2])+"%;background:"+b[3]+"\'></u></i></div>").join("");')

# ---------- CSS: override layout rules with reworked layout block ----------
css = r'''
/* Reworked app layout: fixed top bar and bottom nav, one scrolling body, section views instead of an overlay sheet */
html,body{overscroll-behavior:none}
body{background:radial-gradient(900px 480px at 50% -8%,color-mix(in srgb,var(--acc) 12%,var(--bg)),var(--bg) 62%) fixed var(--bg)}
.app{height:100%;height:100dvh;display:flex;flex-direction:column;background:var(--bg);position:relative}
@media(min-width:560px){.app{box-shadow:0 0 0 1px var(--line),0 24px 70px rgba(0,0,0,.14)}}
#game{flex:1;min-height:0;height:auto;display:flex;flex-direction:column;position:relative}
header{position:relative;z-index:2;flex:none;gap:10px;justify-content:flex-start;align-items:center;padding:10px 12px;background:var(--card);border-bottom:1px solid var(--line);box-shadow:0 2px 12px rgba(0,0,0,.05)}
.av{width:42px;height:42px;font-size:21px;box-shadow:0 4px 12px rgba(0,0,0,.18)}
.av i{right:-4px;bottom:-4px;border:2px solid var(--card);border-radius:9px;padding:1px 4px;font-size:9px}
.hd b{font-size:15px;letter-spacing:.1px;line-height:1.25}
.hd span{font-size:11px;color:var(--mute);margin-top:1px}
.ib{width:36px;height:36px;border-radius:50%;background:var(--bg);border:1px solid var(--line);display:grid;place-items:center;font-size:17px;padding:0;flex:none}
.cp{background:color-mix(in srgb,var(--acc) 9%,var(--card));border:1px solid color-mix(in srgb,var(--acc) 28%,var(--line));border-radius:14px;padding:7px 11px;line-height:1.1;flex:none}
#cash{font-size:14px;font-weight:800;font-variant-numeric:tabular-nums;white-space:nowrap}
.body-scroll{flex:1;min-height:0;overflow-y:auto;-webkit-overflow-scrolling:touch;overscroll-behavior:contain;display:flex;flex-direction:column;padding:12px 12px 22px}
.body-scroll>*{flex:none}
.visual-stage{margin:0 0 10px;border-radius:18px;box-shadow:0 12px 28px rgba(20,16,40,.22)}
.bars{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;padding:0;margin:0 0 14px}
.b{display:grid;grid-template-columns:auto 1fr;grid-template-areas:"ic lb" "vl vl" "bar bar";align-items:center;column-gap:4px;row-gap:3px;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:9px 10px;font-size:12px;box-shadow:0 2px 8px rgba(0,0,0,.04)}
.b span{grid-area:ic;font-size:14px;line-height:1}
.b small{grid-area:lb;font-size:10px;font-weight:650;color:var(--mute);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.b em{grid-area:vl;font-style:normal;font-size:17px;font-weight:800;text-align:left;color:var(--ink);font-variant-numeric:tabular-nums;line-height:1.1}
.b i{grid-area:bar;display:block;height:5px;border-radius:3px;background:var(--line);overflow:hidden}
.b u{display:block;height:100%;border-radius:3px;transition:width .3s}
.visual-head{padding:0 2px 6px}
.visual-shelf{margin:0 -12px 12px;padding:0 12px 8px}
.visual-card{width:112px;border-radius:14px}
.feed-head{display:flex;align-items:baseline;gap:8px;padding:2px 2px 8px}
.feed-head span{font-size:10px;font-weight:800;letter-spacing:1.4px;text-transform:uppercase;color:var(--mute)}
.feed-head small{font-size:11px;color:var(--mute);opacity:.8}
.log{flex:none;overflow:visible;padding:0 0 6px;gap:7px}
.lg{border-radius:12px;padding:9px 11px;font-size:13.5px;line-height:1.4;box-shadow:0 1px 3px rgba(0,0,0,.04)}
.lg.yr{top:0;padding:8px 2px 2px;font-size:11px;letter-spacing:1.2px;text-transform:uppercase;z-index:1}
.sheet{position:static;left:auto;right:auto;bottom:auto;max-height:none;display:flex;flex-direction:column;background:none;border-radius:0;box-shadow:none;z-index:auto;padding:0;animation:pop .2s ease-out;min-height:calc(100vh - 152px);min-height:calc(100dvh - 152px)}
.sh{display:flex;justify-content:space-between;align-items:flex-start;gap:10px;padding:0 2px 10px}
.sh-kicker{display:block;font-size:10px;font-weight:800;letter-spacing:1.4px;text-transform:uppercase;color:var(--mute);margin:0 0 2px}
.sh b{font-size:19px;letter-spacing:.1px;line-height:1.2}
.sh .ib{width:32px;height:32px;font-size:13px}
.chips{padding:0 0 10px;gap:6px;scrollbar-width:none}
.chips::-webkit-scrollbar{display:none}
.chips button{padding:7px 13px;border-radius:20px;font-size:12.5px;background:var(--card);box-shadow:0 1px 3px rgba(0,0,0,.04)}
.chips button.on{background:var(--acc);border-color:var(--acc);color:#fff;box-shadow:0 3px 10px color-mix(in srgb,var(--acc) 35%,transparent)}
.panel,.sheet .panel{display:grid;grid-template-columns:1fr;gap:8px;max-height:none;overflow:visible;padding:0 0 8px;flex:none;min-height:0}
.panel button{padding:12px 13px;border-radius:14px;border:1px solid var(--line);background:var(--card);font-size:14px;font-weight:650;line-height:1.35;text-align:left;box-shadow:0 2px 8px rgba(0,0,0,.04);transition:transform .1s ease,border-color .15s ease}
.panel button small{font-size:11.5px;font-weight:500;margin-top:3px;color:var(--mute);line-height:1.4}
.panel button:not(:disabled):hover{border-color:color-mix(in srgb,var(--acc) 45%,var(--line))}
.panel button:not(:disabled):active{transform:scale(.985)}
.panel button:disabled{opacity:.45;box-shadow:none}
.inf{font-size:12.5px;line-height:1.45;color:var(--mute);padding:2px 2px 4px}
.panel .lg{border-radius:12px;background:var(--card)}
.nav{z-index:4;height:66px;padding:0 4px 6px;align-items:flex-end;background:color-mix(in srgb,var(--card) 92%,transparent);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);border-top:1px solid var(--line);box-shadow:0 -4px 18px rgba(0,0,0,.06)}
.nv{gap:2px;padding:9px 0 2px;font-size:20px;color:var(--mute)}
.nv small{font-size:10px;letter-spacing:.2px;margin-top:2px}
.nv.on{color:var(--acc);border-top:0;padding-top:9px}
.nv.on:before{content:"";position:absolute;top:0;left:26%;right:26%;height:3px;border-radius:0 0 3px 3px;background:var(--acc)}
.nv.on small{color:var(--acc)}
.nv u{top:5px;right:calc(50% - 22px);min-width:17px;height:17px;border:2px solid var(--card)}
.age{width:72px;height:72px;margin:-30px 2px 0;font-size:24px;border-width:4px;box-shadow:0 8px 20px color-mix(in srgb,var(--acc) 45%,transparent)}
.age small{font-size:9.5px;letter-spacing:.2px;margin-top:1px}
.modal{background:rgba(10,8,18,.58);backdrop-filter:blur(6px);-webkit-backdrop-filter:blur(6px)}
.mc{border-radius:20px;box-shadow:0 24px 60px rgba(0,0,0,.35)}
'''
rep('\n</style></head>', css+'</style></head>')

open(p,'w',encoding='utf-8').write(s)
print('written',len(orig),'->',len(s))
