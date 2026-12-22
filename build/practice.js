// 練習區：網址是 #practice 時只留題目。答案就地展開，或跳到筆記再按「回練習區」。
(function(){
  const KEY='__PFX___practice_v1',cards=[...document.querySelectorAll('article.q')].filter(c=>!c.closest('dialog'));
  const panel=document.getElementById('ppanel'),body=document.body,back=document.getElementById('backp');
  // 練習順序：考古題在前。只改顯示順序，不搬動頁面內容，手寫筆跡的定位才不會變
  const groups=__ORDER__.map(([t,k,ids])=>[t,ids,null,k]),host=__HOST__;
  const kind=k=>new Set(groups.filter(g=>g[3]===k).flatMap(g=>g[1])),past=kind('past'),old=kind('out');
  const used=groups.flatMap(g=>g[1]);groups.find(g=>!g[1].length)[1].push(...cards.map(c=>c.id).filter(id=>!used.includes(id)));
  let pos=1,num=0;
  groups.forEach(g=>{
    const h=document.createElement('h3');h.className='phead';h.textContent=g[0];h.style.order=pos++;host.append(h);g[2]=h;
    g[1].forEach(id=>{const c=document.getElementById(id);c.style.order=pos++;const t=c.querySelector('.qtag');if(t)t.dataset.n='第 '+(++num)+' 題'});
  });
  let res={},y=0,filter='all',t0=0,tick=0;
  try{res=JSON.parse(localStorage.getItem(KEY)||'{}')||{}}catch(e){}
  const out=panel.querySelector('.pdone'),clock=panel.querySelector('.pclock');
  const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(res))}catch(e){}};
  function paint(){
    cards.forEach(c=>{
      const v=res[c.id]||'';c.dataset.p=v;
      c.querySelectorAll('.pbar .rate').forEach(b=>b.setAttribute('aria-pressed',b.dataset.v===v));
    });
    out.textContent='寫得出來 '+cards.filter(c=>res[c.id]==='y'&&!old.has(c.id)).length+' / '+(cards.length-old.size);
  }
  function apply(){
    cards.forEach(c=>c.classList.toggle('pskip',filter==='past'?!past.has(c.id):filter==='new'?!!res[c.id]:filter==='n'?res[c.id]!=='n':false));
    panel.querySelectorAll('[data-f]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.f===filter));
    groups.forEach(g=>g[2].classList.toggle('on',g[1].some(id=>!document.getElementById(id).classList.contains('pskip'))));
    panel.querySelector('.pnone').hidden=cards.some(c=>!c.classList.contains('pskip'));
  }
  function open(c,on){
    c.classList.toggle('open',on);
    c.querySelector('.show').textContent=on?'收起答案，回到題目':'顯示答案與解析';
    c.querySelector('.show').setAttribute('aria-expanded',on);
  }
  const top=c=>window.scrollTo({top:c.getBoundingClientRect().top+scrollY-__TOP__,behavior:'instant'});
  cards.forEach(c=>{
    const bar=document.createElement('div');bar.className='pbar';
    bar.innerHTML='<button type="button" class="show" aria-expanded="false">顯示答案與解析</button><button type="button" class="rate y" data-v="y">寫得出來</button><button type="button" class="rate n" data-v="n">寫不出來</button><a href="#'+c.id+'">到筆記看</a>';
    bar.querySelector('.show').onclick=()=>{open(c,!c.classList.contains('open'));if(!c.classList.contains('open'))top(c)};
    bar.querySelectorAll('.rate').forEach(b=>b.onclick=()=>{res[c.id]=res[c.id]===b.dataset.v?'':b.dataset.v;save();paint()});
    c.append(bar);
  });
  panel.querySelectorAll('[data-f]').forEach(b=>b.onclick=()=>{filter=b.dataset.f;apply()});
  panel.querySelector('.prand').onclick=()=>{
    const seen=cards.filter(c=>!c.classList.contains('pskip')),now=seen.filter(c=>!old.has(c.id)),all=now.length?now:seen,pool=all.filter(c=>!res[c.id]),from=pool.length?pool:all;
    if(from.length){const c=from[Math.floor(Math.random()*from.length)];open(c,false);top(c)}
  };
  panel.querySelector('.ptime').onclick=e=>{
    if(tick){clearInterval(tick);tick=0;e.target.textContent='重新計時';return}
    t0=Date.now();e.target.textContent='停止計時';
    const show=()=>{const s=Math.floor((Date.now()-t0)/1000);clock.textContent=Math.floor(s/60)+':'+String(s%60).padStart(2,'0')};
    show();tick=setInterval(show,1000);
  };
  addEventListener('scroll',()=>{if(body.classList.contains('practice')&&location.hash==='#practice')y=scrollY},{passive:true});
  document.addEventListener('click',()=>{if(body.classList.contains('practice'))y=scrollY},true);
  function route(first){
    const on=location.hash==='#practice',was=body.classList.contains('practice');
    document.querySelectorAll('.sitebar [data-k]').forEach(a=>{if((a.dataset.k==='p')===on)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current')});
    if(on===was)return;
    const keep=y;
    body.classList.toggle('practice',on);
    if(on){document.querySelectorAll('#cram[aria-pressed=true],#btn-cram[aria-pressed=true],[data-smode=all][aria-pressed=false]').forEach(b=>b.click());apply();paint();window.scrollTo({top:first?0:keep,behavior:'instant'})}
    else{
      back.classList.add('on');
      const el=location.hash.length>1&&document.getElementById(decodeURIComponent(location.hash.slice(1)));
      if(el){el.scrollIntoView({behavior:'instant'});window.scrollBy({top:-__TOP__,behavior:'instant'})}
    }
    dispatchEvent(new Event('resize'));
  }
  addEventListener('hashchange',()=>route(false));
  paint();route(true);
})();
