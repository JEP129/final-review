(function(){
  const KEY='guide_done_v1';let done=[];try{done=JSON.parse(localStorage.getItem(KEY)||'[]')}catch(e){}
  const mark=()=>document.querySelectorAll('.toc a').forEach(a=>a.classList.toggle('ok',done.includes(a.dataset.g)));
  document.querySelectorAll('article.q').forEach(c=>{
    c.querySelector('.slot').append(c.querySelector('.pad'));
    const w=c.querySelector('.wbtn'),ok=c.querySelector('.ok');
    w.onclick=()=>{const on=c.classList.toggle('wr');c.classList.add('wrote');w.textContent=on?'寫完了，對答案':'不看答案，寫一次';(on?c:c.querySelector('.ans')).scrollIntoView({block:'start'})};
    ok.checked=done.includes(c.id);
    ok.onchange=()=>{done=done.filter(x=>x!==c.id);if(ok.checked)done.push(c.id);try{localStorage.setItem(KEY,JSON.stringify(done))}catch(e){}mark()};
    c.querySelectorAll('.bl').forEach(b=>b.onclick=()=>{b.classList.toggle('on');b.setAttribute('aria-label',b.classList.contains('on')?b.textContent:'顯示答案')});
    c.querySelectorAll('.mc button').forEach(b=>b.onclick=()=>{b.classList.add(b.dataset.ok==='1'?'y':'n');b.querySelector('i').hidden=false});
  });
  mark();
})();
