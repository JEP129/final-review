// 教學動畫引擎。GA.add(名稱,{label,vb:[寬,高],dur:秒,still:0–1,opts:[{id,items:[[值,文字],…]}],steps:[[起點,說明],…]或(s)=>[…],draw:(p,s,h)=>svg字串})
// draw 是純函式：p 為 0–1 的進度，s 為目前選項，h 為下面的畫圖工具
(function(){
  const c=x=>Math.max(0,Math.min(1,x)),f=x=>Math.round(x*10)/10;
  const h={
    clamp:c,lerp:(a,b,t)=>a+(b-a)*t,
    seg:(p,a,b)=>{const t=c((p-a)/(b-a));return t*t*(3-2*t)},
    line:(x1,y1,x2,y2,k='k',w=2,d='')=>`<path class="s${k}" stroke-width="${w}"${d?` stroke-dasharray="${d}"`:''} d="M${f(x1)} ${f(y1)}L${f(x2)} ${f(y2)}"/>`,
    path:(d,k='k',w=2,x='')=>`<path class="s${k}" stroke-width="${w}" ${x} d="${d}"/>`,
    area:(d,k='g')=>`<path class="t${k}" d="${d}"/>`,
    poly:(a,k='k',w=2.4)=>a.length?`<path class="s${k}" stroke-width="${w}" d="M${a.map(q=>f(q[0])+' '+f(q[1])).join('L')}"/>`:'',
    arrow(x1,y1,x2,y2,k='k',w=2.4){const l=Math.hypot(x2-x1,y2-y1);if(l<2)return '';const s=Math.min(9,l),ux=(x2-x1)/l,uy=(y2-y1)/l,bx=x2-ux*s,by=y2-uy*s;
      return h.line(x1,y1,bx,by,k,w)+`<path class="f${k}" d="M${f(x2)} ${f(y2)}L${f(bx-uy*s*.55)} ${f(by+ux*s*.55)}L${f(bx+uy*s*.55)} ${f(by-ux*s*.55)}Z"/>`},
    text:(x,y,t,k='k',z=16,a='middle')=>`<text class="f${k}" x="${f(x)}" y="${f(y)}" font-size="${z}" text-anchor="${a}">${t}</text>`,
    circ:(x,y,r,k='k',fill='')=>`<circle class="s${k} ${fill?'t'+fill:'pp'}" stroke-width="2" cx="${f(x)}" cy="${f(y)}" r="${f(r)}"/>`,
    dot:(x,y,r=6,k='r')=>`<circle class="f${k}" cx="${f(x)}" cy="${f(y)}" r="${f(r)}"/>`,
    ell:(x,y,rx,ry,k='g',rot=0)=>`<ellipse class="s${k} t${k}" stroke-width="1.6" cx="${f(x)}" cy="${f(y)}" rx="${f(rx)}" ry="${f(ry)}"${rot?` transform="rotate(${f(rot)} ${f(x)} ${f(y)})"`:''}/>`,
    rect:(x,y,w,hh,k='k',fill='',r=3)=>`<rect class="s${k} ${fill?'t'+fill:'pp'}" stroke-width="2" x="${f(x)}" y="${f(y)}" width="${f(Math.max(0,w))}" height="${f(Math.max(0,hh))}" rx="${r}"/>`,
    bar:(x,y,w,hh,k='b')=>`<rect class="f${k}" x="${f(x)}" y="${f(y)}" width="${f(Math.max(0,w))}" height="${f(Math.max(0,hh))}"/>`,
    ball:(x,y,t,k='b',r=13)=>`<circle class="s${k} pp" stroke-width="2.2" cx="${f(x)}" cy="${f(y)}" r="${r}"/><text class="f${k}" x="${f(x)}" y="${f(y+5.5)}" font-size="15" font-weight="700" text-anchor="middle">${t}</text>`,
    // 光波：從 (x1,y1) 到 (x2,y2)，len 是波長，ph 讓波前進
    wave(x1,y1,x2,y2,amp=8,len=22,ph=0,k='g',w=2.4){const l=Math.hypot(x2-x1,y2-y1);if(l<3)return '';const ux=(x2-x1)/l,uy=(y2-y1)/l,a=[];
      for(let d=0;d<=l;d+=2){const e=Math.min(1,d/10,(l-d)/10),o=amp*e*Math.sin(2*Math.PI*(d/len-ph));a.push([x1+ux*d-uy*o,y1+uy*d+ux*o])}return h.poly(a,k,w)},
    spring(x1,y1,x2,y2,n=6,amp=6,k='k'){const a=[[x1,y1]],dx=x2-x1,dy=y2-y1,l=Math.hypot(dx,dy)||1;for(let i=1;i<n*2;i++){const t=i/(n*2),o=i%2?amp:-amp;a.push([x1+dx*t-dy/l*o,y1+dy*t+dx/l*o])}a.push([x2,y2]);return h.poly(a,k,2)},
    axes:(x,y,w,hh,xt='',yt='')=>h.arrow(x,y,x+w,y)+h.arrow(x,y,x,y-hh)+(xt?h.text(x+w,y+19,xt,'m',15,'end'):'')+(yt?h.text(x+6,y-hh+6,yt,'m',15,'start'):''),
    // 函數曲線：fn 回傳 y 座標，只畫到 upto
    curve(fn,x0,x1,upto=1,k='b',w=2.6,n=120){const a=[];for(let i=0;i<=n*c(upto);i++){const x=x0+(x1-x0)*i/n;a.push([x,fn(x)])}return h.poly(a,k,w)},
    gauss:(x,m,s)=>Math.exp(-((x-m)*(x-m))/(2*s*s)),
    step:(x,m,s)=>1/(1+Math.exp(-(x-m)/s))
  };
  const defs={};
  const GA=window.GA={h,defs,add:(n,d)=>{defs[n]=d},
    render(n,p,s){const d=defs[n],o={};(d.opts||[]).forEach(q=>o[q.id]=q.items[0][0]);return `<svg viewBox="0 0 ${d.vb.join(' ')}" role="img" aria-label="${d.label}">${d.draw(p,Object.assign(o,s),h)}</svg>`},
    mount(host){
      const n=host.dataset.anim,d=defs[n];if(!d){host.textContent='動畫載入失敗：'+n;return}
      const s={};(d.opts||[]).forEach(q=>s[q.id]=q.items[0][0]);
      host.innerHTML=`<div class="gsvg"></div><p class="gcap" aria-live="off"></p>`+
        (d.opts||[]).map(q=>`<div class="gopt" role="group">${q.items.map(([v,t])=>`<button type="button" data-o="${q.id}" data-v="${v}">${t}</button>`).join('')}</div>`).join('')+
        `<div class="gctl"><button type="button" class="gplay">播放</button><input type="range" min="0" max="1000" value="0" aria-label="動畫進度"></div>`;
      const v=host.querySelector('.gsvg'),cap=host.querySelector('.gcap'),b=host.querySelector('.gplay'),r=host.querySelector('input');
      let p=d.still??0,on=false,run=0,want=!matchMedia('(prefers-reduced-motion: reduce)').matches,vis=false,last=0,lastDraw=0;
      const steps=()=>typeof d.steps==='function'?d.steps(s):d.steps||[];
      function paint(){
        v.innerHTML=GA.render(n,p,s);r.value=Math.round(p*1000);
        const now=steps().filter(q=>q[0]<=p+1e-6).pop();const t=now?now[1]:'';if(cap.innerHTML!==t)cap.innerHTML=t;
        host.querySelectorAll('[data-o]').forEach(x=>x.setAttribute('aria-pressed',s[x.dataset.o]===x.dataset.v));
      }
      function tick(t,id){
        if(!on||id!==run)return;
        if(last)p=(p+(t-last)/1000/d.dur)%1;last=t;
        if(t-lastDraw>30){lastDraw=t;paint()}
        requestAnimationFrame(q=>tick(q,id));
      }
      function sync(){const go=want&&vis&&!document.hidden;b.textContent=want?'暫停':'播放';if(go&&!on){on=true;last=0;const id=++run;requestAnimationFrame(q=>tick(q,id))}else if(!go)on=false}
      b.onclick=()=>{want=!want;sync()};
      r.oninput=()=>{want=false;p=Math.min(.999,r.value/1000);sync();paint()};
      host.querySelectorAll('[data-o]').forEach(x=>x.onclick=()=>{s[x.dataset.o]=x.dataset.v;paint()});
      new IntersectionObserver(e=>{vis=e[e.length-1].intersectionRatio>=.3;if(vis&&want&&!on&&p===(d.still??0))p=0;sync()},{threshold:.35}).observe(host);
      document.addEventListener('visibilitychange',sync);
      paint();sync();
    }};
})();
