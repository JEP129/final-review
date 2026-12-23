# 有機練習頁 exam.html：今年範圍（CH5–CH7）的考古題＋老師星號題。build.py 呼叫 page()
# 題目英文照原卷逐字抄。ref＝教學課次，逐點詳解在 exam_pts.py，樣本兩題寫在這裡。
# pts：每點 (考卷英文, 中文意思, 為什麼)；mc：每個選項 (英文, 中文, 對不對, 原因)
import re, pathlib
import course
from exam_pts import P as PTS
G=course.G; LES={l['id']:l for l in course.L}
RI='哪些訊號屬於 Raman inactive（Raman 看不到）？'
PAST=[
dict(id='q04',s='IR 和 Raman 的機制',src='考卷一（二）10%',ref='g01',
 en='Please describe the difference in mechanism between infrared spectroscopy and Raman spectroscopy in detail.',zh='請詳細說明紅外光譜和 Raman 光譜在機制上的差異。'),
dict(id='q05',s='Raman inactive ①',src='考卷一（八）10%',ref='g02',en='[Multiple choice] Which signals belong to Raman inactive:',zh=RI,mc=[
 ('(a) H₂ stretching vibration','H₂ 伸縮振動',0,'鍵拉長時極化率變大，看得到。'),
 ('(b) SO₂ asymmetric stretching','SO₂ 非對稱伸縮',0,'SO₂ 是彎的，沒有對稱中心，看得到。'),
 ('(c) CO₂ symmetric stretching','CO₂ 對稱伸縮',0,'兩邊一起拉長，極化率跟著變，看得到。'),
 ('(d) H₂O symmetric stretching','H₂O 對稱伸縮',0,'H₂O 是彎的，沒有對稱中心，看得到。'),
 ('(e) CO₂ asymmetric stretching','CO₂ 非對稱伸縮',1,'一邊長、一邊短，極化率的變化互相抵消，看不到。')]),
dict(id='p26',s='Raman inactive ②',src='考卷二（六）10%',ref='g02',en='[Multiple choice] Which signals belong to Raman inactive:',zh=RI,mc=[
 ('(a) H₂O asymmetric stretching','H₂O 非對稱伸縮',0,'H₂O 沒有對稱中心，看得到。筆記旁邊的鉛筆字選了 (a)，不要跟著選。'),
 ('(b) CO₂ out of plane bending','CO₂ 面外彎曲',1,'CO₂ 有對稱中心，彎曲時偶極矩改變，只有 IR 看得到。'),
 ('(c) CO₂ symmetric stretching','CO₂ 對稱伸縮',0,'兩邊一起拉長，極化率跟著變，看得到。'),
 ('(d) SO₂ symmetric stretching','SO₂ 對稱伸縮',0,'SO₂ 沒有對稱中心，看得到。'),
 ('(e) H₂ stretching vibration','H₂ 伸縮振動',0,'鍵拉長時極化率變大，看得到。'),
 ('(f) CO₂ asymmetric stretching','CO₂ 非對稱伸縮',1,'一邊長、一邊短，極化率的變化互相抵消，看不到。')]),
dict(id='p27',s='Stokes、FTIR、去偏振比',src='考卷二（七）10%',ref='g03',ref2='g04',anims='scatter ftir depol',en='[Multiple choice] Please select the correct item:',zh='選出正確的敘述：',mc=[
 ('(a) the energy of Stokes line is larger than that of Anti-Stokes line','Stokes 線的能量比 anti-Stokes 線大',0,'Stokes 光留了 ΔE 給分子，能量比較小。比較大的是它的強度。'),
 ('(b) Rayleigh scattering belongs to inelastic scattering','Rayleigh 散射屬於非彈性散射',0,'Rayleigh 散射前後能量一樣，是彈性散射（elastic scattering）。'),
 ('(c) FTIR belongs to non-dispersive IR','FTIR 屬於非分光式 IR',1,'FTIR 用干涉儀（interferometer），沒有用光柵或稜鏡把波長分開。'),
 ('(d) depolarization ratio can be used to verify the symmetry of molecular structure','去偏振比可以用來驗證分子結構的對稱性',1,'比值跟振動的對稱性有關。CCl₄ 對稱的 459 cm⁻¹ 只有 0.005，非對稱的 218、314 cm⁻¹ 約 0.75。')]),
dict(id='q08',draw=1,anims='dtadraw',s='畫高分子的 DTA 圖',src='新考古 (6) 10%・CH6 三顆星 p.21',ref='g09',
 en='Please draw the signals of a crystalline polymer from DTA analysis.',zh='請畫出結晶高分子在 DTA 分析中的訊號。',pts=[
 ('Plot <b>ΔT = T<sub>s</sub> − T<sub>r</sub></b> against temperature. <b>Exothermic</b> is up and <b>endothermic</b> is down.','縱軸 ΔT，橫軸溫度。放熱朝上，吸熱朝下。','T<sub>s</sub> 是樣品溫度，T<sub>r</sub> 是參考物溫度。樣品放熱時比參考物熱，線就往上。'),
 ('<b>Glass transition (T<sub>g</sub>):</b> a small <b>downward step in the baseline</b>, with <b>no peak</b>.','玻璃轉移：往下一小階，沒有峰。','T<sub>g</sub> 沒有吸熱或放熱（ΔH = 0），只是熱容變大，樣品升溫慢一點，基線就停在比較低的位置。'),
 ('<b>Crystallization (T<sub>c</sub>):</b> an <b>upward exothermic peak</b>. The chains form crystals and release heat.','結晶：峰朝上。分子鏈排成晶體，放出熱。','過了 T<sub>g</sub>，鏈段能動了，才有辦法排整齊。'),
 ('<b>Melting (T<sub>m</sub>):</b> a <b>downward endothermic peak</b>. The crystals absorb heat and melt.','熔化：峰朝下。晶體吸熱。','拆開排好的晶體要給熱，樣品暫時比參考物冷。'),
 ('<b>Oxidation:</b> an <b>upward exothermic peak</b> in air. In N₂ there is <b>no oxidation</b>, so this peak becomes a flat line.','氧化：在空氣中峰朝上。在氮氣中不會氧化，這個峰變成平線。','氧化會放熱。講義圖在峰下面多畫一條平線，標 No oxidation。'),
 ('<b>Decomposition:</b> the curve goes <b>down</b> at high temperature.','分解：最後線往下掉。','講義圖這樣畫。實際上分解可能吸熱，也可能放熱。')],
 trap='把 T<sub>g</sub> 畫成尖峰，或忘了在縱軸標出放熱、吸熱的方向。五個訊號要畫在同一條連續的線上。'),
dict(id='q11',s='MDSC 和傳統 DSC',src='考卷一（六）10%',ref='g12',
 en='Please write the mechanism of modulated DSC (MDSC) and explain the difference in MDSC signal compared to that of traditional DSC.',zh='請寫出調變式 DSC（MDSC）的機制，並解釋它的訊號和傳統 DSC 有什麼不同。'),
dict(id='n5',s='MDSC 兩種訊號',src='新考古 (5) 10%・CH6 p.31–35',ref='g12',
 en='Please carefully describe the mechanism of modulated DSC (no need to draw), and describe which signals of a crystalline polymer belong to reverse type and non-reverse type, respectively.',
 zh='請仔細說明調變式 DSC 的機制（不用畫圖），並分別說明結晶高分子的哪些訊號屬於 reverse type，哪些屬於 non-reverse type。',pts=[
 ('MDSC <b>adds a sine wave to the linear temperature ramp</b>. This gives small heating and cooling cycles.','在等速升溫上加一個正弦波，變成小小的升溫、降溫循環。','一般 DSC 只有等速升溫，兩種熱疊在一起，分不開。讓溫度上下抖，才看得出誰會跟著抖。'),
 ('The total heat flow has two parts: a <b>heat capacity</b> part and a <b>kinetic</b> part.<br>dH/dt = C<sub>p</sub>(dT/dt) + f(T, t)','總熱流有兩部分：熱容和動力學。','C<sub>p</sub> 是熱容，dT/dt 是升溫速率，f(T, t) 是動力學。熱容部分是樣品升溫本來就要的熱，升溫忽快忽慢，它就跟著變。動力學部分是樣品自己在變化，例如結晶，通常跟不上。'),
 ('A <b>Fourier transform</b> separates them into <b>reversing</b> (heat capacity) and <b>nonreversing</b> (kinetic) heat flow.','用傅立葉轉換拆成 reversing（熱容）和 nonreversing（動力學）兩條。','考卷寫 reverse type、non-reverse type，就是講義的 reversing、nonreversing。'),
 ('<b>Reversing:</b> glass transition (<b>T<sub>g</sub></b>) and melting (<b>T<sub>m</sub></b>).','Reversing：玻璃轉移和熔化。','T<sub>g</sub> 就是熱容改變。講義圖中，熔化的大峰也在這條，nonreversing 那條只有一個小峰。'),
 ('<b>Nonreversing:</b> crystallization (<b>T<sub>c</sub></b>).','Nonreversing：結晶。','分子鏈要花時間才排得好，跟不上溫度的快速起伏。')],
 trap='把 T<sub>m</sub> 放到 nonreversing。照講義 p.34，它在 reversing。'),
dict(id='n3',draw=1,anims='dfm dfray focalx',s='畫雙聚焦質量分析器',src='新考古 (3) 10%・CH7-2 p.66–68',ref='g20',
 en='Please draw and carefully describe the mechanism for double focusing mass analyzer.',zh='請畫出雙聚焦質量分析器，並仔細說明它的機制。'),
dict(id='n9',s='質譜觀念選擇題',src='新考古 (9) 10%',ref='g19',anims='esi restof appi',en='[Multiple choice] Please select the correct item:',zh='選出正確的敘述：',mc=[
 ('(a) Electrospray ionization is easy to induce serious sample degradations.','電灑游離容易造成樣品嚴重降解',0,'ESI 很溫和，碎片很少。'),
 ('(b) Field ionization belongs to hard source.','場游離屬於硬游離',0,'FI 是軟游離。硬的是 EI。'),
 ('(c) The resolution of quadrupole mass analyzer is higher than that of time-of-flight mass analyzer.','四極柱的解析度比飛行時間高',1,'講義 CH7-1 p.43 寫 TOF 的解析度比四極柱差。'),
 ('(d) Atmospheric pressure photoionization (APPI) uses low energy electrons to ionize samples.','APPI 用低能電子游離樣品',0,'APPI 用紫外光。photo 就是光。'),
 ('(e) MALDI is easy to obtain multiple-charged ions.','MALDI 容易得到多價離子',0,'MALDI 主要是單價離子。容易得到多價離子的是 ESI。'),
 ('(f) Field desorption method is easy to obtain multiple-charged ions.','場脫附容易得到多價離子',0,'FD 主要是單價的 (M+H)⁺。')]),
]
# 老師星號題：題目和英文寫法直接用教學課的；q01 的課文是選擇題，題目另寫
STAR=[('q01','g03','Stokes 能階圖'),('q03','g04','去偏振比'),('q02','g05','波動模型'),('q18','g06','彈簧模型與自由度'),('q06','g07','熱天平'),('q07','g08','DTA 原理'),('q09','g10','兩種 DSC'),('q10','g11','DSC 校正與結晶度'),('q12','g13','EI'),('q13','g14','CI、FI、FD'),('q14','g15','MALDI 與 FAB'),('q15','g16','四極柱'),('q16','g17','TOF'),('q17','g18','磁扇形與四種比較')]
OWN={'q01':('Please plot the energy-level diagram of Rayleigh, Stokes, and Anti-Stokes scattering. Explain why Stokes lines are stronger, how temperature affects the ratio, and when Anti-Stokes lines are used.','請畫出 Rayleigh、Stokes、anti-Stokes 散射的能階圖，並解釋為什麼 Stokes 線較強、溫度如何影響兩者的比值，以及什麼時候會用 anti-Stokes 線。')}
DRAW={'q01':'ramandraw'}
C=[dict(c,k='past') for c in PAST]
for i,g,s in STAR:
    l=LES[g]; en,zh=OWN.get(i,(l['en'],l['zh']))
    C.append(dict(id=i,k='star',s=s,src=re.sub(r'^考古[^・]*・','',l['src']),ref=g,en=en,zh=zh.split('（上一題')[0]))
    if i in DRAW: C[-1].update(draw=1,anims=DRAW[i])
