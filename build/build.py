# 合併網站組建：python build/build.py
# 來源（只讀）：../biomaterials-final-site/index.html、../organic-analysis-final/index.html
# 輸出：index.html（首頁＋重疊地圖）、bio.html、organic.html、slides/
import re, shutil, pathlib, json
from s14 import section, Q, OUT, STAR, card
from overlap import OV, REL
from board import B as BD, as_card, figs
import course
from lang import BQ, BA, OQ, FIG1, AFIG
B=pathlib.Path(__file__).parent; SITE=B.parent; ROOT=SITE.parent
bio=(ROOT/'biomaterials-final-site/index.html').read_text(encoding='utf-8')
org=(ROOT/'organic-analysis-final/index.html').read_text(encoding='utf-8')

def sub(s,a,b,n=1):
    c=s.count(a); assert c==n, f'{c} != {n}: {a[:70]}'
    return s.replace(a,b)

def bar(cur):
    it=[('index.html','總覽'),('bio.html','生醫筆記'),('bio.html#practice','生醫練習'),('guide.html','有機教學'),('organic.html','有機筆記'),('organic.html#practice','有機練習')]
    out=''
    for h,t in it:
        f,_,p=h.partition('#'); same=f==cur and cur!='index.html'
        k=f' data-k="{"p" if p else "n"}"' if same else ''
        # 同頁切換只改 #，不重新載入
        out+=f'<a href="{("#practice" if p else "#top") if same else h}"{k}'+(' aria-current="page"' if f==cur and not p else '')+f'>{t}</a>'
    return '<div class="sitebar" id="top">'+out+'</div>'
# 今年範圍。生醫：11/25、12/02、12/16 板書＋參考書 Ch12、13（使用者 12/18 說明）；有機：期末講義 CH5–CH7
# 每組：標題、種類（past＝今年範圍內的考古題，out＝期中範圍的舊題）、題號；題號空白的那組收剩下的題
PORDER={'bio':[
  ['考古題：今年範圍內','past',['pq-te-chal','pq-cd','pq-pnipam','pq-part','pq-fig1','pq-learn']],
  ['板書：老師特別標記','',['bd-class','sim-s8-atom','sim-s11-sum']],
  ['板書：老師出的例題','',['ex-bcc','ex-cal','ex-ams-mass','ex-res']],
  ['板書：推導與儀器','',['pq-std-add','bd-bragg','sim-s11-tof-mag','sim-s9','sim-s10','bd-flame','bd-furnace','bd-type','bd-emt']],
  ['板書：定義與觀念','',[]],
  ['期中已考過的舊期末題（Ch5、6、8、9），最後再看','out',OUT]],
 'org':[
  ['考古題：今年範圍內（CH5–CH7）','past',['q05','q04','q11']],
  ['老師星號與筆記重點','',[]],
  ['期中講過的內容（吸收、螢光、定量法），最後再看','out',['q23','q21','q26','q19','q20','q24','q22','q25','q27']]]}
NOUT={k:sum(len(g[2]) for g in v if g[1]=='out') for k,v in PORDER.items()}
def practice(pfx,top,note):
    f=[('all','全部'),('past','考古題'),('new','還沒練'),('n','寫不出來的')]
    panel='<section id="ppanel" class="added"><h2>練習區</h2><p>'+note+'</p><div class="pctl">'+''.join(f'<button type="button" data-f="{k}" aria-pressed="false">{t}</button>' for k,t in f)+'<button type="button" class="prand">隨機一題</button><button type="button" class="ptime">開始計時</button><output class="pclock"></output><output class="pdone"></output></div><p class="pnone" hidden>這一類目前沒有題目。</p></section>'
    js=(B/'practice.js').read_text(encoding='utf-8').replace('__PFX__',pfx).replace('__TOP__',str(top)).replace('__ORDER__',json.dumps(PORDER[pfx],ensure_ascii=False)).replace('__HOST__',"document.getElementById('sec14')" if pfx=='bio' else "document.querySelector('.wrap')")
    return panel,'<a id="backp" href="#practice">回練習區</a>\n<script>\n'+js+(B/'pad.js').read_text(encoding='utf-8').replace('__PFX__',pfx)+'</script>\n'
