const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
for(const n of ['ember','lumi','hill','kira','duka']){
 let p=await b.newPage({viewport:{width:1440,height:900},deviceScaleFactor:1.5});await p.goto('file://'+__dirname+'/'+n+'.html');await p.waitForTimeout(1500);await p.screenshot({path:__dirname+'/out/'+n+'.png'});await p.close();
 p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:3});await p.goto('file://'+__dirname+'/'+n+'-m.html');await p.waitForTimeout(1200);await p.screenshot({path:__dirname+'/out/'+n+'-m.png'});await p.close();}
await b.close();})();
// tablet shots (desktop layout at ~iPad landscape aspect)
(async()=>{const {chromium}=require('playwright');const b=await chromium.launch();
for(const n of ['ember','lumi','hill','kira','duka']){const p=await b.newPage({viewport:{width:1440,height:1006},deviceScaleFactor:1.2});await p.goto('file://'+__dirname+'/'+n+'.html');await p.waitForTimeout(1500);await p.screenshot({path:__dirname+'/out/'+n+'-t.png'});await p.close();}
await b.close();})();
