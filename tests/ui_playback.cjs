// Offline player regression: builds disposable media with the current Docker image.
const assert=require('node:assert/strict');
const fs=require('node:fs'),os=require('node:os'),path=require('node:path');
const {spawn,spawnSync}=require('node:child_process');
const delay=ms=>new Promise(resolve=>setTimeout(resolve,ms));
async function until(check,reason){for(let i=0;i<100;i++){try{const value=await check();if(value)return value;}catch{}await delay(80);}throw Error(reason);}
async function run(){
  const temp=fs.mkdtempSync(path.join(os.tmpdir(),'gridtube-playback-'));
  const image=process.env.GRIDTUBE_TEST_IMAGE||/image:\s*(\S+)/.exec(fs.readFileSync('compose.yaml','utf8'))[1];
  let browser,socket,server;
  let watchedRequests=0;
  const sessionTokens=new Set();let watchSeconds=0;
  let normalWatchSeconds=0;
  let watchedVideoRequests=0;
  let completedVideoRequests=0;
  try{
    const encoded=spawnSync('docker',['run','--rm','--network','none','-v',`${temp}:/fixture`,image,
      'ffmpeg','-loglevel','error','-f','lavfi','-i','color=c=black:s=160x90:r=5:d=40','-an',
      '-c:v','libvpx','-deadline','realtime','/fixture/main.webm'],{encoding:'utf8',windowsHide:true});
    assert.equal(encoded.status,0,encoded.stderr||encoded.error?.message);
    const media=fs.readFileSync(path.join(temp,'main.webm'));
    const video={id:'fixture0001',title:'Offline playback fixture',filename:'main.webm',duration:8,width:1920,height:1080,
      state:'ready',position:0,audio:'pt-BR',audio_tracks:{en:'extra.en.m4a'},subtitles:{}};
    server=require('node:http').createServer((req,res)=>{
      (async()=>{
        const url=new URL(req.url,'http://localhost').pathname;
        const send=(type,body)=>res.writeHead(200,{'Content-Type':type,'Content-Length':Buffer.byteLength(body)}).end(body);
        const json=value=>send('application/json',JSON.stringify(value));
        if(url==='/')return send('text/html; charset=utf-8',fs.readFileSync('static/index.html','utf8').replace('</head>',"<script>localStorage.setItem('gridtube.locale','pt-BR')</script></head>"));
        if(url==='/static/app.js')return send('text/javascript',fs.readFileSync('static/app.js'));
        if(url==='/static/style.css')return send('text/css',fs.readFileSync('static/style.css'));
        if(url==='/static/icon.svg')return send('image/svg+xml',fs.readFileSync('static/icon.svg'));
        if(url==='/favicon.ico')return send('image/x-icon',fs.readFileSync('static/favicon.ico'));
        if(url==='/api/state')return json({channels:[],playlists:[],counts:{ready:1},settings:{}});
        if(url==='/api/statistics/library')return json({videos:12,shorts:2,streams:1,duration:5400,watched:3,queued:0,failed:0,channels:2,playlists:3,bytes:734003200,files:30,free_bytes:53687091200});
        if(url==='/api/statistics/insights')return json({longest_streak:4,days_watched:6,streak_days:[],by_hour:Array.from({length:24},(_,hour)=>hour===21?90:0),
          by_weekday:[0,90,0,0,0,0,0],top_channels:[{channel_id:'',name:'',seconds:90,videos:1}],rewatched:[{video_id:'fixture0001',title:'Fixture video',days:2}],
          sessions:1,average_completion:0.75,history_enabled:true});
        if(url==='/api/history'){const now=new Date(),pad=number=>String(number).padStart(2,'0');
          return json({enabled:true,more:false,items:[{day:`${now.getFullYear()}-${pad(now.getMonth()+1)}-${pad(now.getDate())}`,video_id:'fixture0001',title:'Fixture video',
            channel_id:null,channel_name:'',duration:8,end_position:8,last:1,seconds:90,completed:1,sessions:2,available:true,thumbnail:null}]});}
        if(url==='/api/statistics')return json({today:watchSeconds,week:watchSeconds,month:watchSeconds,all_time:watchSeconds,
          normal_today:normalWatchSeconds,normal_week:normalWatchSeconds,normal_month:normalWatchSeconds,normal_all_time:normalWatchSeconds,
          videos_today:watchedVideoRequests?1:0,videos_week:watchedVideoRequests?1:0,videos_month:watchedVideoRequests?1:0,videos_all_time:watchedVideoRequests?1:0,
          completed_today:completedVideoRequests?1:0,completed_week:completedVideoRequests?1:0,completed_month:completedVideoRequests?1:0,completed_all_time:completedVideoRequests?1:0});
        if(url==='/api/watch-time'){let body='';for await(const chunk of req)body+=chunk;const record=JSON.parse(body);assert.match(record.session,/^[0-9a-f]{24}$/);assert.equal(record.video_id,'fixture0001');assert.ok(record.hour>=0&&record.hour<=23&&record.weekday>=0&&record.weekday<=6&&record.position>=0);sessionTokens.add(record.session);watchSeconds+=record.seconds;normalWatchSeconds+=record.normal_seconds;return json({ok:true});}
        if(url==='/api/watch-video'){let body='';for await(const chunk of req)body+=chunk;const record=JSON.parse(body);assert.equal(record.video_id,'fixture0001');assert.match(record.session,/^[0-9a-f]{24}$/);sessionTokens.add(record.session);watchedVideoRequests++;if(record.completed)completedVideoRequests++;return json({ok:true});}
        if(url==='/api/videos')return json({videos:[video],total:1});
        if(url==='/api/videos/fixture0001/tracks')return json({video,jobs:[{kind:'subtitle',code:'pt-BR',state:'failed',error:'track_rate_limited',retry_at:1,auto_retry_at:Math.floor(Date.now()/1000)+900}]});
        if(url==='/api/videos/fixture0001/progress'){for await(const chunk of req){}return json({ok:true});}
        if(url==='/api/videos/fixture0001/watched'){let body='';for await(const chunk of req)body+=chunk;assert.equal(JSON.parse(body).watched,true);watchedRequests++;return json({ok:true});}
        if(url==='/media/fixture0001/main.webm'||url==='/playback/fixture0001/en'){
          const range=/bytes=(\d+)-(\d*)/.exec(req.headers.range||'');
          const start=range?Number(range[1]):0,end=range&&range[2]?Math.min(Number(range[2]),media.length-1):media.length-1;
          res.writeHead(range?206:200,{'Content-Type':'video/webm','Accept-Ranges':'bytes','Content-Length':end-start+1,
            ...(range?{'Content-Range':`bytes ${start}-${end}/${media.length}`}:{})});return res.end(media.subarray(start,end+1));
        }
        res.writeHead(404).end();
      })().catch(error=>{console.error(error);res.writeHead(500).end();});
    });
    await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve));
    const url=`http://127.0.0.1:${server.address().port}/`,profile=path.join(temp,'chrome');fs.mkdirSync(profile);
    const chrome=process.env.GRIDTUBE_CHROME||(process.platform==='win32'?'C:/Program Files/Google/Chrome/Application/chrome.exe':'chromium');
    browser=spawn(chrome,['--headless','--disable-gpu','--no-first-run','--autoplay-policy=no-user-gesture-required',
      '--remote-debugging-port=0',`--user-data-dir=${profile}`,url],{stdio:'ignore',windowsHide:true});
    browser.on('error',error=>console.error(error.message));
    const port=await until(()=>fs.readFileSync(path.join(profile,'DevToolsActivePort'),'utf8').split(/\r?\n/)[0],'No browser port');
    const target=await until(async()=>(await fetch(`http://127.0.0.1:${port}/json/list`).then(r=>r.json())).find(p=>p.type==='page'&&p.url===url),'No test tab');
    socket=new WebSocket(target.webSocketDebuggerUrl);await new Promise((resolve,reject)=>{socket.onopen=resolve;socket.onerror=reject;});
    let serial=0;const calls=new Map();
    socket.onmessage=event=>{const result=JSON.parse(event.data),call=calls.get(result.id);if(call){calls.delete(result.id);result.error?call.reject(result.error):call.resolve(result.result);}};
    const cdp=(method,params={})=>new Promise((resolve,reject)=>{const id=++serial;calls.set(id,{resolve,reject});socket.send(JSON.stringify({id,method,params}));});
    const evaluate=async expression=>{const result=await cdp('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true});if(result.exceptionDetails)throw Error(JSON.stringify(result.exceptionDetails));return result.result.value;};
    await until(()=>evaluate('Boolean(document.querySelector("[data-action=watch]"))'),'Watch action unavailable');
    await evaluate('document.querySelector("[data-action=watch]").click()');
    await until(()=>evaluate('document.querySelector("#player")?.readyState>=1'),'Main media unavailable');
    const controlLayout=await evaluate('({native:document.querySelector("#player").controls,left:[...document.querySelectorAll(".player-controls-left [id]")].map(node=>node.id),right:[...document.querySelector(".player-controls-right").children].map(node=>node.id),sizes:[...document.querySelectorAll(".player-controls-left button,.player-controls-right > button:not(.autoplay-control),#track-settings > summary")].map(node=>{const r=node.getBoundingClientRect();return [Math.round(r.width),Math.round(r.height)]}),bounds:{bar:document.querySelector(".watch-controls").getBoundingClientRect().toJSON(),left:document.querySelector(".player-controls-left").getBoundingClientRect().toJSON(),right:document.querySelector(".player-controls-right").getBoundingClientRect().toJSON(),seek:document.querySelector("#player-seek").getBoundingClientRect().toJSON()}})');
    assert.equal(controlLayout.native,false,'The player should use the aligned custom controls rather than browser-native controls');
    assert.equal(await evaluate('document.querySelector("#player-quality").textContent'),'FHD');
    assert.equal(await evaluate('document.querySelector("#player-quality").hidden'),false,'Quality badge should match saved resolution metadata');
    const badgePosition=await evaluate('({badge:document.querySelector("#player-quality").getBoundingClientRect().toJSON(),gear:document.querySelector("#track-settings svg").getBoundingClientRect().toJSON()})');
    assert.ok(badgePosition.badge.left<badgePosition.gear.right&&badgePosition.badge.right>badgePosition.gear.left&&badgePosition.badge.top<badgePosition.gear.bottom&&badgePosition.badge.bottom>badgePosition.gear.top,`Resolution badge should sit close against the settings gear: ${JSON.stringify(badgePosition)}`);
    assert.equal(await evaluate('document.querySelector(".track-alert")'),null,'The red alert dot should not appear over the settings gear');
    assert.deepEqual(controlLayout.left,['player-play','player-volume-toggle','player-volume','player-time']);
    assert.deepEqual(controlLayout.right,['autoplay-toggle','captions-toggle','track-settings','theater-toggle','fullscreen-toggle'],'Autoplay is offered for every video, not only inside playlists');
    const autoplayBefore=await evaluate('document.querySelector("#autoplay-toggle").getAttribute("aria-checked")');
    await evaluate('document.querySelector("#autoplay-toggle").click()');
    assert.notEqual(await evaluate('document.querySelector("#autoplay-toggle").getAttribute("aria-checked")'),autoplayBefore,'The autoplay switch should toggle');
    assert.equal(await evaluate('localStorage.getItem("gridtube.autoAdvance")'),String(autoplayBefore!=='true'),'The autoplay choice should be remembered');
    await evaluate('document.querySelector("#autoplay-toggle").click()');
    assert.ok(controlLayout.sizes.every(([width,height])=>width===40&&height===40),`Player buttons should share a 40px hit area: ${JSON.stringify(controlLayout.sizes)}`);
    assert.ok(controlLayout.bounds.left.left<=controlLayout.bounds.bar.left+14&&controlLayout.bounds.right.right>=controlLayout.bounds.bar.right-14&&controlLayout.bounds.seek.width>=controlLayout.bounds.bar.width-24,`Player controls should span the full player width: ${JSON.stringify(controlLayout.bounds)}`);
    await evaluate('document.querySelector("#player").pause()');
    const closedGear=await evaluate('document.querySelector("#track-settings > summary").getBoundingClientRect().toJSON()');
    assert.equal(await evaluate('document.querySelector(".watch-frame").classList.contains("controls-visible")'),true,'Paused playback should keep the control bar and player settings visible');
    await evaluate('document.querySelector("#player").click()');
    await until(()=>evaluate('!document.querySelector("#player").paused'),'Clicking the video surface should start playback');
    await evaluate('document.querySelector("#player").click()');
    await until(()=>evaluate('document.querySelector("#player").paused'),'Clicking the video surface should pause playback');
    await evaluate('document.querySelector("#player").play()');
    await until(()=>evaluate('!document.querySelector("#player").paused'),'Playback should start before testing mute bubbling');
    await evaluate('document.querySelector("#player-volume-toggle svg").dispatchEvent(new MouseEvent("click",{bubbles:true,button:0}))');
    assert.equal(await evaluate('document.querySelector("#player").muted'),true,'The volume icon should mute playback');
    assert.equal(await evaluate('document.querySelector("#player").paused'),false,'Clicking the mute icon must not pause playback even after the icon is replaced');
    await evaluate('document.querySelector("#player-volume-toggle svg").dispatchEvent(new MouseEvent("click",{bubbles:true,button:0}))');
    assert.equal(await evaluate('document.querySelector("#player").muted'),false,'The volume icon should restore sound');
    assert.equal(await evaluate('document.querySelector("#player").paused'),false,'Unmuting must not pause playback');
    await evaluate('document.querySelector("#theater-toggle").click()');
    assert.equal(await evaluate('document.querySelector("#watch-layout").classList.contains("theater")'),true,'The theater icon should toggle theater mode');
    await evaluate('document.querySelector("#theater-toggle").click()');
    await evaluate('document.querySelector("#player").pause()');
    await evaluate('document.querySelector("#player-play").click()');
    await until(()=>evaluate('!document.querySelector("#player").paused'),'Playback did not start for the controls visibility check');
    await delay(2400);
    assert.equal(await evaluate('document.querySelector(".watch-frame").classList.contains("controls-visible")'),false,'The player settings button should hide with the controls during uninterrupted playback');
    assert.equal(await evaluate('getComputedStyle(document.querySelector(".watch-controls")).visibility'),'hidden');
    await evaluate('document.querySelector("#player-play").click()');
    await until(()=>evaluate('document.querySelector("#player").paused'),'Pause control did not pause playback');
    assert.equal(await evaluate('document.querySelector(".watch-frame").classList.contains("controls-visible")'),true,'Pausing should restore the control bar and player settings');
    await evaluate('document.querySelector("#player-play").click()');
    await until(()=>evaluate('!document.querySelector("#player").paused'),'Playback did not restart for the pointer check');
    await evaluate('document.querySelector(".watch-frame").dispatchEvent(new PointerEvent("pointermove",{bubbles:true}))');
    await delay(220);
    assert.equal(await evaluate('getComputedStyle(document.querySelector(".watch-controls")).visibility'),'visible','Pointer activity should restore the controls and player settings');
    await delay(2400);
    assert.equal(await evaluate('getComputedStyle(document.querySelector(".watch-controls")).visibility'),'hidden','The player settings button should hide after the playback controls time out');
    await evaluate('document.querySelector("#player").pause()');
    await evaluate('document.querySelector("#track-settings > summary").click()');
    assert.equal(await evaluate('["#playback-speed-options","#audio-options [data-audio-choice]","#subtitle-options [data-subtitle-choice]","#theater-mode"].every(selector=>document.querySelector(selector)?.closest(".track-settings-panel")===document.querySelector(".track-settings-panel"))'),true,'Playback speed, audio, subtitles and theater mode should share the player settings panel');
    assert.equal(await evaluate('document.querySelector("#audio-options .menu-option").textContent.trim()'),'Original','The source audio should be labeled Original regardless of reported language metadata');
    assert.equal(await evaluate('document.querySelector("#audio-value").textContent'),'Original','The main settings view should show the current audio track');
    const menuViews='[...document.querySelectorAll(".settings-view")].filter(view=>!view.hidden).map(view=>view.dataset.view)';
    assert.deepEqual(await evaluate(menuViews),['main'],'Settings should open on the main menu');
    assert.match(await evaluate('document.querySelector("#track-jobs .track-auto-retry").textContent'),/^Nova tentativa automática: \d{2}\D?\d{2}/,'A rate-limited subtitle should say when it will be requested again');
    const menuRow=await evaluate('(()=>{const row=document.querySelector("[data-menu-open=speed]").getBoundingClientRect(),panel=document.querySelector(".track-settings-panel").getBoundingClientRect(),frame=document.querySelector(".watch-frame").getBoundingClientRect();return {row:row.toJSON(),panel:panel.toJSON(),frame:frame.toJSON()}})()');
    assert.ok(menuRow.row.height>=36&&menuRow.panel.top>=menuRow.frame.top&&menuRow.panel.right<=menuRow.frame.right,`Settings menu should fit inside the player: ${JSON.stringify(menuRow)}`);
    await evaluate('document.querySelector("[data-menu-open=audio]").click()');
    assert.deepEqual(await evaluate(menuViews),['audio'],'Rows with a chevron should open their submenu');
    await evaluate('window.dispatchEvent(new KeyboardEvent("keydown",{key:"Escape",bubbles:true,cancelable:true}))');
    assert.deepEqual(await evaluate(menuViews),['main'],'Escape should return from a submenu to the main menu');
    assert.equal(await evaluate('document.querySelector("#track-settings").open'),true,'Escape in a submenu should keep the settings menu open');
    const controlAlignment=await evaluate('({gear:document.querySelector("#track-settings > summary").getBoundingClientRect().toJSON(),play:document.querySelector("#player-play").getBoundingClientRect().toJSON(),fullscreen:document.querySelector("#fullscreen-toggle").getBoundingClientRect().toJSON()})');
    assert.ok(Math.abs(controlAlignment.gear.top-controlAlignment.play.top)<2&&Math.abs(controlAlignment.gear.bottom-controlAlignment.fullscreen.bottom)<2,`Player icons should share one aligned row: ${JSON.stringify(controlAlignment)}`);
    assert.ok(Math.abs(closedGear.top-controlAlignment.gear.top)<1&&Math.abs(closedGear.bottom-controlAlignment.gear.bottom)<1,`Opening settings should not shift the gear: ${JSON.stringify({closedGear,openGear:controlAlignment.gear})}`);
    await evaluate('document.querySelector("[data-menu-open=speed]").click();document.querySelectorAll("[data-playback-rate]")[5].click()');
    assert.equal(await evaluate('document.querySelector("#player").playbackRate'),1.5);
    assert.equal(await evaluate('localStorage.getItem("gridtube.playbackRate")'),'1.5');
    assert.equal(await evaluate('document.querySelector("#playback-speed-value").textContent'),'1,5×','The speed row should show the chosen rate');
    assert.deepEqual(await evaluate(menuViews),['main'],'Choosing a speed should return to the main menu');
    await evaluate('window.dispatchEvent(new KeyboardEvent("keydown",{key:"<",shiftKey:true,bubbles:true,cancelable:true}))');
    assert.equal(await evaluate('document.querySelector("#player").playbackRate'),1.25,'Shift+< should reduce the playback speed');
    await evaluate('window.dispatchEvent(new KeyboardEvent("keydown",{key:">",shiftKey:true,bubbles:true,cancelable:true}))');
    assert.equal(await evaluate('document.querySelector("#player").playbackRate'),1.5,'Shift+> should increase the playback speed');
    await evaluate('document.querySelector("#theater-mode").click()');
    assert.equal(await evaluate('document.querySelector("#watch-layout").classList.contains("theater")'),true,'Theater mode should be controlled from player settings');
    await evaluate('window.dispatchEvent(new KeyboardEvent("keydown",{key:"t",bubbles:true,cancelable:true}))');
    await evaluate('document.querySelector("[data-menu-open=speed]").click();document.querySelectorAll("[data-playback-rate]")[5].click()');
    await evaluate('window.dispatchEvent(new KeyboardEvent("keydown",{key:"r",bubbles:true,cancelable:true}))');
    assert.equal(await evaluate('document.querySelector("#player").playbackRate'),1,'R should restore normal speed');
    await evaluate('document.querySelector("[data-menu-open=speed]").click();document.querySelectorAll("[data-playback-rate]")[5].click()');
    await evaluate('document.querySelector("#player").pause();document.querySelector("#player").currentTime=1');
    await until(()=>evaluate('!document.querySelector("#player").seeking'),'Initial seek incomplete');
    await evaluate('document.querySelector("[data-menu-open=audio]").click();document.querySelector("[data-audio-choice=en]").click()');
    assert.equal(await evaluate('document.querySelector("#track-settings").open'),true,'Choosing a re-rendered menu option should not close the settings menu');
    assert.equal(await evaluate('document.querySelector("#audio-value").textContent'),await evaluate('document.querySelector("[data-audio-choice=en]").textContent.trim()'),'The audio row should show the chosen track');
    await until(()=>evaluate('document.querySelector("#player").currentSrc.includes("/playback/")&&document.querySelector("#player").readyState>=1'),'Alternate media unavailable');
    assert.equal(await evaluate('document.querySelector("#player").playbackRate'),1.5,'Changing audio should preserve playback speed');
    await evaluate('document.querySelector("#player").currentTime=5');
    await until(()=>evaluate('!document.querySelector("#player").seeking&&document.querySelector("#player").currentTime>=4.9'),'Alternate seek incomplete');
    await evaluate('document.querySelector("#player").dispatchEvent(new Event("error"))');
    await until(()=>evaluate('document.querySelector("#player").currentSrc.includes("/media/")&&document.querySelector("#player").readyState>=1'),'Fallback media unavailable');
    const paused=await evaluate('({position:document.querySelector("#player").currentTime,paused:document.querySelector("#player").paused})');
    assert.ok(Math.abs(paused.position-5)<0.2,`Fallback lost the current position: ${JSON.stringify(paused)}`);
    assert.equal(paused.paused,true);
    assert.equal(await evaluate('document.querySelector("#audio-options .menu-option").getAttribute("aria-checked")'),'true','Playback fallback should mark the original audio as selected');
    await evaluate('document.querySelector("[data-audio-choice=en]").click()');
    await until(()=>evaluate('document.querySelector("#player").currentSrc.includes("/playback/")&&document.querySelector("#player").readyState>=1'),'Second alternate media unavailable');
    await evaluate('document.querySelector("#player").currentTime=3');
    await until(()=>evaluate('!document.querySelector("#player").seeking'),'Second seek incomplete');
    await evaluate('document.querySelector("#player").play()');
    await until(()=>evaluate('!document.querySelector("#player").paused'),'Playback did not start');
    await evaluate('document.querySelector("#player").dispatchEvent(new Event("error"))');
    await until(()=>evaluate('document.querySelector("#player").currentSrc.includes("/media/")&&document.querySelector("#player").readyState>=2&&!document.querySelector("#player").paused'),'Playing fallback did not resume');
    const playing=await evaluate('document.querySelector("#player").currentTime');
    assert.ok(playing>=2.9&&playing<4,`Playing fallback lost position: ${playing}`);
    await delay(1200);
    await evaluate('document.querySelector("#player").pause()');
    await until(()=>watchSeconds>0,'Continuous playback time was not recorded on pause');
    const previousWatchSeconds=watchSeconds;
    const previousNormalSeconds=normalWatchSeconds;
    await evaluate('window.__watchClock=0;Object.defineProperty(performance,"now",{value:()=>window.__watchClock,configurable:true});document.querySelector("#player").currentTime=0;document.querySelector("#player").playbackRate=1;document.querySelector("#player").play()');
    await until(()=>evaluate('!document.querySelector("#player").paused'),'Long watch-time fixture did not start');
    await evaluate('window.__watchClock=390000');
    await delay(10500);
    assert.ok(watchSeconds>=previousWatchSeconds+390,`First periodic flush should record six and a half minutes, got ${watchSeconds-previousWatchSeconds} seconds`);
    assert.ok(normalWatchSeconds>=previousNormalSeconds+390,'At 1×, normal-speed time should match real playback time');
    await evaluate('new Promise(resolve=>{const p=document.querySelector("#player");p.addEventListener("ratechange",resolve,{once:true});p.playbackRate=2})');
    await evaluate('window.__watchClock=780000');
    await delay(10500);
    assert.ok(watchSeconds>=previousWatchSeconds+780,`Playback time should keep accruing after a periodic flush, got ${watchSeconds-previousWatchSeconds} seconds`);
    assert.ok(normalWatchSeconds>=previousNormalSeconds+1170,`At 2×, normal-speed time should grow twice as fast, got ${normalWatchSeconds-previousNormalSeconds} seconds`);
    // A network stall can happen while buffered video keeps playing; counting must not stop.
    await evaluate('new Promise(resolve=>{const p=document.querySelector("#player");p.addEventListener("seeked",resolve,{once:true});p.currentTime=0})');
    await evaluate('document.querySelector("#player").dispatchEvent(new Event("stalled"))');
    await evaluate('window.__watchClock=1170000');
    await delay(10500);
    assert.ok(watchSeconds>=previousWatchSeconds+1170,`Playback time should keep accruing through a network stall, got ${watchSeconds-previousWatchSeconds} seconds`);
    await evaluate('document.querySelector("#player").pause();document.querySelector("#player").currentTime=document.querySelector("#player").duration-.2;document.querySelector("#player").play()');
    await until(()=>evaluate('document.querySelector("#player").ended'),'Full fixture video did not finish');
    await until(()=>watchedRequests===1,'Finishing playback did not mark the video watched');
    await until(()=>watchedVideoRequests>=2,'Finishing playback did not update the existing watched-video record with completion');
    assert.ok(watchSeconds>=7,`Full playback should record the real played time, got ${watchSeconds} seconds`);
    await evaluate('document.querySelector("[data-action=scope][data-value=stats]").click()');
    await until(()=>evaluate('document.querySelector(".watch-video-statistics .watch-stat-grid")?.children.length===4'),'Statistics page did not render');
    assert.equal(await evaluate('document.querySelectorAll(".watch-video-statistics .watch-stat-card").length'),4);
    // Space under 1 GB shows in MB; the archive block lists videos, channels, playlists, length, space and free disk.
    assert.equal(await evaluate('document.querySelectorAll(".archive-statistics .watch-stat-card").length'),6);
    assert.match(await evaluate('document.querySelector(".archive-statistics").textContent'),/700 MB/);
    assert.match(await evaluate('document.querySelector(".archive-statistics").textContent'),/50 GB/);
    assert.equal(await evaluate('document.querySelectorAll(".watch-normal-statistics .watch-stat-card").length'),4);
    assert.match(await evaluate('document.querySelector(".watch-normal-statistics .watch-stat-comparison").textContent'),/economizados/);
    assert.equal(await evaluate('document.querySelector(".watch-video-statistics .watch-stat-card strong").textContent'),'1 vídeo');
    assert.equal(await evaluate('document.querySelector(".watch-video-statistics .watch-stat-completed").textContent'),'1 completo');
    const watchTimeLabel=await evaluate('document.querySelector(".watch-statistics:not(.watch-video-statistics):not(.archive-statistics) .watch-stat-card strong").textContent');
    assert.ok(watchSeconds>0,`Playback time requests should store seconds, got ${watchSeconds}`);
    assert.notEqual(watchTimeLabel,'0 min','Watch time should not appear as zero after recorded playback');
    assert.ok(await evaluate('parseFloat(getComputedStyle(document.querySelector(".watch-video-statistics")).marginTop)>=24'),'Videos watched section should have spacing above it');
    assert.equal(sessionTokens.size,1,'One playback must report under a single session token');
    assert.equal(await evaluate('document.querySelectorAll(".watch-habits .watch-stat-card").length'),3);
    assert.equal(await evaluate('document.querySelectorAll(".watch-habits .habit-bar").length'),31);
    assert.match(await evaluate('document.querySelector(".watch-habits .habit-list li span").textContent'),/Avulsos/);
    await evaluate('document.querySelector("[data-action=scope][data-value=watched]").click()');
    await until(()=>evaluate('document.querySelectorAll(".history-item").length===1'),'History page did not render');
    assert.equal(await evaluate('document.querySelector(".history-day h2").textContent'),'Hoje');
    assert.match(await evaluate('document.querySelector(".history-meta").textContent'),/1 min 30 s assistidos|assistidos/);
    assert.equal(await evaluate('document.querySelector(".content-tabs [aria-pressed=true]").textContent.trim()'),'Histórico');
    console.log('Chromium verified repeated real-time flushes, speed-weighted 1× totals, savings statistics, mute-click bubbling, completed-video counts, playback and settings.');
  }finally{
    socket?.close();if(browser&&browser.exitCode===null){const done=new Promise(resolve=>browser.once('exit',resolve));browser.kill();await Promise.race([done,delay(2000)]);}
    if(server){server.closeAllConnections();server.close();}
    const absolute=path.resolve(temp),parent=path.resolve(os.tmpdir());
    if(absolute.startsWith(parent+path.sep)&&path.basename(absolute).startsWith('gridtube-playback-')){try{fs.rmSync(absolute,{recursive:true,force:true,maxRetries:2,retryDelay:250});}catch{}}
  }
}
run().catch(error=>{console.error(error);process.exitCode=1;});
