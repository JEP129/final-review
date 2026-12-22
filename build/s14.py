# §14：期末考古題中，生醫站原本沒有的 8 題（內容取自 biomaterials-midterm.html PE10–PE16，課本頁碼照原站）
TACT = '''<svg viewBox="0 0 300 240" role="img" aria-label="三種立體規則性：等規側基同側、對規左右交替、雜規亂排">
<text x="12" y="13" class="sm">① Isotactic: same side</text>
<path d="M20 43 L280 43 M40 43 L40 32 M84 43 L84 32 M128 43 L128 32 M172 43 L172 32 M216 43 L216 32 M260 43 L260 32" class="s-ink"/>
<g class="sm" text-anchor="middle"><text x="40" y="29" class="b">R</text><text x="84" y="29" class="b">R</text><text x="128" y="29" class="b">R</text><text x="172" y="29" class="b">R</text><text x="216" y="29" class="b">R</text><text x="260" y="29" class="b">R</text></g>
<text x="12" y="78" class="sm">② Syndiotactic: alternating sides</text>
<path d="M20 108 L280 108 M40 108 L40 97 M84 108 L84 120 M128 108 L128 97 M172 108 L172 120 M216 108 L216 97 M260 108 L260 120" class="s-ink"/>
<g text-anchor="middle"><text x="40" y="94" class="b">R</text><text x="84" y="133" class="b">R</text><text x="128" y="94" class="b">R</text><text x="172" y="133" class="b">R</text><text x="216" y="94" class="b">R</text><text x="260" y="133" class="b">R</text></g>
<text x="12" y="156" class="sm">③ Atactic: random sides</text>
<path d="M20 186 L280 186 M40 186 L40 175 M84 186 L84 175 M128 186 L128 198 M172 186 L172 175 M216 186 L216 198 M260 186 L260 198" class="s-ink"/>
<g text-anchor="middle"><text x="40" y="172" class="b">R</text><text x="84" y="172" class="b">R</text><text x="128" y="211" class="b">R</text><text x="172" y="172" class="b">R</text><text x="216" y="211" class="b">R</text><text x="260" y="211" class="b">R</text></g>
<text x="12" y="234" class="sm m">R = side group, line = backbone</text></svg>'''
PLGA = '''<svg viewBox="0 0 300 172" role="img" aria-label="PGA 與 PLA 重複單元並排，PLA 多一個甲基">
<text x="12" y="18" class="sm">PGA: faster</text><text x="162" y="18" class="sm">PLA: slower</text>
<path d="M16 59 H10 V119 H16 M119 59 H125 V119 H119 M166 59 H160 V119 H166 M269 59 H275 V119 H269" class="s-mut"/>
<g text-anchor="middle"><text x="28" y="94">O</text><text x="64" y="94">CH₂</text><text x="100" y="94">C</text><text x="100" y="60">O</text>
<text x="178" y="94">O</text><text x="214" y="94">CH</text><text x="250" y="94">C</text><text x="250" y="60">O</text>
<text x="132" y="130" class="m sm">n</text><text x="282" y="130" class="m sm">n</text></g>
<path d="M1 90 H20 M36 90 H50 M78 90 H93 M97 81 V65 M103 81 V65 M107 90 H137 M151 90 H170 M186 90 H202 M226 90 H243 M247 81 V65 M253 81 V65 M257 90 H287" class="s-ink"/>
<path d="M214 80 V50" class="s-red"/><text x="214" y="43" class="r" text-anchor="middle">CH₃</text>
<text x="12" y="156" class="sm">More hydrophilic</text><text x="162" y="156" class="sm">More hydrophobic</text></svg>'''

