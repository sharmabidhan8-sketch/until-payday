import re # cardl
t=open('tpl2.html').read()
i=t.index('<style>')+8;j=t.index('</style>');t=t[:i]+open('css4.css').read()+t[j:]
D='Personal spending app set in a bright, futuristic 3D world. Home is a floating city you can turn: a glass orb holds what is left to spend and a train rides to payday. Goals are a climb up a moving 3D mountain. Checks a purchase before you pay, suggests which card to use, locks spending for a set time, tracks limits, savings goals and travel costs, and brings in bank statement files. Colours and fonts can be changed. Also called a budget app, money tracker or expense tracker.'
t=re.sub(r'(<meta name="claude:search" content=")[^"]*',lambda m:m.group(1)+D,t)
def r(x,y):
    global t
    assert t.count(x)==1,(t.count(x),x[:60]);t=t.replace(x,y)
r('<link id="gf" rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600;700;800&display=swap">','<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Unbounded:wght@400;500;600&display=swap">\n<link id="gf" rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600;700;800&display=swap">')
a=t.index('<svg id="scene"');b=t.index('</svg>',a)+6
t=t[:a]+'<div class="world" id="w-home" role="img"></div><div id="tags"></div>'+t[b:]
r('id="hl" style="padding-top:14px"','id="hl" style="padding-top:clamp(14px,3vh,34px)"')
r(' class="hi" id="hi" tabindex="0" role="group" aria-label="Highlights"',' class="hi" id="hi"')
for k in('cards','goals','setup'):r(f'<div class="topb" id="top-{k}"></div>',f'<div class="topb"><div class="world" id="w-{k}"></div>'+('<div class="mt" aria-hidden="true"><span class="tag st" id="m-top"></span><span class="tag st" id="m-me"></span></div>' if k=='goals' else '')+f'<div class="txt"><div class="wrap" id="tx-{k}"></div></div></div>')
S='<div class="gap"><div class="hd"><h2>How the number is worked out</h2><button data-do="paid">My pay landed</button></div><div id="sum"></div></div>'
i=t.index(S);j=t.index('</section>',i);assert not t[i+len(S):j].strip(),t[i+len(S):j]
t=t[:i]+'</section>\n  <div class="full"><div class="wrap"><div class="hd" style="margin:0"><h2>How the number is worked out</h2><button data-do="paid">My pay landed</button></div><div class="eq" id="sum"></div></div></div>'+t[j+10:]
r('/*ICONS*/',open('icons.txt').read());r('/*ART*/',open('art.js').read());r('/*ART2*/',open('art2.js').read())
app=open('app4.js').read();assert app.count('const NAV=')==1
r('/*APP*/',app.replace('const NAV=',open('finish.js').read()+open('world.js').read()+'const NAV='))
for k in('cards','goals'):
    r(f'id="{k}"',f'id="{k}l"');t=t.replace(f"$('{k}')",f"$('{k}l')")
open('art/index.html','w').write(t);print(len(t))
js=t[t.rindex('<script'):];open('chk.js','w').write(js[js.index('>')+1:js.rindex('</script>')])

# ---- the real website: same app, saves in the browser, installs, works offline
import hashlib,os,shutil,json
O=os.environ.get('OUT','/home/user/until-payday/');FB=json.loads(os.environ['FB']) if os.environ.get('FB') else json.load(open('api.json')) if os.path.exists('api.json') else None
if O!='/home/user/until-payday/':shutil.copytree('/home/user/until-payday/icons',O+'icons',dirs_exist_ok=True)
for d in('lib','fonts','icons'):os.makedirs(O+d,exist_ok=True)
shutil.copy('three-kit.js','art/lib/');shutil.copy('three-kit.js',O+'lib/')
for n in('geist','unbounded'):shutil.copy(f'f/node_modules/@fontsource-variable/{n}/files/{n}-latin-wght-normal.woff2',O+f'fonts/{n}.woff2')
i=t.index('<style>');j=t.index('</style>');css=t[i+7:j];t=t[:i]+'<link rel="stylesheet" href="app.css">'+t[j+8:]
FF=''.join("@font-face{font-family:%s;src:url(fonts/%s.woff2) format('woff2');font-weight:100 900;font-display:swap}\n"%(a,b) for a,b in(('Geist','geist'),('Unbounded','unbounded')))
open(O+'app.css','w').write(FF+css)
i=t.rindex('<script');j=t.rindex('</script>');tag=t[i:t.index('>',i)+1];code=t[i+len(tag):j]
def c(x,y,n=1):
    global code
    assert code.count(x)==n,(code.count(x),x[:70]);code=code.replace(x,y)
