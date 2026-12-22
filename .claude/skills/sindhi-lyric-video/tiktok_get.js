const { chromium } = require('playwright'); const fs=require('fs'); const [url,out]=process.argv.slice(2);
(async()=>{const b=await chromium.launch({proxy:{server:process.env.HTTPS_PROXY}});const c=await b.newContext();const p=await c.newPage();
const r=await p.goto(url,{waitUntil:'domcontentloaded',timeout:35000});
const d=await p.evaluate(()=>{try{const j=JSON.parse(document.getElementById('__UNIVERSAL_DATA_FOR_REHYDRATION__').textContent).__DEFAULT_SCOPE__['webapp.video-detail'];const i=j.itemInfo?.itemStruct;return{st:j.statusCode,msg:j.statusMsg,desc:i?.desc,dur:i?.video?.duration,music:i?.music?.title,urls:[i?.video?.playAddr,i?.video?.downloadAddr,i?.music?.playUrl].filter(Boolean)}}catch(e){return{err:e.message}}});
console.log(r.status(),JSON.stringify({...d,urls:(d.urls||[]).map(u=>new URL(u).host)}));
for(const u of d.urls||[]){try{const q=await c.request.get(u,{headers:{referer:'https://www.tiktok.com/'},timeout:30000});console.log(new URL(u).host,q.status(),(await q.body()).length);if(q.ok()){fs.writeFileSync(out,await q.body());break}}catch(e){console.log(new URL(u).host,'ERR',e.message.slice(0,70))}}
await b.close()})().catch(e=>{console.log('ERR',e.message.slice(0,120));process.exit(1)});
