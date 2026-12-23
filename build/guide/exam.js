// 練習頁：對答案、自評、篩選、抽題、計時。自評沿用舊練習區的鍵，之前標過的不會不見
(function(){
  const KEY='org_practice_v1',PK='org_points_v1',$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
  const read=k=>{try{return JSON.parse(localStorage.getItem(k)||'{}')||{}}catch(e){return {}}},write=(k,v)=>{try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}};
  const cards=$$('article.q'),res=read(KEY),pts=read(PK);let filter='all',paper=[],t0=0,tick=0;
  const letter=b=>$('[lang=en]',b).textContent.slice(0,3);
  function paint(){
    cards.forEach(c=>{const v=res[c.id]||'';$$('.rate [data-v]',c).forEach(b=>b.setAttribute('aria-pressed',b.dataset.v===v));$(`.idx [data-g="${c.id}"]`).dataset.p=v});
  }
  const shows=c=>filter==='past'?c.classList.contains('past'):filter==='n'?res[c.id]==='n':filter==='paper'?paper.includes(c.id):true;
  function apply(){
    cards.forEach(c=>{const on=shows(c);c.classList.toggle('skip',!on);$(`.idx [data-g="${c.id}"]`).classList.toggle('off',!on)});
    $$('.ctl [data-f]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.f===filter));
    $('.none').hidden=cards.some(shows);
  }
  function clock(on){
    clearInterval(tick);tick=0;$('.time').textContent=on?'停止計時':'重新計時';
    if(!on)return;
    t0=Date.now();const show=()=>{const s=Math.floor((Date.now()-t0)/1000);$('.clock').textContent=Math.floor(s/60)+':'+String(s%60).padStart(2,'0')};
    show();tick=setInterval(show,1000);
  }
  function open(c,on){
    $('.sol',c).hidden=!on;$('.show',c).hidden=on;c.classList.toggle('done',on);
    if(c.dataset.mc==='1'){
      const o=$$('.opts button',c),pick=o.filter(b=>b.getAttribute('aria-pressed')==='true'),ok=o.filter(b=>b.dataset.ok==='1');
      $$('.ow',c).forEach(w=>w.hidden=!on);
      if(on){
        const hit=pick.length===ok.length&&pick.every(b=>b.dataset.ok==='1');
        $('.verdict',c).textContent='答案 '+ok.map(letter).join('')+(pick.length?hit?'，答對了':'，你選了 '+pick.map(letter).join(''):'');
      }else{$('.verdict',c).textContent='';o.forEach(b=>b.setAttribute('aria-pressed',false))}
    }
    if(on)$$('.ga:empty',c).forEach(GA.mount);
  }
  cards.forEach(c=>{
    $('.slot',c).append($('.pad',c));
    $('.show',c).onclick=()=>open(c,true);
    $('.hide',c).onclick=()=>{open(c,false);c.scrollIntoView({block:'start'})};
    $$('.opts button',c).forEach(b=>b.onclick=()=>{if(!c.classList.contains('done'))b.setAttribute('aria-pressed',b.getAttribute('aria-pressed')!=='true')});
    $$('.rate [data-v]',c).forEach(b=>b.onclick=()=>{res[c.id]=res[c.id]===b.dataset.v?'':b.dataset.v;write(KEY,res);paint()});
    $$('.pts input',c).forEach((b,i)=>{b.checked=(pts[c.id]||[]).includes(i);b.onchange=()=>{pts[c.id]=$$('.pts input',c).flatMap((x,j)=>x.checked?[j]:[]);write(PK,pts)}});
  });
  const draw=(a,n)=>a.map(x=>[Math.random(),x]).sort((x,y)=>x[0]-y[0]).slice(0,n).map(x=>x[1]);
  $$('.ctl [data-f]').forEach(b=>b.onclick=()=>{
    filter=b.dataset.f;
    if(filter==='paper'){
      // 每份考卷都是 8 題左右，有選擇題也有問答題
      const P=cards.filter(c=>c.classList.contains('past')),mc=P.filter(c=>c.dataset.mc==='1');
      paper=[...draw(mc,2),...draw(P.filter(c=>!mc.includes(c)),3),...draw(cards.filter(c=>!P.includes(c)),3)].map(c=>c.id);
      cards.forEach(c=>open(c,false));clock(true);
    }
    apply();
  });
  $('.time').onclick=()=>clock(!tick);
  // 從別頁或目錄連過來時，篩選可能藏住那一題
  function go(){const c=location.hash.length>1&&document.getElementById(location.hash.slice(1));if(c&&c.classList.contains('skip')){filter='all';apply();c.scrollIntoView()}}
  addEventListener('hashchange',go);
  paint();apply();
})();