PCSS=(B/'practice.css').read_text(encoding='utf-8')
BAR='''
.sitebar{display:flex;gap:4px;justify-content:center;padding:8px max(12px,env(safe-area-inset-left,0px));padding-top:max(8px,env(safe-area-inset-top,0px));background:#14233f}
.sitebar a{color:#dbe4f7;text-decoration:none;font:600 15px/1 system-ui,"Noto Sans TC",sans-serif;padding:13px 14px;border-radius:8px;white-space:nowrap}
@media(max-width:520px){.sitebar{gap:0;padding-left:4px;padding-right:4px}.sitebar a{font-size:14px;padding:13px 7px}}
@media(max-width:430px){.sitebar{padding-left:2px;padding-right:2px}.sitebar a{font-size:13px;padding:14px 4px}}
.sitebar a:hover{background:#243a63}.sitebar a[aria-current]{background:#fff;color:#14233f}
.sitebar a:focus-visible{outline:2px solid #fff;outline-offset:-3px}
'''
XL='''
.xlink{display:block;margin:10px 0;padding:9px 13px;border-radius:8px;background:var(--amber-soft);font-size:14.5px;line-height:1.65;color:var(--ink)}
.xlink b{color:var(--amber)}.xlink a{white-space:nowrap;color:inherit;font-weight:600}
'''
# ---------- 生醫 ----------
bio=sub(bio,'</style>\n</head>',BAR+XL+PCSS+'''
body.practice :is(#ink-canvas,#gn-bar,#study),body.practice .wrap>:not(article.q,#sec14,#ppanel),body.practice #sec14>:not(article.q,.phead){display:none!important}
body.practice article.q:not(.open)>:not(.qtag,.qen,.qzh,.ins,.pfig,.pbar,.pad),body.practice article.q:not(.open) .ins>:not(.qzh),body.practice :is(.help-key,.lv,.done){display:none!important}
body.practice article.q.open .pfig{display:none!important}
body.practice article.q .qtag::before{content:attr(data-n);color:var(--ink);font:700 16px var(--body)}
.ins{overflow:hidden}.oldwrap{position:relative;height:0;margin:0}.oldwrap .oldans{position:absolute;left:0;right:0;visibility:hidden;margin:0;pointer-events:none}
.oldwrap.keep{height:auto;margin:10px 0}.oldwrap.keep .oldans{position:static;visibility:visible;pointer-events:auto}
#reader .oldwrap,body.cram .oldwrap,body.practice .oldwrap,#content .ins .qzh{display:none!important}
.added .tbl{margin:14px 0 26px}.cmp td:nth-child(1){min-width:112px}.cmp .mk{display:inline-block;margin-right:7px}
.mk.ok{color:var(--teach)}.mk.part{color:var(--amber)}.mk.bad{color:var(--red)}
.smallfig{max-width:420px}.bdfig{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,250px),1fr));gap:12px;align-items:center}.afig{display:none}body.practice .open .afig,#content .afig{display:grid}#content .pfig{display:block;max-width:760px}
.qtable{border-collapse:collapse;margin:10px 0 2px;font-size:15px}.qtable th,.qtable td{border-bottom:1px solid var(--rule);padding:6px 22px 6px 0;text-align:left}
.bdfig:has(svg:nth-child(3):last-child):not(:has([data-wide])){grid-template-columns:repeat(3,1fr)}.bdfig svg:only-child,.bdfig svg[data-wide]{grid-column:1/-1;max-width:620px;margin:auto}
.done{display:flex;width:max-content;margin:12px 0 0 auto;gap:6px;align-items:center;font:500 13px var(--body);color:var(--muted);cursor:pointer;min-height:32px}
.done input{width:18px;height:18px;accent-color:var(--teach)}
#reader .done{display:none}
#cram[aria-pressed=true]{background:var(--amber);color:var(--sheet)}
body.cram #ink-canvas,body.cram #gn-bar{display:none}
body.cram .wrap>:not(h1,h2,article.q,#sec14),body.cram #sec14>:not(h2,article.q),body.cram .xlink{display:none}
body.cram article.q>:not(.qtag,.qen,.qzh,.ins,.short,.done),body.cram .ins>:not(.qzh),body.cram #ppanel{display:none}
body.cram h2.nocard{display:none}
@media print{.sitebar{display:none}}
</style>
</head>''') if '</style>\n</head>' in bio else None
assert bio
bio=sub(bio,'<nav id="study"',bar('bio.html')+'\n<nav id="study"')
bio=sub(bio,'<button id="quiz">自測</button>','<button id="cram" aria-pressed="false">背誦</button><button id="quiz">自測</button>')
# 手寫筆跡用區塊序號定位：新增內容一律排在 anchors 最後
bio=sub(bio,"filter(el=>!el.matches('.plain'))","filter(el=>!el.matches('.plain,.added'))")
bio=sub(bio,"':scope > .plain:not(.miller,","':scope > .plain:not([id^=hint-bd-],.miller,")
bio=sub(bio,"document.getElementById('pmt'));","document.getElementById('pmt'),...wrap.querySelectorAll(':scope > .added:not(#ppanel,[id^=bd-])'),document.getElementById('ppanel'),document.getElementById('bd-class'),...wrap.querySelectorAll(':scope > [id^=bd-]:not(#bd-class)'));")
bio=sub(bio,"'pq-te-chal':[2416,2464,'reactor',2485]","'pq-te-chal':[2416,2464,'reactor',2485],"+','.join(f"'{q[0]}':['hint-{q[0]}']" for q in Q+[STAR]+BD))
bio=sub(bio,'（物理課本常寫 B，意義完全相同）','（有機分析講義寫 B；生醫考卷照板書寫 H）')
bio=sub(bio,'（共 17 張考題／模擬題卡','（共 39 張考題／模擬題卡')
bio=sub(bio,'§1–§13 完整教學筆記','§1–§14 完整教學筆記')
bio=sub(bio,'（§1–§13）</title>','（§1–§14）</title>')
bio=sub(bio,'<!-- FINAL:END -->','<!-- FINAL:END -->\n'+section())
short={'pq-nat':'天然材料','pq-ta':'鉭','pq-metal':'金屬','pq-tact':'立體規則性','pq-plga':'PLA／PGA','pq-mn':'Mn 計算','pq-cvd':'CVD／PVD','pq-learn':'課程心得'}
bio=sub(bio,'<div class="qindex">','<ul class="toc added"><li><a href="#s14"><b>14</b>歷屆期末考卷與同學整理對照</a></li></ul>\n<div class="qindex">')
i=bio.index('板書模擬題（7 題）'); i=bio.rindex('<div class="qi-row">',0,i)
bio=bio[:i]+'<div class="qi-row"><span class="qi-lab">板書題（14 題）</span>'+''.join(f'<a class="sq" href="#{k}">{v}</a>' for k,v in [('bd-class','§1 材料分析分類 ★')]+[(b[0],b[3].split('（')[0]) for b in BD])+'</div>\n  <div class="qi-row"><span class="qi-lab">舊期末題（§14，多數期中已考）</span>'+''.join(f'<a class="pq" href="#{k}">{v}</a>' for k,v in short.items())+'</div>\n  '+bio[i:]
for sec in dict.fromkeys(o[1] for o in OV):
    t=''.join(f'<span class="xlink added2"><b>有機分析 {o[3].upper().replace("Q0","Q")}</b> {o[0]}：{o[7]}。有機寫法：{o[5]}。<a href="organic.html#{o[3]}">看有機的題目</a></span>' for o in OV if o[1]==sec)
    m=re.search(rf'<h2 id="{sec}">.*?</h2>',bio); bio=bio[:m.end()]+f'\n<div class="added">{t}</div>'+bio[m.end():]
