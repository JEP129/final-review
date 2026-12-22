# 板書補充題：板書講過、原站沒有題目的主題。題幹照板書擬，圖沿用同一節筆記的 SVG。
import re
from lang import BQ
SRC='題幹是照板書擬的，不是考古題。'
# id, 插在哪個標題之前, 圖（aria-label 開頭）, 標籤, 英文題, 中譯, 白話標題, 白話, 名詞, 中文作答, 簡答中, 簡答英, 出處
B=[
('bd-comp','s2',['儀器方法流程'],'§1 儀器的五個基本組成（11/25 板書）',
 'What is the difference between classical and instrumental methods? Draw the basic components of an instrumental method.',
 '古典方法和儀器方法有什麼不同？請畫出儀器方法的基本組成。',
 '給樣品一點能量，再聽它怎麼回應','儀器先給能量，樣品做出反應，偵測器把反應變成訊號，處理器再變成你看得懂的數字。',
 [('analyte','待測物'),('response','響應，樣品的反應')],
 ['① <b>古典方法：</b>看顏色、溶解度、氣味等簡單性質來判斷。','② <b>儀器方法：</b>用儀器測量待測物的物理或化學性質，再轉成訊號。','③ <b>五個組成：</b>能量來源 → 樣品中的待測物 → 可測量的響應 → 訊號偵測器 → 訊號處理器。','④ <b>響應有四種：</b>電磁輻射、電性、質量、熱。'],
 '古典方法看顏色、溶解度、氣味；儀器方法依序是能量來源、待測物、響應、偵測器、訊號處理器。',
 'Classical methods use color, solubility and odor. An instrumental method has an energy source, the analyte in the sample, a measurable response, a signal detector and a signal processor.','11/25 板書 01、02。'),
('bd-signal','s2',[],'§1 訊號與光譜方法的分類（11/25 板書）',
 'Into which three groups are the signals used in instrumental methods classified? List the five parts of instrumental analysis in the textbook.',
 '儀器方法使用的訊號分成哪三組？課本把儀器分析分成哪五大部分？',
 '記 6、4、5','電磁輻射 6 種，電性 4 種，其他 5 種。課本的五大部分，前兩部分用光，第三部分用電。',
 [('electroanalytical','電分析的'),('separation','分離')],
 ['① <b>電磁輻射（6 種）：</b>發射、吸收、散射、折射、繞射、旋光。','② <b>電性（4 種）：</b>電位、電荷、電流、電阻。','③ <b>其他（5 種）：</b>質量、質荷比、反應速率、熱特性、放射性。','④ <b>課本五大部分：</b>原子光譜、分子光譜、電分析化學、分離方法、其他方法。'],
 '訊號分電磁輻射 6 種、電性 4 種、其他 5 種；課本分原子光譜、分子光譜、電分析化學、分離方法、其他方法。',
 'Signals: electromagnetic radiation (6), electrical properties (4), and others such as mass and thermal properties (5). Textbook parts: atomic spectroscopy, molecular spectroscopy, electroanalytical chemistry, separation methods, miscellaneous methods.','11/25 板書 02、03。板書只寫 6、4、5，各項名稱是課本 Table 1-1 的補充。'),
('bd-prec','s3',['靶：落點聚在一起但偏離','靶：落點散開','靶：落點聚在一起且'],'§2 精密度與準確度（11/25 板書⑤）',
 'What are precision and accuracy? Write the equations used to express them.',
 '什麼是精密度與準確度？請寫出表示它們的公式。',
 '射箭：射得集中，還是射得準？','精密度看箭是不是都射在同一區。準確度看箭離靶心多遠。射得很集中，也可能整群都偏掉。',
 [('x̄','平均值'),('N','測量次數')],
 ['① <b>精密度（precision）：</b>重複測量的結果彼此有多接近，反映隨機誤差。','② <b>標準差</b> s = √[Σ(x<sub>i</sub> − x̄)²/(N − 1)]；<b>相對標準差</b> RSD = s/x̄；<b>變異係數</b> CV = RSD × 100%；<b>變異數</b> = s²。','③ <b>準確度（accuracy）：</b>測量結果和真值有多接近，用誤差表示。','④ <b>絕對誤差</b>（測量值 − 真值，要保留正負號）E<sub>a</sub> = E<sub>r</sub> + E<sub>s</sub>，也就是隨機誤差加系統誤差。隨機誤差忽高忽低，系統誤差固定偏同一個方向。'],
 '精密度看重複測量有多接近，用 s、RSD、CV、s² 表示；準確度看離真值多近，誤差 = 隨機誤差 + 系統誤差。',
 'Precision describes random error: s, RSD = s/x̄, CV = RSD × 100%, variance = s². Accuracy describes closeness to the true value: E<sub>a</sub> = E<sub>r</sub> + E<sub>s</sub>.','11/25 板書 05–07。板書的標準差寫成 δ，這裡寫 s。'),
('bd-dl','s3',['空白訊號有噪訊','校正曲線：低濃度'],'§2 偵測極限與動態範圍（11/25 板書）',
 'Define detection limit and dynamic range, and write the equation of the detection limit.',
 '請定義偵測極限與動態範圍，並寫出偵測極限的公式。',
 '訊號要比雜訊高多少，才敢說「有」？','測不含待測物的空白溶液時，讀數也會小幅跳動。訊號要明顯高過這個跳動，才能說真的測到東西。',
 [('blank','空白，不含待測物的樣品'),('S<sub>m</sub>','最小可辨訊號')],
 ['① <b>偵測極限：</b>能被偵測到的最低待測物濃度或質量。','② <b>最小可辨訊號：</b>S<sub>m</sub> = S̄<sub>bl</sub> + k·s<sub>bl</sub>。S̄<sub>bl</sub> 是空白訊號平均值，s<sub>bl</sub> 是空白的標準差，k 是常數（通常取 3，補充）。','③ <b>偵測極限濃度：</b>C<sub>m</sub> = (S<sub>m</sub> − S̄<sub>bl</sub>)/m = k·s<sub>bl</sub>/m，m 是校正曲線斜率。','④ <b>動態範圍：</b>分析方法可以使用的濃度範圍，從能定量的最低濃度（圖中 LOQ），到訊號開始偏離直線的最高濃度（圖中 LOL，補充）。'],
 '偵測極限是能測到的最低濃度，C<sub>m</sub> = (S<sub>m</sub> − S̄<sub>bl</sub>)/m；動態範圍是方法可用的濃度範圍。',
 'The detection limit is the minimum concentration or mass that can be detected: S<sub>m</sub> = S̄<sub>bl</sub> + k·s<sub>bl</sub>, C<sub>m</sub> = (S<sub>m</sub> − S̄<sub>bl</sub>)/m. The dynamic range is the useful range of the method.','11/25 板書 08。k = 3 是補充，板書只寫常數。'),
('bd-em','s5',['對數波長軸','由高能量到低能量'],'§4 電磁波譜與光譜方法（11/25 板書）',
 'Arrange the regions of the electromagnetic spectrum from short to long wavelength, and state the quantum transition used in each spectroscopic method.',
 '請把電磁波譜各區由短波長排到長波長，並寫出各種光譜方法對應的量子躍遷。',
 '波長越短，能量越高，動到的東西越深','γ 射線能動到原子核，X 光動到內層電子，可見光動到鍵結電子，紅外光能量較低，只夠讓分子振動和轉動。',
 [('transition','躍遷，在能階之間跳動'),('spin','自旋')],
 ['① <b>由短到長：</b>γ 射線 → X 光 → 紫外光 → 可見光 → 紅外光 → 微波 → 無線電波。','② E = hc/λ，波長越短，能量越高。','③ <b>對應的躍遷：</b><br>γ 射線（0.005–1.4 Å）：原子核<br>X 光（0.1–100 Å）：內層電子，得到原子資訊<br>真空紫外光（10–180 nm）、紫外－可見光（180–780 nm）：鍵結電子，得到分子資訊<br>紅外光吸收、拉曼散射（板書寫 0.78–300 μm）：分子的振動與轉動<br>微波（0.75–3.75 mm）：分子轉動','④ <b>自旋：</b>電子自旋共振 ESR（3 cm）是電子自旋；核磁共振 NMR（0.6–10 m）是磁場中的原子核自旋。'],
 '由短到長：γ、X 光、紫外、可見、紅外、微波、無線電波；對應原子核、內層電子、鍵結電子、振動與轉動、轉動、自旋。',
 'γ-ray: nuclear; X-ray: inner electrons; UV-visible: bonding electrons; IR and Raman: vibration and rotation; microwave: rotation; ESR: electron spin; NMR: nuclear spin in a magnetic field.','11/25 板書 12–14。'),
('bd-wave','s6',['兩條正弦曲線','左邊兩道同頻率'],'§5 波的方程式與干涉（11/25 板書）',
 'Write the equation of a sine wave and define each term. Compare constructive and destructive interference.',
 '請寫出正弦波的方程式並定義每一項，再比較建設性干涉與破壞性干涉。',
 '兩個人推鞦韆，同時推還是互相抵消？','步調一致就越盪越高。步調剛好相反，就互相抵消。',
 [('phase','相位，波走到哪一步'),('interference','干涉，波相遇後疊加')],
 ['① y = A sin(ωt + φ)。y 是位移，A 是振幅，ω 是角速度，t 是時間，φ 是相位角。','② <b>建設性干涉：</b>兩道同頻率、出發時同相的波，路徑差 = nλ，兩波同相，振幅相加而增強。','③ <b>破壞性干涉：</b>路徑差 = (λ/2)·n（n 為奇數），到達時兩波反相，振幅相消；兩波振幅相同時完全抵消。'],
 'y = A sin(ωt + φ)；路徑差是整數個波長就增強，差半波長的奇數倍就抵消。',
 'y = A sin(ωt + φ): y is the displacement, A the amplitude, ω the angular velocity, t the time, φ the phase angle. In phase (path difference nλ) gives constructive interference; out of phase (odd multiples of λ/2) gives destructive interference.','11/25 板書 15、16。「n 為奇數」是補充，板書只寫 (λ/2)n。'),
('bd-bragg','s7',['兩層原子面反射'],'§6 推導 Bragg 定律（11/25 板書）',
 "Derive Bragg's law with a diagram.",
 '請畫圖推導 Bragg 定律。',
 '下層的光多走一小段路','兩道 X 光打在上下兩層原子。下層那道要多走一段，多走的剛好是整數個波長，兩道光才會互相加強。',
 [('d<sub>hkl</sub>','晶面間距'),('θ','入射光與晶面的夾角')],
 ['先畫兩層原子面，上層原子是 P，下層原子是 Q。從 P 向下層光的入射線和反射線各畫一條垂線，垂足是 S 和 T。','① 光 2 比光 1 多走的路徑 = SQ + QT。','② 直角三角形的斜邊 PQ = d<sub>hkl</sub>，所以 SQ = QT = d<sub>hkl</sub> sinθ，所以路徑差 = 2d<sub>hkl</sub> sinθ。','③ 路徑差等於整數個波長時是建設性干涉，因此 <b>nλ = 2d<sub>hkl</sub> sinθ</b>。','④ 立方晶（a = b = c）：d<sub>hkl</sub> = a/√(h² + k² + l²)。'],
 '下層光多走 SQ + QT = 2d sinθ；等於 nλ 時加強，所以 nλ = 2d sinθ。',
 'The extra path is SQ + QT = 2d<sub>hkl</sub> sinθ. Constructive interference requires nλ = 2d<sub>hkl</sub> sinθ. For a cubic crystal, d<sub>hkl</sub> = a/√(h² + k² + l²).','11/25 板書 17。'),
('bd-nmr','s8',['基態 ε1 與激發態','外加磁場使原子核'],'§7 吸收、放光與 NMR（12/02 板書）',
 'Explain the absorption and emission of radiation with an energy-level diagram. Why can absorption identify an analyte? How does NMR work?',
 '請用能階圖說明輻射的吸收與放光。為什麼吸收可以辨認待測物？NMR 的原理是什麼？',
 '能階像樓梯，能量要剛好才跳得上去','光子的能量要剛好等於兩個能階的高度差，粒子才會吸收它。每種物質的高度差不同，所以能用來認人。',
 [('ground state','基態，最低能階'),('excited state','激發態')],
 ['① <b>吸收：</b>光子能量剛好等於能階差，ΔE = ε₂ − ε₁ = hν，粒子就從基態跳到激發態。','② <b>放光：</b>激發態的粒子回到低能階，把多餘的能量以光子 hν 放出。','③ <b>辨認待測物：</b>每種物質的能階差固定，所以吸收的頻率也固定。','④ <b>NMR：</b>某些元素的原子核有自旋，放進磁場後能階會分裂；無線電波的光子能量 hν 等於分裂的 ΔE 時就被吸收，稱為核磁共振。'],
 '光子能量等於能階差才會被吸收，回到低能階時放光；能階差固定，所以能辨認待測物。原子核自旋的能階在磁場中分裂，吸收無線電波就是 NMR。',
 'Absorption occurs when hν = ΔE = ε₂ − ε₁; emission releases the excess energy as photons. ΔE is constant for each analyte. In NMR, a magnetic field splits the nuclear spin energy states, and radio-frequency photons with hν = ΔE are absorbed.','12/02 板書 f2、f4、f5。'),
('bd-flame','s9',['火焰原子吸收儀剖面','俯視燃燒頭'],'§8 火焰原子化器（12/02 板書）',
 'Draw a flame atomizer and describe its performance. Why is the burner head long and narrow?',
 '請畫出火焰原子化器並說明它的性能。為什麼燃燒頭要做得又長又窄？',
 '把樣品噴成霧，再送進火裡','大水滴太重會掉下去流走，只有細霧進得了火焰。所以大部分樣品都浪費了。',
 [('burner head','燃燒頭'),('light path b','光程，光穿過火焰的距離')],
 ['① <b>流程：</b>樣品、燃料、助燃氣進入霧化室 → 大顆粒掉落排出 → 細霧進入燃燒頭的火焰，經乾燥、氣化、解離成自由原子 → 中空陰極燈（HCL）的光穿過火焰 → 單光器。','② <b>火焰溫度：</b>乙炔加空氣 1700–1900 °C；乙炔加 O₂ 或 N₂O 是 2500–3100 °C。','③ <b>性能：</b>再現性好；樣品利用率差；靈敏度差，原子只停留約 10⁻⁴ 秒。','④ <b>燃燒頭又長又窄：</b>依 A = εbc，光程 b 越長，吸光度 A 越大。'],
 '樣品霧化後只有細霧進入火焰；再現性好，但樣品利用率與靈敏度差。燃燒頭細長是為了增加光程 b。',
 'Sample, fuel and oxidant enter the chamber; big particles are removed and the fine mist reaches the flame. It is reproducible, but sample efficiency and sensitivity are poor (10⁻⁴ s). A long burner increases the light path b in A = εbc.','12/02 板書 f6、f9。溫度照板書數值；課本常見值是乙炔加空氣 2100–2400 °C、加 O₂ 3050–3150 °C、加 N₂O 2600–2800 °C，考試照板書寫。'),
('bd-furnace','s9',['電熱霧化器石墨管','電熱霧化的訊號'],'§8 石墨爐的構造與定量；AAS 與 AFS（12/02 板書）',
 'Draw an electrothermal atomizer and explain how the sample concentration is obtained from the signal. What is the difference between AAS and AFS?',
 '請畫出電熱原子化器，並說明如何由訊號求出樣品濃度。AAS 和 AFS 有什麼不同？',
 '把樣品關在管子裡加熱，原子留得比較久','每加熱一次，偵測器就看到一個尖峰。峰越高，濃度越高。',
 [('peak height H','峰高'),('fluorescence','螢光，吸光後再放出的光')],
 ['① <b>構造：</b>樣品（液體、漿液、固體）放在石墨管內加熱，光穿過管子，進入分光光度計。','② <b>氣流：</b>內部氣流帶走管內的煙霧，外部氣流保護石墨管不被空氣氧化（補充）。','③ <b>定量：</b>每次加熱得到一個尖峰。先測標準品，用峰高 H 對濃度作校正曲線，再由樣品的峰高求濃度。','④ <b>AAS 與 AFS：</b>AAS 測原子吸收了多少光；AFS 測原子吸光後放出的螢光。'],
 '樣品在石墨管內加熱，光穿過管子；用標準品的峰高 H 對濃度作校正曲線。AAS 測吸收，AFS 測螢光。',
 'The sample is heated inside a graphite tube while light passes through it. Peak height H of the standards is plotted against concentration to find the sample concentration. AAS measures absorbed light; AFS measures emitted fluorescence.','12/02 板書 f6、f11。氣流作用與 AAS、AFS 的差別是補充，板書只列名稱。'),
('bd-amu','s11',[],'§10 原子質量單位與平均原子量（12/16 板書）',
 'Define the atomic mass unit (Da). Calculate the average atomic weight of carbon if ¹²C = 99%, ¹³C = 0.8% and ¹⁴C = 0.2%. (Use mass numbers as the isotopic masses.)',
 '請定義原子質量單位（Da）。若 ¹²C = 99%、¹³C = 0.8%、¹⁴C = 0.2%，計算碳的平均原子量。（用質量數當同位素質量）',
 '像算加權平均成績','每種同位素的質量乘上它佔的比例，再全部加起來。佔 99% 的 ¹²C 影響最大，所以答案很接近 12。',
 [('isotope','同位素'),('fraction abundance','豐度，佔的比例')],
 ['① <b>定義：</b>1 amu = 1 Da = 一顆中性 ¹²C 原子質量的 1/12。','② 1 Da = (1/12) × 12 g ÷ (6.02214 × 10²³) = 1.66054 × 10⁻²⁴ g = <b>1.66054 × 10⁻²⁷ kg</b>','③ <b>平均原子量：</b>A = ΣA<sub>i</sub>P<sub>i</sub>，A<sub>i</sub> 是同位素質量，P<sub>i</sub> 是豐度。','④ A = 12 × 0.99 + 13 × 0.008 + 14 × 0.002 = 11.88 + 0.104 + 0.028 = <b>12.012</b>'],
 '1 Da 是一顆 ¹²C 原子質量的 1/12，等於 1.66054 × 10⁻²⁷ kg；平均原子量 = Σ（同位素質量 × 豐度）= 12.012。',
 '1 Da = 1/12 of the mass of one neutral ¹²C atom = 1.66054 × 10⁻²⁷ kg. Average atomic weight A = ΣA<sub>i</sub>P<sub>i</sub> = 12 × 0.99 + 13 × 0.008 + 14 × 0.002 = 12.012.','12/16 板書 IMG_6477–6479。豐度是老師舉例的數字，和自然界不同；板書只列公式，代入計算是我加的。'),
('bd-type','s12',['質譜儀基本組成'],'§10–11 質譜儀的組成與原子質譜類型（12/16 板書）',
 'Draw the components of a mass spectrometer. List two types of atomic mass spectrometry and their ion sources and mass analyzers.',
 '請畫出質譜儀的組成，並列出兩種原子質譜及其離子源與質量分析器。',
 '先帶電，再分類，最後數一數','樣品變成離子才推得動。質量分析器把不同 m/z 分開，轉換器再數每一種有多少。',
 [('inlet','進樣'),('transducer','轉換器，把離子變成電訊號')],
 ['① <b>組成：</b>進樣系統 → 離子化 → 質量分析器 → 離子轉換器 → 訊號處理器。板書把中間三部分畫在真空框裡（ICP 電漿例外，它在大氣壓下，補充）。','② 結果是質譜圖，橫軸 m/z，縱軸強度 I。','③ <b>電漿質譜（ICP-MS）：</b>離子源是氬氣電漿。','④ <b>二次離子質譜（SIMS）：</b>用加速離子轟擊樣品表面，產生離子。','⑤ <b>質量分析器：</b>板書列出三種，兩者都可以搭配：四極柱、雙聚焦、飛行時間（TOF）。'],
 '進樣 → 離子化 → 質量分析器 → 離子轉換器 → 訊號處理器；ICP-MS 用氬氣電漿，SIMS 用加速離子轟擊；分析器有四極柱、雙聚焦、TOF。',
 'Inlet system → ionization → mass analyzer → ion transducer → signal processor. Plasma MS uses an argon plasma; SIMS uses accelerated ion bombardment. Analyzers for both: quadrupole, double-focusing and time-of-flight.','12/16 板書 IMG_6480、6486。'),
('bd-emt','s12',['第一型離散','第二型連續'],'§11 電子倍增管 EMT（12/16 板書）',
 'Explain how an electron multiplier tube (EMT) works, and compare the discrete-dynode and continuous-dynode types.',
 '請說明電子倍增管（EMT）的原理，並比較分立式與連續式兩種。',
 '一顆打出好幾顆，像骨牌越倒越多','一顆離子撞出幾顆電子，每顆電子再撞出更多電子。撞很多次後，小訊號就變大了。',
 [('dynode','倍增極，被撞後會放出電子的電極'),('cathode','陰極')],
 ['① <b>原理：</b>離子撞擊陰極打出電子，電子被電場加速後撞擊倍增極，每次都打出更多電子，最後把放大的電流送到放大器。','② <b>第一型，分立式（discrete dynode）：</b>由多個分開的倍增極組成，電子在各極之間逐級放大。','③ <b>第二型，連續式（continuous dynode）：</b>是一根彎曲的喇叭形管，內壁是半導體，電子沿著內壁反覆撞擊而放大。'],
 '離子撞出電子，電子反覆撞擊倍增極而放大。分立式用多個分開的電極，連續式用一根彎曲的管子。',
 'Ions strike the surface and release electrons, which strike dynodes and release more electrons. Type I uses separate dynodes; type II uses one curved continuous tube, and electrons multiply along its inner wall.','12/16 板書 IMG_6486、6487。'),
]
BQ.update({b[0]:b[5] for b in B})
def figs(src,b):
    out=''
    for n,lab in enumerate(b[2]):
        m=[x for x in re.findall(r'<svg[^>]*>[\s\S]*?</svg>',src) if f'aria-label="{lab}' in x]; assert len(m)==1,(b[0],lab,len(m))
        g=m[0].replace('核分裂能階差','核自旋能階差')
        # 筆記頁這張圖的原子是程式畫的，複製時直接畫好
        g=g.replace('<g id="atoms"></g>','<g>'+''.join(f'<circle class="atom" cx="{x}" cy="{y}" r="9"/>' for y in (100,190) for x in range(80,441,60))+'</g>')
        for i in re.findall(r'\bid="([^"]+)"',g):
            k=f'{b[0]}-{n}-{i}'
            g=g.replace(f'id="{i}"',f'id="{k}"').replace(f'url(#{i})',f'url(#{k})').replace(f'href="#{i}"',f'href="#{k}"')
        # 寬圖自己佔一列，字才夠大；火焰圖固定顯示全部元件
        if float(re.search(r'viewBox="[-\d.]+ [-\d.]+ ([\d.]+)',g)[1])>400: g=g.replace('<svg','<svg data-wide',1)
        g=re.sub(r'data-view="[^"]*"','data-view="all"',g)
        out+=g
    return out
def as_card(src,b):
    # 轉成 s14.card 的欄位
    return (b[0],b[3],b[4],b[6],b[7],b[8],''.join(f'<p>{x}</p>' for x in b[9]),figs(src,b),b[10],b[11],'出處：'+b[12]+SRC)
