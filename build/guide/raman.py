# 每課一個 dict。body 裡 [[anim:名稱]] 會換成動畫；fill 裡 {{字}} 是填空
L=[
dict(id='g01',ch='ch5',tag='past',src='考古卷一（二）10%',ref='q04',slides='ch5_s009 ch5_s010 ch5_s015',t='IR 和 Raman 差在哪',
 en='Please describe the difference in mechanism between infrared spectroscopy and Raman spectroscopy in detail.',
 zh='請詳細說明紅外光光譜和 Raman 光譜在機制上的差異。',
 body='''<p>分子裡的鍵像彈簧，一直在振動。IR 和 Raman 都在量這個振動，差別在光用什麼方式碰到它。圖中 v = 0 是平常的振動狀態，v = 1 是高一階，兩階差 ΔE。</p>
[[anim:irraman]]
<h4>① 光被吃掉，還是被彈開</h4>
<p>IR 用的紅外光，光子能量剛好等於 v = 0 和 v = 1 的差，分子把整顆光子<b>吸收</b>（absorption），直接跳到 v = 1。</p>
<p>Raman 用雷射，能量大很多。光的電場把電子雲拉歪，分子暫時到了<b>虛態</b>（virtual state，不是真正的能階），馬上又把光放出來。放出的光能量變了，叫<b>非彈性散射</b>（inelastic scattering）。</p>
<h4>② 振動時，什麼東西要改變</h4>
<p>IR 靠分子自己的正負電荷接住光，所以振動時<b>偶極矩</b>（dipole moment）要改變。</p>
<p>Raman 靠電子雲被拉歪，所以振動時電子雲<b>好不好拉</b>要改變，這叫<b>極化率</b>（polarizability）。鍵拉長時電子抓得鬆，比較好拉。</p>
<h4>③ 量到的數字一樣</h4>
<p>同一個振動，Raman 的位移（Raman shift）等於 IR 的吸收頻率，因為都是同一階 ΔE。最後舉 CO₂ 當例子，下一課就會看到為什麼。</p>''',
 ans=['① <b>IR</b> is an <b>absorption</b> process. The molecule absorbs an IR photon and goes directly from v = 0 to v = 1. <b>Raman</b> is an <b>inelastic scattering</b> process. The laser <b>distorts the electron cloud</b> and excites the molecule to a <b>virtual state</b>. The scattered light has a different energy (hν ± ΔE).',
  '② IR active: the <b>dipole moment</b> must change during the vibration. Raman active: the <b>polarizability</b> must change during the vibration.',
  '③ For the same vibration, the <b>Raman shift equals the IR absorption frequency</b>. Example: CO₂ symmetric stretching is only <b>Raman</b> active. CO₂ asymmetric stretching is only <b>IR</b> active.'],
 mem='背三組對照：absorb ↔ scatter，direct ↔ virtual state，dipole ↔ polarizability',
 fill=['IR is an {{absorption}} process. The molecule goes directly from v = 0 to {{v = 1}}.','Raman is an {{inelastic scattering}} process. The laser distorts the {{electron cloud}} and excites the molecule to a {{virtual state}}.','IR active: the {{dipole moment}} must change. Raman active: the {{polarizability}} must change.','For the same vibration, the Raman {{shift}} equals the IR {{absorption}} frequency.']),
dict(id='g02',ch='ch5',tag='past',src='考古卷一（八）、卷二（六）各 10%',ref='q05',slides='ch5_s016 ch5_s017 ch5_s018 ch5_s019',t='哪些振動 Raman 看不到',
 en='[Multiple choice] Which signals belong to Raman inactive: (a) H₂ stretching vibration (b) SO₂ asymmetric stretching (c) CO₂ symmetric stretching (d) H₂O symmetric stretching (e) CO₂ asymmetric stretching',
 zh='哪些 Raman 看不到：(a) H₂ 伸縮 (b) SO₂ 非對稱伸縮 (c) CO₂ 對稱伸縮 (d) H₂O 對稱伸縮 (e) CO₂ 非對稱伸縮',
 body='''<p>inactive 是「沒有訊號」。每種振動都點一次，看兩件事：<b class="cg">電子雲</b>整體有沒有變得更好拉或更難拉？<b>紅色箭頭</b>（偶極矩）有沒有改變？</p>
[[anim:modes]]
<h4>考場上問自己兩句話</h4>
<p><b>1.</b> 分子有對稱中心嗎？<b>沒有</b> → 這題的 H₂O、SO₂ 都是 Raman active，刪掉。</p>
<p><b>2.</b> 有對稱中心（H₂、CO₂），振動時偶極矩會改變嗎？<b>會</b> → IR 看得到，Raman 就看不到，選它。</p>
<p>第 2 句叫<b>互斥原理</b>（mutual exclusion principle）：有對稱中心的分子，同一個振動不會兩種光譜都看得到。所以這題選 <b>(e)</b>。</p>''',
 ans=['Answer: <b>(e)</b>','CO₂ asymmetric stretching is <b>Raman inactive</b>. One bond lengthens while the other shortens, so there is <b>no net change in polarizability</b>.','<b>Mutual exclusion principle:</b> for a molecule with a <b>center of symmetry</b>, IR active modes are Raman inactive.'],
 mc=dict(en='Which signals belong to Raman inactive:',zh='換你：卷二（六）。哪些 Raman 看不到？先選，再看原因。',items=[
  ['(a) H₂O asymmetric stretching',0,'H₂O 沒有對稱中心，看得到。'],['(b) CO₂ out of plane bending',1,'有對稱中心，偶極矩會上下翻，所以只有 IR 看得到。'],['(c) CO₂ symmetric stretching',0,'極化率變大變小，看得到。'],['(d) SO₂ symmetric stretching',0,'SO₂ 沒有對稱中心，看得到。'],['(e) H₂ stretching vibration',0,'鍵拉長時極化率變大，看得到。'],['(f) CO₂ asymmetric stretching',1,'一長一短，極化率的變化相抵，看不到。']]),
 mem='H₂O、SO₂ 沒有對稱中心 → 刪；CO₂ 有對稱中心，偶極矩又會變 → 選',
 fill=['CO₂ asymmetric stretching is Raman inactive, because there is no net change in {{polarizability}}.','For a molecule with a {{center of symmetry}}, IR active modes are Raman {{inactive}}.']),
dict(id='g03',ch='ch5',tag='past star',src='考古卷二（七）10%・CH5 星號 p.5、7、9、10',ref='q01',slides='ch5_s005 ch5_s007 ch5_s009 ch5_s010',t='Stokes、Rayleigh、anti-Stokes',
 en='[Multiple choice] Please select the correct item: (a) the energy of Stokes line is larger than that of Anti-Stokes line (b) Rayleigh scattering belongs to inelastic scattering (c) FTIR belongs to non-dispersive IR (d) depolarization ratio can be used to verify the symmetry of molecular structure',
 zh='選出正確的項目：(a) Stokes 線的能量比 anti-Stokes 線大 (b) Rayleigh 散射屬於非彈性散射 (c) FTIR 屬於非分光式 IR (d) 去偏振比可用來確認分子結構的對稱性',
 body='''<p>這一課解決 (a)(b)，下一課解決 (c)(d)。把放出來的光和射進去的光比能量，只有三種結果。</p>
[[anim:scatter]]
<h4>① 能量</h4>
<p>分子回到原位，光的能量不變，是<b>彈性</b>（elastic）散射，叫 <b>Rayleigh</b>。所以 (b) 錯。</p>
<p>分子留下一階能量，光少了 ΔE，叫 <b>Stokes</b>。分子把一階能量還給光，光多了 ΔE，叫 <b>anti-Stokes</b>。所以 (a) 錯。</p>
<h4>② 強度</h4>
<p>室溫下待在 v = 1 的分子很少，所以 anti-Stokes 很弱。<mark>Stokes 強的是訊號，不是能量。</mark>按「高溫」看看：v = 1 的分子變多，anti-Stokes 就變強。</p>
<h4>③ 什麼時候用 anti-Stokes</h4>
<p>平常用比較強的 Stokes。樣品自己會發螢光時，螢光會蓋住 Stokes 那一側，這時才改用 anti-Stokes。</p>''',
 ans=['① <b>Rayleigh</b> is <b>elastic</b> scattering, E = hν. <b>Stokes:</b> hν − ΔE. <b>Anti-Stokes:</b> hν + ΔE.','② Stokes lines are stronger, because <b>most molecules are in v = 0</b> at room temperature. When the <b>temperature increases</b>, more molecules are in v = 1, so the anti-Stokes/Stokes ratio increases.','③ Anti-Stokes lines are used when <b>fluorescence interferes</b> with the Stokes lines.'],
 mem='<b>S</b>tokes = <b>S</b>ubtract（減），<b>A</b>nti-Stokes = <b>A</b>dd（加）',
 fill=['Rayleigh is {{elastic}} scattering.','Stokes: hν {{−}} ΔE. Anti-Stokes: hν {{+}} ΔE.','Stokes lines are stronger, because most molecules are in {{v = 0}} at room temperature.','Anti-Stokes lines are used when {{fluorescence}} interferes with the Stokes lines.']),
dict(id='g04',ch='ch5',tag='past star',src='考古卷二（七）(c)(d)・CH5 星號 p.20–22',ref='q03',slides='ch5_s020 ch5_s021 ch5_s022',t='FTIR 和去偏振比',
 en='What is the depolarization ratio in Raman spectroscopy, and how is it used to verify molecular symmetry?',
 zh='什麼是 Raman 的去偏振比？怎麼用它判斷對稱性？（上一題的 (c)(d)）',
 body='''<h4>(c) FTIR 為什麼是 non-dispersive</h4>
<p>分光式儀器用光柵或稜鏡把波長分開，再一個一個量。FTIR 改用<b>干涉儀</b>（interferometer），沒有把波長分開，所以是 non-dispersive（非分光式），(c) 對。</p>
[[anim:ftir]]
<h4>(d) 去偏振比看對稱性</h4>
<p>雷射是偏振光。散射光裡，偏振方向和原來平行的叫 I<sub>∥</sub>，垂直的叫 I<sub>⊥</sub>。I<sub>⊥</sub> 除以 I<sub>∥</sub> 就是<b>去偏振比</b>（depolarization ratio）p。切換兩種振動，看 I<sub>⊥</sub> 差多少。</p>
[[anim:depol]]
<p>量 p 就能知道這條線來自對稱還是非對稱的振動，(d) 對。第三題答案是 <b>(c)(d)</b>。</p>''',
 ans=['The depolarization ratio is <b>p = I<sub>⊥</sub> / I<sub>∥</sub></b>. It depends on the <b>symmetry of the vibration</b>.','For CCl₄, the 459 cm⁻¹ line is a <b>symmetric</b> breathing vibration, so p is very small (<b>0.005</b>). The 218 and 314 cm⁻¹ lines are <b>nonsymmetric</b>, so p is about <b>0.75</b>.','FTIR is <b>non-dispersive</b>, because it uses an <b>interferometer</b> instead of a grating or prism.'],
 mem='CCl₄：對稱振動 p = 0.005，非對稱振動 p ≈ 0.75',
 fill=['The depolarization ratio p = {{I⊥ / I∥}} depends on the {{symmetry}} of the vibration.','For the symmetric vibration of CCl₄, p is {{0.005}}.','FTIR is non-dispersive, because it uses an {{interferometer}}.']),
dict(id='g05',ch='ch5',tag='star',src='CH5 星號 p.11–13（老師寫：不導，考概念）',ref='q02',slides='ch5_s011 ch5_s012 ch5_s013',t='波動模型：一個光怎麼變三個頻率',
 en='Explain the physical concept of the wave model of Raman and Rayleigh scattering, and state the selection rule for Raman activity.',
 zh='說明 Raman 與 Rayleigh 散射波動模型的物理概念，並寫出 Raman 的選擇律。',
 body='''<p>老師在這頁寫「不導，考概念」。不用背三角函數，看懂這個動畫就能寫。</p>
[[anim:wavemod]]
<h4>① 光拉電子雲，產生誘導偶極</h4>
<p>光的電場 E 把電子雲拉歪，分子暫時有了<b>誘導偶極</b>（induced dipole）m = αE。α 是極化率，也就是好不好拉。</p>
<h4>② 分子在振動，α 跟著起伏</h4>
<p>兩個起伏相乘，放出來的光就混出三個頻率：原本的 ν<sub>ex</sub>（Rayleigh）、少一個振動頻率的 ν<sub>ex</sub> − ν<sub>v</sub>（Stokes）、多一個的 ν<sub>ex</sub> + ν<sub>v</sub>（anti-Stokes）。</p>
<h4>③ α 不變就沒有 Raman</h4>
<p>按「極化率不變」：旁邊兩條線消失，只剩 Rayleigh。這就是<b>選擇律</b>（selection rule）：振動時極化率要改變，∂α/∂r ≠ 0。</p>''',
 ans=['① The electric field of light <b>distorts the electron cloud</b> and gives an <b>induced dipole</b>, m = αE.','② The vibration changes the <b>polarizability</b> α, so the scattered light has three frequencies: <b>ν<sub>ex</sub></b> (Rayleigh), <b>ν<sub>ex</sub> − ν<sub>v</sub></b> (Stokes) and <b>ν<sub>ex</sub> + ν<sub>v</sub></b> (anti-Stokes).','③ <b>Selection rule:</b> the polarizability must change during the vibration, <b>∂α/∂r ≠ 0</b>. If it does not change, only Rayleigh scattering is observed.'],
 mem='光拉一下（m = αE）→ 振動改 α → 三個頻率',
 fill=['The electric field distorts the electron cloud and gives an {{induced dipole}}, m = αE.','The three frequencies are ν<sub>ex</sub> ({{Rayleigh}}), ν<sub>ex</sub> − ν<sub>v</sub> ({{Stokes}}) and ν<sub>ex</sub> + ν<sub>v</sub> ({{anti-Stokes}}).','Selection rule: the {{polarizability}} must change during the vibration.']),
dict(id='g06',ch='ch5',tag='star',src='課堂筆記打星號（*Different）',ref='q18',slides='notes_s005 notes_s006',t='振動的彈簧模型：理想和真實',
 en='Give the vibrational frequency of a harmonic oscillator, and compare harmonic and anharmonic oscillators. State the vibrational degrees of freedom.',
 zh='寫出簡諧振子的振動頻率，比較簡諧與非簡諧振子，並寫出振動自由度。',
 body='''<p>兩個原子中間當成一根彈簧。k 是彈簧多硬（鍵多強），m 是質量。</p>
[[anim:osc]]
<h4>① 頻率</h4>
<p>鍵越強、原子越輕，振動越快：ν<sub>m</sub> = (1/2π)√(k/m)。兩個原子時，m 用約化質量。</p>
<h4>② 理想和真實差在哪</h4>
<p>理想彈簧（<b>harmonic</b>）能階等距，而且永遠拉不斷。真實的鍵（<b>anharmonic</b>）越往上能階越密，能量夠大就斷掉（dissociation）。</p>
<h4>③ 有幾種振動</h4>
<p>N 個原子有 3N 種運動，扣掉整體平移 3 種、轉動 3 種，剩 3N − 6。直線分子繞自己的軸轉不算，只扣 2 種轉動，所以是 3N − 5。CO₂ 是直線，3×3 − 5 = 4；H₂O 是彎的，3×3 − 6 = 3。</p>''',
 ans=['① ν<sub>m</sub> = (1/2π)√(k/m). k: force constant; m: (reduced) mass.','② <b>Harmonic:</b> the energy levels are <b>equally spaced</b>, and the bond never breaks. <b>Anharmonic:</b> the spacing becomes <b>smaller at higher energy</b>, and the bond can <b>dissociate</b>.','③ Vibrational degrees of freedom: <b>3N − 5</b> for linear molecules, <b>3N − 6</b> for nonlinear molecules. Example: CO₂ has 4, H₂O has 3.'],
 mem='理想：等距、不斷。真實：越高越密、會斷。',
 fill=['In a harmonic oscillator, the energy levels are {{equally spaced}}.','In an anharmonic oscillator, the spacing becomes {{smaller}} at higher energy, and the bond can {{dissociate}}.','Linear: {{3N − 5}}. Nonlinear: {{3N − 6}}.']),
]
MDSC=dict(id='g12',ch='ch6',tag='past',src='考古卷一（六）、另一份 (5) 各 10%',ref='q11',slides='ch6_s031 ch6_s033 ch6_s034 ch6_s035',t='MDSC 比 DSC 多了什麼',
 en='Please write the mechanism of modulated DSC (MDSC) and explain the difference in MDSC signal compared to that of traditional DSC.',
 zh='請寫出調變式 DSC（MDSC）的機制，並說明它的訊號和傳統 DSC 有什麼不同。',
 body='''<p>DSC 量到的<b>熱流</b>（heat flow）其實是兩件事加在一起：</p>
<p class="eq">dH/dt = C<sub>p</sub> (dT/dt) + f(T, t)</p>
<p>前項是<b>熱容</b> C<sub>p</sub> 乘上升溫速率，讓樣品升溫本來就要給的熱。後項是<b>動力學</b>（kinetic），樣品自己在變化，例如結晶、硬化。</p>
[[anim:mdsc]]
<h4>① 怎麼做：升溫時加正弦波</h4>
<p>升溫速率忽快忽慢，熱容那項就跟著起伏；結晶這類變化通常跟不上。</p>
<h4>② 怎麼分：用傅立葉轉換拆成兩條</h4>
<p>跟著起伏的叫 <b>reversing</b>（熱容），剩下的叫 <b>nonreversing</b>（動力學）。</p>
<h4>③ 訊號差在哪：一條變三條</h4>
<p>傳統 DSC 只有 total 一條，兩件事同時發生就很難分開。MDSC 看得出 T<sub>g</sub> 通常只在 reversing。</p>
<h4>④ 結晶高分子的訊號怎麼分</h4>
<p>另一份考卷問：結晶高分子（crystalline polymer）的訊號，哪些屬於 reversing，哪些屬於 nonreversing？<b>T<sub>g</sub>、T<sub>m</sub></b> 主要在 reversing，<b>T<sub>c</sub></b>（結晶）在 nonreversing。</p>
<p class="nt">放熱峰在講義的圖上約 135 °C，內文寫 150 °C，以圖為準。</p>''',
 ans=['① MDSC <b>adds a sine wave to the linear temperature ramp</b>. This produces small heating and cooling cycles.','② A <b>Fourier transform</b> separates the total heat flow into two signals: <b>reversing</b> (heat capacity) and <b>nonreversing</b> (kinetic processes).','③ Traditional DSC gives only the <b>total heat flow</b>, so overlapping transitions are hard to separate. In MDSC, <b>T<sub>g</sub></b> usually appears only in the reversing signal. <b>Exothermic or endothermic</b> events may appear in either or both signals.','④ For a crystalline polymer, <b>T<sub>g</sub> and T<sub>m</sub></b> appear mainly in the <b>reversing</b> signal. <b>Crystallization (T<sub>c</sub>)</b> appears in the <b>nonreversing</b> signal.'],
 mem='add（加正弦波）→ separate（拆兩條）→ compare（一條對三條）',
 fill=['MDSC adds a {{sine wave}} to the linear temperature ramp.','A {{Fourier transform}} separates the total heat flow into {{reversing}} (heat capacity) and {{nonreversing}} (kinetic processes) signals.','T<sub>g</sub> and T<sub>m</sub> appear mainly in the {{reversing}} signal. Crystallization appears in the {{nonreversing}} signal.'])