from lang import BQ
# id, 考卷, 題目, 白話標題, 白話, 名詞, 考卷寫法(中英), 圖, 簡答中, 簡答英, 出處
Q = [
('pq-nat','110-1 期末 (9) · 111-1 期末 (9)',
 'List the different criteria that natural materials need to satisfy in order for it to be used in biomedical applications. (6 factors)',
 '前三項都是「不要傷身體」','無毒、不發炎、不過敏是一組。後三項是「要有用」：夠強、細胞肯貼上去、買得起。',
 [('non-allergenic','不引發過敏'),('cell attachment','細胞附著在材料上'),('differentiation','細胞變成有特定功能的種類')],
 '''<p>① <b>無毒</b>（non-toxic）</p><p>② <b>不引發發炎</b>（non-inflammatory）</p><p>③ <b>不引發過敏</b>（non-allergenic）</p><p>④ <b>機械性質合乎需求</b>（satisfactory mechanical properties）</p><p>⑤ <b>需要時能誘導細胞貼附與分化</b>（cell attachment and differentiation）</p><p>⑥ <b>成本低</b>（low cost）</p>''','',
 '天然材料要無毒、不致炎、不致敏，機械性質足夠，需要時能讓細胞貼附與分化，而且成本低。',
 'Non-toxic, non-inflammatory, non-allergenic, satisfactory mechanical properties, able to induce cell attachment and differentiation if needed, and low cost.',
 'Agrawal Ch8 開頭 p.198。111-1 有人寫「防止細胞活動、可加工性」等六項，只拿 5/10。'),
('pq-ta','110-1 期末 (2) · 111-1 期末 (2)','What is the main advantage and disadvantage of tantalum?',
 '表面有氧化層保護，但本身不夠強','鉭的表面有穩定氧化層，像自帶一層防護漆，所以耐腐蝕、身體也能接受。缺點是拉一拉比較容易變形或斷掉。',
 [('Ta','鉭'),('yield strength','降伏強度，開始永久變形的應力'),('tensile strength','抗拉強度，能承受的最大拉應力')],
 '''<p>① <b>優點：</b>耐腐蝕性與生物相容性好，因為表面有穩定的氧化層。</p><p>② <b>缺點：</b>降伏強度與抗拉強度低（low yield and tensile strength）。</p>''','',
 '鉭耐腐蝕、生物相容性好，因為表面有穩定氧化層；缺點是降伏強度與抗拉強度低。',
 'Advantage: corrosion resistance and biocompatibility. Disadvantage: low yield and tensile strength.',
 'Agrawal §5.5 p.128。兩屆拿 10 分的答案，缺點都寫抗拉強度低。'),
('pq-metal','110-1 期末 (1) · 111-1 期末 (1)','What properties are metals used for biomedical applications should exhibit? (4 factors)',
 '放進身體後會遇到什麼？','體液會腐蝕它，免疫系統會檢查它，關節會磨它，體重會壓它。四個遭遇對應四個條件。',
 [('corrosion','腐蝕'),('wear','磨耗')],
 '''<p>① <b>高耐腐蝕性</b>（corrosion resistance）</p><p>② <b>生物相容性</b>（biocompatibility）</p><p>③ <b>高耐磨耗性</b>（wear resistance）</p><p>④ <b>優異的機械性質</b>（mechanical properties）</p>''','',
 '生醫金屬要耐腐蝕、生物相容、耐磨耗，並有優異的機械性質。',
 'High corrosion resistance, biocompatibility, high wear resistance, and excellent mechanical properties.',
 'Agrawal Ch5 開頭 p.113。只列這四項就拿 10/10，漏掉 wear resistance 的只拿 5/10。'),
('pq-tact','110-1 期末 (3) · 111-1 期末 (3)','What is the difference between isotactic, syndiotactic and atactic forms of polymers? Which are more likely to be crystalline in nature?',
 '把側基想成排隊時舉的手','全部舉同一邊，或左右輪流舉，隊伍都能靠緊。亂舉就會互相卡住，排不緊也就不容易結晶。',
 [('side group','側基，接在主鏈旁的基團'),('backbone','主鏈'),('crystalline','結晶的，鏈排列整齊')],
 '''<p>① <b>等規（isotactic）：</b>側基全部在主鏈同一側。</p><p>② <b>對規（syndiotactic）：</b>側基規則地左右交替。</p><p>③ <b>雜規（atactic）：</b>側基隨機排列。</p><p>④ <b>等規與對規較容易結晶</b>，因為排列規則，分子鏈可以緊密堆疊。</p>''',TACT,
 '等規的側基在同一側，對規左右交替，雜規亂排。前兩種排列規則、鏈能排緊，所以較容易結晶。',
 'Isotactic: same side. Syndiotactic: alternating. Atactic: random. Isotactic and syndiotactic are more likely to be crystalline.',
 'Agrawal §6.1、§6.3.2 p.138–139、145。三張小圖加最後一句結論拿 10/10；沒寫誰較易結晶的只拿 3 分。'),
('pq-plga','110-1 期末 (5) · 111-1 期末 (5)','Use the chemical structures of PLA and PGA to explain the differences in their rates of hydrolytic degradation.',
 '甲基像替酯鍵撐了一把傘','水要碰到酯鍵才能切斷鏈。PLA 多一個怕水的甲基擋在旁邊，水較難靠近，所以降解慢。',
 [('PLA','聚乳酸'),('PGA','聚乙醇酸'),('–CH₃','甲基'),('hydrophobic','疏水'),('ester bond','酯鍵，水解時斷開的鍵')],
 '''<p>先畫出兩個結構。</p><p>① <b>PLA 多一個甲基（–CH₃）側基</b>，較疏水，也擋住水接近酯鍵，所以<b>水解較慢</b>。</p><p>② <b>PGA 沒有甲基</b>，較親水，水容易接觸酯鍵，所以<b>水解較快</b>。</p>''',PLGA,
 'PLA 多一個甲基，較疏水，水不容易碰到酯鍵，所以水解較慢；PGA 沒有甲基、較親水，水解較快。',
 'The extra methyl group makes PLA more hydrophobic, so PLA degrades more slowly than PGA.',
 'Agrawal §6.4.3 p.150–151。畫出兩個結構加「多一個甲基」就拿 10/10。'),
('pq-mn','110-1 期末 (4)','Three polymer samples with the following properties are mixed together to get 1 Kg of polymer mixture. What is overall Mn?',
 '總重量除以總條數','Mn 是平均每條鏈多重，所以要先把每種樣品的重量換成鏈的莫耳數，加起來，再拿總重量去除。',
 [('M<sub>n</sub>','數均分子量'),('w<sub>i</sub>','重量分率，40% 寫成 0.40')],
 '''<p>M<sub>n</sub> = 總質量／總莫耳數 = 1 / Σ(w<sub>i</sub>/M<sub>n,i</sub>)</p><p>= 1 / [0.40/(2.3×10⁵) + 0.35/(3.2×10⁵) + 0.25/(5.1×10⁵)] = 1 / (3.323×10⁻⁶ mol/g)</p><p><b>M<sub>n</sub> = 3.01×10⁵ g/mol</b></p>''','',
 '數均分子量是總重量除以總莫耳數，算出來是 3.01×10⁵ g/mol。',
 'Mn = 1/Σ(wi/Mn,i) = 3.01×10⁵ g/mol.',
 'Agrawal §6.1.1 式 6.1 p.139–140。110-1 有人用重量加權平均寫 3.315×10⁵ 也拿 10/10，但照定義應為 3.01×10⁵。'),
('pq-cvd','110-1 期末 (10)','How is chemical vapor deposition different from physical vapor deposition?',
 '搬磚頭，還是現場長出來？','PVD 把材料的原子搬過去貼上，原子走直線，背面貼不到。CVD 讓氣體在熱表面反應，當場長出一層，彎彎角角也長得到。',
 [('evaporation','蒸鍍'),('sputtering','濺鍍'),('precursor','前驅物，反應用的氣體原料')],
 '''<p>① <b>PVD：</b>在真空中用蒸鍍或濺鍍等<b>物理方式</b>，把材料的原子搬到表面。原子走直線，背面和死角鍍不到。</p><p>② <b>CVD：</b>氣態前驅物在熱的表面起<b>化學反應</b>，長成薄膜。複雜形狀也鍍得均勻，但需要較高溫度。</p>''','',
 'PVD 用蒸鍍或濺鍍等物理方式把原子搬到表面；CVD 靠氣體在熱表面起化學反應長出薄膜，複雜形狀也鍍得均勻，但溫度較高。',
 'PVD moves atoms physically (evaporation, sputtering); CVD forms the film by a chemical reaction of gases on a hot surface.',
 'Agrawal Ch9。只寫膜厚薄、沒寫物理與化學差別的答案，只拿 5/10。'),
('pq-learn','110-1 期末 (11)','What did you learn in this class?',
 '挑三件事，各寫一句','這題沒有標準答案。照課程順序寫，內容具體就好，可以換成你自己印象最深的部分。',
 [],
 '''<p>① 我學到儀器如何把物理或化學響應變成訊號，以及如何用精密度、偵測極限和動態範圍來選擇分析方法。</p><p>② 我學到 AAS 與 ICP-MS 如何測量元素，並了解兩者在靈敏度、成本和干擾上的差別。</p><p>③ 我也學到藥物傳遞如何把濃度維持在治療窗內，以及組織工程如何結合細胞、支架與生長因子。</p>''','',
 '寫三件事：儀器怎麼把響應變成訊號、AAS 與 ICP-MS 怎麼測元素、藥物傳輸與組織工程的目的。',
 'I learned how instruments work, how AAS and ICP-MS measure elements, and how drug delivery and tissue engineering help patients.',
 '擬答，不是課本內容。'),
]

