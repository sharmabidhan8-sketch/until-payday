const {chromium}=require('playwright');const fs=require('fs');const U='http://localhost:8125/';const wire=[];let net=true;
const map=u=>u.replace('https://api.test','http://127.0.0.1:8130');
(async()=>{const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const dev=async(n,vp)=>{const c=await b.newContext({viewport:vp,reducedMotion:'reduce',locale:'en-AU',serviceWorkers:'block',acceptDownloads:true});c.on=c.on;const st={on:true};
 await c.route('https://api.test/**',async r=>{const q=r.request();if(!st.on)return r.abort();const cors={'access-control-allow-origin':'*','access-control-allow-headers':'*, authorization','access-control-allow-methods':'*'};if(q.method()==='OPTIONS')return r.fulfill({status:204,headers:cors});wire.push(q.url()+' '+(q.postData()||''));const x=await fetch(map(q.url()),{method:q.method(),headers:{'content-type':q.headers()['content-type']||'',origin:'https://sharmabidhan8-sketch.github.io','cf-connecting-ip':n,...(q.headers().authorization?{authorization:q.headers().authorization}:{})},body:q.postData()||undefined});const t=await x.text();if(x.status>=400)console.log('   ['+n+'] '+x.status+' '+t.replace(/\s+/g,' ').slice(0,150));await r.fulfill({status:x.status,headers:{...cors,'content-type':'application/json'},body:t})});
 const p=await c.newPage();p.setDefaultTimeout(9000);p.on('pageerror',e=>console.log('PE',n,e.message));p.on('console',m=>['error','warning'].includes(m.type())&&!/GPU|WebGL|GL Driver|Failed to load/.test(m.text())&&console.log('LOG',n,m.text().slice(0,220)));
 await p.goto(U);await p.waitForTimeout(1500);
 return{p,c,st,go:h=>p.evaluate(h=>location.hash=h,h).then(()=>p.waitForTimeout(250)),left:async()=>{await p.evaluate(()=>location.hash='home');await p.waitForTimeout(300);return p.textContent('#left')},docs:()=>p.evaluate(()=>{const o={};for(const k in localStorage)if(k.startsWith('until-payday/'))o[k.slice(13)]=JSON.parse(localStorage[k]);return o}),toast:()=>p.textContent('#toast'),
  sync:async()=>{await p.evaluate(()=>{location.hash='setup'});await p.waitForTimeout(150);await p.click('[data-do=syncnow]');await p.waitForTimeout(700)},
  buy:async(a,note)=>{await p.evaluate(()=>location.hash='home');await p.waitForTimeout(150);await p.evaluate(()=>document.querySelector('#toast').replaceChildren());await p.click('#b-buy');await p.fill('#d-amt',String(a));await p.fill('#d-note',note);await p.click('#d-go');await p.waitForTimeout(150)}}};
const ph=await dev('phone',{width:390,height:844}),P=ph.p,pc=await dev('computer',{width:1280,height:800}),C=pc.p;
const mk=async(d,m,b)=>{await d.p.click('[data-do=own]');for(const [k,x] of Object.entries({n1:m,l1:'1234',b1:b,pa:'3000',pb:'300'}))await d.p.fill('#d-'+k,x);await d.p.fill('#d-pn',new Date(Date.now()+6*864e5).toISOString().slice(0,10));await d.p.click('#d-go');await d.p.waitForTimeout(400)};
const inn=async(d,mkk,em,pw,p2)=>{await d.go('setup');await d.p.click(`#accb [data-do=signin]${mkk?'[data-id=new]':':not([data-id])'}`);await d.p.fill('#d-em',em);await d.p.fill('#d-pw',pw);if(mkk)await d.p.fill('#d-p2',p2??pw);await d.p.click('#d-go');await d.p.waitForTimeout(mkk&&p2?300:2600)};
const E='Tester@Example.com',W='correct horse battery';const ok=(n,c,x='')=>console.log(c?'PASS':'**FAIL**',n,x);const spends=o=>Object.entries(o).filter(([k])=>k.startsWith('tx')).flatMap(([,d])=>d.list).map(t=>t.note).sort().join();
await mk(ph,'CommBank secretname','2000');await ph.buy(25,'lunchsecret');
await ph.go('setup');await P.evaluate(()=>document.querySelector('#acc').scrollIntoView({block:'center'}));await P.waitForTimeout(300);await P.screenshot({path:'acc1.png'});
await inn(ph,1,E,W,'nope nope nope');ok('mismatch refused',/don't match/.test(await P.textContent('#d-er')));await P.screenshot({path:'acc2.png'});await P.keyboard.press('Escape');
await inn(ph,1,E,W);ok('created',/signed in/.test(await ph.toast()),await P.textContent('#acct'));
await inn(pc,0,E,'wrong password!!');ok('wrong password refused',/don't match|isn't right/.test(await C.textContent('#d-er')),await C.textContent('#d-er'));await C.keyboard.press('Escape');
await inn(pc,1,E,W);ok('second sign-up refused',/already has/.test(await C.textContent('#d-er')));await C.keyboard.press('Escape');
await inn(pc,0,'tester@example.com',W);ok('computer shows phone numbers',await pc.left()===await ph.left(),await pc.left()+' vs '+await ph.left());await pc.go('setup');await C.evaluate(()=>document.querySelector('#acc').scrollIntoView({block:'center'}));await C.waitForTimeout(300);await C.screenshot({path:'acc3.png'});
// offline on both, then merge
ph.st.on=pc.st.on=false;await ph.buy(10,'phoneOff');await pc.buy(7,'pcOff');await ph.sync();ok('offline note',/offline/.test(await P.textContent('#acct')));ph.st.on=pc.st.on=true;await ph.sync();await pc.sync();await ph.sync();
let a=await ph.docs(),z=await pc.docs();ok('both spends on both',spends(a)===spends(z)&&spends(a)==='lunchsecret,pcOff,phoneOff',spends(a));ok('balance adds up',a.main.cards[0].bal===1958&&z.main.cards[0].bal===1958,a.main.cards[0].bal+' '+z.main.cards[0].bal);
// at the very same time
await Promise.all([ph.buy(3,'sameA'),pc.buy(4,'sameB')]);await C.waitForTimeout(3200);await pc.sync();await ph.sync();await pc.sync();a=await ph.docs();z=await pc.docs();ok('same moment',spends(a)===spends(z)&&/sameA,sameB/.test(spends(a))&&a.main.cards[0].bal===1951&&z.main.cards[0].bal===1951,spends(a)+' '+a.main.cards[0].bal+' '+z.main.cards[0].bal);
ok('screens agree',await pc.left()===await ph.left(),await pc.left());
// undo removes on the other side too
await ph.buy(99,'oops');await P.waitForTimeout(1800);await P.evaluate(()=>document.querySelector('#toast button').click());await P.waitForTimeout(1800);await pc.sync();ok('undo reaches the other',!/oops/.test(spends(await pc.docs()))&&(await pc.docs()).main.cards[0].bal===1951);
// reload keeps the sign-in, automatic pull
await P.reload();await P.waitForTimeout(2500);await ph.go('setup');ok('still signed in after reload',/tester@example.com/.test(await P.textContent('#acct')),await P.textContent('#acct'));
// scrambled on the wire
const all=wire.join('\n');ok('nothing readable sent',!/secretname|lunchsecret|correct horse|correct%20horse|2000/.test(all.replace(/[A-Za-z0-9+/=]{200,}/g,'')));ok('password never sent',!all.includes(W));
// rules
const B='http://127.0.0.1:8130/api/',O={'content-type':'application/json'},pj=(p,b,h={})=>fetch(B+p,{method:b?'POST':'GET',headers:{...O,...h},body:b?JSON.stringify(b):undefined});const fk='A'.repeat(43)+'=';
const s=await(await pj('signup',{email:'stranger@example.com',pass:fk})).json(),H={authorization:'Bearer '+s.token};
ok('stranger sees only own empty space',(await(await pj('vault',0,H)).json()).data===null);
ok('no sign-in, no data',(await pj('vault')).status===401&&(await pj('vault',0,{authorization:'Bearer '+fk+''})).status===401);
ok('stranger cannot delete another',(await pj('delete',{email:'tester@example.com',pass:fk},H)).status===401);
ok('other websites blocked',(await pj('vault',0,{...H,origin:'https://evil.example'})).status===403);
ok('junk refused',(await pj('vault',{ver:0,data:'<script>'},H)).status===400&&(await pj('vault',{ver:-1,data:'A'.repeat(60)},H)).status===400&&(await pj('signup',{email:"x' OR 1=1",pass:fk})).status===400);
let c429=0;for(let i=0;i<14;i++)if((await pj('login',{email:'tester@example.com',pass:fk},{'cf-connecting-ip':'9.9.9.9'})).status===429)c429++;ok('password guessing stopped',c429===4,c429);
// third device with its own numbers
const t3=await dev('third',{width:390,height:844});await mk(t3,'Other card','50');await inn(t3,0,E,W);ok('asks which to keep',/Which numbers/.test(await t3.p.textContent('#dlg h2')));await t3.p.screenshot({path:'acc4.png'});await t3.p.keyboard.press('Escape');await t3.p.waitForTimeout(200);ok('cancel changes nothing',(await t3.docs()).main.cards[0].name==='Other card'&&/Sign in on/.test(await t3.p.textContent('#acct')));
await inn(t3,0,E,W);await t3.p.click('#d-go');await t3.p.waitForTimeout(1200);ok('account kept',(await t3.docs()).main.cards[0].bal===1951);
await t3.p.click('[data-do=signout]');await t3.p.check('[name=rm]');await t3.p.click('#d-go');await t3.p.waitForTimeout(900);ok('signed out and cleared',Object.keys(await t3.docs()).length===0,await t3.toast());await pc.sync();ok('others keep theirs',(await pc.docs()).main.cards[0].bal===1951);
// delete account
await ph.go('setup');await P.click('[data-do=closeacc]');await P.fill('#d-pw','bad bad bad');await P.click('#d-go');await P.waitForTimeout(1300);ok('delete needs password',/isn't right/.test(await P.textContent('#d-er')));await P.fill('#d-pw',W);await P.click('#d-go');await P.waitForTimeout(1800);ok('deleted, numbers stay',(await ph.docs()).main.cards[0].bal===1951&&/Sign in on/.test(await P.textContent('#acct')));
ok('hidden buttons gone',await C.evaluate(()=>[...document.querySelectorAll('[hidden]')].every(e=>getComputedStyle(e).display==='none')&&getComputedStyle(document.querySelector('#b-wipe')).display==='none'));ok('overflow',await P.evaluate(()=>document.documentElement.scrollWidth-innerWidth)<=0);await b.close()})().catch(e=>{console.log('FAIL',e.message.slice(0,500));process.exit(1)})