bio=sub(bio,'核分裂能階差 ΔE','核自旋能階差 ΔE'); bio=sub(bio,'等於核分裂 ΔE','等於核自旋能階差 ΔE')
# 板書補充題放在各節結尾；手寫定位序號排在最後，舊筆跡不受影響
src0=bio
for i,at,c in [('bd-class','s2',STAR)]+[(b[0],b[1],as_card(src0,b)) for b in BD]:
    mark='<div class="part-div" id="final-part">' if at=='s7' else f'<h2 id="{at}">'
    bio=sub(bio,mark,card(c).replace('<article class="q"','<article class="q added"')+'\n'+mark)
pp,pj=practice('bio',12,'生醫可用中文作答。直接寫在題目下方，寫完再看答案。<br>今年範圍：11/25、12/02、12/16 的板書，加上參考書 Ch12、Ch13。')
bio=sub(bio,'<h1>',pp+'\n<h1>')
# 題目中譯與中文作答放進 .ins；原本的中英夾雜答案收進 .oldwrap（上面有舊筆跡時才顯示）
for k,zh in BQ.items():
    if k not in BA: continue
    a=bio.index(f'<article class="q" id="{k}">'); e=bio.index('</article>',a); c=bio[a:e]
    m=re.search(r'\n  <div class="ans">[\s\S]*?</div>\n(?=\s*<div class="short">)',c); assert m and m[0].count('<div')==1,k
    old=m[0].strip(); assert '考卷寫法' in old
    old=old.replace('<div class="ans">','<div class="ans oldans">').replace('考卷寫法','中英對照',1)
    fig=f'<div class="pfig">{FIG1}</div>' if k=='pq-fig1' else ''
    ins='<div class="ins"><p class="qzh">'+zh+'</p>'+'<div class="ans"><span class="lab">考卷寫法（中文作答）</span>'+''.join(f'<p>{x}</p>' for x in BA[k])+'</div></div>'+fig
    if k in AFIG: ins+='<div class="fig bdfig afig">'+figs(src0,(k,'',AFIG[k]))+'</div>'
    c=c[:m.start()]+'\n  '+ins+'\n  <div class="oldwrap">'+old+'</div>\n'+c[m.end():]
    bio=bio[:a]+c+bio[e:]
