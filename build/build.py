# 合併網站組建：python build/build.py
# 來源（只讀）：../biomaterials-final-site/index.html、../organic-analysis-final/index.html
# 輸出：index.html（首頁＋重疊地圖）、bio.html、organic.html、slides/
import re, shutil, pathlib, json
from s14 import section, Q
from overlap import OV, REL
B=pathlib.Path(__file__).parent; SITE=B.parent; ROOT=SITE.parent
bio=(ROOT/'biomaterials-final-site/index.html').read_text(encoding='utf-8')
org=(ROOT/'organic-analysis-final/index.html').read_text(encoding='utf-8')

def sub(s,a,b,n=1):
    c=s.count(a); assert c==n, f'{c} != {n}: {a[:70]}'
    return s.replace(a,b)

def bar(cur):
    it=[('index.html','總覽'),('bio.html','生醫材料'),('organic.html','有機分析')]
    return '<div class="sitebar">'+''.join(f'<a href="{h}"'+(' aria-current="page"' if h==cur else '')+f'>{t}</a>' for h,t in it)+'</div>'
BAR='''
.sitebar{display:flex;gap:4px;justify-content:center;padding:8px max(12px,env(safe-area-inset-left,0px));padding-top:max(8px,env(safe-area-inset-top,0px));background:#14233f}
.sitebar a{color:#dbe4f7;text-decoration:none;font:600 15px/1 system-ui,"Noto Sans TC",sans-serif;padding:13px 16px;border-radius:8px}
.sitebar a:hover{background:#243a63}.sitebar a[aria-current]{background:#fff;color:#14233f}
.sitebar a:focus-visible{outline:2px solid #fff;outline-offset:-3px}
'''
XL='''
.xlink{display:block;margin:10px 0;padding:9px 13px;border-radius:8px;background:var(--amber-soft);font-size:14.5px;line-height:1.65;color:var(--ink)}
.xlink b{color:var(--amber)}.xlink a{white-space:nowrap;color:inherit;font-weight:600}
'''
# ---------- 生醫 ----------
bio=sub(bio,'</style>\n</head>',BAR+XL+'''
.added .tbl{margin:14px 0 26px}.cmp td:nth-child(1){min-width:112px}.cmp .mk{display:inline-block;margin-right:7px}
.mk.ok{color:var(--teach)}.mk.part{color:var(--amber)}.mk.bad{color:var(--red)}
.smallfig{max-width:420px}
.done{display:flex;width:max-content;margin:12px 0 0 auto;gap:6px;align-items:center;font:500 13px var(--body);color:var(--muted);cursor:pointer;min-height:32px}
.done input{width:18px;height:18px;accent-color:var(--teach)}
#reader .done{display:none}
#cram[aria-pressed=true]{background:var(--amber);color:var(--sheet)}
body.cram #ink-canvas,body.cram #gn-bar{display:none}
body.cram .wrap>:not(h1,h2,article.q,#sec14),body.cram #sec14>:not(h2,article.q),body.cram .xlink{display:none}
body.cram article.q>:not(.qtag,.qen,.short,.done){display:none}
body.cram h2.nocard{display:none}
@media print{.sitebar{display:none}}
</style>
</head>''') if '</style>\n</head>' in bio else None
assert bio
bio=sub(bio,'<nav id="study"',bar('bio.html')+'\n<nav id="study"')
bio=sub(bio,'<button id="quiz">自測</button>','<button id="cram" aria-pressed="false">背誦</button><button id="quiz">自測</button>')
# 手寫筆跡用區塊序號定位：新增內容一律排在 anchors 最後
bio=sub(bio,"filter(el=>!el.matches('.plain'))","filter(el=>!el.matches('.plain,.added'))")
bio=sub(bio,"document.getElementById('pmt'));","document.getElementById('pmt'),...wrap.querySelectorAll(':scope > .added'));")
bio=sub(bio,"'pq-te-chal':[2416,2464,'reactor',2485]","'pq-te-chal':[2416,2464,'reactor',2485],"+','.join(f"'{q[0]}':['hint-{q[0]}']" for q in Q))
bio=sub(bio,'（物理課本常寫 B，意義完全相同）','（有機分析講義寫 B；生醫考卷照板書寫 H）')
bio=sub(bio,'（共 17 張考題／模擬題卡','（共 25 張考題／模擬題卡')
bio=sub(bio,'§1–§13 完整教學筆記','§1–§14 完整教學筆記')
bio=sub(bio,'（§1–§13）</title>','（§1–§14）</title>')
bio=sub(bio,'<!-- FINAL:END -->','<!-- FINAL:END -->\n'+section())
short={'pq-nat':'天然材料','pq-ta':'鉭','pq-metal':'金屬','pq-tact':'立體規則性','pq-plga':'PLA／PGA','pq-mn':'Mn 計算','pq-cvd':'CVD／PVD','pq-learn':'課程心得'}
bio=sub(bio,'<div class="qindex">','<ul class="toc added"><li><a href="#s14"><b>14</b>歷屆期末考卷與同學整理對照</a></li></ul>\n<div class="qindex">')
i=bio.index('板書模擬題（7 題）'); i=bio.rindex('<div class="qi-row">',0,i)
bio=bio[:i]+'<div class="qi-row"><span class="qi-lab">歷屆考古題（§14，8 題）</span>'+''.join(f'<a class="pq" href="#{k}">{v}</a>' for k,v in short.items())+'</div>\n  '+bio[i:]
for sec in dict.fromkeys(o[1] for o in OV):
    t=''.join(f'<span class="xlink added2"><b>有機分析 {o[3].upper().replace("Q0","Q")}</b> {o[0]}：{o[7]}。有機寫法：{o[5]}。<a href="organic.html#{o[3]}">看有機的題目</a></span>' for o in OV if o[1]==sec)
    m=re.search(rf'<h2 id="{sec}">.*?</h2>',bio); bio=bio[:m.end()]+f'\n<div class="added">{t}</div>'+bio[m.end():]
