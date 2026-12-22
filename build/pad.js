// 練習區手寫：每題一塊作答區，筆跡以題號為鍵存進 IndexedDB，和版面位置無關
(function(){
  const PFX='__PFX__',cards=[...document.querySelectorAll('article.q')].filter(c=>!c.closest('dialog'));
  const H0=280,GROW=220,COL={ink:null,blue:'#2f6fe0',red:'#e0453a'};
  const ui={tool:'pen',col:'ink',finger:false};
  try{ui.finger=localStorage.getItem('practice_finger')==='1'}catch(e){}
  const pads=new Map();let drawing=null,db=null;
  const opened=new Promise(ok=>{
    try{
      const r=indexedDB.open('final-review-practice',1);
      r.onupgradeneeded=()=>r.result.createObjectStore('ink');
      r.onsuccess=()=>{db=r.result;ok()};r.onerror=()=>ok();
    }catch(e){ok()}
  });
  function warn(){document.querySelectorAll('.padmsg').forEach(m=>m.hidden=false)}
  function write(p){
    clearTimeout(p.t);p.t=0;
    const key=PFX+':'+p.id,data={w:p.w,h:p.h,s:p.s};
    if(!db){warn();return}
    try{
      const tx=db.transaction('ink','readwrite'),st=tx.objectStore('ink');
      if(p.s.length)st.put(data,key);else st.delete(key);
      tx.onerror=tx.onabort=warn;
    }catch(e){warn()}
  }
  const save=p=>{clearTimeout(p.t);p.t=setTimeout(()=>write(p),250)};
  const flush=()=>pads.forEach(p=>{if(p.t)write(p)});
  addEventListener('pagehide',flush);document.addEventListener('visibilitychange',()=>{if(document.hidden)flush()});

  const scale=p=>p.cv.clientWidth/p.w;
  function size(p){
    const cw=p.box.clientWidth;if(!cw)return;
    if(!p.s.length&&!p.u.length&&drawing?.p!==p)p.w=cw
    const ch=Math.round(p.h*cw/p.w),d=Math.min(devicePixelRatio||1,2);
    p.cv.style.height=ch+'px';
    if(p.near){const W=Math.round(cw*d),H=Math.round(ch*d);if(p.cv.width!==W||p.cv.height!==H){p.cv.width=W;p.cv.height=H}draw(p)}
    else if(p.cv.width>1){p.cv.width=1;p.cv.height=1}
  }
  function seg(p,st,from){
    const c=p.cx,k=p.cv.width/p.w,a=st.p;
    c.setTransform(k,0,0,k,0,0);c.lineCap=c.lineJoin='round';
    c.strokeStyle=c.fillStyle=COL[st.c]||getComputedStyle(p.box).color;
    if(a.length===3){c.beginPath();c.arc(a[0],a[1],1.3,0,7);c.fill();return}
    for(let i=Math.max(3,from);i<a.length;i+=3){
      c.lineWidth=1.2+a[i+2]*2.4;
      const x1=a[i-3],y1=a[i-2],x0=i>3?(a[i-6]+x1)/2:x1,y0=i>3?(a[i-5]+y1)/2:y1;
      c.beginPath();c.moveTo(x0,y0);c.quadraticCurveTo(x1,y1,(x1+a[i])/2,(y1+a[i+1])/2);c.stroke();
    }
    if(st.done){const n=a.length;c.beginPath();c.moveTo((a[n-6]+a[n-3])/2,(a[n-5]+a[n-2])/2);c.lineTo(a[n-3],a[n-2]);c.stroke()}
  }
  function draw(p){
    p.cx.setTransform(1,0,0,1,0,0);p.cx.clearRect(0,0,p.cv.width,p.cv.height);
    p.s.forEach(st=>seg(p,st,3));
  }
  function sync(){
    pads.forEach(p=>{
      p.box.querySelectorAll('[data-t]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.t===(ui.tool==='era'?'era':ui.col)));
      p.box.querySelector('[data-a=finger]').setAttribute('aria-pressed',ui.finger);
      p.box.querySelector('[data-a=undo]').disabled=!p.u.length;
      p.box.querySelector('[data-a=clear]').disabled=!p.s.length;
      p.cv.style.touchAction=ui.finger?'none':'auto';
    });
  }
  const mark=p=>{p.u.push([p.s.slice(),p.h]);if(p.u.length>40)p.u.shift()};
  function erase(p,x,y){
    const r=11/scale(p),keep=p.s.filter(st=>{
      const a=st.p;
      for(let i=0;i<a.length;i+=3){
        const x1=a[i],y1=a[i+1],x2=a[i+3]??x1,y2=a[i+4]??y1,dx=x2-x1,dy=y2-y1,l=dx*dx+dy*dy;
        const t=l?Math.max(0,Math.min(1,((x-x1)*dx+(y-y1)*dy)/l)):0;
        if(Math.hypot(x-x1-t*dx,y-y1-t*dy)<r)return false;
      }
      return true;
    });
    if(keep.length!==p.s.length){if(!drawing.hit){mark(p);drawing.hit=true}p.s=keep;draw(p)}
  }
  const can=e=>e.pointerType==='pen'||(e.pointerType==='mouse'&&e.button===0)||(e.pointerType==='touch'&&ui.finger);
  function at(p,e){const r=p.cv.getBoundingClientRect(),k=p.w/r.width;return [+((e.clientX-r.left)*k).toFixed(1),+((e.clientY-r.top)*k).toFixed(1)]}
  function down(p,e){
    if(drawing||!can(e))return;
    e.preventDefault();
    try{p.cv.setPointerCapture(e.pointerId)}catch(x){}
    const [x,y]=at(p,e),era=ui.tool==='era'||(e.pointerType==='pen'&&(e.button===5||e.buttons&32));
    drawing={p,id:e.pointerId,era};
    if(era)erase(p,x,y);
    else{drawing.st={c:ui.col,p:[x,y,e.pressure||.5]};seg(p,drawing.st,3)}
  }
  function move(p,e){
    if(!drawing||drawing.p!==p||e.pointerId!==drawing.id)return;
    e.preventDefault();
    const ev=e.getCoalescedEvents?.()||[],a=drawing.st?.p,from=a?.length;
    for(const q of ev.length?ev:[e]){
      const [x,y]=at(p,q);
      if(drawing.era){erase(p,x,y);continue}
      if(Math.hypot(x-a[a.length-3],y-a[a.length-2])*scale(p)<1.2)continue;
      a.push(x,y,+(q.pressure||.5).toFixed(2));
    }
    if(a&&a.length>from)seg(p,drawing.st,from);
  }
  function up(p,e){
    if(!drawing||drawing.p!==p||e.pointerId!==drawing.id)return;
    const {st,hit}=drawing;drawing=null;
    if(st){
      st.done=1;mark(p);p.s.push(st);
      let low=0;for(let i=1;i<st.p.length;i+=3)low=Math.max(low,st.p[i]);
      if(low>p.h-50){p.h+=GROW;size(p)}else draw(p);
    }
    if(st||hit){save(p);sync()}
  }
  const act={
    undo(p){const u=p.u.pop();if(!u)return;[p.s,p.h]=u;size(p);save(p)},
    clear(p){if(!p.s.length)return;mark(p);p.s=[];draw(p);save(p)},
    more(p){p.h+=GROW;size(p);if(p.s.length)save(p)},
    finger(){ui.finger=!ui.finger;try{localStorage.setItem('practice_finger',ui.finger?'1':'0')}catch(e){}}
  };
  const near=new IntersectionObserver(es=>es.forEach(e=>{const p=pads.get(e.target);p.near=e.isIntersecting;size(p)}),{rootMargin:'600px 0px'});
  const wide=new ResizeObserver(es=>es.forEach(e=>{const p=pads.get(e.target);if(p.cw!==p.box.clientWidth){p.cw=p.box.clientWidth;size(p)}}));
  cards.forEach(card=>{
    const box=document.createElement('div');box.className='pad';
    box.innerHTML='<div class="padbar"><button type="button" data-t="ink">黑筆</button><button type="button" data-t="blue">藍筆</button><button type="button" data-t="red">紅筆</button><button type="button" data-t="era">橡皮擦</button><button type="button" data-a="undo">復原</button><button type="button" data-a="clear">清空</button><button type="button" data-a="more">加長</button><button type="button" data-a="finger">手指可寫</button></div><canvas aria-label="手寫作答區" width="1" height="1"></canvas><p class="padmsg" hidden>這個瀏覽器無法保存手寫內容，關掉頁面後會消失。</p>';
    const cv=box.querySelector('canvas'),p={id:card.id,box,cv,cx:cv.getContext('2d'),w:700,h:H0,s:[],u:[],near:false,t:0};
    pads.set(box,p);
    box.querySelectorAll('[data-t]').forEach(b=>b.onclick=()=>{if(b.dataset.t==='era')ui.tool='era';else{ui.tool='pen';ui.col=b.dataset.t}sync()});
    box.querySelectorAll('[data-a]').forEach(b=>b.onclick=()=>{act[b.dataset.a](p);sync()});
    cv.addEventListener('pointerdown',e=>down(p,e));
    cv.addEventListener('pointermove',e=>move(p,e));
    cv.addEventListener('pointerup',e=>up(p,e));cv.addEventListener('pointercancel',e=>up(p,e));
    // 筆靠近時才關掉捲動，手指仍可捲頁
    cv.addEventListener('pointerover',e=>{cv.style.touchAction=e.pointerType==='pen'||ui.finger?'none':'auto'});
    cv.addEventListener('touchstart',e=>{const t=e.changedTouches[0];if(ui.finger||t.touchType==='stylus')e.preventDefault()},{passive:false});
    cv.addEventListener('contextmenu',e=>e.preventDefault());
    card.append(box);near.observe(box);wide.observe(box);
  });
  // 寫字時手掌碰到螢幕不要捲頁
  addEventListener('touchmove',e=>{if(drawing&&e.cancelable)e.preventDefault()},{passive:false});
  matchMedia('(prefers-color-scheme: dark)').addEventListener('change',()=>pads.forEach(p=>p.near&&draw(p)));
  sync();
  opened.then(()=>{
    if(!db){warn();return}
    pads.forEach(p=>{
      const r=db.transaction('ink').objectStore('ink').get(PFX+':'+p.id);
      r.onsuccess=()=>{const v=r.result;if(v&&!p.s.length){p.w=v.w;p.h=v.h;p.s=v.s;size(p);sync()}};
    });
  });
})();