# 同學答案對照：題目, 考過, 同學寫, 判定(ok/part/bad), 考卷要補什麼, 錨點
# 今年期中（10/28 公布 Ch1、2、3、5、6、8、9）已考過的舊期末題
OUT = ['pq-ta','pq-nat','pq-metal','pq-tact','pq-plga','pq-mn','pq-cvd']
# 板書④旁老師打了紅星，原站沒有題目；題幹是照板書擬的
STAR = ('bd-class','§1 材料分析的分類（11/25 板書④，老師打紅星）',
 'Classify the techniques of material analysis into two groups and give examples of each group.',
 '看裡面的結構，還是看最外面那一層？','想知道材料內部長什麼樣子，用微結構分析。想知道表面有什麼元素或化學鍵，用表面分析。',
 [('microstructure','微結構'),('surface','表面'),('spectroscopy','光譜（能譜）法')],
 '''<p>① <b>微結構分析（microstructure analysis）：</b>XRD（X 光繞射）、OM（光學顯微鏡）、SEM（掃描式電子顯微鏡）、TEM（穿透式電子顯微鏡）。</p><p>② <b>表面分析（surface analysis）：</b>ESCA（化學分析電子能譜）、SIMS（二次離子質譜）、AES（歐傑電子能譜）、IR（紅外光譜）、Raman（拉曼光譜）、AFM（原子力顯微鏡）。</p><p>③ <b>SEM 與 TEM 的差別（補充）：</b>SEM 用電子束掃描表面，看表面形貌；TEM 讓電子穿過很薄的樣品，看內部結構。</p>''','',
 '微結構分析有 XRD、OM、SEM、TEM；表面分析有 ESCA、SIMS、AES、IR、Raman、AFM。',
 'Microstructure analysis: XRD, OM, SEM, TEM. Surface analysis: ESCA, SIMS, AES, IR, Raman, AFM.',
 '出處：11/25 板書④（老師在④旁打紅星，並用紅筆把 SEM、TEM 括在一起；板書把 AES 寫成 microscopy，正式名稱是 Auger electron spectroscopy）。題幹是照板書擬的，不是考古題。')