code=code.replace('window.claude','window.site')
c("Saved privately to your Claude account, so it opens on your other devices too.","Saved only in this browser, on this device. Nothing is sent anywhere, so download a backup now and then.")
c("Open this page on claude.ai while signed in, then try again.","This browser is blocking storage. Leave private browsing, then try again.")
c("fresh.slice(0,2).forEach(a=>{","fresh.slice(0,2).forEach(a=>{site.tell(a);")
c("$('b-wipe').hidden=MODE!=='own';","$('b-wipe').hidden=MODE!=='own';siteBtns();")
c("MODE='own';flag(1);kept={};location.hash='home';","MODE='own';flag(1);kept={};navigator.storage?.persist?.();location.hash='home';")
c("if($('gf').href!==u)$('gf').href=u;","if(k.fo==='Geist')$('gf').removeAttribute('href');else if($('gf').href!==u)$('gf').href=u;")
c("$('eg').hidden=MODE==='own'}","$('eg').hidden=MODE==='own'&&!DEMO}")
c("const fail=t=>{$('egt').textContent=t}","const fail=t=>{if(!DEMO)$('egt').textContent=t}")
c("$('per').textContent=none?'Add your card and payday to begin.':","if(none)$('per').innerHTML='Add your card to begin, or <a href=\"?example\">see an example</a>.';else $('per').textContent=")
c("const flag=v=>{try{","const flag=v=>{if(DEMO)return;try{")
k=code.index('const hot=window.site');code=code[:k]+open('site-post.js').read().replace('/*ACCOUNT*/',open('account.js').read().replace('/*FB*/null/*FB*/','DEMO?null:'+json.dumps(FB)) if FB else 'const ACC=null;early=false;')+open('site-example.js').read()+code[k:]
open(O+'app.js','w').write(open('site-pre.js').read()+code)
t=t[:i]+'<script type="module" src="app.js"></script>'+t[j+9:]
t=re.sub(r'<meta name="claude:search"[^>]*>','<meta name="description" content="See what is left to spend until payday, check a purchase before you pay, lock spending and climb to your savings goals in a living 3D world. Your numbers stay on your device.">',t)
t=t.replace('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Unbounded:wght@400;500;600&display=swap">\n<link id="gf" rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600;700;800&display=swap">',"""<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src 'self' https://fonts.gstatic.com; img-src 'self' data: blob:; connect-src 'self' https://fonts.googleapis.com https://fonts.gstatic.com; object-src 'none'; base-uri 'none'; form-action 'none'">
<meta name="theme-color" content="#48bcff"><meta property="og:title" content="Until payday"><meta property="og:description" content="What's left to spend until payday, in a living 3D world."><meta property="og:image" content="icons/share.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="manifest" href="manifest.webmanifest"><link rel="icon" href="icons/icon-192.png"><link rel="apple-touch-icon" href="icons/icon-180.png"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="Until payday">
<link rel="preload" href="fonts/unbounded.woff2" as="font" type="font/woff2" crossorigin><link id="gf" rel="stylesheet">""")
B='<button data-do="wipe" id="b-wipe">';assert t.count(B)==1
t=t.replace(B,'<button data-do="tellme" id="b-tell">Turn on alerts</button><button data-do="install" id="b-inst">Install the app</button><button data-do="backup" id="b-save">Download a backup</button><button data-do="restore">Restore a backup</button><input type="file" id="rf" accept=".json,application/json" hidden>'+B)
W='https://sharmabidhan8-sketch.github.io/until-payday/'
t=t.replace('<title>Until payday</title>','<title>Until payday: spending tracker and savings goals</title>').replace('content="icons/share.jpg"',f'content="{W}icons/share.jpg"').replace('<link rel="manifest"',f'<link rel="canonical" href="{W}"><meta property="og:url" content="{W}"><link rel="manifest"')
open(O+'sitemap.xml','w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{W}</loc></url></urlset>\n')
if FB:
    A='<div class="pan"><h2>Your data</h2>';assert t.count(A)==1;t=t.replace(A,'<div class="pan" id="acc" hidden><h2>Your account</h2><p class="m" id="acct"></p><div class="btns" style="margin:0" id="accb"></div></div>'+A)
    t=t.replace("connect-src 'self'","connect-src 'self' "+FB['url']).replace('Your numbers stay on your device.','Your numbers stay on your device, or sign in to match them on your phone and computer.')
assert 'app.css' in t and 'manifest' in t and '<style' not in t
open(O+'index.html','w').write(t)
json.dump({'name':'Until payday','short_name':'Until payday','description':"What's left to spend until payday.",'start_url':'./','scope':'./','display':'standalone','background_color':'#48bcff','theme_color':'#48bcff','categories':['finance'],'share_target':{'action':'./?share','method':'POST','enctype':'multipart/form-data','params':{'title':'title','text':'text'}},'icons':[{'src':f'icons/icon-{s}.png','sizes':f'{s}x{s}','type':'image/png','purpose':'any'} for s in(192,512)]+[{'src':'icons/mask-512.png','sizes':'512x512','type':'image/png','purpose':'maskable'}]},open(O+'manifest.webmanifest','w'))
FL=['./','app.css','app.js','lib/three-kit.js','fonts/geist.woff2','fonts/unbounded.woff2','manifest.webmanifest','icons/icon-192.png','icons/badge.png']
h=hashlib.sha256()
for f in FL:
    p=O+('index.html' if f=='./' else f)
    if os.path.exists(p):h.update(open(p,'rb').read())
open(O+'sw.js','w').write(open('sw.tpl.js').read().replace('__V__',h.hexdigest()[:10]).replace('__F__',json.dumps(FL)))
print('site ok')
