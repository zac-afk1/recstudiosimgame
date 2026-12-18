import io, os
p = 'encore_record_label_tycoon.html'
s = io.open(p, encoding='utf-8').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (old[:60], s.count(old))
    s = s.replace(old, new)
rep('if(Math.random()<.7)evt();render()}', 'render()}')
rep('albs:[],en:12,cmp:0,qp:0,li:0,ended:0};', 'albs:[],en:12,cmp:0,qp:0,li:0,ended:0,hp:85,joy:75,life:R(74,92),ach:[],seenEv:[],nSgl:0};')
rep('$("#en").textContent=S.en?MO[12-S.en]+" · "+S.en+" left":"year done";', '$("#en").textContent=S.en?MO[12-S.en]+" · "+S.en+" left":"Age up";')
rep('render()}]]),["Close",()=>{}]])}', 'render()}]]),\n...(a.p?[]:[["💬 Compliment them",()=>{enrich(a);if(a.relationship<25&&Math.random()<.4){a.relationship=cl(a.relationship-4,0,100);say(a.n+" brushes off the compliment.","bad")}else{a.relationship=cl(a.relationship+R(4,10),0,100);a.h=Math.min(100,a.h+2);say(a.n+" lights up at your kind words.","good")}render()}],["🎁 Give a gift ("+M(Math.max(500,Math.round(T().rec*.5)))+")",()=>{enrich(a);const g=Math.max(500,Math.round(T().rec*.5));if(S.cash<g){say("Not enough cash.","bad")}else{S.cash-=g;a.relationship=cl(a.relationship+R(9,16),0,100);a.h=Math.min(100,a.h+5);say(a.n+" loves the gift.","good")}render()}],["☕ Spend an afternoon together (1 month)",()=>{enrich(a);if(use()){a.relationship=cl(a.relationship+R(10,18),0,100);a.h=Math.min(100,a.h+6);S.joy=cl((S.joy==null?75:S.joy)+3,0,100);say("You and "+a.n+" talked for hours. The bond grows.","good")}render()}]]),\n["Close",()=>{}]])}')
rep('" · Happy "+a.h+" · "+a.sg.length+" songs"', '" · Happy "+a.h+" · ♥ "+(a.relationship==null?50:Math.round(a.relationship))+" · "+a.sg.length+" songs"')
rep('mk(p,"🏁 Retire and see your legacy",off,()=>modal(', 'row(p,"👤 You · age "+S.age+" · Health "+Math.round(S.hp==null?85:S.hp)+" · Happiness "+Math.round(S.joy==null?75:S.joy)+". Life events pop up when you age up. Retire or keep working — this label is your life’s work.");\nconst vac=Math.max(2000,Math.round(T().rec*1.2));\nmk(p,"🌴 Take a vacation<small>"+M(vac)+" · 1 month · restores health and happiness</small>",off||S.cash<vac||S.en<1,()=>{if(use()){S.cash-=vac;S.hp=cl((S.hp==null?85:S.hp)+R(9,15),0,100);S.joy=cl((S.joy==null?75:S.joy)+R(10,16),0,100);say("You took a real vacation. You feel rested and sharp.","good")}render()});\nmk(p,"🏋️ Work out and sleep early<small>1 month · free · health improves</small>",off||S.en<1,()=>{if(use()){S.hp=cl((S.hp==null?85:S.hp)+R(3,6),0,100);S.joy=cl((S.joy==null?75:S.joy)+2,0,100);say("A month of early nights and long walks. Health improves.","good")}render()});\nmk(p,"🏁 Retire and see your legacy",off,()=>modal(')
rep('"\\nLegacy "+Math.round(S.leg)+" · Albums "+S.albs.length+" · Cash "+M(S.cash)+(top?', '"\\nLegacy "+Math.round(S.leg)+" · Albums "+S.albs.length+" · Cash "+M(S.cash)+"\\nYou lived to age "+S.age+" · Health "+Math.round(S.hp==null?85:S.hp)+" · Achievements "+((S.ach||[]).length)+"/"+ACH.length+" · Life ribbon: "+ribbon()+(top?')
rep('S.rivalHeat=S.rivalHeat||0;S.careerVersion=2;', 'S.rivalHeat=S.rivalHeat||0;S.careerVersion=2;S.hp=S.hp==null?85:S.hp;S.joy=S.joy==null?75:S.joy;S.life=S.life||R(74,92);S.ach=S.ach||[];S.seenEv=S.seenEv||[];S.nSgl=S.nSgl||0;')
rep('S.yr++;S.age++;say("— Year "+S.yr+" —","yr");', 'S.yr++;S.age++;say("— Year "+S.yr+" · age "+S.age+" —","yr");')
here = os.path.dirname(os.path.abspath(__file__))
import base64, gzip
raw = ''.join(io.open(os.path.join(here, f), encoding='utf-8').read() for f in ('block1.b64', 'block2.b64', 'block3.b64'))
block = gzip.decompress(base64.b64decode(raw)).decode('utf-8')
anchor = 'window.addEventListener("beforeunload",saveGame);'
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + block)
io.open(p, 'w', encoding='utf-8', newline='').write(s)
print('applied', len(s.encode('utf-8')))