assert bio.count('class="qzh"')==39
# 自測也要看得到題目中譯
bio=sub(bio,"card.querySelector('.qen').cloneNode(true),reveal,answer","card.querySelector('.qen').cloneNode(true),card.querySelector('.qzh').cloneNode(true),...[...card.querySelectorAll('.pfig')].map(x=>x.cloneNode(true)),reveal,answer")
bio=sub(bio,"if(!child.matches('.qtag,.qen'))","if(!child.matches('.qtag,.qen,.qzh,.pfig,.pbar,.pad'))")
# 自測只抽今年範圍內的題目
bio=sub(bio,"  let index=0;\n  function question(i){","  {const gone="+json.dumps(OUT)+";cards.splice(0,cards.length,...cards.filter(c=>!gone.includes(c.id)))}\n  let index=0;\n  function question(i){")
# 手寫筆跡：位置一律換算成舊版面的座標存放，插入新內容後舊筆跡仍落在原本的字上
bio=sub(bio,"  const panes=Array.from(wrap.querySelectorAll('.tbl,.eqblock'));",'''  const panes=Array.from(wrap.querySelectorAll('.tbl,.eqblock'));
  function moved(el){
    const w=el&&el.querySelector(':scope > .oldwrap');
    if(!w)return null;
    const box=s=>el.querySelector(s).getBoundingClientRect(),r=el.getBoundingClientRect();
    const mg=(s,p)=>parseFloat(getComputedStyle(el.querySelector(s))[p])||0;
    const q=box(':scope > .qen'),ins=box(':scope > .ins'),old=box('.oldans'),sh=box(':scope > .short');
    const g=Math.max(mg(':scope > .qen','marginBottom'),10),a0=q.bottom-r.top+g,s0=a0+old.height+10;
    return {w,a0,s0,insTop:ins.top-r.top,insBottom:ins.bottom-r.top,keep:w.classList.contains('keep'),dOld:old.top-r.top-a0,dShort:sh.top-r.top-s0,oldBottom:old.bottom-r.top};
  }
  function shiftOf(st,m){
    if(!m||st.z)return 0;
    const y=st.p[0][1];
    return y<m.a0-3?0:y<m.s0-5?m.dOld:m.dShort;
  }
  let seen=null,seenN=-1;
  function keepOld(){
    if(seen===state.strokes&&seenN===state.strokes.length)return;
    seen=state.strokes;seenN=seen.length;
    const on=new Set();
    for(const st of seen){const m=moved(anchors[st.a]);if(m&&!st.z&&st.p[0][1]>=m.a0-3&&st.p[0][1]<m.s0-5)on.add(m.w)}
    wrap.querySelectorAll('.oldwrap').forEach(w=>w.classList.toggle('keep',on.has(w)));
  }''')
