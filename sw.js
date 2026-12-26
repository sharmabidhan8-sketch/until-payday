const V='until-payday-d5648632d1',F=["./", "app.css", "app.js", "lib/three-kit.js", "fonts/geist.woff2", "fonts/unbounded.woff2", "manifest.webmanifest", "icons/icon-192.png", "icons/badge.png"];
addEventListener('install',e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(F.map(u=>new Request(u,{cache:'reload'})))).then(()=>skipWaiting()))});
addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==V&&x!=='fonts').map(x=>caches.delete(x)))).then(()=>clients.claim()))});
addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method==='POST'&&u.origin===location.origin&&u.searchParams.has('share'))return e.respondWith(e.request.formData().catch(()=>null).then(f=>Response.redirect('./#msg='+encodeURIComponent([f?.get('title'),f?.get('text')].filter(x=>typeof x==='string'&&x).join('\n').slice(0,4000)),303)));
  if(e.request.method!=='GET')return;
  if(/^fonts\.(googleapis|gstatic)\.com$/.test(u.hostname))return e.respondWith(caches.open('fonts').then(async c=>await c.match(e.request)||fetch(e.request).then(r=>{if(r.ok||r.type==='opaque')c.put(e.request,r.clone());return r})));
  if(u.origin===location.origin)e.respondWith(caches.open(V).then(async c=>await c.match(e.request,{ignoreSearch:true})||(e.request.mode==='navigate'?await c.match('./'):null)||fetch(e.request)))});
addEventListener('notificationclick',e=>{e.notification.close();e.waitUntil(clients.matchAll({type:'window'}).then(c=>c[0]?c[0].focus():clients.openWindow('./')))});
