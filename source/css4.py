import re
c=open('css3.css').read()
def cut(a,b,new):
    global c
    assert c.count(a)==1,(c.count(a),a);i=c.index(a);j=c.index(b,i);c=c[:i]+new+c[j:]
def r(a,b):
    global c
    assert c.count(a)==1,(c.count(a),a[:70]);c=c.replace(a,b)
cut("@property --lite","*{box-sizing","""@property --s1{syntax:'<color>';inherits:true;initial-value:#48bcff}@property --s2{syntax:'<color>';inherits:true;initial-value:#a8dfff}@property --s3{syntax:'<color>';inherits:true;initial-value:#fff0e2}
:root{color-scheme:light;--bg:#fff;--ink:#0b1b3a;--acc:#ff5436;--on:#0b1b3a;--si:#0b1b3a;--font:"Geist";--disp:"Unbounded";
--mute:color-mix(in oklab,var(--ink) 72%,var(--bg));--line:color-mix(in oklab,var(--ink) 14%,var(--bg));--pri:#38b6ff;--pan:color-mix(in oklab,var(--pri) 10%,var(--bg));
--warn:#ffb224;--sky:linear-gradient(var(--s1),var(--s2) 46%,var(--s3) 80%,var(--bg));transition:--s1 1.2s,--s2 1.2s,--s3 1.2s}
""")
r("h2{font-size:clamp(1.6rem,3vw,2.2rem);font-weight:600;line-height:1.08;letter-spacing:-.03em}","h2{font:500 clamp(1.45rem,2.9vw,2.2rem)/1.12 var(--disp),var(--font),sans-serif;letter-spacing:-.045em}")
cut("#eg{","#eg[hidden]","#eg{background:var(--bg);color:var(--ink);font-size:.93rem;padding:8px 0}#eg .wrap{display:flex;flex-wrap:wrap;gap:6px 16px;align-items:center;justify-content:space-between}#eg button{min-height:40px}\n")
cut("header{","header .wrap","header{background:var(--s1);color:var(--si);position:relative;z-index:4}\n")
r("h1{font-size:1.2rem;font-weight:600;flex:1;letter-spacing:-.02em}","h1{font:600 1.1rem/1 var(--disp),var(--font),sans-serif;flex:1;letter-spacing:-.05em}")
r("nav a:hover{background:#ffffff14}\nnav a[aria-current]{background:#fff;color:#0c0d10}","nav a:hover{background:#ffffff4d}\nnav a[aria-current]{background:#fff;color:#0b1b3a}")
cut("/* the stage */",".big{","""/* 3D places */
#hero,.topb{position:relative;overflow:hidden;background:var(--sky);color:var(--si)}#hero{height:min(860px,calc(100vh - 66px));min-height:640px}.world{position:absolute;inset:0}.world::after{content:"";position:absolute;inset:auto 0 -1px;height:90px;background:linear-gradient(transparent,var(--bg) 94%);pointer-events:none}.world::before{content:"";position:absolute;inset:0 0 auto;height:80px;background:linear-gradient(var(--s1),transparent);pointer-events:none}#gl{display:block;width:100%;height:100%;touch-action:pan-y;cursor:grab}#gl:active{cursor:grabbing}
.txt{position:absolute;inset:0;pointer-events:none;z-index:2}.txt button{pointer-events:auto}#tags,.mt{position:absolute;inset:0;pointer-events:none;overflow:hidden;z-index:1}
.tag{position:absolute;left:0;top:0;min-height:44px;padding:0 13px 0 5px;border:0;border-radius:22px;background:#ffffffe0;color:#0b1b3a;display:flex;gap:8px;align-items:center;font-size:.88rem;font-weight:500;white-space:nowrap;box-shadow:0 8px 22px -10px #0b1b3a80;transition:none}.tag i{width:34px;height:34px;border-radius:50%;display:grid;place-items:center}.tag.st{min-height:32px;padding:0 13px;background:var(--acc);color:var(--on);z-index:30;font-weight:600}.tag:empty{display:none}.no3d .tag{display:none}
""")
cut(".big{",".lead{",".big{font:500 clamp(3.7rem,9.6vw,8.4rem)/.95 var(--disp),var(--font),sans-serif;letter-spacing:-.085em;margin:12px 0 14px -.03em;font-variant-numeric:tabular-nums}\n")
r(".gh{background:#ffffff1f;color:#fff;border-color:#ffffff3d}.gh:hover{background:#ffffff30}",".gh{background:#ffffffd9;color:#0b1b3a;border-color:transparent}")
r("main section.pg{padding-block:28px 100px}","main section.pg{padding-block:26px 90px}")
cut("/* photographs",".met{height","""/* tiles */
.tls{display:grid;grid-template-columns:repeat(4,1fr);grid-auto-rows:clamp(230px,22vw,300px);grid-auto-flow:dense;gap:14px}.tile.xl{grid-column:span 2;grid-row:span 2}.tile.w{grid-column:span 2}
.tile{position:relative;overflow:hidden;width:100%;padding:0;border:0;text-align:left;border-radius:30px;display:flex;flex-direction:column}.pic{flex:1;min-height:0;overflow:hidden;display:block;align-self:stretch}svg.art{width:100%;height:100%;display:block;overflow:visible}.tile .pic{transition:transform .6s cubic-bezier(.2,1.4,.4,1)}
.cap{position:relative;align-self:stretch;padding:12px 18px 16px;display:flex;justify-content:space-between;align-items:end;gap:10px;background:inherit}.tile .cap{background:color-mix(in srgb,currentColor 7%,transparent)}.cap .n{display:block;font-weight:600;font-size:1.05rem}.cap b{font:500 1.35rem/1.1 var(--disp),var(--font),sans-serif;letter-spacing:-.06em}.cap small{display:block;color:inherit}.tile.xl .cap{padding:18px 26px 24px}.tile.xl .cap b{font-size:clamp(1.8rem,4vw,3.2rem)}
""")
r(".tile.off .ph{filter:grayscale(1) brightness(.42)}",".tile.off .pic{filter:grayscale(.85) opacity(.4)}")
r(".shut{position:absolute;inset:0;display:grid;place-items:center;color:#fff;",".shut{position:absolute;inset:0;display:grid;place-items:center;color:inherit;")
r(".tile .shut b{display:flex;align-items:center;gap:7px}",".tile .shut b{display:flex;align-items:center;gap:7px;background:#0b1b3a;color:#fff;border-radius:18px;padding:5px 13px 5px 9px;font-size:.95rem}")
r(".card .shut{background:#08090bc7}",".card .shut{background:#0b1b3ad9;color:#fff}")
cut("/* highlights */","/* cards */","""/* foil notes */
.hi{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-top:20px}.hi>div{position:relative;overflow:hidden;border-radius:30px;padding:22px 22px 24px;color:#0b1b3a;background:linear-gradient(115deg,#b8f3ff,#fff6b0 30%,#ffc9dc 55%,#b9f5dc 78%,#b8f3ff);background-size:300% 100%}.hi .h1{background-image:linear-gradient(115deg,#fff0a3,#ffc4b0 30%,#c4f0ff 60%,#fff0a3)}.hi .h2{background-image:linear-gradient(115deg,#b5f5cf,#d8fbff 35%,#fff3b0 65%,#b5f5cf)}.hi .h3{background-image:linear-gradient(115deg,#ffc6de,#ffe6b8 35%,#c3f1ff 70%,#ffc6de)}.hi p{font-weight:600}.hi b{display:block;font:500 clamp(1.8rem,3.3vw,2.7rem)/1.1 var(--disp),var(--font),sans-serif;letter-spacing:-.075em;margin:26px 0 6px}.hi small{color:inherit;display:block}
/* the sum */
.full{background:var(--acc);color:var(--on);padding:54px 0 60px}.full button{background:var(--bg);color:var(--ink);border-color:transparent}.eq{display:flex;flex-wrap:wrap;gap:14px 22px;align-items:center;margin-top:40px}.eq>div{flex:1 1 170px}.eq svg.i{width:30px;height:30px;display:block}.eq b{display:block;font:500 clamp(1.9rem,3.6vw,3rem)/1.1 var(--disp),var(--font),sans-serif;letter-spacing:-.08em;margin:10px 0 3px}.eq span{font-weight:500}.op{font:500 2.4rem/1 var(--disp),sans-serif}.eq .yo{background:var(--bg);color:var(--ink);border-radius:30px;padding:20px 24px;flex-basis:210px}
/* page tops */
.topb{height:clamp(470px,45vw,620px)}.topb .txt{display:flex;align-items:center}.topb .txt>.wrap{width:100%;margin:0 auto}.topb .txt h2{font:600 1.1rem/1.3 var(--font),sans-serif;letter-spacing:0}.topb .btns button:not(.go){background:#ffffffd9;color:#0b1b3a;border-color:transparent}.chips button[aria-pressed=true]{background:var(--acc)!important;color:var(--on)!important}.topb .lead{max-width:24ch}
#v-goals .topb{height:clamp(600px,56vw,760px)}#v-goals .topb .txt{align-items:start;padding-top:clamp(20px,4vw,56px)}
/* limits */
.gs{display:grid;grid-template-columns:repeat(4,1fr);gap:26px}.g{text-align:center}.g svg{display:block;width:100%;max-width:220px;margin:0 auto 14px;overflow:visible}.g b{display:block;font:500 clamp(1.25rem,2.1vw,1.7rem)/1.2 var(--disp),var(--font),sans-serif;letter-spacing:-.06em}.g p{font-weight:600}.g small{display:block}
""")
r("box-shadow:0 34px 50px -26px #000,0 0 0 1px #ffffff1f,inset 0 1px 0 #ffffff66","box-shadow:0 30px 44px -26px #0b1b3ab0,inset 0 1px 0 #ffffff8c")
c=re.sub(r"\.card \.f b\{[^}]*\}",".card .f b{display:block;font:500 1.75rem/1.1 var(--disp),var(--font),sans-serif;letter-spacing:-.07em}",c)
cut(".band{",".bars{",".band{background:var(--sky);color:var(--si);padding:26px 0 46px}.band small,.band .m{color:inherit}\n.seg{display:inline-flex;padding:4px;border-radius:26px;background:#ffffff66}.seg button{border:0;background:none;border-radius:22px;min-height:44px}.seg button[aria-pressed=true]{background:#fff;color:#0b1b3a}\n")
r(".bars text{fill:#fff;",".bars text{fill:var(--si);")
r("overflow:hidden;flex:none}\n.br{","overflow:hidden;flex:none;display:block}\n.br{")
cut(".goal{",".num{",".goal{border-radius:30px;background:var(--pan);padding:26px clamp(18px,3vw,36px);margin-bottom:14px;display:grid;gap:18px}.goal .num{font-size:clamp(2.2rem,5vw,3.6rem);margin:4px 0 0}.tb{height:26px;border-radius:13px;background:color-mix(in oklab,var(--ink) 10%,var(--bg));padding:4px;overflow:hidden}.tb i{display:block;height:100%;min-width:18px;border-radius:9px;background:linear-gradient(#ffffff80,transparent 55%),var(--acc);transform-origin:left}\n")
cut("\n.num{",".set{","\n.num{font:500 clamp(2.5rem,6.6vw,5.4rem)/1 var(--disp),var(--font),sans-serif;letter-spacing:-.08em;margin:8px 0 12px;font-variant-numeric:tabular-nums}\n")
r(".pan{background:var(--pan);border-radius:20px;",".pan{background:var(--pan);border-radius:30px;")
r("dialog::backdrop{background:#000000b8}","dialog::backdrop{background:#0b1b3a99}")
cut("dialog .top{position:relative;","\n.end{","dialog .top{height:200px;overflow:hidden}")
r("background:color-mix(in oklab,var(--ink) 5%,var(--bg));font-size","background:var(--bg);font-size")
r("#d-amt.xl{height:84px;font-size:3rem;font-weight:500;letter-spacing:-.05em}","#d-amt.xl{height:84px;font:500 2.5rem/1 var(--disp),var(--font),sans-serif;letter-spacing:-.07em}")
c=c.replace('#f3f4f6;color:#0c0d10','#0b1b3a;color:#fff').replace('#0c0d1066','#ffffff80').replace('0 14px 40px #000c','0 14px 40px #0b1b3a66')
cut("@media(max-width:900px)","@media(prefers-reduced-motion","""@media(max-width:900px){.split,.set{grid-template-columns:minmax(0,1fr)}.gs,.hi{grid-template-columns:1fr 1fr}.op{display:none}.eq>div{flex-basis:40%}}
@media(max-width:759px){.topb{height:600px}#v-goals .topb{height:720px}.topb .txt{align-items:start;padding-top:18px}.tag:not(.st){padding:0 5px}.tag:not(.st) span{display:none}}
@media(max-width:680px){#toast{bottom:84px}body{padding-bottom:70px}nav{position:fixed;z-index:10;inset:auto 0 0 0;display:grid;grid-template-columns:repeat(5,1fr);/* not fully solid: a solid bar here makes Chromium cut the top off the canvas */background:color-mix(in srgb,var(--bg) 96%,transparent);color:var(--ink);border-top:1px solid var(--line);padding:6px 6px 8px}nav a{flex-direction:column;gap:2px;justify-content:center;padding:4px 0;font-size:.8rem;border-radius:16px}nav a[aria-current]{background:var(--acc);color:var(--on)}
#hero{height:calc(100svh - 130px);min-height:690px}.acts{gap:8px;margin-top:14px}.acts button{padding:0 13px;font-size:1rem;gap:7px;min-height:50px}#eg .wrap{flex-wrap:nowrap}#eg button{flex:none}.tls{grid-template-columns:1fr 1fr;grid-auto-rows:206px;gap:10px}.tile{border-radius:24px}.tile.xl{grid-row:auto}.tile.w{grid-column:auto}.tile.mw{grid-column:span 2}.cap{padding:9px 14px 13px}.cap b{font-size:1.1rem}.tile.xl .cap{padding:10px 18px 15px}.tile.xl .cap b{font-size:1.6rem}.gap{margin-top:56px}.hi{gap:10px}.hi>div{padding:17px;border-radius:24px}.hi b{margin-top:16px}
dialog{margin:auto 0 0;width:100vw;max-width:100vw;border-radius:28px 28px 0 0}dialog .top{height:150px}.end .go{flex:1 0 100%;order:-1;min-height:54px}}
""")
r(".tile:hover .ph{transform:scale(1.05)}",".tile:hover .pic{transform:scale(1.07) translateY(-3px)}\n.hi>div{animation:in .8s cubic-bezier(.2,.8,.2,1) backwards,fo 9s linear infinite;animation-delay:calc(var(--i,0)*55ms),calc(var(--i,0)*-2s)}@keyframes fo{to{background-position:-300% 0}}\n.wv{animation:wv 3.2s linear infinite}.w2{animation-duration:4.6s;animation-direction:reverse}@keyframes wv{to{transform:translateX(60px)}}.rise{animation:ri 1.8s cubic-bezier(.2,.9,.3,1)}@keyframes ri{from{transform:translateY(110px)}}\n.tb i{animation:mt 1.3s cubic-bezier(.2,.8,.2,1)}")
# motion used by the drawn dialog pictures
t=open('tpl2.html').read().split('/* motion */')[1]
extra='\n'.join(l for l in t.split('\n') if re.match(r'\.(drop|fall|dial|sandl|tw)\b',l))
r("@media(prefers-reduced-motion:no-preference){\n","@media(prefers-reduced-motion:no-preference){\n"+extra+"\n")
for k in (r"\.bgp\{animation[^\n]*\n",r"\.climb\{[^\n]*\n",r"\.hal\{[^\n]*\n",r"\.arc\{[^\n]*\n",r"\.flow i\{[^\n]*\n",r"\.gly[^\n]*\n"):c=re.sub(k,'',c)
c=c.replace("width:4px;height:18px","width:10px;height:16px")
r('.met i{display:block;height:100%;background:var(--ink)','.met i{display:block;height:100%;background:color-mix(in oklab,var(--pri) 70%,#0b1b3a)')
c=c.replace('.met{height:4px;border-radius:2px','.met{height:7px;border-radius:4px')
r('border-radius:20px;background:#0b1b3a;color:#fff;box-shadow:0 14px 40px #0b1b3a66}#toast button{background:none;color:inherit;border-color:#ffffff80;min-height:40px}','border-radius:20px;background:#fff;color:#0b1b3a;box-shadow:0 14px 40px #0b1b3a4d}#toast button{background:var(--acc);color:var(--on);border-color:transparent;min-height:44px;white-space:nowrap;flex:none}')
c=c.replace('dialog .top{height:200px','.mg{padding:14px 18px;margin-top:10px}.mg .two{margin-top:8px}dialog .top{height:200px',1)
c=c.replace('.mg{padding','.er{color:#c2185b;font-weight:600}.er:empty{display:none}.mg{padding',1)
c=c.replace('input[type=checkbox]{','[hidden]{display:none!important}input[type=checkbox],input[type=radio]{',1)
c+='''
#who{display:flex;gap:8px}#who:empty{display:none}.lgn{min-height:42px!important;padding:0 16px;border-radius:21px;font-weight:600;white-space:nowrap;text-decoration:none;display:inline-flex;align-items:center;gap:6px;color:#0b1b3a}#who .lgn:not(.go){background:#fff;border-color:transparent}
header .wrap{min-height:58px}#per a{pointer-events:auto;color:inherit;font-weight:600;text-underline-offset:3px}.exm{display:none}
@media(max-width:680px){header .wrap{padding-block:8px;gap:10px}.lgn{padding:0 13px}}
'''
open('css4.css','w').write(c)
