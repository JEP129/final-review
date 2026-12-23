# CH7 質譜：前三課產生離子，後三課分離離子。
L = [
dict(id='g13', ch='ch7', tag='star', src='CH7-1 星號 p.11、12、15、20 ＋ 筆記 p.7', ref='q12',
 slides='ch7a_s011 ch7a_s012 ch7a_s015 ch7a_s019 ch7a_s020', t='EI 怎麼把分子打成離子',
 en='Explain the mechanism, typical reactions, advantages, and disadvantages of electron ionization (EI), and distinguish between a collision product peak and an isotope peak.',
 zh='說明電子游離的機制、典型反應與優缺點，並區分碰撞產物峰和同位素峰。',
 body='''<p>質譜法（mass spectrometry）先讓分子帶電，這一步叫游離（ionization）。分析器依<b>質荷比（mass-to-charge ratio）</b>把離子分開，再由偵測器量出各組的訊號強度。質荷比寫成 m/z，就是離子的質量 m 除以電荷數 z，帶兩個正電就除以 2。</p>
[[anim:ei]]
<h4>① 電子從哪裡來</h4>
<p>電子游離（electron ionization，EI）用加熱的鎢或錸燈絲（filament）放出電子 e⁻。電子經約 70 V 加速，帶著約 70 eV 的動能垂直撞上氣態分子 M。M 被打掉一個電子，連同入射的那個，共有兩個電子離開。</p>
<p class="eq">M + e⁻ → M·⁺ + 2e⁻</p>
<h4>② 分子離子怎麼碎</h4>
<p>分子離子（molecular ion）M·⁺ 帶一個正電，點代表未成對電子。EI 給的能量高，屬於<b>硬游離（hard ionization）</b>。離子可直接碎裂（fragmentation），也可能先重排或碰撞再碎裂。推斥極（repeller）把正離子推向負極板的開口，送進分析器。</p>
<h4>③ 碎片多有好有壞</h4>
<p>約百萬分之一的分子游離，但離子電流大，靈敏度高。碎片有助判斷結構，分子離子峰卻可能消失。樣品要能揮發且小於約 10³ Da，氣化時還可能熱分解。</p>
<h4>④ 多 1 的峰怎麼認</h4>
<p>調高樣品壓力，看 M+1 峰和分子離子峰的高度比。離子撞上分子取得氫是二級反應，產生的<b>碰撞產物峰（collision product peak）</b>比例會升高。<b>同位素峰（isotope peak）</b>取決於天然豐度，比例不變。</p>''',
 ans=['① In EI, electrons from a heated W/Re <b>filament</b> are accelerated through about <b>70 V</b>. They strike gas molecules at right angles: M + e⁻ → M·⁺ + 2e⁻.',
      '② EI is <b>hard ionization</b>. The molecular ion can fragment directly or after <b>rearrangement</b> or a <b>collision</b>.',
      '③ EI gives <b>high sensitivity</b> and many fragments for structure identification, but the molecular ion peak may disappear. It needs <b>volatile</b> samples below about 10³ Da, which may break down on heating.',
      '④ A <b>collision product peak</b> such as (M+H)⁺ comes from a second-order reaction, so its relative height rises with pressure. An <b>isotope peak</b> depends on natural abundance, so its relative height is <b>pressure-independent</b>.'],
 mem='一個電子進，兩個電子出。加壓後看峰高比，碰撞升、同位素不變。',
 fill=['Electrons from a heated {{filament}} are accelerated through about {{70 V}}.',
       'EI is {{hard ionization}} and may cause {{rearrangement}} before fragmentation.',
       'EI gives {{high sensitivity}} but needs {{volatile}} samples.',
       'The relative height of a {{collision product peak}} rises with pressure.',
       'The relative height of an {{isotope peak}} is {{pressure-independent}}.']),

dict(id='g14', ch='ch7', tag='star', src='CH7-1 星號 p.21–26（p.22 手寫「尖端放電」）', ref='q13',
 slides='ch7a_s021 ch7a_s022 ch7a_s024 ch7a_s025 ch7a_s026', t='CI、FI、FD 怎麼讓分子少碎一點',
 en='Compare chemical ionization (CI), field ionization (FI), and field desorption (FD), and explain the differences among the EI, FI, and FD mass spectra of glutamic acid (M = 147).',
 zh='比較化學游離、場游離和場脫附，並解釋麩胺酸（M = 147）的 EI、FI、FD 質譜有何差異。',
 body='''<p>軟游離（soft ionization）讓分子帶電時少斷幾個鍵，方便找出分子量。切換麩胺酸（glutamic acid）的三張譜，看看最高的峰，也就是基峰（base peak），落在哪裡。</p>
[[anim:soft]]
<h4>① CI 先讓試劑氣體帶電</h4>
<p>化學游離（chemical ionization）先用電子打大量甲烷，經反應產生 CH₅⁺ 和 C₂H₅⁺。它們把質子交給氣態分子 M，得到 <b>(M+H)⁺</b>，這叫質子轉移（proton transfer）。若樣品失去氫負離子，則得到 (M−H)⁺。</p>
<h4>② FI 讓氣體靠近尖端</h4>
<p>場游離（field ionization）在碳微尖端加 10–20 kV，電場集中到約 10⁸ V/cm。記住老師寫的<b>尖端放電（tip discharge）</b>。電子靠量子穿隧（quantum tunneling）從氣態分子移到尖端，分子振動增加很少。</p>
<h4>③ FD 把樣品塗上去</h4>
<p>場脫附（field desorption）把液體或固體塗在多尖端發射器上，強電場讓離子直接離開表面。必要時稍微加熱，適合不易揮發或怕熱的樣品。</p>
<h4>④ 同一個分子，三種基峰</h4>
<p>EI 碎片最多，<b>84</b> 最高，147 幾乎消失。FI 以脫水再加質子的 <b>130</b> 為主，也看得到 148。FD 幾乎只剩加一個質子的 <b>148</b> 和小小的 149 同位素峰。</p>''',
 ans=['① In <b>CI</b>, excess methane acts as a <b>reagent gas</b> and forms CH₅⁺ and C₂H₅⁺. They react with gas molecules by <b>proton transfer</b> to give (M+H)⁺ or by hydride transfer to give (M−H)⁺, with few fragments.',
      '② In <b>FI</b>, 10–20 kV creates a strong field (10⁸ V/cm) at carbon tips (<b>tip discharge</b>). The tips remove electrons from gas molecules by <b>quantum tunneling</b> with little fragmentation.',
      '③ In <b>FD</b>, the sample is <b>coated on the emitter</b>. A strong field releases ions directly from nonvolatile or heat-sensitive samples.',
      '④ For glutamic acid, <b>EI</b> gives many fragments (base peak <b>84</b>, almost no 147). <b>FI</b> gives a base peak at <b>130</b> and a small peak at 148, while <b>FD</b> gives mainly (M+H)⁺ at <b>148</b> and an isotope peak at 149.'],
 mem='CI 交質子，FI 抽電子，FD 塗尖端。麩胺酸 EI、FI、FD 的基峰依序是 84、130、148。',
 fill=['CI gives (M+H)⁺ by {{proton transfer}}.',
       'In FI, tips remove electrons by {{quantum tunneling}}.',
       'In FD, the sample is {{coated on the emitter}}.',
       'The base peaks for EI, FI and FD are {{84}}, {{130}} and {{148}}, respectively.']),

dict(id='g15', ch='ch7', tag='star', src='CH7-1 星號 p.27–31、33 ＋ 筆記 p.8', ref='q14',
 slides='ch7a_s027 ch7a_s028 ch7a_s029 ch7a_s031 ch7a_s033', t='MALDI 和 FAB 怎麼保住大分子',
 en='Describe the mechanisms, matrices, and applications of MALDI and fast atom bombardment (FAB), and explain why both are soft ionization methods suitable for large polar biomolecules.',
 zh='說明 MALDI 和快速原子撞擊的機制、基質與應用。為什麼這兩種軟游離法適合大型極性生物分子？',
 body='''<p>這兩種方法都把少量分析物（analyte）分散在大量基質（matrix）裡，讓分子從表面離開並帶電。看圖時先找 M，再看打到基質的是光還是原子。</p>
[[anim:maldi]]
<h4>① MALDI 用光打基質</h4>
<p>基質輔助雷射脫附游離（matrix-assisted laser desorption/ionization）先讓樣品和吸光的菸鹼酸（nicotinic acid）在金屬板上共結晶。脈衝雷射（pulsed laser）打到基質，基質吸光後帶著分析物一起脫附。</p>
<p>在表面上方的離子羽流（ion plume）裡，帶質子的基質可把 H⁺ 交給 M。離子進入飛行時間（time-of-flight，TOF）分析器，能測到像 IgG 抗體這樣的大分子，講義的單價峰在 149,190。</p>
<h4>② FAB 用中性原子撞液面</h4>
<p>快速原子撞擊（fast atom bombardment）把樣品溶在黏稠的甘油（glycerol）裡。氬或氙先游離，加速到數 keV 再中和。高速原子撞上液面，濺射（sputter）出正、負離子。液體還能填回撞出的凹洞。</p>
<h4>③ 為什麼都很溫和</h4>
<p>樣品不用先加熱氣化。MALDI 由基質吸收雷射，FAB 只在瞬間受熱，所以碎片少，所以適合怕熱、極性高的生物大分子。</p>''',
 ans=['① In <b>MALDI</b>, the sample co-crystallizes with a light-absorbing matrix such as <b>nicotinic acid</b>. A <b>pulsed laser</b> causes desorption and proton transfer in the plume, and TOF measures large ions such as IgG.',
      '② In <b>FAB</b>, Ar or Xe ions are accelerated to several keV and neutralized. Fast <b>neutral atoms</b> hit the sample in liquid <b>glycerol</b> and sputter positive and negative ions.',
      '③ Both are <b>soft</b> methods with <b>no prior vaporization</b> by heat. Large polar biomolecules give few fragments.'],
 mem='MALDI 讓基質吸光再交質子，FAB 用中性原子撞甘油。兩者都省去先加熱氣化。',
 fill=['A {{pulsed laser}} excites a matrix such as {{nicotinic acid}} in MALDI.',
       'The sample gains a proton by {{proton transfer}} in the plume.',
       'In FAB, fast {{neutral atoms}} hit the sample in liquid {{glycerol}}.',
       'Both are {{soft}} methods with {{no prior vaporization}} by heat.']),

dict(id='g16', ch='ch7', tag='star', src='CH7-1 紅框 p.3、33 ＋ p.34–40、筆記星號 p.6', ref='q15',
 slides='notes_s006 ch7a_s034 ch7a_s036 ch7a_s038 ch7a_s040', t='四極柱為什麼只放中間的離子過去',
 en='Explain how a quadrupole mass analyzer separates ions by m/z using high-pass, low-pass, and band-pass mass filters, and list its advantages.',
 zh='說明四極柱如何用高通、低通和帶通濾波依 m/z 分離離子，並列出優點。',
 body='''<p>四極柱（quadrupole）讓離子沿四根平行圓柱之間的空隙前進，偏得太遠就會撞柱。圖中三種正離子的電荷數相同，所以越重，m/z 越大。</p>
[[anim:quad]]
<h4>① 四根柱，兩組電壓</h4>
<p>相對的兩根接成一對。兩對的直流電壓（DC）一正一負，疊加的射頻交流電壓（RF）相差 180°，一邊升時另一邊降。把前進方向叫 z 軸，從兩個方向看，就有 xz 和 yz 兩個平面。</p>
<h4>② 各擋一端，合起來只剩中間</h4>
<p>只看 xz，正直流那對柱在交流電壓轉負時，輕離子容易偏太遠而撞柱，重的能過，叫<b>高通（high-pass）</b>。</p>
<p>只看 yz，輕離子跟得上 RF 的變化，重離子來不及調整，被負直流拉去撞柱，叫<b>低通（low-pass）</b>。兩個平面同時作用，只有一小段 m/z 在兩邊都穩定，叫<b>帶通（band-pass）</b>。</p>
<h4>③ 怎麼掃完整張譜</h4>
<p>固定 DC 和 RF 振幅的比值，同時調高兩者，通過的 m/z 就跟著變大。四極柱輕巧、耐用、便宜，掃完整張譜可少於 100 ms。</p>''',
 ans=['① Four parallel rods form two opposite pairs. They carry <b>opposite DC voltages</b> and RF voltages <b>180° out of phase</b>.',
      '② In xz, light ions hit the rods (<b>high-pass</b>), while in yz, negative DC pulls heavy ions into the rods (<b>low-pass</b>). Together they form a <b>band-pass</b> filter that passes only a narrow m/z range.',
      '③ Raise DC and RF together at a <b>constant ratio</b> to scan. The quadrupole is <b>compact</b>, rugged, low-cost and fast (less than <b>100 ms</b>).'],
 mem='「通」是看誰過。xz 高通放重，yz 低通放輕，兩邊都過才到偵測器。',
 fill=['The RF voltages are {{180° out of phase}}.',
       'The xz plane acts as a {{high-pass}} filter and the yz plane as a {{low-pass}} filter.',
       'Together they form a {{band-pass}} filter.',
       'Raise DC and RF at a {{constant ratio}} to scan in less than {{100 ms}}.']),

dict(id='g17', ch='ch7', tag='star', src='CH7-1 紅框 p.3、33 ＋ p.41–45', ref='q16',
 slides='ch7a_s041 ch7a_s042 ch7a_s043 ch7a_s044 ch7a_s045', t='TOF 怎麼用抵達時間算出質荷比',
 en='Explain the principle of a time-of-flight (TOF) mass analyzer, derive the flight-time equation, and explain why a reflectron improves resolution.',
 zh='說明飛行時間分析器的原理，推導飛行時間公式，並解釋離子反射鏡如何提高解析度。',
 body='''<p>飛行時間（time-of-flight，TOF）分析器讓一批離子一起出發，量它們多久到達偵測器。直線式比較<b>不同 m/z</b>，切到反射式，改看<b>同一 m/z</b> 卻快慢不同的兩顆離子。</p>
[[anim:tof]]
<h4>① 用電壓算出速率</h4>
<p>m 是離子質量，z 是電荷數，e 是基本電荷量。大寫 V 是加速電壓，小寫 v 是速率。忽略起始動能，同電荷的離子經過相同電壓，得到一樣的動能（kinetic energy）。</p>
<p class="eq">zeV = ½mv²，所以 v = √(2zeV/m)</p>
<h4>② 用距離除以速率</h4>
<p>進入無場漂移管（field-free drift tube）後，離子等速前進。管長是 L，飛行時間是 t，代入剛算出的 v 就得到</p>
<p class="eq">t = L/v = L√(m/(2zeV))</p>
<p>固定 L 和 V，時間和質荷比的平方根成正比，所以 <b>m/z 小的先到</b>。</p>
<h4>③ 快的多走一段</h4>
<p>實際上，同一種離子的起始位置和動能略有差異，到達時間分散，峰就變寬。離子反射鏡（reflectron）用電場讓離子折返。快的進得更深，路程更長，回來時和慢的幾乎同時到，解析度（resolution）就提高了。</p>''',
 ans=['① A pulse of ions is accelerated through V. Ions of the same charge gain the same <b>kinetic energy</b>, zeV = ½mv², so v = √(2zeV/m).',
      '② In a <b>field-free drift tube</b> of length L, <b>t = L/v = L√(m/(2zeV))</b>. Ions with <b>smaller m/z</b> arrive first.',
      '③ Initial energy and position spreads broaden peaks. A <b>reflectron</b> improves resolution because faster ions of the same m/z go <b>deeper</b>, travel farther and arrive with the slower ions.'],
 mem='不同質荷比，小的先到。同一質荷比，快的折返前多走一段，回來一起到。',
 fill=['Ions of the same charge gain the same {{kinetic energy}}.',
       'In a {{field-free drift tube}}, t = L/v = {{L√(m/(2zeV))}}.',
       'Ions with {{smaller m/z}} arrive first.',
       'In a {{reflectron}}, faster ions of the same m/z go {{deeper}}.']),

dict(id='g18', ch='ch7', tag='past star', src='考古題 (3) 10%（畫圖見第 20 課）・CH7-1 紅框 p.3、33 ＋ CH7-2 p.62–68', ref='q17',
 slides='ch7b_s017 ch7b_s018 ch7b_s019 ch7b_s022 ch7b_s023', t='磁場怎麼選質量，雙聚焦又多做了什麼',
 en='Derive m/z = B²r²e/(2V) for a magnetic sector analyzer. Explain how an electrostatic analyzer (ESA) enables double focusing and compare the four mass analyzers.',
 zh='推導磁扇形分析器的質荷比公式，說明靜電分析器如何達成雙聚焦，並比較四種分析器。',
 body='''<p>磁扇形分析器（magnetic sector analyzer）讓離子在磁場裡轉彎，只有半徑 r 剛好的離子能穿過出口。試著改變磁場強度 B 或加速電壓 V，看看哪種離子會通過。</p>
[[anim:sector]]
<h4>① 用兩個式子消去速率</h4>
<p>m 是質量，z 是電荷數，e 是基本電荷量，v 是速率。加速後 <b>zeV = ½mv²</b>。離子垂直進入磁場，磁力提供向心力（centripetal force）。</p>
<p class="eq">Bzev = mv²/r，所以 v = Bzer/m</p>
<p>代回動能式，得到 zeV = ½m(Bzer/m)²。約掉共同的因子，整理得 <b>m/z = B²r²e/(2V)</b>。固定 r，每次只調一項，調高 B 選到較大的 m/z，調高 V 則選到較小的 m/z。</p>
<h4>② 先把動能範圍縮小</h4>
<p>磁場能做方向聚焦（directional focusing），但同種離子動能不同，轉彎半徑就不同，峰會變寬。加上靜電分析器（electrostatic analyzer，ESA），兩片彎曲的直流極板讓動能太高的撞上狹縫上緣，太低的撞下緣。</p>
<h4>③ 兩種聚焦在同一點</h4>
<p>能量聚焦（energy focusing）和方向聚焦落在同一點，就叫<b>雙聚焦（double focusing）</b>。峰變窄，質量量測精密度可達百萬分之幾（ppm）。</p>
<h4>④ 四種分析器怎麼選</h4>
<table><thead><tr><th>分析器</th><th>分離方式與特色</th></tr></thead><tbody>
<tr><td>四極柱</td><td>兩個平面一起篩選 m/z，掃描快。</td></tr>
<tr><td>TOF</td><td>量飛行時間，質量範圍幾乎無上限。</td></tr>
<tr><td>磁扇形</td><td>靠轉彎半徑選 m/z，只做方向聚焦。</td></tr>
<tr><td>雙聚焦</td><td>先用 ESA 篩動能，再用磁場分開 m/z，解析度高。</td></tr>
</tbody></table>''',
 ans=['① Acceleration gives <b>zeV = ½mv²</b>. Magnetic force supplies the centripetal force, <b>Bzev = mv²/r</b>, so substituting v = Bzer/m gives <b>m/z = B²r²e/(2V)</b>.',
      '② A magnetic sector gives only <b>directional focusing</b>, so energy spread broadens peaks. Curved DC plates in the <b>ESA</b> direct ions with too much or too little kinetic energy into the slit edges.',
      '③ In <b>double focusing</b>, energy and directional focusing meet at one point. This gives high resolution and mass precision of a few <b>ppm</b>.',
      '④ A <b>quadrupole</b> scans fast, and <b>TOF</b> has a nearly unlimited mass range. A <b>magnetic sector</b> selects m/z by radius, and double focusing adds an ESA for higher resolution.'],
 mem='先用磁力等於向心力求 v，再代回動能式。雙聚焦先篩動能，再依質荷比轉彎。',
 fill=['Acceleration gives {{zeV = ½mv²}}.',
       'From {{Bzev = mv²/r}}, we get v = Bzer/m and then m/z = {{B²r²e/(2V)}}.',
       'A magnetic sector gives only {{directional focusing}}.',
       'Adding an {{ESA}} enables {{double focusing}}.',
       'A {{quadrupole}} scans fast, and {{TOF}} has a nearly unlimited mass range.']),

dict(id='g19', ch='ch7', tag='past', src='考古題 (9) 10%・CH7-1 p.43、CH7-2 p.48–53', ref='q14',
 slides='ch7b_s003 ch7b_s005 ch7b_s008 ch7a_s043 ch7a_s026', t='質譜選擇題：六個選項一次判斷',
 en='[Multiple choice] Please select the correct item: (a) Electrospray ionization is easy to induce serious sample degradations. (b) Field ionization belongs to hard source. (c) The resolution of quadrupole mass analyzer is higher than that of time-of-flight mass analyzer. (d) Atmospheric pressure photoionization (APPI) uses low energy electrons to ionize samples. (e) MALDI is easy to obtain multiple-charged ions. (f) Field desorption method is easy to obtain multiple-charged ions.',
 zh='選出正確的項目：(a) 電灑游離容易造成樣品嚴重降解 (b) 場游離屬於硬游離 (c) 四極柱的解析度比飛行時間高 (d) APPI 用低能電子游離樣品 (e) MALDI 容易得到多價離子 (f) 場脫附容易得到多價離子',
 body='''<p>裡面有兩個前面沒教過的方法：ESI 和 APPI。先認識它們，再判斷六個選項。</p>
<p class="nt">講義 CH7 第一頁手寫「只考紅框」，紅框是六種低壓離子源和四種分析器，ESI、APPI 不在裡面。時間不夠先看 (b)(c)(e)(f)。</p>
<h4>① ESI：很溫和，帶很多電荷</h4>
<p>電灑游離（electrospray ionization）把樣品溶液從帶高電壓的針尖噴出來，變成帶正電的液滴。溶劑蒸發，液滴變小，正電擠到撐不住就裂開。最後只剩分子，身上帶著好幾個正電，叫<b>多價離子</b>（multiply charged ion），而且幾乎不會碎。</p>
[[anim:esi]]
<p>電荷多有什麼好處？質荷比會變小，很重的蛋白質也能用四極柱量。</p>
[[anim:mzsplit]]
<h4>② APPI：用紫外光，不是電子</h4>
<p>大氣壓光游離（atmospheric pressure photoionization）用<b>紫外光</b>打掉氣體分子的一個電子。photo 就是光。</p>
[[anim:appi]]
<h4>③ 解析度：四極柱比 TOF 好</h4>
<p>講義 CH7-1 第 43 張寫 TOF 的解析度比四極柱和磁場分析器差。</p>
[[anim:restof]]''',
 ans=['Answer: <b>(c)</b>','(a) <b>ESI</b> is a soft method. It gives <b>little fragmentation</b> and <b>multiply charged</b> ions. (b) <b>FI</b> is a <b>soft</b> source.','(c) <b>TOF</b> has <b>lower resolution</b> than a quadrupole.','(d) <b>APPI</b> uses <b>ultraviolet light</b>, not low-energy electrons. (e)(f) <b>MALDI</b> and <b>FD</b> give mainly <b>singly charged</b> ions.'],
 mem='ESI 帶很多電、APPI 用光、FI 是軟的、TOF 解析度較差',
 mc=dict(en='Please select the correct item:',zh='先自己選，再看原因。',items=[
  ['(a) Electrospray ionization is easy to induce serious sample degradations.',0,'ESI 很溫和，碎片很少。'],
  ['(b) Field ionization belongs to hard source.',0,'場游離是軟游離，硬的是 EI。'],
  ['(c) The resolution of quadrupole mass analyzer is higher than that of time-of-flight mass analyzer.',1,'講義寫 TOF 的解析度比四極柱差。'],
  ['(d) Atmospheric pressure photoionization (APPI) uses low energy electrons to ionize samples.',0,'APPI 用紫外光。'],
  ['(e) MALDI is easy to obtain multiple-charged ions.',0,'容易得到多價離子的是 ESI。MALDI 最高的是單價峰。'],
  ['(f) Field desorption method is easy to obtain multiple-charged ions.',0,'FD 主要是單價的 (M+H)⁺。']]),
 fill=['ESI gives {{little fragmentation}} and {{multiply charged}} ions.','APPI uses {{ultraviolet light}}, not low-energy electrons.','TOF has {{lower resolution}} than a quadrupole.','MALDI and FD give mainly {{singly charged}} ions.']),
dict(id='g20', ch='ch7', tag='past', src='考古題 (3) 10%・CH7-2 p.66–68', ref='q17',
 slides='ch7b_s021 ch7b_s022 ch7b_s023', t='畫出雙聚焦質量分析器',
 en='Please draw and carefully describe the mechanism for double focusing mass analyzer.', zh='請畫出雙聚焦質量分析器，並仔細說明它的機制。',
 body='''<p>同一種離子離開離子源時，方向有點不同，動能也有點不同，峰就會變寬。雙聚焦把這兩個問題一次解決。</p>
[[anim:dfm]]
<p>拖動拉桿，一筆一筆跟著畫。圖上有兩次轉彎、兩次交叉，下面一個一個講。</p>
<h4>① 為什麼要轉彎</h4>
<p>直走的話，所有離子都打在同一個地方，分不出來。轉彎時，每種離子的圈不一樣大，落點才會不同。</p>
[[anim:whybend]]
<p><b>第一次轉彎在 ESA</b>：兩片彎曲的極板，外側正、內側負，把正離子推向內側。圈的大小由<b>動能</b>決定。動能太高的撞上狹縫上緣，太低的撞下緣，只留下動能相近的。</p>
<p><b>第二次轉彎在磁場</b>（magnetic analyzer）：動能已經差不多，圈的大小就由<b>質荷比 m/z</b> 決定。</p>
<h4>② 為什麼會交叉</h4>
<p>離子從離子源出來，方向會差一點點。走外圈的在場裡路比較長，轉得比較多；走內圈的轉得比較少。出來以後，兩條路就互相靠近、交叉。交叉的地方就是<b>聚焦</b>（focus）。</p>
[[anim:whycross]]
<h4>③ 為什麼交叉兩次</h4>
<p>因為經過兩個會轉彎的場，每過一個就聚一次。第一次交叉以後沒有力，離子直直走，又會分開，所以要靠磁場再聚一次。</p>
[[anim:dfray]]
<p>再按「只有動能不同」：這種誤差在狹縫<b>還沒有</b>交叉，要到出口才會合。ESA 分開多少，磁場就收回多少。所以只有出口那一點，方向和動能兩種誤差都消掉。</p>
<table><thead><tr><th>名稱</th><th>意思</th><th>靠什麼做到</th></tr></thead><tbody>
<tr><td>方向聚焦<br>directional focusing</td><td>出發方向不同的，收回同一點</td><td>ESA 和磁場各做一次</td></tr>
<tr><td>能量聚焦<br>energy focusing</td><td>動能不同的，收回同一點</td><td>ESA 先分開，磁場再收回，要兩個搭配</td></tr>
</tbody></table>
<p>聚焦是把散開的<b>收回來</b>，篩選是把不要的<b>擋掉</b>，擋掉的工作由兩條狹縫做。ESA 狹縫擋掉動能差太多的離子，出口狹縫只讓要量的那種 m/z 通過。</p>
<h4>④ 雙聚焦點（point of double focus）</h4>
<p>圖上的叉叉不是零件，是兩條<b>想像的線</b>。每種 m/z 的離子都會在某個位置聚成一點，把這些點連起來，就是焦面（focal plane）。依序按三個按鈕，看叉叉怎麼來。</p>
[[anim:focalx]]
<p>只有交叉的地方，方向和動能的誤差同時消掉。出口狹縫和離子收集器放在這裡，峰窄，解析度就高。</p>''',
 ans=['Ions leave the source with different <b>directions</b> and <b>kinetic energies</b>, so the peaks become broad.','① The <b>ESA</b> has two curved plates with a DC voltage. It passes only ions in a <b>narrow kinetic energy range</b>. Other ions hit the <b>ESA slit</b> and are removed.','② The <b>magnetic analyzer</b> separates the ions by <b>m/z</b>.','③ <b>Energy focusing</b> and <b>directional focusing</b> meet at the same point, so the <b>resolution is high</b>.'],
 mem='作圖順序：離子源 → ESA → ESA 狹縫 → 磁場 → 離子路徑 → 兩條焦面交叉 → 收集器',
 fill=['The {{ESA}} passes only ions in a {{narrow kinetic energy range}}.','The {{magnetic analyzer}} separates the ions by m/z.','{{Energy focusing}} and {{directional focusing}} meet at the same point.']),
]