CMP = [
 ('鉭的優缺點','兩屆','優點對；缺點寫「密度高、成本高」','bad','缺點改寫「降伏強度與抗拉強度低」','pq-ta'),
 ('微粒系統三類','2023','微球、微膠囊、脂質體','bad','微球與微膠囊同屬第一類「高分子微粒」，漏了「高分子微胞」','pq-part'),
 ('組織工程挑戰','兩屆','六個名詞，只有血管新生對上課本','bad','補「支架放大後養分擴散不足」「適時適量供應生長因子」','pq-te-chal'),
 ('天然材料 6 條件','兩屆','相容、可降解、無毒、無免疫原性、機械性質、易加工','part','補不發炎、細胞貼附與分化、低成本','pq-nat'),
 ('PNIPAM 的角色','兩屆','溫度敏感，膨潤或收縮控制釋放','part','補 LCST 32 °C：低於它膨潤載藥，高於它收縮釋藥','pq-pnipam'),
 ('控制藥物傳遞','兩屆','定義與好處都有','part','補「治療窗」「恆定速率」兩個關鍵詞','pq-cd'),
 ('四種釋放曲線','2023','四張圖名稱全對','part','每張補一句曲線特徵','pq-fig1'),
 ('CVD 與 PVD','2022','化學反應對物理方式','ok','有空再補「PVD 走直線」與「CVD 溫度較高」','pq-cvd'),
 ('金屬 4 條件','兩屆','四項全對','ok','','pq-metal'),
 ('PLA 與 PGA','兩屆','結構與甲基解釋全對','ok','','pq-plga'),
 ('混合後的 Mn','2022','3.01×10⁵ g/mol，正確','ok','','pq-mn'),
 ('等規／對規／雜規','兩屆','沒有寫答案','bad','三張小圖加「哪兩種較易結晶」','pq-tact'),
 ('What did you learn','2022','沒有寫答案','bad','準備三句話','pq-learn'),
]
MARK = {'ok':'可以照寫','part':'要補','bad':'要改'}

