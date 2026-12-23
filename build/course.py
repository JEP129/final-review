# 有機教學頁：build.py 呼叫 page(bar)。內容在 guide/raman.py、thermal.py、mass.py，動畫在同名 .js
import re, pathlib, runpy, json
G=pathlib.Path(__file__).parent/'guide'
_r,_t,_m=(runpy.run_path(str(G/f'{n}.py')) for n in ('raman','thermal','mass'))
L=_r['L']+_t['L']+[_r['MDSC']]+_m['L']
CH=[('ch5','CH5 Raman'),('ch6','CH6 熱分析'),('ch7','CH7 質譜')]
CSS=(G/'course.css').read_text(encoding='utf-8')
def check(site):
    ids=[l['id'] for l in L]; assert ids==[f'g{i:02d}' for i in range(1,len(L)+1)],ids
    js=''.join((G/f'{n}.js').read_text(encoding='utf-8') for n in ('raman','thermal','mass'))
    for l in L:
        for s in l['slides'].split(): assert (site/f'slides/{s}.webp').exists(),(l['id'],s)
        for a in re.findall(r'\[\[anim:(\w+)\]\]',l['body']): assert re.search(rf"add\(['\"]{a}['\"]",js),a
        plain=re.sub(r'<[^>]+>','',' '.join(l['ans'])).lower().replace('&gt;','>')
        for f in l['fill']:
            for w in re.findall(r'\{\{(.+?)\}\}',f): assert w.lower() in plain,(l['id'],w)
VDIR=pathlib.Path(__file__).parent.parent/'videos'; VID=json.loads((VDIR/'list.json').read_text(encoding='utf-8'))
def video(k,t):
    s=VID[k][1]; f=VDIR/f'{k}.mp4'; v=f'{f.stat().st_size:x}'  # 換新片時網址跟著變，不會看到舊的暫存
    return f'<button type="button" class="vid" data-v="videos/{k}.mp4?{v}" aria-label="播放影片：{t}"><img src="videos/{k}.jpg?{v}" loading="lazy" alt="" width="960" height="540"><span>播放影片　{s//60}:{s%60:02d}</span></button>'
def PRACTICE(l):
    import exam
    q=exam.CARD.get(l['id']); return f'　<a href="exam.html#{q}">去練習這一題</a>' if q else ''
def lesson(l,n):
    past='past' in l['tag']; star='star3' in l['tag'] and '★★★' or 'star' in l['tag'] and '★' or ''
    chip=('<span class="chip past">考古題</span>' if past else '')+(f'<span class="chip star">{star} 老師標記</span>' if star else '')
    body=re.sub(r'\[\[anim:(\w+)\]\]',r'<div class="ga" data-anim="\1"></div>',l['body']).replace('<table>','<div class="tw"><table>').replace('</table>','</table></div>')
    mc=''
    if 'mc' in l:
        m=l['mc']; mc=f'<div class="mc"><h3>{m["zh"]}</h3>'+''.join(f'<button type="button" data-ok="{ok}"><span lang="en">{t}</span><i hidden>{"選。" if ok else "不選。"}{w}</i></button>' for t,ok,w in m['items'])+'</div>'
    fill=''.join('<li>'+re.sub(r'\{\{(.+?)\}\}',r'<button type="button" class="bl" aria-label="顯示答案"><span>\1</span></button>',f)+'</li>' for f in l['fill'])
    sl=''.join(f'<a href="slides/{s}.webp" target="_blank"><img src="slides/{s}.webp" loading="lazy" alt="講義圖 {s}" width="900" height="696"></a>' for s in l['slides'].split())
    return f'''<article class="q" id="{l['id']}">
<header><p class="meta"><b>第 {n} 課</b>{chip}<span>{l['src']}</span></p><h2>{l['t']}</h2></header>
<div class="ask"><p lang="en">{l['en']}</p><p>{l['zh']}</p></div>
{video(l['id'],l['t'])}
<div class="teach">{body}</div>
<div class="ans" lang="en"><h3 lang="zh-Hant">考卷寫法</h3>{''.join(f'<p>{x}</p>' for x in l['ans'])}</div>
<p class="mem"><b>記法</b>{l['mem']}</p>
{mc}<div class="fill"><h3>先想，再點空格看答案</h3><ol lang="en">{fill}</ol></div>
<div class="act"><button type="button" class="wbtn">不看答案，寫一次</button><label><input type="checkbox" class="ok">會了</label></div>
<div class="slot"></div>
<details class="src"><summary>講義原圖</summary><div class="sl">{sl}</div></details>
<p class="more"><a href="organic.html#{l['ref']}">更詳細的解說</a>{PRACTICE(l)}</p>
</article>'''
def page(bar,barcss,padcss,padjs,site):
    check(site); n=0; toc=''; main=''
    for c,t in CH:
        toc+=f'<div><h3>{t}</h3><ol>'; main+=f'<h1 class="cht" id="{c}">{t}</h1>'
        for l in L:
            if l['ch']!=c: continue
            n=int(l['id'][1:]); k='<b class="past">考古</b>' if 'past' in l['tag'] else '<b class="star">'+('★★★' if 'star3' in l['tag'] else '★')+'</b>'
            toc+=f'<li value="{n}"><a href="#{l["id"]}" data-g="{l["id"]}">{l["t"]}</a>{k}</li>'; main+=lesson(l,n)
        toc+='</ol></div>'
    js=''.join((G/f'{f}.js').read_text(encoding='utf-8')+'\n' for f in ('engine','raman','thermal','mass'))
    return f'''<!doctype html>
<html lang="zh-Hant"><head><meta charset="utf-8"><title>有機分析教學</title>
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+TC:wght@400;500;700&family=Noto+Serif+TC:wght@700&display=swap">
<style>{barcss}{padcss}{CSS}</style></head><body>
{bar}
<main>
<h1 class="top">有機分析教學</h1>
<p class="lead">每課從題目開始，看影片或讀解說，最後用英文寫一次。時間不夠就先讀標「考古」的九課，再讀打星號的。</p>
<nav class="toc" aria-label="課程目錄">{toc}</nav>
<section class="ov"><h2>先看總覽：六台儀器一次看懂</h2>{video('g00','六台儀器一次看懂')}</section>
{main}
</main>
<script>
{js}
document.querySelectorAll('.ga').forEach(GA.mount);
</script>
<script>
{padjs}
{(G/'course.js').read_text(encoding='utf-8')}
</script>
</body></html>'''