for c in C:
    if c['id'] in PTS: c['pts'],c['trap']=PTS[c['id']]
CARD={}
for c in C: CARD.setdefault(c['ref'],c['id'])
CARD['g04']='p27'
UP=str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻','0123456789+−'); DN=str.maketrans('₀₁₂₃₄₅₆₇₈₉','0123456789')
def fmt(t):
    # Unicode 上下標字太小，換成 sup／sub；短式子不斷行
    t=re.sub('[⁰¹²³⁴-⁹⁺⁻]+',lambda m:f'<sup>{m[0].translate(UP)}</sup>',t); t=re.sub('[₀-₉]+',lambda m:f'<sub>{m[0].translate(DN)}</sub>',t)
    t=re.sub(r'\bv = ([01])',lambda m:f'v\u00a0=\u00a0{m[1]}',t); return re.sub(r'hν (<b>)?([−+±]) ΔE',lambda m:f'hν\u00a0{m[1] or ""}{m[2]}\u00a0ΔE',t)
def anims(c):
    a=c['anims'].split() if 'anims' in c else re.findall(r'\[\[anim:(\w+)\]\]',LES[c['ref']]['body'])
    return ''.join(f'<div class="ga" data-anim="{x}"></div>' for x in a)
def sol(c):
    if 'mc' in c: return anims(c)
    rows=''.join(f'<li><label><input type="checkbox"><span class="n">{"①②③④⑤⑥⑦"[i]}</span><span lang="en">{en}</span></label><div><p>{zh}</p><p class="why">{w}</p></div></li>' for i,(en,zh,w) in enumerate(c['pts']))
    t=f'<ol class="pts full">{rows}</ol><p class="trap"><b>容易寫錯</b>{c["trap"]}</p>'
    return anims(c)+t if c.get('draw') else t+anims(c)
