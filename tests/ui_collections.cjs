// Optional Chromium integration check: node tests/ui_collections.cjs
// Uses an isolated browser profile, synthetic data and the real UI assets.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const {spawn} = require('node:child_process');
const delay = ms => new Promise(resolve => setTimeout(resolve, ms));
const channel = {id:'abc1230001',name:'Archive',source:null,overrides:{},profile:{}};
const regionalChannel = {id:'abc1230005',name:'Regional',source:'https://www.youtube.com/@fixture',overrides:{},profile:{}};
const playlist = {id:'abc1230002',name:'Collection'};
let slowResolutions = false;
const state = {channels:[channel,regionalChannel],playlists:[playlist],counts:{},settings:{download_mode:'compact',quality:'720'}};
let videos = Array.from({length:65}, (_,i)=>({id:`item${String(i).padStart(7,'0')}`,title:`Video ${i}`,kind:'videos',is_new:i===0,channel_id:channel.id,state:'ready'}));
videos.push({id:'short000001',title:'Short fixture',kind:'shorts',channel_id:channel.id,state:'ready'},
  {id:'live0000001',title:'Live fixture',kind:'streams',channel_id:channel.id,state:'ready'});
const requests = [];
let previewPhase=false;
let pending = true;
const server = require('node:http').createServer((req,res)=>{
  (async()=>{
    const url = new URL(req.url,'http://localhost');
    const chunks=[];
    for await (const chunk of req) chunks.push(chunk);
    const data=chunks.length?JSON.parse(Buffer.concat(chunks)):null;
    requests.push({method:req.method,path:url.pathname,query:url.search,data,locale:req.headers['x-gridtube-locale']});
    const send=(type,body)=>res.writeHead(200,{'Content-Type':type,'Content-Length':Buffer.byteLength(body)}).end(body);
    const json=value=>send('application/json',JSON.stringify(value));
    if (url.pathname==='/') return send('text/html; charset=utf-8',fs.readFileSync('static/index.html','utf8').replace('</head>',"<script>if(localStorage.getItem('gridtube.ui-test.detect')!=='1')localStorage.setItem('gridtube.locale','pt-BR')</script></head>"));
    if (url.pathname==='/static/app.js') return send('text/javascript; charset=utf-8',fs.readFileSync('static/app.js'));
    if (url.pathname==='/static/style.css') return send('text/css',fs.readFileSync('static/style.css'));
    if (url.pathname==='/static/icon.svg') return send('image/svg+xml',fs.readFileSync('static/icon.svg'));
    if (url.pathname==='/favicon.ico') return send('image/x-icon',fs.readFileSync('static/favicon.ico'));
    if (url.pathname==='/fixtures/poster.svg') return send('image/svg+xml','<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360"><defs><linearGradient id="a"><stop stop-color="#163c51"/><stop offset="1" stop-color="#651f32"/></linearGradient></defs><path fill="url(#a)" d="M0 0h640v360H0z"/><text x="50" y="170" fill="white" font-family="sans-serif" font-size="44">Offline archive</text></svg>');
    if (url.pathname==='/api/settings'&&req.method==='PUT') {state.settings={...state.settings,...data};return json(state.settings);}
    if (url.pathname.endsWith('/watched')&&req.method==='POST') {
      const row=videos.find(v=>v.id===url.pathname.split('/')[3]);row.watched=data.watched;if(data.watched)row.is_new=false;return json({ok:true});
    }
    if (url.pathname.endsWith('/ignored')&&req.method==='POST') {
      videos.find(v=>v.id===url.pathname.split('/')[3]).ignored=data.ignored;return json({ok:true});
    }
    if (url.pathname.endsWith('/retry')&&req.method==='POST') {
      const row=videos.find(v=>v.id===url.pathname.split('/')[3]);row.state='queued';row.error=null;return json({ok:true});
    }
    if (url.pathname.startsWith('/api/downloads/')&&req.method==='DELETE') {
      videos=videos.filter(v=>v.id!==url.pathname.split('/')[3]);return json({cancelling:false});
    }
    if (url.pathname==='/api/videos/item0000099/tracks') return json({video:{id:'item0000099',title:'Test video',filename:'main.mp4',state:'ready',duration:60},jobs:[]});
    if (/^\/api\/videos\/[^/]+\/tracks$/.test(url.pathname)) {
      const row=videos.find(v=>v.id===url.pathname.split('/')[3]);
      return json({video:{...row,filename:'main.mp4',duration:60},jobs:[]});
    }
    if (url.pathname.endsWith('/opened')&&req.method==='POST') {
      videos.find(v=>v.id===url.pathname.split('/')[3]).is_new=false;return json({ok:true});
    }
    if (url.pathname==='/api/videos/item0000099/progress') return json({ok:true});
    if (url.pathname==='/api/history') return json({items:[],more:false,enabled:true});
    if (url.pathname==='/api/state') return json({...state,channels:state.channels.map(row=>row===regionalChannel?{...row,
      profile:{description:req.headers['x-gridtube-locale']==='pt-BR'?'Seja bem-vindo ao meu arquivo.':'Welcome to my archive.',locale_available:true}}:row)});
    if (url.pathname==='/api/videos') {
      const scope=url.searchParams.get('scope')||'';
      let rows=scope.startsWith('channel:')?videos.filter(v=>v.channel_id===scope.slice(8)):videos;
      rows=rows.filter(v=>Boolean(v.ignored)===(scope==='ignored'));
      if(scope==='watched')rows=rows.filter(v=>v.watched);
      if(previewPhase){
        const mode=url.searchParams.get('state');
        rows=rows.filter(v=>mode==='jobs'?v.state!=='ready':mode==='library'?true:v.state==='ready');
      }
      if(url.searchParams.has('kind')) rows=rows.filter(v=>v.kind===url.searchParams.get('kind'));
      const excluded=url.searchParams.getAll('exclude_kind');
      rows=rows.filter(v=>!excluded.includes(v.kind));
      for(const filter of url.searchParams.getAll('filter')) {
        rows=rows.filter(v=>filter==='unwatched'?!v.watched:filter==='new'?v.is_new:filter==='progress'?['queued','running','cancelling'].includes(v.state)||v.state==='ready'&&v.position>0&&!v.watched:filter==='today'?v.upload_date===url.searchParams.get('today'):true);
      }
      if(url.searchParams.get('sort')==='oldest')rows=[...rows].reverse();
      const start=(Number(url.searchParams.get('page')||1)-1)*60;
      return json({videos:rows.slice(start,start+60),total:rows.length});
    }
    if (req.method==='POST'&&url.pathname==='/api/resolutions') {
      if (slowResolutions) await delay(700);
      const id=new URL(data.url).searchParams.get('v');
      const offered={link0000001:[360,1080],cat00000002:[360,720,1080],wait0000001:[360,720]};
      return json({id,resolutions:offered[id]||[360,480,720]});
    }
    if (req.method==='POST'&&url.pathname==='/api/videos/resolution') {
      const rows=videos.filter(v=>data.all?v.error==='resolution_choice':data.ids.includes(v.id));
      rows.forEach(row=>{row.state='queued';row.error=null;});return json({changed:rows.length,skipped:0});
    }
    if (url.pathname==='/api/scans/playlists') return json({ok:true});
    if (url.pathname==='/api/scans') {
      const entries=['cat00000001','cat00000002'].map((id,i)=>({id,title:`Catalog ${i+1}`,kind:'videos',duration:60}));
      if (url.searchParams.has('ids')) return json({ids:entries.map(item=>item.id)});
      return json({state:'ready',name:'Regional',total:2,selectable:2,entries,playlists:[],playlists_state:'ready'});
    }
    if (req.method==='POST'&&url.pathname.endsWith('/queue')) return json({queued:data.selected.length,blocked:0});
    if (url.pathname.endsWith('/delete-preview')) return json({name:'Archive',ids:videos.map(v=>v.id),shared:1});
    if (url.pathname==='/api/videos/delete') {
      if (pending) {pending=false;return json({pending:true,removed:0});}
      videos=videos.filter(v=>!data.ids.includes(v.id));
      return json({pending:false,removed:data.ids.length});
    }
    if (req.method==='POST'&&url.pathname==='/api/channels') {
      const row={...data,id:'abc1230003',source:null,profile:{}};
      state.channels.push(row);return json({id:row.id});
    }
    if (req.method==='POST'&&url.pathname.endsWith('/move')) {
      videos.find(v=>url.pathname.includes(v.id)).channel_id=data.channel;return json({ok:true});
    }
    if (req.method==='POST'&&url.pathname==='/api/playlists') {
      const row={...data,id:'abc1230004'};
      state.playlists.push(row);return json({id:row.id});
    }
    if (req.method==='PUT'&&url.pathname==='/api/playlists/'+playlist.id) {
      Object.assign(playlist,data);return json({ok:true});
    }
    if (req.method==='DELETE'&&url.pathname==='/api/playlists/'+playlist.id) {
      state.playlists=state.playlists.filter(p=>p.id!==playlist.id);videos=[];
      return json({pending:false,removed:data.ids.length});
    }
    res.writeHead(404).end();
  })().catch(error=>{console.error(error);res.writeHead(500).end();});
});
async function until(check,reason) {
  for(let i=0;i<100;i++){try{const result=await check();if(result)return result;}catch{}await delay(100);}
  throw Error(reason);
}
async function run() {
  const temp=fs.mkdtempSync(path.join(os.tmpdir(),'gridtube-bulk-'));
  let browser,socket;
  try {
    const profile=path.join(temp,'chrome');fs.mkdirSync(profile);
    await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve));
    const url=`http://127.0.0.1:${server.address().port}/`;
    const chrome=process.env.GRIDTUBE_CHROME||(process.platform==='win32'?'C:/Program Files/Google/Chrome/Application/chrome.exe':'chromium');
    browser=spawn(chrome,['--headless','--disable-gpu','--no-first-run','--remote-debugging-port=0',`--user-data-dir=${profile}`,'--window-size=1280,850',url],{stdio:'ignore',windowsHide:true});
    browser.on('error',error=>{console.error(error.message);});
    const port=await until(()=>fs.readFileSync(path.join(profile,'DevToolsActivePort'),'utf8').split(/\r?\n/)[0],'No Chromium debugging port');
    const target=await until(async()=>(await fetch(`http://127.0.0.1:${port}/json/list`).then(r=>r.json())).find(p=>p.type==='page'&&p.url===url),'No test tab');
    socket=new WebSocket(target.webSocketDebuggerUrl);
    await new Promise((resolve,reject)=>{socket.onopen=resolve;socket.onerror=reject;});
    const calls=new Map();let serial=0;
    socket.onmessage=event=>{const message=JSON.parse(event.data),call=calls.get(message.id);if(message.method==='Runtime.exceptionThrown')console.error(message.params.exceptionDetails?.text,message.params.exceptionDetails?.exception?.description);if(call){calls.delete(message.id);message.error?call.reject(message.error):call.resolve(message.result);}};
    const cdp=(method,params={})=>new Promise((resolve,reject)=>{const id=++serial;calls.set(id,{resolve,reject});socket.send(JSON.stringify({id,method,params}));});
    await cdp('Runtime.enable');
    const evaluate=async expression=>{
      const result=await cdp('Runtime.evaluate',{expression,returnByValue:true});
      if(result.exceptionDetails) throw Error(JSON.stringify(result.exceptionDetails));
      return result.result.value;
    };
    const click=selector=>evaluate(`document.querySelector(${JSON.stringify(selector)}).click()`);
    await until(()=>evaluate('document.querySelectorAll("[data-select-video]").length===60'),'Cards unavailable');
    assert.equal(await evaluate('document.querySelector(".content-tabs [aria-pressed=true]").dataset.value'),'videos');
    assert.equal(await evaluate('document.querySelectorAll(".card .new-badge").length'),1);
    await click('[data-action=contentKind][data-value=shorts]');
    await until(()=>evaluate('document.querySelectorAll(".card").length===1&&document.querySelector(".card").dataset.videoId==="short000001"'),'Shorts filter unavailable');
    await click('.card [data-action=watch]');
    await until(()=>evaluate('Boolean(document.querySelector("#player"))'),'Short player unavailable');
    await click('[data-action=back]');
    await until(()=>evaluate('document.querySelector(".content-tabs [aria-pressed=true]")?.dataset.value==="shorts"'),'Shorts tab not restored after watching');
    await click('[data-action=contentKind][data-value=streams]');
    await until(()=>evaluate('document.querySelector(".card")?.dataset.videoId==="live0000001"'),'Live filter unavailable');
    await click('[data-value="channel:abc1230001"]');
    await until(()=>evaluate('document.querySelector(".content-tabs [aria-pressed=true]")?.dataset.value==="videos"'),'Channel did not default to videos');
    await click('[data-action=contentKind][data-value=shorts]');
    await until(()=>evaluate('document.querySelector(".card")?.dataset.videoId==="short000001"'),'Channel shorts unavailable');
    await click('[data-action=scope][data-value=""]');
    await until(()=>evaluate('document.querySelectorAll(".card").length===60'),'Library did not default to videos');
    await click('.card [data-action=watch][data-value=item0000000]');
    await until(()=>requests.some(r=>r.path==='/api/videos/item0000000/opened'),'Opening did not clear the badge');
    await click('[data-action=back]');
    await until(()=>evaluate('document.querySelectorAll(".card").length===60&&!document.querySelector(".new-badge")'),'New badge did not disappear after opening');
    await click('[data-action=settings]');
    const fieldHeights=await evaluate('[...document.querySelectorAll(".prefs-grid select,.prefs-grid input")].map(element=>element.getBoundingClientRect().height)');
    assert.ok(fieldHeights.length===11&&fieldHeights.every(height=>height===38),JSON.stringify(fieldHeights));
    assert.equal(await evaluate('Math.abs(document.querySelector("[name=pref_auto_subtitles]").getBoundingClientRect().top-document.querySelector("[name=pref_quality_fallback]").getBoundingClientRect().top)<1'),true);
    const settingsImage=await cdp('Page.captureScreenshot',{format:'png'});
    fs.writeFileSync(path.join(os.tmpdir(),'gridtube-settings-preview.png'),Buffer.from(settingsImage.data,'base64'));
    assert.equal(await evaluate('document.querySelector("[name=pref_lives]").closest("label").firstChild.textContent.trim()'),'Lives');
    assert.equal(await evaluate('document.querySelector("[name=pref_lives] option[value=exclude]").textContent'),'Não baixar Lives');
    assert.equal(await evaluate('document.querySelector("[name=pref_lives] option[value=only]").textContent'),'Somente Lives');
    assert.equal(await evaluate('document.querySelector("[name=pref_shorts] option[value=exclude]").textContent'),'Não baixar Shorts');
    assert.equal(await evaluate('document.querySelector("#settings-downloads").textContent.includes("Desativar não exclui arquivos já baixados")'),true);
    await click('[data-action=settingsTab][data-value=interface]');
    await evaluate('document.querySelector("[name=hideShorts]").checked=true;document.querySelector("[name=hideLives]").checked=true;document.querySelector("#settings-interface button[type=submit]").click()');
    await until(()=>evaluate('!document.querySelector("dialog").open&&document.querySelectorAll(".content-tabs button").length===1'),'Hide controls did not remove tabs');
    await cdp('Page.reload',{ignoreCache:true});
    await until(()=>evaluate('document.querySelectorAll(".card").length===60&&document.querySelectorAll(".content-tabs button").length===1'),'Visibility settings did not persist');
    await click('[data-action=scope][data-value=inbox]');
    await until(()=>evaluate('!document.querySelector(".hero")&&document.querySelectorAll(".content-tabs button").length===1&&document.querySelectorAll(".card").length===60'),'Unfiled tabs/visibility unavailable');
    assert.equal(await evaluate('[...document.querySelectorAll(".card")].every(row=>row.dataset.videoId.startsWith("item"))'),true);
    await click('[data-action=settings]');
    await click('[data-action=settingsTab][data-value=interface]');
    await evaluate('document.querySelector("[name=hideShorts]").checked=false;document.querySelector("#settings-interface button[type=submit]").click()');
    await until(()=>evaluate('!document.querySelector("dialog").open'),'Visibility save did not finish');
    await click('[data-action=scope][data-value=""]');
    await until(()=>evaluate('document.querySelectorAll(".content-tabs button").length===2'),'Independent visibility controls failed');
    await click('[data-action=settings]');
    await click('[data-action=settingsTab][data-value=interface]');
    await evaluate('document.querySelector("[name=hideLives]").checked=false;document.querySelector("#settings-interface button[type=submit]").click()');
    await until(()=>evaluate('!document.querySelector("dialog").open&&document.querySelectorAll(".content-tabs button").length===3'),'Tabs were not restored');
    await click('[data-action=scope][data-value=inbox]');
    await until(()=>evaluate('document.querySelectorAll(".content-tabs button").length===3'),'Unfiled content tabs unavailable');
    await click('[data-action=contentKind][data-value=shorts]');
    await until(()=>evaluate('document.querySelector(".card")?.dataset.videoId==="short000001"'),'Unfiled Shorts unavailable');
    await click('[data-action=contentKind][data-value=streams]');
    await until(()=>evaluate('document.querySelector(".card")?.dataset.videoId==="live0000001"'),'Unfiled live streams unavailable');
    await click('[data-action=scope][data-value=""]');
    await until(()=>evaluate('document.querySelectorAll(".card").length===60'),'Default videos not restored after Unfiled');
    assert.equal(await evaluate('document.querySelector(".selection-toolbar").hidden'),true);
    assert.equal(await evaluate('[...document.querySelectorAll(".video-select")].every(label=>getComputedStyle(label).display==="none")'),true);
    await click('[data-action=settings]');
    assert.equal(await evaluate('document.querySelector("[name=pref_quality]").closest("label").firstChild.textContent.trim()'),'Resolução máxima');
    await evaluate('document.querySelector("[name=pref_download_mode]").value="original"');
    assert.equal(await evaluate('document.querySelector("[name=pref_quality]").value'),'720');
    assert.equal(await evaluate('document.querySelector("#settings-downloads").textContent.includes("O limite de resolução vale para os dois modos")'),true);
    await click('[data-action=close]');
    await click('[data-value=downloads]');
    await until(()=>evaluate('Boolean(document.querySelector(".job [data-action=selectionMenu]"))'),'Download selection menu unavailable');
    await click('.job [data-action=selectionMenu]');
    await click('#video-context-menu [data-action=selectVideo]');
    assert.equal(await evaluate('document.querySelector(".selection-toolbar").hidden'),false);
    await click('[data-action=clearSelection]');
    assert.equal(await evaluate('document.querySelector(".selection-toolbar").hidden'),true);
    await click('[data-value="channel:abc1230001"]');
    await until(()=>evaluate('Boolean(document.querySelector("[data-action=edit]"))'),'Channel actions unavailable');
    assert.equal(await evaluate('Boolean(document.querySelector("#library [data-action=deleteChannel]"))'),false);
    await click('[data-action=edit]');
    assert.equal(await evaluate('document.querySelector("[name=pref_download_mode]").selectedOptions[0].textContent.includes("Compacto")'),true);
    await evaluate('document.querySelector("[name=pref_quality]").value="1080";document.querySelector("[name=pref_quality]").dispatchEvent(new Event("change",{bubbles:true}))');
    assert.equal(await evaluate('document.querySelector("[name=pref_download_mode]").value'),'');
    await evaluate('document.querySelector("#simple [name=name]").value=""');
    await click('dialog [data-action=deleteChannel]');
    await until(()=>evaluate('Boolean(document.querySelector("#remove-bulk"))'),'Deletion preview unavailable');
    assert.equal(await evaluate('document.querySelector("#remove-bulk").textContent.includes("67")'),true);
    assert.equal(await evaluate('document.querySelector("#remove-bulk").textContent.includes("outras playlists")'),true);
    assert.equal(await evaluate('getComputedStyle(document.querySelector("#remove-bulk [value=disk]")).backgroundColor'),'rgb(174, 28, 50)');
    await click('[data-action=close]');
    const point=await evaluate('(()=>{const box=document.querySelector("[data-video-id=item0000000] .visual").getBoundingClientRect();return {x:box.left+30,y:box.top+30}})()');
    await cdp('Input.dispatchMouseEvent',{type:'mousePressed',button:'right',buttons:2,clickCount:1,...point});
    await cdp('Input.dispatchMouseEvent',{type:'mouseReleased',button:'right',buttons:0,clickCount:1,...point});
    await until(()=>evaluate('Boolean(document.querySelector("#video-context-menu [data-action=selectVideo]"))'),'Right-click menu unavailable');
    assert.equal(await evaluate('location.pathname'),'/');
    await cdp('Input.dispatchKeyEvent',{type:'keyDown',key:'Escape',code:'Escape',windowsVirtualKeyCode:27});
    await cdp('Input.dispatchKeyEvent',{type:'keyUp',key:'Escape',code:'Escape',windowsVirtualKeyCode:27});
    assert.equal(await evaluate('Boolean(document.querySelector("#video-context-menu"))'),false);
    assert.equal(await evaluate('document.activeElement.dataset.action'),'organize');
    await evaluate('document.querySelector("[data-video-id=item0000000]").dispatchEvent(new MouseEvent("contextmenu",{bubbles:true,clientX:innerWidth-1,clientY:innerHeight-1}))');
    const menuBounds=await evaluate('(()=>{const menu=document.querySelector("#video-context-menu"),box=menu.getBoundingClientRect();return {right:box.right,bottom:box.bottom,width:box.width,height:box.height,innerWidth,innerHeight,left:menu.style.left,top:menu.style.top}})()');
    assert.ok(menuBounds.right<=menuBounds.innerWidth&&menuBounds.bottom<=menuBounds.innerHeight,JSON.stringify(menuBounds));
    await click('#video-context-menu [data-action=selectVideo]');
    assert.equal(await evaluate('document.querySelector(".selection-toolbar").hidden'),false);
    assert.equal(await evaluate('[...document.querySelectorAll(".video-select")].every(label=>getComputedStyle(label).display!=="none")'),true);
    await click('[data-select-video=item0000000]');
    assert.equal(await evaluate('document.querySelector(".selection-toolbar").hidden'),true);
    assert.equal(await evaluate('[...document.querySelectorAll(".video-select")].every(label=>label.hidden)'),true);
    await click('[data-action=organize][data-value=item0000000]');
    await click('dialog [data-action=selectVideo]');
    assert.equal(await evaluate('document.querySelector("dialog").open'),false);
    assert.equal(await evaluate('document.querySelector("#selected-count").textContent.startsWith("1 ")'),true);
    await evaluate('document.querySelector("[data-select-video=item0000002]").dispatchEvent(new MouseEvent("click",{bubbles:true,shiftKey:true}))');
    assert.equal(await evaluate('document.querySelectorAll("[data-select-video]:checked").length'),3);
    await click('[data-action=page][data-value="2"]');
    await until(()=>evaluate('document.querySelectorAll("[data-select-video]").length===5'),'Second page unavailable');
    await click('#select-page');
    assert.equal(await evaluate('document.querySelector("#selected-count").textContent.startsWith("8 ")'),true);
    await click('[data-action=deleteSelected]');
    await click('#remove-bulk [value=disk]');
    await until(()=>evaluate('!document.querySelector("dialog").open'),'Bulk deletion did not finish');
    const deletions=requests.filter(r=>r.path==='/api/videos/delete');
    assert.equal(deletions.length,2);assert.equal(deletions[1].data.ids.length,8);assert.equal(deletions[1].data.disk,true);
    await click('[data-action=organize]');
    assert.equal(await evaluate('document.querySelector("dialog").classList.contains("organize-dialog")'),true);
    assert.equal(await evaluate('document.querySelector("dialog").getBoundingClientRect().width<=460&&document.querySelector("dialog").getBoundingClientRect().height<500'),true);
    const organizeImage=await cdp('Page.captureScreenshot',{format:'png'});
    fs.writeFileSync(path.join(os.tmpdir(),'gridtube-organize-preview.png'),Buffer.from(organizeImage.data,'base64'));
    assert.equal(await evaluate('Boolean(document.querySelector("#new-channel,#new-playlist"))'),false);
    await evaluate('const channelSelect=document.querySelector("#move select");channelSelect.value="__new__";channelSelect.dispatchEvent(new Event("change"))');
    assert.equal(await evaluate('Boolean(document.querySelector("dialog [data-action=deleteChannel]"))'),false);
    await evaluate('document.querySelector("#simple [name=name]").value="New channel";document.querySelector("#simple button[type=submit]").click()');
    await until(()=>evaluate('!document.querySelector("dialog").open'),'Create and move did not finish');
    assert.equal(requests.filter(r=>r.path.endsWith('/move')).at(-1).data.channel,'abc1230003');
    await click('[data-action=organize]');
    await evaluate('const playlistSelect=document.querySelector("#add-to select");playlistSelect.value="__new__";playlistSelect.dispatchEvent(new Event("change"))');
    await evaluate('document.querySelector("#simple [name=playlistName]").value="New playlist";document.querySelector("#simple button[type=submit]").click()');
    await until(()=>evaluate('!document.querySelector("dialog").open'),'Create and add did not finish');
    assert.ok(requests.find(r=>r.path==='/api/playlists'&&r.method==='POST').data.video);
    await click('[data-value="playlist:abc1230002"]');
    await until(()=>evaluate('Boolean(document.querySelector("[data-action=deletePlaylist]"))'),'Playlist actions unavailable');
    await click('[data-action=editPlaylist]');
    assert.equal(await evaluate('document.querySelector("#simple [name=playlistName]")?.value'),'Collection');
    await evaluate('document.querySelector("#simple [name=playlistName]").value="Renamed collection";document.querySelector("#simple [name=playlistTags]").value="study, science";document.querySelector("#simple [name=playlistDescription]").value="A focused collection";document.querySelector("#simple button[type=submit]").click()');
    await until(()=>evaluate('!document.querySelector("dialog").open'),'Playlist rename did not finish');
    const playlistUpdate=requests.find(r=>r.path==='/api/playlists/abc1230002'&&r.method==='PUT'&&r.data.name==='Renamed collection');
    assert.deepEqual(playlistUpdate.data.tags,['study','science']);
    assert.equal(playlistUpdate.data.description,'A focused collection');
    await until(()=>evaluate('Boolean(document.querySelector("#collection-tag-filter"))'),'Tag filter unavailable');
    await evaluate('(()=>{const tagFilter=document.querySelector("#collection-tag-filter");tagFilter.value="p:study";tagFilter.dispatchEvent(new Event("change",{bubbles:true}))})()');
    await until(()=>evaluate('document.querySelector("#collection-tag-filter")?.value==="p:study"'),'Playlist tag filter unavailable');
    assert.ok(requests.some(r=>r.path==='/api/videos'&&new URLSearchParams(r.query).get('playlist_tag')==='study'));
    await until(()=>evaluate('Boolean(document.querySelector("#collection-tag-filter"))'),'Tag filter unavailable');
    await evaluate('(()=>{const tagFilter=document.querySelector("#collection-tag-filter");tagFilter.value="";tagFilter.dispatchEvent(new Event("change",{bubbles:true}))})()');
    assert.equal(await evaluate('document.querySelectorAll(".content-tabs button").length'),3);
    await click('[data-action=contentKind][data-value=shorts]');
    await until(()=>evaluate('document.querySelectorAll(".card").length===1&&document.querySelector(".card").dataset.videoId==="short000001"'),'Playlist Shorts unavailable');
    await click('[data-action=contentKind][data-value=streams]');
    await until(()=>evaluate('document.querySelector(".card")?.dataset.videoId==="live0000001"'),'Playlist lives unavailable');
    await click('[data-action=contentKind][data-value=videos]');
    await until(()=>evaluate('document.querySelectorAll(".card").length>1'),'Playlist videos unavailable');
    await cdp('Emulation.setDeviceMetricsOverride',{width:390,height:844,deviceScaleFactor:1,mobile:true});
    assert.equal(await evaluate('document.querySelector(".selection-toolbar").hidden'),true);
    await click('[data-action=organize]');
    await click('dialog [data-action=selectVideo]');
    assert.equal(await evaluate('document.querySelector(".selection-toolbar").hidden'),false);
    await click('[data-action=clearSelection]');
    assert.equal(await evaluate('document.querySelector(".selection-toolbar").hidden'),true);
    assert.equal(await evaluate('document.documentElement.scrollWidth<=innerWidth'),true);
    await click('[data-action=deletePlaylist]');
    await until(()=>evaluate('Boolean(document.querySelector("#remove-bulk"))'),'Playlist preview unavailable');
    assert.equal(await evaluate('document.querySelector("dialog").getBoundingClientRect().right<=innerWidth'),true);
    const screenshot=await cdp('Page.captureScreenshot',{format:'png'});
    const screenshotPath=path.join(os.tmpdir(),'gridtube-bulk-mobile.png');
    fs.writeFileSync(screenshotPath,Buffer.from(screenshot.data,'base64'));
    await click('#remove-bulk [value=keep]');
    await until(()=>evaluate('!document.querySelector("dialog").open'),'Playlist deletion did not finish');
    assert.equal(requests.find(r=>r.method==='DELETE'&&r.path==='/api/playlists/'+playlist.id).data.disk,false);
    await click('[data-value="channel:abc1230005"]');
    await until(()=>evaluate('document.querySelector(".channel-description")?.textContent.includes("Seja bem-vindo")'),'PT-BR channel bio unavailable');
    const controlSizes=await evaluate('[...document.querySelectorAll(".channel-actions button,.content-tabs button,.feed-filters button,.library-order")].map(element=>({height:element.getBoundingClientRect().height,radius:getComputedStyle(element).borderRadius}))');
    assert.ok(controlSizes.length>6&&controlSizes.every(value=>value.height===30&&value.radius==='999px'),JSON.stringify(controlSizes));
    assert.equal(await evaluate('[...document.querySelectorAll(".channel-actions svg")].every(icon=>icon.getBoundingClientRect().width===14&&icon.getBoundingClientRect().height===14)'),true);
    assert.equal(await evaluate('Math.abs(document.querySelector(".content-tabs").getBoundingClientRect().top-document.querySelector("#library-order").getBoundingClientRect().top)<1'),true,
      await evaluate('JSON.stringify([innerWidth,...[".library-filters",".content-tabs","#library-order",".feed-filters"].map(s=>{const b=document.querySelector(s).getBoundingClientRect();return [s,b.left,b.top,b.width,b.height]})])'));
    const controlsScreenshot=await cdp('Page.captureScreenshot',{format:'png'});
    fs.writeFileSync(path.join(os.tmpdir(),'gridtube-controls-preview.png'),Buffer.from(controlsScreenshot.data,'base64'));
    await evaluate('document.querySelector("#language").value="en";document.querySelector("#language").dispatchEvent(new Event("change"))');
    await until(()=>evaluate('document.querySelector(".channel-description")?.textContent.includes("Welcome")'),'English channel bio unavailable');
    assert.ok(requests.some(r=>r.path==='/api/state'&&r.locale?.startsWith('en-')));
    await click('[data-action=edit]');
    assert.equal(await evaluate('document.querySelector("[name=pref_quality]").closest("label").firstChild.textContent.trim()'),'Maximum resolution');
    await click('[data-action=close]');
    await evaluate('document.querySelector("#language").value="pt-BR";document.querySelector("#language").dispatchEvent(new Event("change"))');
    await until(()=>evaluate('document.querySelector(".channel-description")?.textContent.includes("Seja bem-vindo")'),'PT-BR bio not restored after switching back');
    assert.equal(await evaluate('Boolean(document.querySelector("#library [data-action=deleteChannel]"))'),false);
    await click('[data-action=edit]');
    assert.equal(await evaluate('Boolean(document.querySelector("dialog [data-action=deleteChannel]"))'),true);
    await cdp('Page.enable');
    await cdp('Page.addScriptToEvaluateOnNewDocument',{source:"Object.defineProperty(navigator,'languages',{get:()=>['en-GB']});Object.defineProperty(navigator,'language',{get:()=> 'en-GB'})"});
    await evaluate("localStorage.setItem('gridtube.ui-test.detect','1');localStorage.removeItem('gridtube.locale');localStorage.removeItem('untube.locale')");
    await cdp('Page.reload',{ignoreCache:true});
    await until(()=>evaluate('document.documentElement.lang==="en"&&document.querySelector("#language")?.value==="en"'),'Browser language was not selected on first visit');
    await until(()=>requests.filter(r=>r.path==='/api/state').at(-1)?.locale==='en-GB','Browser region not sent to the server');
    await evaluate('window.gridtubeHomeMarker="same document"');
    await click('.mobile-brand');
    await until(()=>evaluate('Boolean(document.querySelector(".hero"))&&!document.querySelector(".channel-page")'),'Brand did not return to the library');
    assert.equal(await evaluate('window.gridtubeHomeMarker'),'same document');
    assert.equal(await evaluate('document.querySelector(".content-tabs").getBoundingClientRect().right<=innerWidth'),true);
    await click('.mobile-brand');
    await until(()=>evaluate('window.gridtubeHomeMarker===undefined&&Boolean(document.querySelector(".hero"))'),'Brand did not reload the library page');
    assert.equal(await evaluate('document.querySelector(".mobile-brand .mark").getAttribute("src")'),'/static/icon.svg');
    await until(()=>evaluate('document.querySelector(".mobile-brand .mark").naturalWidth>0'),'New icon did not load');
    assert.equal(await evaluate('document.querySelector("link[rel=icon]").getAttribute("href")'),'/favicon.ico?v=red-grid');
    await cdp('Emulation.setDeviceMetricsOverride',{width:1280,height:850,deviceScaleFactor:1,mobile:false});
    await evaluate('history.pushState({watchFromApp:true},"","/watch/item0000099");dispatchEvent(new PopStateEvent("popstate"))');
    await until(()=>evaluate('Boolean(document.querySelector("#player"))'),'Watch route unavailable');
    await click('.brand');
    await until(()=>evaluate('location.pathname==="/"&&Boolean(document.querySelector(".hero"))&&!document.querySelector("#player")'),'Desktop brand did not leave the watch route');
    const brandImage=await cdp('Page.captureScreenshot',{format:'png',clip:{x:0,y:0,width:235,height:100,scale:1}});
    fs.writeFileSync(path.join(os.tmpdir(),'gridtube-brand-preview.png'),Buffer.from(brandImage.data,'base64'));
    const ico=fs.readFileSync('static/favicon.ico');
    assert.equal(ico.readUInt16LE(2),1);assert.equal(ico.readUInt16LE(4),6);
    for(let index=0;index<6;index++){
      const entry=6+index*16,size=ico[entry]||256,length=ico.readUInt32LE(entry+8),offset=ico.readUInt32LE(entry+12);
      assert.ok(offset+length<=ico.length);assert.equal(ico.readUInt32BE(offset+16),size);assert.equal(ico.readUInt32BE(offset+20),size);
    }
    previewPhase=true;
    const today=new Date(),day=`${today.getFullYear()}${String(today.getMonth()+1).padStart(2,'0')}${String(today.getDate()).padStart(2,'0')}`;
    const base={kind:'videos',channel_id:channel.id,upload_date:day,duration:120,preview_thumbnail:'/fixtures/poster.svg'};
    videos=[{...base,id:'ready000001',title:'Saved video',state:'ready',quality_unavailable:480,quality_saved:360},
      {...base,id:'queue000001',title:'Waiting video',state:'queued'},
      {...base,id:'run00000001',title:'Downloading video',state:'running',progress_phase:'video',percent:16},
      {...base,id:'fail0000001',title:'Failed video',state:'failed',error:'lives_disabled'}];
    await click('[data-action=scope][data-value="channel:abc1230001"]');
    await until(()=>evaluate('document.querySelectorAll(".pending-card").length===3'),'Channel did not index pending cards');
    assert.equal(await evaluate('Math.abs(document.querySelector(".content-tabs").getBoundingClientRect().top-document.querySelector(".feed-filters").getBoundingClientRect().top)<1&&Math.abs(document.querySelector(".content-tabs").getBoundingClientRect().top-document.querySelector("#library-order").getBoundingClientRect().top)<1'),true);
    assert.equal(await evaluate('document.querySelector(".pending-card.running").textContent.includes("16%")'),true);
    assert.equal(await evaluate('Boolean(document.querySelector(".pending-card.failed [data-action=retry]"))'),true);
    assert.equal(await evaluate('document.querySelector(".pending-card [data-action=cancelDownload]").classList.contains("danger")'),true);
    assert.equal(await evaluate('document.querySelector(".feed-filters [data-value=all]").getAttribute("aria-pressed")'),'true');
    assert.equal(await evaluate('document.querySelectorAll(".pending-card [data-action=watch]").length'),0);
    await until(()=>evaluate('[...document.querySelectorAll(".pending-card img")].every(img=>img.complete&&img.naturalWidth>0)'),'Pending thumbnails unavailable');
    const qualityBadge=await evaluate('(()=>{const badge=document.querySelector("[data-video-id=ready000001] .quality-badge");return badge&&{text:badge.textContent,label:badge.getAttribute("aria-label"),height:badge.getBoundingClientRect().height}})()');
    assert.deepEqual({text:qualityBadge?.text,label:qualityBadge?.label},{text:'360p · 480p ✕',label:'480p unavailable on YouTube; saved in 360p.'});
    assert.ok(qualityBadge.height<=22,'Quality warning badge should stay compact');
    assert.equal(await evaluate('document.querySelectorAll(".quality-badge").length'),1,'Only the capped video should carry the quality warning');
    const cardScreenshot=await cdp('Page.captureScreenshot',{format:'png'});
    fs.writeFileSync(path.join(os.tmpdir(),'gridtube-download-cards.png'),Buffer.from(cardScreenshot.data,'base64'));
    await click('[data-video-id=ready000001] [data-action=organize]');
    await click('dialog [data-action=markWatched]');
    await until(()=>evaluate('Boolean(document.querySelector(".watched-badge"))'),'Manual watched marking unavailable');
    await click('[data-action=libraryFilter][data-value=unwatched]');
    await until(()=>evaluate('document.querySelectorAll(".card").length===3'),'Unwatched filter did not hide watched');
    await click('[data-action=libraryFilter][data-value=progress]');
    await until(()=>evaluate('document.querySelectorAll(".card").length===2'),'Combined filters did not narrow results');
    assert.equal(await evaluate('document.querySelectorAll(".feed-filters button[aria-pressed=true]").length'),2);
    await click('[data-action=libraryFilter][data-value=all]');
    await until(()=>evaluate('document.querySelectorAll(".card").length===4'),'All filter did not restore videos');
    await evaluate('document.querySelector("#library-order").value="oldest";document.querySelector("#library-order").dispatchEvent(new Event("change"))');
    await until(()=>evaluate('document.querySelector(".card")?.dataset.videoId==="fail0000001"'),'Oldest order unavailable');
    await cdp('Page.reload',{ignoreCache:true});
    await until(()=>evaluate('document.querySelector("#library-order")?.value==="oldest"&&document.querySelectorAll(".pending-card").length===3'),'Order preference did not persist');
    await click('[data-action=scope][data-value=watched]');
    await until(()=>evaluate('document.querySelector(".content-tabs [aria-pressed=true]")?.dataset.value==="history"&&Boolean(document.querySelector(".history-paused,.empty"))===true&&document.querySelectorAll(".card").length===0'),'History tab unavailable');
    await click('[data-action=contentKind][data-value=videos]');
    await until(()=>evaluate('document.querySelectorAll(".card").length===1&&document.querySelector(".card").dataset.videoId==="ready000001"'),'Watched sidebar unavailable');
    await click('[data-action=organize]');await click('dialog [data-action=ignoreVideo]');
    await until(()=>evaluate('!document.querySelector(".card")'),'Ignored video remained in watched');
    await click('[data-action=scope][data-value=ignored]');
    await until(()=>evaluate('document.querySelector(".card")?.dataset.videoId==="ready000001"'),'Ignored sidebar unavailable');
    assert.equal(await evaluate('Boolean(document.querySelector("#navigation [data-value=continue]"))'),false);
    await click('[data-action=organize]');await click('dialog [data-action=ignoreVideo]');
    await until(()=>evaluate('!document.querySelector(".card")'),'Return to library did not clear ignored');
    await click('[data-action=scope][data-value="channel:abc1230001"]');
    await until(()=>evaluate('document.querySelectorAll(".card").length===4'),'Unignored video did not return');
    await click('[data-action=cancelDownload][data-value=queue000001]');
    await until(()=>evaluate('!document.querySelector("[data-video-id=queue000001]")'),'Queue cancel did not update channel');
    await click('[data-action=retry][data-value=fail0000001]');
    await until(()=>evaluate('document.querySelector("[data-video-id=fail0000001]").classList.contains("queued")'),'Retry did not update channel');
    await click('[data-action=scope][data-value=downloads]');
    await until(()=>evaluate('document.querySelectorAll(".job").length===2'),'Downloads did not mirror channel jobs');
    assert.equal(await evaluate('document.querySelector("#library").textContent.includes("16%")'),true);
    await click('[data-action=settings]');
    assert.equal(await evaluate('document.querySelector("[name=pref_max_duration]").placeholder'),'No limit');
    assert.equal(await evaluate('document.querySelector("[name=pref_auto_delete_days]").placeholder'),'Never');
    assert.equal(await evaluate('document.querySelector("[name=pref_new_badge_days]").placeholder'),'Until the video is opened');
    await evaluate('document.querySelector("[name=pref_max_duration]").value=12;document.querySelector("[name=pref_auto_delete_days]").value=7;document.querySelector("[name=pref_new_badge_days]").value=3;document.querySelector("#settings-downloads button[type=submit]").click()');
    await until(()=>evaluate('!document.querySelector("dialog").open'),'Numeric preferences did not save');
    const preferences=requests.filter(r=>r.path==='/api/settings').at(-1).data;
    assert.deepEqual([preferences.max_duration,preferences.auto_delete_days,preferences.new_badge_days],[12,7,3]);
    await cdp('Emulation.setDeviceMetricsOverride',{width:390,height:844,deviceScaleFactor:1,mobile:true});
    await click('[data-action=scope][data-value="channel:abc1230001"]');
    await until(()=>evaluate('Boolean(document.querySelector(".feed-filters"))'),'Mobile filters unavailable');
    assert.equal(await evaluate('Math.abs(document.querySelector(".content-tabs").getBoundingClientRect().top-document.querySelector("#library-order").getBoundingClientRect().top)<1'),true,
      await evaluate('JSON.stringify([innerWidth,...[".library-filters",".content-tabs","#library-order",".feed-filters"].map(s=>{const b=document.querySelector(s).getBoundingClientRect();return [s,b.left,b.top,b.width,b.height]})])'));
    assert.equal(await evaluate('document.documentElement.scrollWidth<=innerWidth'),true);
    await cdp('Emulation.setDeviceMetricsOverride',{width:1280,height:850,deviceScaleFactor:1,mobile:false});
    videos=[{...base,id:'wait0000001',title:'Needs a resolution',state:'failed',error:'resolution_choice',requested_quality:'480',offered_resolutions:[360,720]},
      {...base,id:'wait0000002',title:'Also waiting',state:'failed',error:'resolution_choice',requested_quality:'480',offered_resolutions:[144,360,1080]}];
    const options=selector=>evaluate(`[...document.querySelector(${JSON.stringify(selector)}).options].map(option=>option.value)`);
    const resolutionReady=()=>until(()=>evaluate('document.querySelector("dialog [name=quality]")?.disabled===false'),'Resolution choices unavailable');
    await click('[data-action=scope][data-value=downloads]');
    await until(()=>evaluate('document.querySelectorAll(".job.awaiting").length===2'),'Waiting videos were not marked');
    assert.equal(await evaluate('document.querySelector("[data-video-id=wait0000001]").textContent.includes("480p is not offered for this video. Available: 360p, 720p.")'),true);
    assert.equal(await evaluate('Boolean(document.querySelector("[data-video-id=wait0000001] [data-action=retry]"))'),false);
    await click('[data-video-id=wait0000001] [data-action=chooseResolution]');await resolutionReady();
    assert.deepEqual(await options('dialog [name=quality]'),['360','720','best']);
    assert.equal(await evaluate('document.querySelector("dialog [name=quality]").value'),'360');
    await click('dialog [data-action=close]');
    await click('[data-action=chooseForAll]');await resolutionReady();
    assert.deepEqual(await options('dialog [name=quality]'),['below','above','360','best']);
    await click('dialog [type=submit]');
    await until(()=>evaluate('!document.querySelector("dialog").open&&!document.querySelector(".job.awaiting")'),'Bulk choice did not requeue');
    assert.deepEqual(requests.filter(r=>r.path==='/api/videos/resolution').at(-1).data,{all:true,quality:'below'});

    await click('[data-action=link]');
    await evaluate('const url=document.querySelector("dialog [name=url]");url.value="https://www.youtube.com/watch?v=link0000001";url.dispatchEvent(new Event("input",{bubbles:true}))');
    await until(()=>evaluate('document.querySelector("dialog .resolution-warning")?.hidden===false'),'Link dialog did not warn');
    const linkBlocked=()=>evaluate('document.querySelector("dialog [type=submit]").disabled');
    assert.deepEqual(await options('dialog [name=pref_quality]'),['choose','360','1080','best']);
    assert.equal(await evaluate('document.querySelector("dialog .resolution-warning").textContent'),
      '720p is not offered for this video. Choose an available resolution to enable the download.');
    assert.equal(await linkBlocked(),true,'A link without the default resolution must wait for a choice');
    await evaluate('const quality=document.querySelector("dialog [name=pref_quality]");quality.value="1080";quality.dispatchEvent(new Event("change",{bubbles:true}))');
    assert.equal(await evaluate('document.querySelector("dialog .resolution-warning").hidden'),true);
    assert.equal(await linkBlocked(),false);
    await click('dialog [data-action=close]');

    regionalChannel.overrides={quality:'480'};
    await cdp('Page.reload',{ignoreCache:true});
    await until(()=>evaluate('Boolean(document.querySelector("[data-action=scope][data-value=\'channel:abc1230005\']"))'),'Reload lost the sidebar');
    await click('[data-action=scope][data-value="channel:abc1230005"]');
    await until(()=>evaluate('Boolean(document.querySelector("[data-action=browse]"))'),'Channel browse unavailable');
    await click('[data-action=browse]');
    await until(()=>evaluate('document.querySelectorAll(".catalog-item input").length===2'),'Catalog entries unavailable');
    assert.equal(await evaluate('document.querySelector("#catalog-resolution").hidden'),true);
    slowResolutions = true;
    await evaluate('document.querySelectorAll(".catalog-item input").forEach(box=>box.click())');
    await until(()=>evaluate('document.querySelector("#catalog-progress")?.hidden===false'),'No progress bar while videos are checked');
    assert.equal(await evaluate('document.querySelector("#catalog-quality-pick").hidden'),true,'The picker must stay hidden while checking');
    assert.match(await evaluate('document.querySelector("#catalog-resolution .resolution-status").textContent'),/Checking resolutions/);
    const checkingShot=await cdp('Page.captureScreenshot',{format:'png'});
    fs.writeFileSync(path.join(os.tmpdir(),'gridtube-channel-checking.png'),Buffer.from(checkingShot.data,'base64'));
    slowResolutions = false;
    await until(()=>evaluate('document.querySelector("#catalog-resolution .resolution-warning").hidden===false&&document.querySelector("#catalog-resolution .resolution-status").hidden'),'Channel selection did not warn');
    assert.equal(await evaluate('document.querySelector("#catalog-resolution .resolution-warning").textContent'),
      '1 of 2 selected videos lack 480p. Choose an available resolution to enable the download.');
    const catalogBlocked=()=>evaluate('document.querySelector("#catalog-submit").disabled');
    const toggleSecond=()=>evaluate('document.querySelectorAll(".catalog-item input")[1].click()');
    assert.deepEqual(await options('#catalog-quality'),['choose','360','720','best']);
    assert.equal(await evaluate('document.querySelector("#catalog-resolution").hidden||document.querySelector("#catalog-quality-pick").hidden'),false,'The picker appears when a choice is needed');
    assert.equal(await evaluate('document.querySelector("#catalog-progress").hidden'),true,'The progress bar disappears once checked');
    assert.equal(await catalogBlocked(),true,'The download must wait for an available resolution');
    await toggleSecond();
    assert.deepEqual(await options('#catalog-quality'),['','360','480','720','best']);
    assert.equal(await catalogBlocked(),false,'A selection that has the default can download it');
    assert.equal(await evaluate('document.querySelector("#catalog-resolution").hidden'),true,'No picker is needed when the default works');
    await toggleSecond();
    assert.equal(await catalogBlocked(),true);
    await cdp('Emulation.setDeviceMetricsOverride',{width:390,height:844,deviceScaleFactor:1,mobile:true});
    assert.equal(await evaluate('(()=>{const box=document.querySelector("dialog").getBoundingClientRect(),submit=document.querySelector("#catalog-submit").getBoundingClientRect();return document.querySelector("dialog").scrollWidth<=Math.ceil(box.width)&&submit.bottom<=innerHeight&&submit.right<=innerWidth})()'),true,'Channel warning should fit a phone');
    const warningShot=await cdp('Page.captureScreenshot',{format:'png'});
    fs.writeFileSync(path.join(os.tmpdir(),'gridtube-channel-warning.png'),Buffer.from(warningShot.data,'base64'));
    await evaluate('const pick=document.querySelector("#catalog-quality");pick.value="360";pick.dispatchEvent(new Event("change",{bubbles:true}))');
    assert.equal(await evaluate('document.querySelector("#catalog-resolution .resolution-warning").hidden'),true);
    assert.equal(await catalogBlocked(),false);
    await click('#catalog-submit');
    await until(()=>evaluate('!document.querySelector("dialog").open'),'Channel selection did not queue');
    assert.deepEqual(requests.filter(r=>r.path.endsWith('/queue')).at(-1).data,{selected:['cat00000001','cat00000002'],capture_overrides:{quality:'360'}});
    console.log('Chromium verified: pending channel cards/progress/retry/cancel, combined filters, saved sorting, numeric settings, watched/ignored workflows, tabs, visibility, localization, collections, resolution choices and mobile layout.');
    console.log('Screenshot:',screenshotPath);
  } finally {
    socket?.close();
    if(browser&&browser.exitCode===null){const done=new Promise(resolve=>browser.once('exit',resolve));browser.kill();await Promise.race([done,delay(2000)]);}
    server.closeAllConnections();server.close();
    const absolute=path.resolve(temp),parent=path.resolve(os.tmpdir());
    if(absolute.startsWith(parent+path.sep)&&path.basename(absolute).startsWith('gridtube-bulk-')) {
      try{fs.rmSync(absolute,{recursive:true,force:true,maxRetries:2,retryDelay:250});}catch{}
    }
  }
}
run().catch(error=>{console.error(error);process.exitCode=1;});
