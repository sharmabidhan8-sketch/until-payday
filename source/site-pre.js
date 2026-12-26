/* this website keeps everything in the browser: same shape as a small document store */
/* ?example opens the app filled with made-up numbers. They live in this tab only, apart from anything you have saved */
const DEMO=new URLSearchParams(location.search).has('example');
window.site=(()=>{const P=DEMO?'until-payday-example/':'until-payday/',L=(()=>{try{const s=DEMO?sessionStorage:localStorage;s.setItem(P+'?','1');s.removeItem(P+'?');return s}catch{return null}})(),keys=()=>Object.keys(L).filter(k=>k.startsWith(P)),
  snap=()=>({metadata:{},docs:keys().map(k=>({id:k.slice(P.length),data:()=>JSON.parse(L.getItem(k))}))}),
  doc=k=>({async set(v){try{L.setItem(P+k,JSON.stringify(v));site.wrote?.()}catch(e){throw Object.assign(e,{code:'quota_exceeded'})}},async delete(){L.removeItem(P+k);site.wrote?.()}}),
  col={doc,onSnapshot(f){again=()=>f(snap());f(snap());addEventListener('storage',e=>{if(!e.key||e.key.startsWith(P))f(snap())})}};
  let reg=null,again=null;if('serviceWorker'in navigator&&location.protocol!=='file:')navigator.serviceWorker.register('./sw.js').then(r=>{reg=r}).catch(()=>{});
  return{refresh:()=>again?.(),use:async n=>!L?null:n==='db'?{collection:()=>col}:{id:async()=>'me'},all:()=>Object.fromEntries(keys().map(k=>[k.slice(P.length),JSON.parse(L.getItem(k))])),
    put(o){const old=keys().map(k=>[k,L.getItem(k)]);keys().forEach(k=>L.removeItem(k));try{for(const k in o)L.setItem(P+k,JSON.stringify(o[k]))}catch(e){keys().forEach(k=>L.removeItem(k));old.forEach(([k,v])=>L.setItem(k,v));throw e}},
    async tell(a){if(DEMO||!('Notification'in window)||Notification.permission!=='granted')return;const o={body:a.x,tag:a.key,icon:'icons/icon-192.png',badge:'icons/badge.png'};try{(reg||await navigator.serviceWorker.ready).showNotification(a.t,o)}catch{try{new Notification(a.t,o)}catch{}}}}})();