def card(c,n):
    opt=''
    if 'mc' in c: opt='<div class="opts" role="group" aria-label="選項，可複選">'+''.join(f'<button type="button" aria-pressed="false" data-ok="{ok}"><span lang="en">{en}</span><span class="oz">{zh}</span><span class="ow" hidden>{w}</span></button>' for en,zh,ok,w in c['mc'])+'</div>'
    show='<button type="button" class="main show">對答案</button>'+('<p class="verdict" aria-live="polite"></p>' if opt else '')
    sl=''.join(f'<a href="slides/{s}.webp" target="_blank"><img src="slides/{s}.webp" loading="lazy" alt="講義圖 {s}" width="900" height="696"></a>' for s in LES[c['ref']]['slides'].split())
    opt=fmt(opt); en,zh,body=fmt(c['en']),fmt(c['zh']),fmt(sol(c))
    more=''.join(f'<a href="guide.html#{g}">{LES[g]["t"]}（教學）</a>' for g in (c['ref'],c.get('ref2')) if g)
    return f'''<article class="q {c['k']}" id="{c['id']}" data-mc="{int('mc' in c)}">
<header><h2><b>{n}</b>{c['s']}</h2><p>{c['src']}</p></header>
<div class="ask"><p lang="en">{en}</p><p>{zh}</p></div>
{opt+show if opt else ''}<div class="slot"></div>
{'' if opt else show}
<div class="sol" hidden>{body}
<details class="src"><summary>講義原圖</summary><div class="sl">{sl}</div></details>
<p class="more">{more}</p>
<div class="rate"><button type="button" data-v="y">寫得出來</button><button type="button" data-v="n">寫不出來</button><button type="button" class="hide">收起答案</button></div></div>
</article>'''
def page(bar,barcss,padcss,padjs,site):
    js=''.join((G/f'{n}.js').read_text(encoding='utf-8')+'\n' for n in ('engine','raman','thermal','mass'))
    ids=[c['id'] for c in C]; assert len(ids)==len(set(ids))
    for c in C:
        assert any(o[2] for o in c['mc']) if 'mc' in c else c['pts'] and c['trap'],c['id']
        for x in c.get('pts',[]):
            for y in x:
                for t in ('b','sub','sup'): assert y.count(f'<{t}>')==y.count(f'</{t}>'),(c['id'],y)
        for a in re.findall(r'data-anim="(\w+)"',anims(c)): assert re.search(rf"add\(['\"]{a}['\"]",js),a
    P=[c for c in C if c['k']=='past']; S=C[len(P):]
    nav=lambda L,o: ''.join(f'<a href="#{c["id"]}" data-g="{c["id"]}"><b>{o+i}</b>{c["s"]}</a>' for i,c in enumerate(L,1))
    pad='body .pad{display:block!important;margin:14px 0}\n'
    return f'''<!doctype html>
<html lang="zh-Hant"><head><meta charset="utf-8"><title>有機分析練習</title>
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+TC:wght@400;500;700&family=Noto+Serif+TC:wght@700&display=swap">
<style>{barcss}{padcss}{(G/'course.css').read_text(encoding='utf-8')}{pad}{(G/'exam.css').read_text(encoding='utf-8')}</style></head><body>
{bar}
<main>
<h1 class="top">有機分析練習</h1>
<p class="lead">先用英文寫，再對答案。今年講義是 CH5 Raman、CH6 熱分析、CH7 質譜，期中考過的題目不放。</p>
<nav class="idx" aria-label="題目"><h3>考古題</h3><div>{nav(P,0)}</div><h3>老師星號</h3><div>{nav(S,len(P))}</div></nav>
<div class="ctl"><button type="button" data-f="all">全部</button><button type="button" data-f="past">考古題</button><button type="button" data-f="n">寫不出來的</button><button type="button" data-f="paper">抽 8 題模擬考</button><button type="button" class="time">開始計時</button><output class="clock"></output></div>
<p class="none" hidden>目前沒有標「寫不出來」的題目。</p>
{''.join(card(c,i) for i,c in enumerate(C,1))}
</main>
<script>
{js}</script>
<script>
{padjs}
{(G/'exam.js').read_text(encoding='utf-8')}
</script>
</body></html>'''
