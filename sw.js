/* network first, so updates always arrive; the cache only answers when offline */
const C="fco-e4f298ae";
const SHELL=["./","index.html","recipes.json","manifest.webmanifest","fonts/trypewriter.woff2","fonts/youyouyisong.woff2",
  "svg/door-bottom.svg","svg/door-shelf.svg","svg/door-top.svg","svg/fridge-bottom.svg","svg/fridge-shelf.svg","icons/icon-192.png"];
self.addEventListener("install",e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(SHELL)).then(()=>self.skipWaiting()))});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==C).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener("fetch",e=>{
  const r=e.request,u=new URL(r.url);if(r.method!=="GET"||u.origin!==location.origin||u.pathname.endsWith("/version.json"))return;
  const key=u.origin+u.pathname;
  e.respondWith((r.mode==="navigate"?fetch(r.url,{cache:"no-cache",credentials:"same-origin"}):fetch(r)).then(res=>{if(res.ok){const cp=res.clone();caches.open(C).then(c=>c.put(key,cp))}return res})
    .catch(()=>caches.match(key).then(m=>m||caches.match(r,{ignoreSearch:true}))));
});
