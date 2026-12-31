const fs=require('fs'),path=require('path'),{chromium}=require('playwright');
(async()=>{
 const b=await chromium.launch({executablePath:process.env.CHROMIUM_EXECUTABLE || undefined,headless:true,args:['--no-sandbox','--disable-dev-shm-usage','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--disable-gpu-sandbox','--no-zygote','--single-process']});
 const outputDir=path.resolve(__dirname,'..','dist','browser-qa');fs.mkdirSync(outputDir,{recursive:true});
 const c=await b.newContext({viewport:{width:1440,height:900},offline:true});
 let p=await c.newPage(),errs=[],network=[],consoleErrors=[],failed=[];
 p.on('pageerror',e=>errs.push(String(e)));p.on('console',m=>{if(m.type()==='error')consoleErrors.push(m.text().slice(0,300))});
 p.on('request',r=>{if(/^https?:/.test(r.url()))network.push(r.url())});
 await c.route(/^https?:\/\//,route=>route.abort());
 await p.goto('file://'+path.resolve(__dirname,'..','dist','Semiconductor-Devices.html'),{waitUntil:'load',timeout:30000});
 await p.waitForFunction(()=>window.lesson&&window.lesson.L.length===60,{timeout:30000});
 const summary=await p.evaluate(()=>({slides:lesson.L.map(s=>({id:s.id,m:s.modes.length,title:s.title})),webgl:!!document.createElement('canvas').getContext('webgl2'),initial:document.querySelector('#screen').dataset.id}));
 const visits=[];
 for(const s of summary.slides){
  try{await p.evaluate(id=>lesson.go(id,0,false),s.id);await p.waitForFunction(id=>document.querySelector('#screen').dataset.id===id,s.id,{timeout:5000});
   await p.waitForTimeout(55);
   const q=await p.evaluate(()=>({id:document.querySelector('#screen').dataset.id,content:document.querySelector('main').innerText.length,canvases:document.querySelectorAll('main canvas').length,svgs:document.querySelectorAll('main svg').length,imgs:[...document.querySelectorAll('main img')].filter(x=>x.complete&&x.naturalWidth===0).length}));
   if(q.id!==s.id||(!q.content&&q.svgs===0)||q.imgs)failed.push({id:s.id,detail:q});visits.push(q);
  }catch(e){failed.push({id:s.id,error:String(e).slice(0,200)});}
 }
 const selections={market:[0,1],economy:[0],drivers:[0],crystal:[0,1,2,3],scale:[0,1,2,3,4],pn:[0],mask:[0,1,2],bell:[0,1,2],firstmos:[0,1],cpu:[0,1,2]};
 let routeTests=[];
 for(let[id,modes]of Object.entries(selections)){if(!summary.slides.some(s=>s.id===id))continue;for(let m of modes){try{await p.evaluate(([id,m])=>lesson.go(id,m,false),[id,m]);await p.waitForTimeout(120);
 const q=await p.evaluate(()=>({id:document.querySelector('#screen').dataset.id,cap:document.querySelector('main .cap')?.innerText??'',canvas:document.querySelectorAll('main canvas').length,svg:document.querySelectorAll('main svg').length,stage:document.querySelector('main .stage')?.innerHTML.length??0}));routeTests.push({id,m,...q});if(q.id!==id||!q.stage)failed.push({id,m,q})}catch(e){failed.push({id,m,error:String(e).slice(0,200)})}}}
 await p.evaluate(()=>lesson.go('pn',0,false));const pn=await p.evaluate(()=>{const el=document.querySelector('input#param');if(!el)return null;el.value='-1';el.dispatchEvent(new Event('input'));const a=document.querySelector('.slider output')?.value;el.value='0.5';el.dispatchEvent(new Event('input'));return [a,document.querySelector('.slider output')?.value]});
 await p.evaluate(()=>{lesson.go('pn',0,false);lesson.action('read:pn')}); const pythonLinks=await p.locator('#popup a[href^="python/"]').count();if(pythonLinks!==2)failed.push({id:'python-links',pythonLinks}); await p.evaluate(()=>{lesson.go('bell',0,false);window.BELL_COMPARISON.open()});let f=await p.locator('#bell-reconstruction-overlay iframe').elementHandle();let frame=await f.contentFrame();
 await frame.waitForFunction(()=>window.BELL_TEST?.ready,{timeout:45000});
 const bellStates=[];
 for(let i=0;i<6;i++){await frame.evaluate(i=>BELL_TEST.go(i,true),i);await p.waitForTimeout(120);bellStates.push(await frame.evaluate(()=>({state:BELL_TEST.state(),camera:BELL_TEST.camera(),labels:document.querySelectorAll('[id*=label], .label').length})))}
 await p.screenshot({path:path.join(outputDir,'bell-smoke.png')});await p.evaluate(()=>BELL_COMPARISON.close());await p.evaluate(()=>lesson.go('crystal',1,false));await p.waitForTimeout(200);await p.screenshot({path:path.join(outputDir,'crystal-smoke.png')});
 let output={initial:summary.initial,slides:summary.slides.length,webgl:summary.webgl,visits:visits.length,selectedModeRoutes:routeTests.length,failed,network,errs,consoleErrors:[...new Set(consoleErrors)],pn,pythonLinks,bellStates,routeTests};fs.writeFileSync(path.join(outputDir,'actual-browser-results.json'),JSON.stringify(output,null,2));console.log(JSON.stringify({...output,routeTests:undefined,bellStates:bellStates.map(x=>({state:x.state,people:x.camera.people,labels:x.labels}))},null,2));
 await b.close();if(failed.length||errs.length||network.length||consoleErrors.length)process.exitCode=1;
})().catch(e=>{console.error(e);process.exitCode=1});