bio=sub(bio,'''    const pane=panes[st.pane];
    if(!pane)return r;''','''    const dy=shiftOf(st,moved(anchors[st.a]));
    if(dy)r={left:r.left,right:r.right,top:r.top+dy,bottom:r.bottom+dy};
    const pane=panes[st.pane];
    if(!pane)return r;''')
bio=sub(bio,'''    if(state.hidden)return;
    // Cache''','''    if(state.hidden||document.body.matches('.practice,.cram'))return;
    keepOld();
    // Cache''')
bio=sub(bio,"    activeAnchorRect=anchors[aIdx].getBoundingClientRect();",'''    activeAnchorRect=anchors[aIdx].getBoundingClientRect();
    const mv=moved(anchors[aIdx]);let onNew=0;
    if(mv){
      const y=e.clientY-activeAnchorRect.top;
      if(y>=mv.insTop&&y<mv.insBottom)onNew=1;
      else if(y>=mv.insBottom){const d=mv.keep&&y<mv.oldBottom?mv.dOld:mv.dShort;activeAnchorRect={left:activeAnchorRect.left,top:activeAnchorRect.top+d}}
    }''')
# 練習與背誦模式不攔筆的點擊，按鈕才按得動
bio=sub(bio,"if(e.pointerType==='pen'&&state.tool!=='scroll'){","if(e.pointerType==='pen'&&state.tool!=='scroll'&&!document.body.matches('.practice,.cram')){")
bio=sub(bio,"p:[[dx,dy,pr]]};","p:[[dx,dy,pr]]};\n    if(onNew)activeStroke.z=1;")
bio=sub(bio,"    if(state.tool==='scroll')return false;","    if(state.tool==='scroll'||document.body.matches('.practice,.cram'))return false;")
c=bio.count("    if(state.tool==='scroll')return;\n"); assert c==1,c
bio=sub(bio,"    if(state.tool==='scroll')return;\n","    if(state.tool==='scroll'||document.body.matches('.practice,.cram'))return;\n")
bio=bio.replace('</body>',pj+'</body>')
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
org=sub(org,'</style></head><body>',BAR+XL+PCSS+'''
body.practice aside,body.practice .wrap>:not(section.ch,#ppanel,.phead),body.practice section.ch:not(#ch5,#ch6,#ch7,#past),body.practice section.ch>:not(article.q){display:none!important}
body.practice .app{display:block}
body.practice article.q:not(.open)>:not(.qhead,.pbar,.pad),body.practice :is(.done-toggle,.badge,.star){display:none!important}
.ans p{margin:5px 0}.zhref{margin-top:10px}.zhref summary{cursor:pointer;font-weight:600;padding:6px 0}.short .en{color:var(--ink);font-size:1em}.short .zh{color:var(--muted);font-size:.94em}
.qhead .qzh{flex-basis:100%;margin:4px 0 0;font-family:var(--body)}
'''+'</style></head><body>\n'+bar('organic.html'))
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
def lines(en):
    en=re.sub(r'\s+(?=[①②③④⑤])','\n',en.strip()); return [x.strip() for x in en.split('\n') if x.strip()]
cards=re.findall(r'<article class="q" id="(q\d+)"',org); assert set(cards)==set(OQ)
for q in cards:
    a=org.index(f'<article class="q" id="{q}"'); e=org.index('</article>',a); c=org[a:e]
    c=sub(c,'<div class="qen">','<div class="qen" lang="en">')
    i=c.index('<div class="qen"'); j=c.index('</div>',i)+6; c=c[:j]+f'\n    <p class="qzh">{OQ[q]}</p>'+c[j:]
    m=re.search(r'<div class="ans"><b class="lab">考卷寫法</b>([\s\S]*?)<br>\s*<b>English：</b>([\s\S]*?)</div>',c); assert m and '<div' not in m[2],q
    en=m[2].replace('\n',' ')
    if q=='q19': en=en.replace(' <b>(b)','\n<b>(b)') if ' <b>(b)' in en else en.replace(' (b) Standard','\n(b) Standard')
    if q=='q21': en=en.replace(' <b>(B)','\n<b>(B)') if ' <b>(B)' in en else en.replace(' (B) Comparison','\n(B) Comparison')
    if q=='q23': en=re.sub(r'\s(?=(?:<b>)?\([1-6]\) )','\n',en)
    if q=='q20': en=en.replace(' Deviations arise','\nDeviations arise')
    L=lines(en)
    for x in L:
        for t in ('b','sub','sup','i','span'): assert len(re.findall(rf'<{t}[ >]',x))==x.count(f'</{t}>'),(q,t,x[:90])
    new='<div class="ans" lang="en"><b class="lab">Exam answer</b>'+''.join(f'<p>{x}</p>' for x in L)+f'<details class="zhref" lang="zh-Hant"><summary>中文對照</summary>{m[1]}</details></div>'
    c=c[:m.start()]+new+c[m.end():]
    c,n=re.subn(r'(<p class="zh">[\s\S]*?</p>)(\s*)(<p class="en">[\s\S]*?</p>)',r'\3\2\1',c,count=1); assert n==1,q
    org=org[:a]+c+org[e:]