bio=bio.replace('</body>','''<script>
(function(){
  const KEY='bio_final_done_v1';let done=[];
  try{done=JSON.parse(localStorage.getItem(KEY)||'[]')}catch(e){}
  document.querySelectorAll('.wrap article.q').forEach(c=>{
    const l=document.createElement('label'),b=document.createElement('input');
    l.className='done';b.type='checkbox';b.checked=done.includes(c.id);
    b.onchange=()=>{done=done.filter(x=>x!==c.id);if(b.checked)done.push(c.id);try{localStorage.setItem(KEY,JSON.stringify(done))}catch(e){}};
    l.append(b,'已掌握');c.append(l);
  });
  document.querySelectorAll('.wrap h2').forEach(h=>{let e=h.nextElementSibling;while(e&&!e.matches('h2,article.q'))e=e.nextElementSibling;h.classList.toggle('nocard',!e||e.matches('h2'))});
  const k=document.getElementById('cram');
  k.onclick=()=>{const on=document.body.classList.toggle('cram');k.setAttribute('aria-pressed',on);window.dispatchEvent(new Event('resize'))};
})();
</script>
</body>''')
# ---------- 有機 ----------
org=sub(org,'</style></head><body>',BAR+XL+'</style></head><body>\n'+bar('organic.html'))
org=sub(org,'藉路徑補償消除同 m/z 動能分散','讓較快的離子多走一段路，補償同 m/z 的動能差')
org=sub(org,'消除動能差大幅提升解析度','補償動能差造成的時間差，提升解析度')
org=sub(org,'達超高解析度（數 ppm）','達超高解析度，質量測量準到數 ppm')
org=sub(org,'達到數 ppm 的超高解析度','達到超高解析度，質量測量準到數 ppm')
org=sub(org,'解析度直衝 ppm 級','解析度最高，質量測量準到 ppm 級')
org=sub(org,'ppm 極致解析選','最高解析度選')
org=sub(org,'解析度極高（ppm 級精確質量）','解析度最高，質量測量準到 ppm 級')
for o in OV:
    q=o[3]; a=org.index(f'<article class="q" id="{q}"'); e=org.index('<div class="ans">',a)
    demo=f' <a href="bio.html#{o[8]}">看動圖</a>' if o[8] else ''
    org=org[:e]+f'<div class="xlink"><b>生醫 {o[2]}</b> {o[7]}。生醫寫法：{o[4]}。<a href="bio.html#{o[1]}">看生醫筆記</a>{demo}</div>\n  '+org[e:]
# ---------- 首頁 ----------
nb=len(re.findall(r'<article class="q"',bio)); no=len(re.findall(r'<article class="q"',org))
rows=''.join(f'''<article class="{o[6]}"><h3>{o[0]}<span>{REL[o[6]]}</span></h3><p class="say">{o[7]}</p>
<div class="two"><p><a href="bio.html#{o[1]}">生醫 {o[2]}</a>{o[4]}</p><p><a href="organic.html#{o[3]}">有機 {o[3].upper().replace("Q0","Q")}</a>{o[5]}</p></div></article>''' for o in OV)
home=(B/'home.html').read_text(encoding='utf-8')
for k,v in {'{{BAR}}':bar('index.html'),'{{BARCSS}}':BAR,'{{ROWS}}':rows,'{{NB}}':str(nb),'{{NO}}':str(no),'{{N}}':str(len(OV))}.items(): home=home.replace(k,v)
assert '{{' not in home
for n,s in (('index.html',home),('bio.html',bio),('organic.html',org)): (SITE/n).write_text(s,encoding='utf-8',newline='\n')
shutil.copytree(ROOT/'organic-analysis-final/slides',SITE/'slides',dirs_exist_ok=True); (SITE/'.nojekyll').touch()
# ---------- 檢查 ----------
pages={n:(SITE/n).read_text(encoding='utf-8') for n in ('index.html','bio.html','organic.html')}
ids={n:re.findall(r'\bid="([^"$+\']+)"',re.sub(r'<script[\s\S]*?</script>','',s)) for n,s in pages.items()}
dyn=set(re.findall(r"add\('[^']+','([^']+)'",pages['bio.html']))
bad=[]
for n,s in pages.items():
    bad+= [(n,'dup',x) for x in set(ids[n]) if ids[n].count(x)>1]
    for h in re.findall(r'href="([^"]+)"',re.sub(r'<script[\s\S]*?</script>','',s)):
        if h.startswith(('http','data:','mailto')): continue
        f,_,a=h.partition('#'); f=f or n
        if not (SITE/f).exists(): bad.append((n,'file',h))
        elif a and a not in ids.get(f,[]) and a not in dyn: bad.append((n,'anchor',h))
print({n:len(s) for n,s in pages.items()},'cards',nb,no,'overlap',len(OV)); print('問題',bad)
