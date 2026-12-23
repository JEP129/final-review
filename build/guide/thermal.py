L = [
dict(id='g07',ch='ch6',tag='star',src='CH6 星號 p.5–7',ref='q06',slides='ch6_s005 ch6_s006 ch6_s007 ch6_s003',t='熱天平回到水平，怎麼知道少了多少質量',
 en='Explain the mechanism and function of a thermobalance in thermogravimetric analysis (TGA), including its null-balance feedback system and design requirements.',
 zh='說明熱重分析中熱天平的功能、歸零回授機制與設計要求。',
 body='''<p>熱重分析（TGA）用熱天平（thermobalance）在控制氣氛下邊加熱邊秤重，看樣品在哪個溫度開始變輕。</p>
[[anim:tga]]
<h4>① 哪裡要隔熱</h4>
<p>樣品盤 B 放在加熱爐（furnace）裡，其餘天平機構都要和爐子<b>熱隔離</b>。常用樣品量是 1–100 mg，質量只變 0.1 μg 也能測到。</p>
<h4>② 怎麼拉回水平</h4>
<p>樣品變輕，橫樑（beam）A 的樣品端翹起。另一端的遮光片（light shutter）擋住部分光，兩顆光電二極體（photodiodes）D 受光不同，電流就不一樣。</p>
<p>放大器 G 把電流差放大，送到永久磁鐵 F 內的線圈（coil）E。磁力把橫樑拉回原位，這叫<b>歸零回授</b>（null-balance feedback）。</p>
<h4>③ 回到水平後讀什麼</h4>
<p>失重越多，維持水平所需的電流改變越大，兩者成正比。H、I 把電流換算成質量，J 畫出質量對溫度的曲線。</p>''',
 ans=['① A thermobalance records <b>mass versus temperature</b> in a controlled atmosphere, usually with 1–100 mg samples and 0.1 μg sensitivity. Keep the pan in the furnace and <b>thermally isolate</b> the rest of the balance.',
      '② Mass loss tilts beam A, so a shutter blocks light to one of two <b>photodiodes</b> (D). Amplifier G sends the signal to coil E in magnet F to restore the <b>null position</b>.',
      '③ The change in <b>coil current</b> is proportional to the mass change. H and I convert the signal to mass for the plot at J.'],
 mem='樣品端翹起，遮光讓電流失衡，線圈拉平後讀電流。',
 fill=['A thermobalance records {{mass versus temperature}}.','Keep the pan in the furnace and {{thermally isolate}} the rest of the balance.','The shutter blocks light to one of two {{photodiodes}}.','The coil restores the {{null position}}.','The change in {{coil current}} is proportional to the mass change.']),
dict(id='g08',ch='ch6',tag='star',src='CH6 星號 p.18–20',ref='q07',slides='ch6_s018 ch6_s019 ch6_s020 ch6_s024',t='DTA 怎麼看樣品比參考物熱還是冷',
 en='Describe the principle and apparatus of differential thermal analysis (DTA), including ΔT = Ts − Tr and the roles of the sample and reference thermocouples (Es and ΔE).',
 zh='說明示差熱分析的原理與裝置，並解釋溫差的定義和兩側熱電偶訊號的用途。',
 body='''<p>示差熱分析（DTA）把樣品和惰性參考物（inert reference）放在同一座爐裡升溫，比較兩邊的溫度。</p>
[[anim:dta]]
<h4>① 誰減誰</h4>
<p>樣品溫度是 T<sub>s</sub>，參考物溫度是 T<sub>r</sub>。溫差 <b>ΔT = T<sub>s</sub> − T<sub>r</sub></b>。結晶放熱，樣品比較熱，溫差為正。熔化吸熱，樣品升溫暫停，落後參考物，溫差為負。</p>
<h4>② 兩個電壓各畫哪一軸</h4>
<p>熱電偶（thermocouple，TC）把溫度變成電壓。樣品電壓 E<sub>s</sub> 讓電腦調整爐電流，控制線性升溫，也換算成<b>橫軸 T<sub>s</sub></b>。兩側的電壓差 ΔE 經放大後換算成<b>縱軸 ΔT</b>。</p>
<h4>③ 圖上為什麼有三組 TC</h4>
<p>樣品和參考物各一組，第三組監測爐溫。爐外有隔熱罩和冷卻夾套。DTA 量溫差，主要用來<b>定性</b>（qualitative）判斷在哪個溫度發生轉變。</p>''',
 ans=['① A sample and an <b>inert reference</b> are heated in one furnace, and <b>ΔT = Ts − Tr</b> is plotted against Ts. Crystallization gives a positive peak and melting gives a negative peak.',
      '② The sample thermocouple voltage <b>Es</b> controls linear heating and gives <b>Ts</b> on the x-axis. Amplify the voltage difference <b>ΔE</b> to obtain <b>ΔT</b> on the y-axis.',
      '③ The furnace has a heat shield, a cooling jacket and <b>three thermocouples</b> for the sample, reference and furnace. DTA is mainly <b>qualitative</b>.'],
 mem='樣品減參考，放熱正、吸熱負。Es 控溫兼畫橫軸，ΔE 放大畫縱軸。',
 fill=['Heat the sample and an {{inert reference}} in one furnace.','Plot {{ΔT = Ts − Tr}} against Ts.','The sample voltage {{Es}} controls linear heating and gives {{Ts}} on the x-axis.','Amplify {{ΔE}} to obtain {{ΔT}} on the y-axis.','DTA is mainly {{qualitative}}.']),
dict(id='g09',ch='ch6',tag='past star3',src='考古題 (6) 10%・CH6 三顆星 p.21、原理 p.22',ref='q08',slides='ch6_s021 ch6_s022 ch6_s018',t='三顆星必畫的高分子熱分析圖',
 en='Sketch a typical differential thermogram (DTA curve) of a polymer heated from room temperature to decomposition. Label Tg, Tc, Tm, oxidation, and decomposition, and explain each feature.',
 zh='畫出高分子從室溫加熱到分解的典型 DTA 曲線，標出並解釋五個特徵。',
 body='''<p>畫 p.21 時，橫軸往右升溫，縱軸是樣品減參考物的溫差 ΔT。先標好<b>放熱（exothermic）向上，吸熱（endothermic）向下</b>。</p>
[[anim:thermogram]]
<h4>① 玻璃轉移溫度 T<sub>g</sub> 為什麼只有階梯</h4>
<p>玻璃轉移（glass transition）時，非晶區的鏈段開始一起移動，材料從硬的玻璃態變成柔軟的橡膠態。熱容（heat capacity）改變，基線往下移。焓變 ΔH 為零，所以<b>沒有峰</b>。</p>
<h4>② 結晶溫度 T<sub>c</sub> 畫上峰</h4>
<p>鏈段能動了，就能排成規則晶體。結晶（crystallization）會放熱，樣品比參考物熱。</p>
<h4>③ 熔化溫度 T<sub>m</sub> 畫下谷</h4>
<p>晶體要吸熱才能熔化（melting），鏈段又變得雜亂，樣品比參考物冷。</p>
<h4>④ 高溫區還有兩件事</h4>
<p>空氣中會氧化（oxidation）放熱，換成氮氣就沿虛線走平。再升溫，長鏈分解（decomposition）成小段。<mark>這張圖的分解往下畫</mark>，實際方向要看反應。</p>''',
 ans=['① Plot ΔT against temperature with <b>exothermic</b> peaks up and <b>endothermic</b> peaks down. At <b>Tg</b> (glass transition), heat capacity changes as the polymer becomes rubbery, giving a downward step but <b>no peak</b> (ΔH = 0).',
      '② At <b>Tc</b> (crystallization), chains form crystals and <b>release heat</b> (Ts &gt; Tr). The peak points up.',
      '③ At <b>Tm</b> (melting), crystals <b>absorb heat</b> (Ts &lt; Tr). The peak points down.',
      '④ <b>Oxidation</b> gives an upward peak in air. In <b>nitrogen</b>, there is no oxidation, so the line stays flat (dashed). <b>Decomposition</b> goes downward in this example.'],
 mem='玻璃下一階，結晶上、熔化下，空氣再上、氮氣走平，最後分解往下。',
 fill=['Plot {{exothermic}} peaks up and {{endothermic}} peaks down.','At Tg, heat capacity changes, giving a downward step but {{no peak}}.','At Tc, chains form crystals and {{release heat}}.','At Tm, crystals {{absorb heat}}.','{{Oxidation}} gives an upward peak in air. In {{nitrogen}}, the line stays flat.']),
dict(id='g10',ch='ch6',tag='star',src='CH6 星號 p.26–27',ref='q09',slides='ch6_s026 ch6_s027 ch6_s024 ch6_s029 ch6_s030',t='DSC 怎麼用兩種方法量熱流',
 en='Explain the principle and instrumentation of power-compensated DSC, and compare it with DTA and heat-flux DSC.',
 zh='說明功率補償式 DSC 的原理與構造，並和 DTA、熱通量式 DSC 比較。',
 body='''<p>示差掃描熱量法（DSC）量樣品和參考物的熱流（heat flow）差。切換兩種儀器，看樣品熔化時，哪一種能讓兩邊維持同溫。</p>
[[anim:dsc]]
<h4>① 功率補償式怎麼維持同溫</h4>
<p>功率補償式（power-compensated）把兩個獨立的小加熱器裝在控溫熱沉（heat sink）上，用鉑電阻溫度計分別量樣品溫度 T<sub>s</sub> 和參考物溫度 T<sub>r</sub>。</p>
<p>熔化時多給樣品一些功率，維持 <b>T<sub>s</sub> = T<sub>r</sub></b>，記下兩邊的功率差。小加熱器反應快、解析度高，靈敏度比熱通量式低。</p>
<h4>② 和 DTA 差在哪裡</h4>
<p>DTA 看溫差，找出何時熔化。DSC 量熱流差，能<b>定量</b>（quantitative）算出熔化吸了多少熱。</p>
<h4>③ 熱通量式怎麼用一座爐子量熱</h4>
<p>熱通量式（heat-flux）讓熱經過同一塊康銅盤（constantan disk）傳到兩側。盤下的 Chromel–康銅熱電偶測溫差，經校正換算成熱流差。另一個 Chromel–alumel 接點估算樣品溫度。</p>''',
 ans=['① <b>Power-compensated DSC</b> uses two independent heaters and Pt resistance thermometers in a heat sink to keep <b>Ts = Tr</b> and record the power difference. It has a faster response and higher resolution but lower sensitivity than heat-flux DSC.',
      '② DTA measures <b>temperature difference</b> and is mainly qualitative. DSC measures <b>heat flow difference</b> and is quantitative.',
      '③ <b>Heat-flux DSC</b> uses one heater and a <b>constantan disk</b>. Chromel–constantan thermocouples give the temperature difference used to calculate heat flow, and a Chromel–alumel junction gives Ts.'],
 mem='雙爐補功率讓兩邊同溫，單爐靠康銅盤把溫差換成熱流。',
 fill=['Power-compensated DSC uses {{two independent heaters}} to keep {{Ts = Tr}}.','It records the {{power difference}}.','DTA measures {{temperature difference}} and DSC measures {{heat flow difference}}.','Heat-flux DSC uses {{one heater}} and a {{constantan disk}}.']),
dict(id='g11',ch='ch6',tag='star',src='CH6 星號 p.37、結晶度 p.39',ref='q10',slides='ch6_s037 ch6_s039 ch6_s036',t='用銦校正 DSC，怎麼算出 PET 的結晶度',
 en='How is a DSC instrument calibrated for baseline, heat flow, and temperature? How is the cell constant used to calculate enthalpy of fusion (ΔHf) and polymer crystallinity?',
 zh='DSC 如何校正基線、熱流和溫度？如何用儀器常數計算熔化焓和高分子結晶度？',
 body='''<p>DSC 用熔化峰的<b>面積</b>算吸了多少熱，再和完全結晶的同種材料比較，就能算出樣品有幾成是晶體。</p>
[[anim:calib]]
<h4>① 校正基線，兩邊都不放盤</h4>
<p>先掃過要測的溫區。電腦記下基線（baseline）的斜率和偏移，之後從每次量測中扣掉。</p>
<h4>② 校正熱流，這次要放空參考盤</h4>
<p>樣品盤放已知質量的銦（indium）。把熔化峰面積和銦已知的熔化熱對照，得到<b>儀器常數</b>（cell constant）。樣品的峰面積乘上這個常數，再除以樣品質量，就是每克熔化焓（enthalpy of fusion）ΔH<sub>f</sub>。</p>
<h4>③ 同一次掃描也能校正溫度</h4>
<p>用銦的已知熔點校正溫度軸。溫區很寬時，要用多種標準品。</p>
<h4>④ 分母要用完全結晶的 PET</h4>
<p>sample 指樣品，crystal 指同種材料完全結晶時的狀態。兩者的熔化焓都用 J/g。代入詳解卡的 PET 例子：</p>
<p class="eq">結晶分率（fractional crystallinity）<br>= (ΔH<sub>f</sub>)<sub>sample</sub> / (ΔH<sub>f</sub>)<sub>crystal</sub><br>= 42.0 / 140 = 0.300 = <b>30.0%</b></p>''',
 ans=['① Run the <b>baseline</b> with <b>no pans</b>. Store the slope and offset and subtract them from later runs.',
      '② Melt a known mass of <b>indium</b> against an <b>empty reference pan</b>. Use its peak area and known heat of fusion to find the <b>cell constant</b>.',
      '③ Use the <b>melting point</b> of indium to calibrate temperature. Use several standards for a wider range.',
      '④ Multiply the sample peak area by the cell constant and divide by sample mass to get ΔHf in J/g. <b>Fractional crystallinity</b> = (ΔHf)sample / (ΔHf)crystal = 42.0 / 140 = 0.300 (<b>30.0%</b>) for PET.'],
 mem='基線無盤，銦對空盤。面積校熱流，熔點校溫度，樣品除以全晶。',
 fill=['Run the baseline with {{no pans}}.','Melt {{indium}} against an {{empty reference pan}} to find the {{cell constant}}.','Use the {{melting point}} of indium to calibrate temperature.','Multiply the sample peak area by the cell constant and divide by {{sample mass}}.','For PET, 42.0 / 140 = {{30.0%}}.']),
]