op,oj=practice('org',12,'有機要用全英文作答。直接寫在題目下方，寫完再看答案。<br>今年期末講義是 CH5 Raman、CH6 熱分析、CH7 質譜。')
org=sub(org,'<main><div class="wrap">','<main><div class="wrap">\n'+op)
i=org.rindex('</body>'); org=org[:i]+oj+org[i:]
for l in course.L:
    a=org.index(f'<article class="q" id="{l["ref"]}"'); e=org.index('<div class="ans"',a)
    org=org[:e]+f'<div class="xlink"><b>第一次讀先看教學</b> <a href="guide.html#{l["id"]}">{l["t"]}（動畫）</a></div>\n  '+org[e:]
guide=course.page(bar('guide.html'),BAR,PCSS[PCSS.index('/* 手寫作答區'):],(B/'pad.js').read_text(encoding='utf-8').replace('__PFX__','guide'),SITE)
# ---------- 首頁 ----------
nb=len(re.findall(r'<article class="q[ "]',bio)); no=len(re.findall(r'<article class="q"',org)); assert (nb,no)==(39,27)
gone=[q for v in PORDER.values() for g in v if g[1]=='out' for q in g[2]]
rows=''.join(f'''<article class="{o[6]}"><h3>{o[0]}<span>{REL[o[6]]}</span></h3><p class="say">{o[7]}</p>
<div class="two"><p><a href="bio.html#{o[1]}">生醫 {o[2]}</a>{o[4]}</p><p><a href="organic.html#{o[3]}">有機 {o[3].upper().replace("Q0","Q")}</a>{o[5]}</p></div></article>''' for o in OV)
home=(B/'home.html').read_text(encoding='utf-8')
for k,v in {'{{BAR}}':bar('index.html'),'{{BARCSS}}':BAR,'{{ROWS}}':rows,'{{NB}}':str(nb-NOUT['bio']),'{{NO}}':str(no-NOUT['org']),'{{GONE}}':json.dumps(gone),'{{N}}':str(len(OV))}.items(): home=home.replace(k,v)
assert '{{' not in home
for n,s in (('index.html',home),('bio.html',bio),('organic.html',org),('guide.html',guide)): (SITE/n).write_text(s,encoding='utf-8',newline='\n')
shutil.copytree(ROOT/'organic-analysis-final/slides',SITE/'slides',dirs_exist_ok=True); (SITE/'.nojekyll').touch()
# ---------- 檢查 ----------
pages={n:(SITE/n).read_text(encoding='utf-8') for n in ('index.html','bio.html','organic.html','guide.html')}
ids={n:re.findall(r'\bid="([^"$+\']+)"',re.sub(r'<script[\s\S]*?</script>','',s)) for n,s in pages.items()}
dyn=set(re.findall(r"add\('[^']+','([^']+)'",pages['bio.html']))
bad=[]
for n,s in pages.items():
    bad+= [(n,'dup',x) for x in set(ids[n]) if ids[n].count(x)>1]
    for h in re.findall(r'href="([^"]+)"',re.sub(r'<script[\s\S]*?</script>','',s)):
        if h.startswith(('http','data:','mailto')): continue
        f,_,a=h.partition('#'); f=f or n
        if not (SITE/f).exists(): bad.append((n,'file',h))
        elif a and a!='practice' and a not in ids.get(f,[]) and a not in dyn: bad.append((n,'anchor',h))
print({n:len(s) for n,s in pages.items()},'cards',nb,no,'overlap',len(OV)); print('問題',bad)