# 考卷上的數據表
MNT='<table class="qtable"><tr><th>Sample</th><th>M<sub>n</sub></th><th>Weight % in mixture</th></tr><tr><td>A</td><td>2.3 × 10⁵</td><td>40</td></tr><tr><td>B</td><td>3.2 × 10⁵</td><td>35</td></tr><tr><td>C</td><td>5.1 × 10⁵</td><td>25</td></tr></table>'
def card(q):
    i,src,en,ht,hint,terms,ans,fig,zs,es,note = q
    dl = '<dl>'+''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in terms)+'</dl>' if terms else ''
    f = f'<div class="fig {"bdfig" if i[:3]=="bd-" else "smallfig"}">{fig}</div>' if fig else ''
    return f'''<aside class="plain" id="hint-{i}"><strong>{ht}</strong><p>{hint}</p>{dl}</aside>
<article class="q" id="{i}">
<div class="qtag"><span class="pbadge">{'板書星號題' if i=='bd-class' else '板書題' if i[:3]=='bd-' else '歷屆期末考古題'}</span>{src}{'　今年期中已考' if i in OUT else ''}</div>
<div class="qen">{en}{MNT if i=='pq-mn' else ''}</div>
<p class="qzh">{BQ[i]}</p>
<div class="ans"><span class="lab">考卷寫法</span>{ans}</div>{f}
<div class="short"><span class="lab">簡答版</span><p class="zhm">{zs}</p><p class="ens">English: {es}</p></div>
<p class="note">{note}</p></article>'''

def section():
    rows=''.join(f'<tr class="c-{v}"><td><a href="#{a}">{t}</a><span class="zh">{y}{"・期中已考" if a in OUT else ""}</span></td><td>{m}</td><td><b class="mk {v}">{MARK[v]}</b>{fix}</td></tr>' for t,y,m,v,fix,a in CMP)
    return f'''<section class="added" id="sec14">
<h2 id="s14">14　歷屆期末考卷與同學整理對照<small>2022/1/14（110-1）· 2023/1/10（111-1）</small></h2>
<div class="tbl"><table class="cmp"><tr><th>題目</th><th>同學的答案</th><th>照課本與滿分卷</th></tr>{rows}</table></div>
{''.join(card(q) for q in Q)}
</section>'''
