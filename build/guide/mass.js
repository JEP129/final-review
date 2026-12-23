// CH7 質譜。所有選項共用同一條時間軸，暫停時也能切換比較。
(function(){
const PI=Math.PI, sin=Math.sin, cos=Math.cos;
const opt=(id,...items)=>({id,items});
const group=(svg,opacity)=>`<g opacity="${opacity}">${svg}</g>`;
const cross=(h,x,y,k)=>h.line(x-5,y-5,x+5,y+5,k,3)+h.line(x-5,y+5,x+5,y-5,k,3);
function slit(h,x,y,gap,height,k='k'){
  return h.line(x,y-height,x,y-gap,k,5)+h.line(x,y+gap,x,y+height,k,5);
}

GA.add('ei',{label:'電子垂直撞擊氣態分子，正離子穿過加速板。比較加壓前後的相對峰高',vb:[480,372],dur:10,still:.49,
 opts:[opt('pressure',['lo','低壓'],['hi','高壓'])],
 steps:s=>[[0,'加熱燈絲放出電子。約 70 V 的電位差讓電子往下加速，氣態分子從左邊進來。'],
   [.32,'電子束和氣流垂直相交。M 失去一個電子成為 M·⁺，連同入射電子共有兩個電子離開。'],
   [.54,'這次分子離子裂成帶正電的 A⁺ 和中性碎片。'],
   [.66,'正的推斥極推出 A⁺，負極板把它加速送往分析器。'],
   [.86,s.pressure==='hi'?'加壓後，離子更常撞到分子。相對於 M·⁺，碰撞產物峰升高，同位素峰維持原比例。':'比較下方兩種可能的來源。切到高壓，看哪一種的 M+1 峰比原先高。']],
 draw(p,s,h){
  const hi=s.pressure==='hi',x=170,y=116;
  let o=h.text(14,27,'燈絲 W / Re','k',16,'start')+h.spring(143,22,197,22,7,5,'a')
    +h.text(230,28,'電子 e⁻','b',16,'start')+h.dot(216,22,5,'b')
    +h.text(196,68,'約 70 V','b',16,'start')+h.arrow(187,40,187,86,'b',1.8)
    +h.text(39,88,'氣態 M','m')+h.arrow(12,y,144,y,'l',3)
    +slit(h,87,y,22,56,'r')+h.text(87,50,'＋','r',20)+h.text(61,195,'推斥極','r')
    +h.rect(134,183,72,9,'b','b')+h.text(x,214,'陽極 ＋','b')
    +h.text(325,44,'負加速板','g')+h.text(426,87,'分析器','k')
    +h.arrow(378,y,463,y,'m')+h.text(329,208,'M + e⁻ → M·⁺ + 2e⁻','k',18);
  for(const a of [275,315,355]) o+=slit(h,a,y,23,54,'g')+h.text(a+13,82,'−','g',18);
  if(p<.32){
    const q=p/.32;
    o+=h.ball(22+148*q,y,'M','k',16)+h.dot(x,31+85*q*q,5,'b');
  }else{
    const t=h.clamp((p-.32)/.2);
    if(t<1)for(const a of [-1,1])o+=h.dot(x+a*26*t,y+26+39*t,5,'b');
    if(p<.54)o+=h.ball(x,y,'M·⁺','r',21);
    else{
      const u=h.seg(p,.54,.66),v=h.clamp((p-.66)/.25);
      o+=h.dot(x-13-5*u,y-21-18*u,8,'m')+h.ball(x+22*u+250*v*v,y,'A⁺','r',16);
      if(u>.92)o+=h.text(125,82,'中性','m',15,'end');
      if(p>.66&&v<.52)o+=h.arrow(103,y,152,y,'r');
    }
  }
  // 分開畫兩個來源，兩圖的分母都固定為分子離子峰。
  o+=`<g opacity="${s.dim2?.12:1}">`+h.line(12,228,468,228,'l')+h.text(240,251,'M+1 的兩種來源｜以 M·⁺ 峰高為準','k',17)
    +h.line(240,265,240,360,'l',1.5);
  for(const [a,k,title,H,desc] of [[20,'r','碰撞產物',hi?56:12,hi?'比例升高':'比例低'],[256,'b','同位素',21,'比例固定']]){
    o+=h.text(a,294,title,k,16,'start')+h.text(a,322,desc,'m',15,'start')
      +h.line(a+90,337,a+208,337,'k',1.6)+h.bar(a+109,265,6,72,'m')+h.bar(a+172,337-H,6,H,k)
      +h.text(a+112,359,'M·⁺','m')+h.text(a+175,359,'M+1',k);
  }
  return o+'</g>';
 }});

// p.24 的代表峰，峰高取圖中概略比例。p.26 另標明 FD 的同位素峰。
const spectra={
 ei:[[18,70],[28,51],[42,31],[56,15],[84,100],[129,6],[147,0.7]],
 fi:[[45,6],[84,40],[129,29],[130,100],[148,11]],
 fd:[[148,100],[149,4]]
};
GA.add('soft',{label:'麩胺酸在 EI、FI、FD 的游離過程和代表峰',vb:[480,312],dur:7,still:.9,
 opts:[opt('mode',['ei','EI'],['fi','FI'],['fd','FD'])],
 steps:s=>({
   ei:[[0,'氣態麩胺酸遇到高速電子。'],[.35,'分子失去電子後容易斷鍵，出現許多小碎片。'],[.58,'最高的是 84。找找右端的 147，分子離子峰幾乎看不見。']],
   fi:[[0,'氣態分子移近帶正電的碳尖端，電場集中在尖端。'],[.35,'電子穿隧移到尖端，正離子離開，碎片比 EI 少。'],[.58,'最高的 130 是脫水再加質子的結果。還能看到加了質子的 148。']],
   fd:[[0,'把樣品直接塗在多尖端發射器上，省去先氣化的步驟。'],[.35,'加上強電場，離子直接從表面脫附。'],[.58,'幾乎只剩 (M+H)⁺ 的 148 峰。旁邊很小的 149 是同位素峰。']]
 })[s.mode],
 draw(p,s,h){
  const mode=s.mode,ei=mode==='ei',fd=mode==='fd',t=h.seg(p,.35,.66),arr=h.seg(p,.5,.82);
  let o=h.line(185,10,185,263,'l',1.5)+h.text(92,27,ei?'EI 電子撞擊':fd?'FD 表面脫附':'FI 尖端放電','k',18)
    +h.text(333,27,'麩胺酸（M = 147）','k',18);
  if(ei){
    o+=h.spring(66,62,118,62,7,5,'a')+h.text(92,217,'氣態進樣','m');
    if(p<.35)o+=h.dot(92,71+66*(p/.35)**2,5,'b')+h.ball(92,137,'M','k',16);
    else if(p<.45)o+=h.ball(92,137,'M·⁺','r',20);
    else for(let i=0;i<6;i++){
      const a=i*PI/3,d=(40+16*(i%2))*t;
      o+=h.dot(92+d*cos(a),137+d*sin(a),i===0?11:6,i%2?'m':'r');
    }
  }else{
    o+=h.line(20,84,20,186,'k',6)+h.text(92,64,fd?'強電場':'10–20 kV','a',17)
      +h.text(92,217,fd?'樣品塗在尖端':'氣態進樣','m');
    for(const y of [100,137,174]){
      o+=h.poly([[20,y-12],[60,y],[20,y+12]],'a',2.6)+h.text(33,y+5,'+','a',15);
      if(fd&&y!==137)o+=h.dot(64,y,6,'g');
    }
    if(fd){
      if(p<.35)o+=h.ball(73,137,'M','g',15);
      else o+=h.ball(74+79*t,137,'+','g',15);
    }else{
      const x=149-51*h.seg(p,0,.35)+55*t;
      o+=h.ball(x,137,p<.35?'M':'＋',p<.35?'k':'g',16);
      if(p>=.35&&p<.56)o+=h.dot(77-17*h.seg(p,.35,.56),137,5,'b');
      o+=h.text(92,242,'10⁸ V/cm','a');
    }
  }
  const X=m=>209+1.46*m,base=ei?84:fd?148:130,k=ei?'r':'g';
  o+=h.arrow(209,226,209,45,'m',1.8)+h.arrow(209,226,466,226,'m',1.8)
    +h.text(220,60,'相對強度','m',15,'start')+h.text(465,268,'m/z','m',15,'end');
  for(const m of [0,40,80,120,160])o+=h.line(X(m),227,X(m),232,'m',1.5)+h.text(X(m),249,m,'m',15);
  for(const [m,H] of spectra[mode]){
    const top=226-H*1.5,major=m===base;
    o+=h.line(X(m),225,X(m),top,'l',1.3);
    if(arr>0)o+=h.bar(X(m)-(major?1.5:.85),226-H*1.5*arr,major?3:1.7,H*1.5*arr,major?k:'b');
    if(major||(!ei&&[45,84,148].includes(m))||(ei&&[18,42,147].includes(m))){
      o+=h.text(X(m),top-9,m,major?k:'b',major?18:15);
    }
    if(m===149)o+=h.text(451,190,'149','b',15)+h.arrow(449,195,X(149)+3,217,'b',1.5);
  }
  return o+h.line(12,276,468,276,'l')+h.text(240,301,ei?'基峰 84，分子離子峰 147 幾乎消失':fd?'基峰 148，旁邊是 149 同位素峰':'基峰 130，仍看得到 (M+H)⁺ 的 148 峰',k,17);
 }});

GA.add('maldi',{label:'比較脈衝雷射激發共結晶與高速中性原子撞擊液態基質',vb:[480,340],dur:9,still:.73,
 opts:[opt('mode',['maldi','MALDI'],['fab','FAB'])],
 steps:s=>s.mode==='fab'?
   [[0,'把樣品溶在黏稠的甘油裡。先將氬原子游離。'],[.13,'氬離子在電場中加速到數 keV，再中和成高速原子。'],
    [.31,'撞上液面的是高速中性原子。'],[.48,'液面濺射出正離子和負離子。'],[.72,'甘油流回凹洞，補平受撞擊的表面。']]:
   [[0,'少量分析物 M 和大量吸光基質在金屬板上一起結晶。'],[.21,'一個雷射脈衝射向基質。'],[.36,'基質吸收光能，帶著中性分析物一起脫附。'],
    [.56,'在羽流中，帶質子的基質把 H⁺ 交給 M，形成 (M+H)⁺。'],[.75,'電場把正離子引出，送進上方的 TOF 分析器。']],
 draw(p,s,h){
  const fab=s.mode==='fab';
  let o=h.rect(52,289,376,14,'k','m')+h.text(240,328,fab?'黏稠液態基質（甘油）':'金屬板','m',17);
  if(fab){
    const u=h.seg(p,.48,.59),rise=h.clamp((p-.48)/.43),dip=26*u*(1-h.seg(p,.72,.96));
    const surface=`M52 224 H166 Q190 224 210 ${224+dip} Q230 224 254 224 H428`;
    o+=h.area(surface+' V289 H52 Z','g')+h.text(330,38,'快速原子撞擊','k',19)
      +h.text(330,69,p<.48?'數 keV 的原子束':'正、負離子濺出','m')+h.text(87,35,p<.13?'游離':p<.31?'加速':'中和後的 Ar','a',17);
    if(rise>.02&&rise<.29)o+=h.path('M52 224 H151 M269 224 H428','g',3);
    else o+=h.path(surface,'g',3);
    const a=h.clamp((p-.13)/.18),v=.48*a*a+.52*h.clamp((p-.31)/.17);
    if(p<.48)o+=h.ball(82+128*v,65+156*v,p<.09||p>=.31?'Ar':'Ar⁺','a',19);
    for(const x of [99,327,380])o+=h.ball(x,259,'M','g',14);
    for(const dir of [-1,1]){
      o+=h.ball(210+dir*(24+77*rise),248-145*rise,p<.48?'M':dir===1?'−':'+',p<.48?'g':dir===1?'b':'r',15);
      if(u>0)for(let j=0;j<4;j++)o+=h.dot(210+dir*(34+j*18)*rise,224-(86+j*14)*rise+61*rise*rise,4,'g');
    }
    return o;
  }
  o+=h.text(240,27,'TOF','k',19)+h.path('M179 10 V72 H214 M301 10 V72 H266','k',3)
    +h.line(135,90,214,90,'m',3,'5 5')+h.line(266,90,345,90,'m',3,'5 5')+h.text(359,96,'引出電極','m',16,'start')
    +h.text(70,33,'脈衝雷射','r',17)
    +h.dot(345,122,7,'g')+h.text(365,128,'基質','g',16,'start')
    +h.ball(345,158,'M','b',14)+h.text(365,164,'分析物','b',16,'start');
  const set=h.seg(p,0,.2),up=h.seg(p,.36,.6),out=h.seg(p,.75,.96);
  for(let i=0;i<15;i++)for(let j=0;j<3;j++){
    const x=72+24*i,y=276-21*j;
    if(j===2&&Math.abs(i-7)<=1)continue;
    o+=h.dot(x+8*(1-set)*sin(i+j),y-(1-set)*(j*9+7*(i%3)),8,'g');
  }
  if(p>=.21&&p<.41){
    const a=h.clamp((p-.36)/.05),b=h.clamp((p-.21)/.15);
    o+=h.wave(83+109*a,72+162*a,83+109*b,72+162*b,5,22,p*19,'r',3);
  }
  const donorX=216-46*up,donorY=234-94*up;
  o+=h.dot(192-39*up,234-52*up,8,p>=.36&&p<.48?'a':'g')
    +h.dot(264+38*up,234-112*up,8,'g')+h.dot(donorX,donorY,10,'g');
  if(p>=.36)for(let i=0;i<7;i++)o+=h.dot(222+up*(i*21-48),234-up*(30+i%3*13),4,'g');
  if(p>=.56&&p<.7){
    const t=h.seg(p,.56,.7);
    o+=h.ball(donorX+24+15*t,donorY,'H⁺','a',14);
  }
  o+=h.ball(240,234-94*up-85*out-27*(1-set),p>=.7?'MH⁺':'M',p>=.7?'r':'b',p>=.7?20:16);
  return o;
 }});

// 上下兩個投影用相同的 z 位置。合看時，任一方向撞柱就終止兩條軌跡。
GA.add('quad',{label:'四極柱的 xz 高通、yz 低通和兩平面共同的帶通範圍',vb:[480,380],dur:8,still:.96,
 opts:[opt('plane',['both','合起來'],['x','只看 xz'],['y','只看 yz'])],
 steps:s=>[[0,'三種正離子向右飛。兩對電極的直流電壓相反，射頻電壓相差 180°。'],
   [.24,s.plane==='y'?'輕離子能跟上快速變化的電場，重離子逐漸被負直流拉向柱子。':'在 xz 平面，輕離子的擺幅越來越大，重離子偏得比較少。'],
   [.51,s.plane==='x'?'輕離子撞到柱子。xz 放行中、重兩種，叫高通。':s.plane==='y'?'重離子撞到柱子。yz 放行輕、中兩種，叫低通。':'輕離子在 xz 撞柱，重離子在 yz 撞柱。另一個投影的軌跡也會跟著中斷。'],
   [.9,s.plane==='both'?'只有中間的離子兩邊都穩定，通過下圖著色的窄範圍，這就是帶通。':'下圖著色的區域可以通過。切到「合起來」，看兩個平面都能通過的範圍。']],
 draw(p,s,h){
  const both=s.plane==='both',u=h.clamp(p/.9),ions=[['輕','b'],['中','g'],['重','r']];
  let o=h.text(14,24,'正離子','m',16,'start')+h.arrow(351,19,424,19,'m')+h.text(442,24,'z','m',17);
  ions.forEach(([name,k],i)=>o+=h.dot(120+77*i,18,6,k)+h.text(140+77*i,24,name,k,17));
  for(const xz of [true,false]){
    if(!both&&xz!==(s.plane==='x'))continue;
    const mid=both?(xz?99:217):157,R=both?39:73,rod=xz?'b':'r';
    o+=h.text(43,mid-9,xz?'xz 高通':'yz 低通',rod,16)
      +h.text(43,mid+17,xz?'正 DC':'負 DC','m',15);
    for(const d of [-1,1])o+=h.rect(86,mid+d*(R+6)-5,322,10,rod,rod,5);
    o+=h.line(88,mid,423,mid,'l',1.3,'5 6')+h.bar(447,mid-R,7,R*2,'m');
    ions.forEach(([name,k],i)=>{
      const hit=xz?i===0:i===2,stop=hit||(both&&i!==1),end=stop ? .55 : 1;
      const y=t=>{
        const q=t/.55;
        if(hit)return mid+(xz?-1:1)*(R-4)*(xz?(.13+.87*q*q)*cos(6*PI*q):.13+.87*q*q+.05*sin(6*PI*q));
        return mid+R*((i-1)*.48+(i===2?.08:.16)*sin((xz?1:-1)*10*PI*t+i));
      };
      const last=Math.min(u,end),x=88+353*last;
      o+=h.curve(X=>y((X-88)/353),88,x,1,k,2.5,90);
      if(stop&&u>=end){
        if(hit)o+=cross(h,x,y(end),k);
      }else o+=h.dot(x,y(last),5.5,k);
    });
  }
  // 筆記 p.6 的通過率圖。斜邊交疊的部分才是通帶。
  const a=[[92,344],[180,344],[239,294],[340,294]],b=[[92,294],[190,294],[249,344],[340,344]];
  const top=both?[[180,344],[215,314.3],[249,344]]:s.plane==='x'?a:b;
  o+=h.line(12,278,468,278,'l',1.5)+h.text(44,315,'通過率','m',15)
    +h.area('M92 344 L'+top.map(q=>q.join(' ')).join(' L')+' L340 344 Z','g')
    +h.arrow(92,344,353,344,'m',1.6)+h.arrow(92,344,92,284,'m',1.6);
  if(s.plane!=='y')o+=h.poly(a,'b',2);
  if(s.plane!=='x')o+=h.poly(b,'r',2);
  ions.forEach(([name,k],i)=>o+=h.text(132+83*i,367,name,k,15));
  return o+h.text(337,367,'m/z','m',15)+h.text(413,315,both?'帶通':s.plane==='x'?'高通':'低通','k',18)
    +h.text(413,342,both?'只過中':'過'+(s.plane==='x'?'中、重':'輕、中'),'g',16);
 }});

GA.add('tof',{label:'直線式依質荷比分時抵達，反射式補償同質荷比的動能差',vb:[480,350],dur:8,still:.93,
 opts:[opt('path',['linear','直線式'],['mirror','反射式'])],
 steps:s=>s.path==='linear'?
   [[0,'比較電荷相同、質量不同的離子。它們同時出發，通過相同的加速電壓。'],[.21,'進入無場區後各自等速前進。輕的速率較大，逐漸拉開距離。'],
    [.62,'輕離子先到，偵測器先記下一個訊號。'],[.88,'重離子後到，得到第二個訊號。兩峰代表不同的 m/z。']]:
   [[0,'改看相同 m/z 的兩顆離子。紅色的起始動能較大，先到反射鏡。'],[.18,'鏡內的電場使離子減速。紅色先進入，還會往更深處走。'],
    [.45,'紅色的折返點較深，藍色的較淺。'],[.63,'藍色先離開反射鏡，紅色在回程逐漸追上。'],[.9,'兩顆幾乎同時抵達，訊號集中成一個窄峰，解析度提高。']],
 draw(p,s,h){
  const mirror=s.path==='mirror',X=t=>66+370*t;
  let o=h.text(240,24,mirror?'同 m/z，起始動能不同':'同電荷，不同 m/z','k',18)
    +h.line(14,253,466,253,'l',1.5)+h.text(19,277,'訊號','m',15,'start')
    +h.arrow(66,317,461,317,'m',1.8)+h.text(458,340,'時間','m',15,'end');
  const peak=(t,k,label)=>{
    const a=X(t);
    if(p>=t)o+=h.poly([[a-6,316],[a,272],[a+6,316]],k,3)+h.text(a,338,label,k,16);
  };
  if(!mirror){
    o+=h.text(55,59,'加速區','a')+h.text(246,59,'無場漂移管','m')+h.text(431,59,'偵測器','m')
      +h.rect(23,74,67,134,'a','a')+h.line(90,74,429,74,'m')+h.line(90,208,429,208,'m')
      +h.bar(430,74,10,134,'k')+h.text(258,237,'管長 L','m',16)
      +h.arrow(212,231,90,231,'l')+h.arrow(305,231,430,231,'l');
    for(const [y,at,k,name] of [[110,.62,'b','輕'],[172,.88,'r','重']]){
      // 加速段與漂移段在交界處速率連續。
      const ramp=at*100/434,t=Math.min(p,at);
      const x=t<ramp?40+50*(t/ramp)**2:90+334*(t-ramp)/(at-ramp);
      o+=h.line(40,y,x,y,k,2.4)+h.dot(x,y,6,k)+h.text(57,y-12,name,k,16);
      peak(at,k,name);
    }
  }else{
    o+=h.text(65,57,'脈衝','m')+h.text(161,57,'快','r',17)+h.dot(140,51,6,'r')
      +h.text(227,57,'慢','b',17)+h.dot(206,51,6,'b')+h.text(367,57,'離子反射鏡','a',17)
      +h.rect(270,71,188,161,'a','a')+h.text(64,243,'偵測器','m')
      +h.bar(49,73,8,31,'m')+h.bar(49,189,8,31,'k');
    for(let x=285;x<451;x+=23)o+=h.line(x,76,x,227,'a',1,'3 6');
    // 水平等速漂移，鏡內等加速度折返。兩速率比互為倒數，總飛行時間相同。
    const t=h.clamp(p/.9);
    for(const [ratio,k,dy] of [[1.55,'r',-7],[1/1.55,'b',7]]){
      const enter=.5/(1+ratio),depth=105*ratio;
      const point=q=>{
        const f=Math.min(q,1-q);
        const x=f<enter?60+210*f/enter:270+depth*(1-((.5-f)/(.5-enter))**2);
        return [x,88+116*q+dy*(1-2*q)];
      };
      const route=Array.from({length:121},(_,i)=>point(i/120));
      o+=group(h.poly(route,k,2),.22)+h.poly(route.slice(0,1+Math.floor(120*t)).concat([point(t)]),k,2.7)
        +h.dot(...point(t),6,k);
    }
    peak(.9,'g','同時到');
  }
  return o+h.line(X(p),267,X(p),317,'a',1.6,'4 4');
 }});

// 以原本通過的離子為基準，三種 m/z 的平方根等比排列。
const settings={base:[1,1,'中'],B:[1.22,1,'重'],V:[1,1.22**2,'輕']};
GA.add('sector',{label:'固定出口，改變磁場或加速電壓選質量，加入 ESA 先濾動能',vb:[480,365],dur:9,still:.96,
 opts:[opt('setup',['mag','只有磁場'],['esa','加上 ESA']),opt('scan',['base','原設定'],['B','調高 B'],['V','調高 V'])],
 steps:s=>[[0,s.setup==='esa'?'同電荷的正離子先進入兩片彎曲的直流極板。動能越大，轉彎半徑越大。':'先看只有磁場的情況。三種離子經相同電壓加速，同一種離子的動能也可能略有差異。'],
   [.29,s.setup==='esa'?'動能太高的撞到狹縫上緣，太低的撞到下緣。動能合適的離子繼續往右。':'沒有先篩動能，連同一種離子也會在磁場中走出不同半徑。'],
   [.42,'進入磁場時，磁力讓正離子向下轉彎。m/z 大的半徑大，走外圈。'],
   [.82,(s.scan==='B'?'調高 B，離子更容易轉彎，改選較大的 m/z。':s.scan==='V'?'調高 V，離子跑得更快，改選較小的 m/z。':'出口位置固定，這次只有中間的 m/z 通過。')+(s.setup==='esa'?'加上 ESA 後，通過的離子束更集中。':'淡色範圍表示同種離子的動能差造成的分散。')]],
 draw(p,s,h){
  const esa=s.setup==='esa',[B,V,chosen]=settings[s.scan];
  const ions=[['輕','b',1/1.22],['中','g',1],['重','r',1.22]];
  let o=h.text(14,26,'同電荷','m',16,'start')+h.text(351,27,'m/z = B²r²e/(2V)','k',18);
  ions.forEach(([name,k],i)=>o+=h.dot(90+55*i,20,5,k)+h.text(109+55*i,26,name,k,16));
  o+=h.rect(227,52,225,138,'b','b')+h.text(359,76,'磁場 B','b',17)
    +h.text(427,253,'出口','m',15,'start')+h.line(224,248,316,248,'k',4)+h.line(338,248,422,248,'k',4)
    +h.rect(296,281,62,9,'k','g')+h.text(327,311,'偵測器','m')
    +h.line(12,321,468,321,'l',1.5);
  const title=s.scan==='B'?'B 增大，V 固定':s.scan==='V'?'V 增大，B 固定':'B、V 原設定';
  o+=h.text(112,349,title,'k',17)+h.text(347,349,'通過出口：'+chosen+'離子',ions.find(a=>a[0]===chosen)[1],18);
  if(esa){
    o+=h.text(76,58,'ESA 篩動能','a',17)+h.text(180,55,'過高','r',15)
      +h.text(180,139,'過低','b',15)+slit(h,180,90,10,26)
      +h.path('M20 181 A109 109 0 0 1 129 72','a',4)
      +h.path('M56 181 A73 73 0 0 1 129 108','a',4)
      +h.text(25,109,'＋','a',18)+h.text(90,144,'−','a',18)+h.text(55,278,'離子源','m');
    // 三束沿電極彎曲，超出動能範圍的兩束止於狹縫。
    for(const d of [-1,1,0]){
      const k=d<0?'r':d>0?'b':'g',u=h.clamp(p/.29);
      const f=t=>{
        if(t<.22)return [38,247-66*t/.22];
        if(t<.8){
          const a=PI/2*(t-.22)/.58;
          return [129-91*cos(a),181-91*sin(a)+d*12*(1-cos(a))];
        }
        return [129+51*(t-.8)/.2,90+d*(12+7*(t-.8)/.2)];
      };
      o+=h.poly(Array.from({length:61},(_,i)=>f(i*u/60)),k,2);
      if(u<1)o+=h.dot(...f(u),4,k);
      else if(d)o+=cross(h,...f(1),k);
    }
    if(p>=.29){
      const a=180+47*h.clamp((p-.29)/.13);
      o+=h.line(180,90,a,90,'g',3);
      if(p<.42)o+=h.dot(a,90,5,'g');
    }
    o+=h.text(148,204,'窄動能範圍','g',16)+h.text(148,228,'再依 m/z 分開','m',15);
  }else{
    o+=h.text(105,65,'離子源與加速區','k',16)+h.bar(19,74,8,32,'m')
      +h.arrow(41,120,200,120,'a')+h.text(119,145,'加速電壓 V','a',16)
      +h.text(110,195,'同一種離子','m',16)+h.text(110,220,'動能有差異','m',16)
      +h.text(110,245,'轉彎半徑也會不同','m',16);
    const x=33+194*h.clamp(p/.42);
    o+=h.line(33,90,x,90,'g',3);
    if(p<.42)o+=h.dot(x,90,5,'g');
  }
  // 均勻磁場內走圓弧，穿出 y=190 的邊界後沿切線等速前進。
  const track=(r,t)=>{
    const a=Math.acos(1-100/r);
    if(t<=.7){
      const q=a*t/.7;
      return [227+r*sin(q),90+r*(1-cos(q))];
    }
    const dy=58*(t-.7)/.3;
    return [227+r*sin(a)+dy*cos(a)/sin(a),190+dy];
  };
  const u=h.clamp((p-.42)/.4),exit=h.clamp((p-.82)/.12);
  for(const [name,k,root] of ions){
    if(p<.42)continue;
    const r=100*root*Math.sqrt(V)/B,pass=name===chosen;
    const path=R=>Array.from({length:81},(_,i)=>track(R,u*i/80));
    if(pass){
      const spread=esa ? .7 : 5;
      const band=path(r-spread).concat(path(r+spread).reverse());
      o+=h.area('M'+band.map(q=>q.join(' ')).join(' L')+' Z',k);
    }
    o+=h.poly(path(r),k,2.6);
    if(p<.42)continue;
    const [x,y]=track(r,u);
    if(u<1)o+=h.dot(x,y,5,k);
    else if(!pass)o+=cross(h,x,y,k);
    else o+=h.line(x,y,x,y+28*exit,k,3)+h.dot(x,y+28*exit,5,k);
  }
  return o;
 }});

// ---- 考古題 (9)、(3) 用的動畫
{const S=Math.sin,PI=Math.PI,F=(o,x)=>`<g opacity="${Math.max(0,Math.min(1,o)).toFixed(2)}">${x}</g>`;
const plus=(h,x,y,r,n,k='r')=>Array.from({length:n},(_,i)=>{const a=2*PI*i/n-PI/2;return h.text(x+r*Math.cos(a),y+r*S(a)+5,'+',k,15)}).join('');
GA.add('esi',{label:'帶電液滴蒸發變小、裂開，最後剩下帶很多正電的離子',vb:[480,300],dur:10,still:.97,
 steps:[[0,'樣品溶液從帶高電壓的針尖噴出，變成帶正電的液滴。'],[.2,'溶劑一直蒸發，液滴變小，正電擠在一起。'],[.45,'擠到撐不住，液滴就裂開（Coulombic explosion）。'],[.72,'最後剩下分子，身上帶著<b>好幾個正電</b>，幾乎沒有碎掉。']],
 draw(p,s,h){let o='';const a=h.seg(p,0,.2),e=h.seg(p,.2,.45),b=h.seg(p,.45,.68),z=h.seg(p,.72,.92);
  o+=h.rect(8,128,70,16,'k','m',2)+h.path('M78 128L96 136L78 144Z','k',2)+h.text(44,166,'針，數千伏特','m',15);
  const x=h.lerp(100,200,a)+45*e,r=h.lerp(12,46,a)-22*e;
  if(b<=0)o+=h.circ(x,136,r,'b','b')+h.ball(x,136,'M','g',Math.min(14,r*.7))+(a>.5?plus(h,x,136,r-9*(r>30?1:.75),8):'')+(e>.05?Array.from({length:6},(_,i)=>{const q=2*PI*i/6+.4,d=r+8+16*((e*3+i*.17)%1);return h.dot(x+d*Math.cos(q),136+d*S(q),2.2,'b')}).join('')+h.text(x,82,'溶劑蒸發','b',16):'');
  else{const w=b;for(let i=0;i<5;i++){const q=2*PI*i/5+.3;o+=F(1-z,h.circ(245+(22+34*w)*Math.cos(q),136+(22+34*w)*S(q),9,'b','b')+h.text(245+(22+34*w)*Math.cos(q),141+(22+34*w)*S(q),'+','r',15))}
   o+=F(1-z,h.text(245,52,'裂開','r',18))}
  if(z>0){const X=h.lerp(262,392,z);o+=F(z,h.ell(X,136,46,28,'g')+h.text(X,142,'M','g',20)+plus(h,X,136,0,0)+[-34,-17,0,17,34].map((d,i)=>h.text(X+d,i%2?104:176,'+','r',20)).join('')+h.text(X,222,'一個分子帶很多正電','r',17)+h.text(X,246,'multiply charged','r',16))}
  return o}});
GA.add('mzsplit',{label:'電荷越多，質荷比越小',vb:[480,290],dur:8,still:.97,
 steps:[[0,'蛋白質很重。只帶一個正電時，m/z 太大，超出四極柱的範圍。'],[.5,'ESI 讓它帶 14 個正電，m/z 除以 14，就量得到了。']],
 draw(p,s,h){const a=h.seg(p,.05,.3),b=h.seg(p,.5,.85),X=v=>50+v/16500*390;
  let o=h.text(240,28,'蛋白質，質量約 15,500','k',19)+h.arrow(50,190,462,190)+h.text(462,214,'m/z','m',16,'end')+h.rect(50,120,X(1500)-50,70,'g','g',2)+h.text(56,108,'四極柱量得到：1500 以下','g',16,'start');
  o+=F(a,h.line(X(15500),190,X(15500),110,'r',5)+h.text(X(15500)-8,100,'1 個正電','r',16));
  if(b>0){const x=h.lerp(X(15500),X(1108),b);o+=h.line(x,190,x,130,'b',5)+(b>.95?h.text(X(1108)+16,150,'14 個正電','b',16,'start')+h.text(240,250,'15,500 ÷ 14 ≈ 1,100','b',20):'')}
  return o}});
GA.add('appi',{label:'紫外光照射氣體分子，打出電子形成正離子',vb:[480,290],dur:7,still:.9,
 steps:[[0,'樣品先變成氣體，飛過紫外光燈下面。'],[.4,'<b>紫外光</b>（光子）直接打掉分子的一個電子。'],[.7,'分子變成正離子。全程用的是光，不是電子束。']],
 draw(p,s,h){let o=h.rect(190,14,100,28,'k','a',5)+h.text(240,34,'UV 燈','k',17)+h.area('M200 44L280 44L330 210L150 210Z','b');
  for(let i=0;i<4;i++){const q=(p*4+i*.25)%1;o+=h.wave(205+i*24,48+q*96,205+i*24-6+i*4,84+q*96,5,11,p*20,'b',2.2)}
  const x=h.lerp(30,440,p),hit=x>240,u=h.clamp((x-240)/70);
  o+=h.line(14,172,466,172,'l',1.5,'5 5')+h.ball(x,172,hit?'M⁺':'M',hit?'r':'k',19);
  if(hit)o+=F(1.2-u,h.ball(240+34*u,172-70*u,'e⁻','b',12));
  return o+h.text(60,250,'氣體分子','m',16)+h.text(420,250,'正離子','r',16)+h.text(240,250,'紫外光打掉一個電子','b',17)}});
GA.add('restof',{label:'比較四極柱與直線式 TOF 的峰寬',vb:[480,280],dur:6,still:.97,
 steps:[[0,'同樣兩個很靠近的峰。四極柱分得開。'],[.5,'直線式 TOF 的峰比較寬，疊在一起。講義說 TOF 的解析度比四極柱差。']],
 draw(p,s,h){const f=(x0,w)=>X=>210-110*Math.min(1.25,h.gauss(X,x0-19,w)+h.gauss(X,x0+19,w)),a=h.clamp(p/.45),b=h.clamp((p-.5)/.42);
  return h.text(120,34,'四極柱','b',20)+h.text(360,34,'TOF（直線式）','r',20)+h.line(240,20,240,250,'l',1.5)+h.arrow(20,210,222,210)+h.arrow(258,210,462,210)+h.curve(f(120,7),24,216,a,'b',3,200)+h.curve(f(360,17),262,456,b,'r',3,200)+(a>=1?h.text(120,248,'分得開','b',18):'')+(b>=1?h.text(360,248,'疊在一起','r',18):'')}});
// 雙聚焦：照 CH7-2 第 67 張的圖，p 每 1/8 多畫一樣
GA.add('dfm',{label:'一步一步畫出雙聚焦質量分析器',vb:[480,338],dur:16,still:.999,
 steps:[[0,'① 左下角：離子源（ion source）和出口狹縫。'],[.125,'② 兩片彎曲的極板，就是 ESA。外側正、內側負。'],[.25,'③ ESA 狹縫（ESA slit），擋掉動能太高和太低的離子。'],[.375,'④ 磁場（magnetic analyzer），讓離子再轉一次彎。'],[.5,'⑤ 畫兩條離子的路。在 ESA 狹縫聚一次，在出口再聚一次。'],[.625,'⑥ 畫兩條交叉的線：能量焦面和方向焦面。這是想像的線，不是零件，所以用虛線。'],[.75,'⑦ 交叉點就是雙聚焦點。真正的零件是放在這裡的出口狹縫和離子收集器。'],[.875,'完成。照這個順序自己畫一次。']],
 draw(p,s,h){const k=i=>h.seg(p,i/8,i/8+.09),hi=i=>p<(i+1)/8&&p>=i/8?'r':'k',T=(x,y,t,i,a='middle')=>s.nolab?'':F(k(i),h.text(x,y,t,hi(i),15,a)),arc=(cx,cy,r,a0,a1,u)=>Array.from({length:41},(_,i)=>{const q=a0+(a1-a0)*u*i/40;return [cx+r*Math.cos(q),cy+r*Math.sin(q)]});
  let o=F(k(0),h.line(36,262,54,262,hi(0),4)+h.line(66,262,84,262,hi(0),4)+h.dot(60,302,6,'g'))+T(60,328,'ion source',0)+T(92,254,'source exit slit',0,'start');
  if(k(1)>0){o+=h.poly(arc(170,210,130,PI,1.5*PI,k(1)),hi(1),4)+h.poly(arc(170,210,90,PI,1.5*PI,k(1)),hi(1),4);o+=F(k(1),[1.08,1.25,1.42].map(q=>h.text(170+145*Math.cos(q*PI),216+145*Math.sin(q*PI),'+','r',18)+h.text(170+76*Math.cos(q*PI),216+76*Math.sin(q*PI),'−','b',18)).join(''))}
  o+=T(14,40,'electrostatic analyzer (ESA)',1,'start');
  o+=F(k(2),h.line(232,64,232,92,hi(2),4)+h.line(232,108,232,136,hi(2),4))+T(232,156,'ESA slit',2);
  o+=F(k(3),h.path('M285 70A105 105 0 0 1 390 175L330 175A45 45 0 0 0 285 130Z',hi(3),3)+h.area('M285 70A105 105 0 0 1 390 175L330 175A45 45 0 0 0 285 130Z','b'))+T(352,52,'magnetic analyzer',3);
  if(k(4)>0){const L=[92,172.8,115,117.8,80],W=L.reduce((a,b)=>a+b),pt=(d,q)=>{const amp=d<92?8*d/92:d<264.8?8:d<326.8?8*(1-(d-264.8)/62):d<379.8?-9*(d-326.8)/53:d<497.6?-9:-9*(1-(d-497.6)/80);const w=amp*q;
     if(d<92)return [60+w,302-d];d-=92;if(d<172.8){const a=PI+d/110;return [170+(110-w)*Math.cos(a),210+(110-w)*Math.sin(a)]}d-=172.8;if(d<115)return [170+d,100+w];d-=115;if(d<117.8){const a=-PI/2+d/75;return [285+(75-w)*Math.cos(a),175+(75-w)*Math.sin(a)]}d-=117.8;return [360-w,175+Math.min(80,d)]},u=h.seg(p,.5,.61);
    for(const q of [-1,1])o+=h.poly(Array.from({length:161},(_,i)=>pt(577.6*u*i/160,q)),'g',2.4);
    if(u>=1){const d=577.6*((p*2.2)%1);o+=h.dot(...pt(d,1),4.5,'g')+h.dot(...pt(d,-1),4.5,'g')}}
  o+=F(k(5),h.line(318,232,384,268,hi(5)==='r'?'r':'a',2.2,'6 5')+h.line(318,278,384,242,hi(5)==='r'?'r':'b',2.2,'6 5'))+T(312,234,'energy focal plane',5,'end')+T(312,290,'direction focal plane',5,'end');
  o+=F(k(6),h.circ(360,255,9,'r','r')+h.rect(346,276,28,12,'k','g'))+T(360,310,'ion collector',6)+T(390,251,'point of',6,'start')+T(390,267,'double focus',6,'start');
  return o}});
}
})();

// 雙聚焦的叉叉怎麼來：把每種 m/z 聚起來的點連成線
GA.add('focalx',{label:'方向焦面和能量焦面是聚焦點連成的線，交叉的地方兩種誤差都消掉',vb:[480,330],dur:8,still:.999,
  opts:[{id:'m',items:[['d','只有方向不同'],['e','只有動能不同'],['x','疊在一起']]}],
  steps:s=>s.m==='x'?[[0,'把兩條線疊起來，只有一個地方相交。'],[.35,'在交叉點，方向不同的會聚在一起，動能不同的也會聚在一起。'],[.65,'所以把<b>出口狹縫</b>和<b>離子收集器</b>放在這裡。這兩個才是真的零件。']]:
    [[0,s.m==='d'?'同一種 m/z、動能一樣，只是出發方向有點不同。磁場讓它們重新聚到一點。':'同一種 m/z、方向一樣，只是動能有點不同。先經過 ESA 再進磁場，也會聚到一點。'],[.5,'三種 m/z 各聚在不同的位置。'],[.68,s.m==='d'?'把這些點連起來，就叫<b>方向焦面</b>（direction focal plane）。':'把這些點連起來，就叫<b>能量焦面</b>（energy focal plane）。位置和剛才那條不一樣。']],
  draw(p,s,h){
    const X=[120,240,360],K=['b','g','r'],N=['輕','中','重'],yd=x=>200-(x-240)*.3,ye=x=>200+(x-240)*.3,f=s.m==='e'?ye:yd;
    let o=h.path('M60 22L420 22L420 62L60 62Z','k',2.4)+h.area('M60 22L420 22L420 62L60 62Z','b')+h.text(240,48,'磁場出口','k',16);
    if(s.m!=='x'){
      const u=h.seg(p,0,.45);
      X.forEach((x,i)=>{const y=f(x),x0=x+(240-x)*.25;[-24,24].forEach(q=>{const a=x0+q,L=y-62,e=62+(L+26)*u,t=(e-62)/L;o+=h.line(a,62,a+(x-a)*t,e,K[i],2.2)});
        if(p>=.45)o+=h.dot(x,y,7,K[i]);o+=h.text(x+(i-1)*34+(i===1?30:0),y+(i===1?(s.m==='d'?20:-10):(i===0)===(s.m==='d')?-5:17),N[i],K[i],16)});
      const v=h.seg(p,.62,.8),k=s.m==='d'?'b':'a';
      if(v>0)o+=h.line(60,f(60),60+360*v,f(60+360*v),k,2.4,'8 6');
      if(p>.8)o+=h.text(240,306,s.m==='d'?'方向焦面（想像的線）':'能量焦面（想像的線）',k,17);
    }else{
      const v=h.seg(p,0,.25);
      o+=h.line(60,yd(60),60+360*v,yd(60+360*v),'b',2.4,'8 6')+h.line(60,ye(60),60+360*v,ye(60+360*v),'a',2.4,'8 6');
      if(p>.25)o+=h.text(424,138,'方向焦面','b',15,'end')+h.text(424,276,'能量焦面','a',15,'end');
      const u=h.seg(p,.3,.55);if(u>0)[-24,-9,9,24].forEach((q,i)=>o+=h.line(240+q,62,240+q*(1-u),62+138*u,i%3?'a':'b',2.2));
      if(p>.55)o+=h.circ(240,200,10,'r','r');
      if(p>.65)o+=h.line(196,213,232,213,'k',4)+h.line(248,213,284,213,'k',4)+h.rect(222,226,36,18,'k','g')+h.text(190,205,'出口狹縫','k',15,'end')+h.text(240,268,'離子收集器','k',15);
    }
    return o}});

// 雙聚焦三張圖：為什麼轉彎、為什麼交叉、為什麼交叉兩次。離子路徑是逐步算出來的，不是示意曲線
(function(){
  // 磁場：速率不變，轉彎半徑正比於速率。從 (x,y,方向 h) 轉到越過 yEnd
  function mag(P,x,y,h0,v,R,yEnd){
    let h=h0;const d=.5;
    for(let i=0;i<4000;i++){h+=d/R/v/2;const dx=d*Math.cos(h),dy=d*Math.sin(h),f=dy>0?Math.min(1,(yEnd-y)/dy):1;x+=dx*f;y+=dy*f;h+=d/R/v/2*(2*f-1);P.push([x,y,h-h0]);if(f<1)break}
    return [x,y,h];
  }
  // 圓柱靜電場（90°）＋磁場（90°），兩邊半徑都是 R；al＝出發方向偏差，dE＝動能偏差
  function full(al,dE,R=95){
    const l=.3506*R,C=[R,-l],P=[[0,0,0]];let v=Math.sqrt(1+dE),vx=v*Math.sin(al),vy=-v*Math.cos(al),x=0,y=0,t=(-l-y)/vy;
    x+=vx*t;y=-l;P.push([x,y,0]);const n1=P.length;vy=-Math.sqrt(vy*vy-2*Math.log((C[0]-x)/R));const ha=Math.atan2(vy,vx),a=(x,y)=>{const p=C[0]-x,q=C[1]-y,r=p*p+q*q;return [p/r,q/r]};
    for(let i=0;i<4000;i++){const d=.5,b=a(x,y),wx=vx+b[0]*d/2,wy=vy+b[1]*d/2,c=a(x+vx*d/2,y+vy*d/2),f=wx>0?Math.min(1,(C[0]-x)/(wx*d)):1;x+=wx*d*f;y+=wy*d*f;vx+=c[0]*d*f;vy+=c[1]*d*f;P.push([x,y,Math.atan2(vy,vx)-ha]);if(f<1)break}
    const n2=P.length,t1=P[n2-1][2];vx=Math.sqrt(vx*vx+2*Math.log((C[1]-y)/R));t=l/vx;x+=l;y+=vy*t;P.push([x,y,0]);const n3=P.length;
    t=R/vx;x+=R;y+=vy*t;P.push([x,y,0]);const n4=P.length,q=mag(P,x,y,Math.atan2(vy,vx),Math.hypot(vx,vy),R,C[1]),n5=P.length,t2=P[n5-1][2],e=C[1]+R;
    P.push([q[0]+(e-q[1])/Math.tan(q[2]),e,0]);return {P,cut:[n1,n2,n3,n4,n5].map(k=>k-1),t1,t2};
  }
  function len(o){const L=[0];for(let i=1;i<o.P.length;i++)L.push(L[i-1]+Math.hypot(o.P[i][0]-o.P[i-1][0],o.P[i][1]-o.P[i-1][1]));o.L=L;o.T=L[L.length-1];return o}
  function upto(o,u,ox,oy){const e=o.T*u,a=[];let i=0;for(;i<o.P.length&&o.L[i]<=e;i++)a.push([ox+o.P[i][0],oy+o.P[i][1]]);
    if(i<o.P.length&&i){const f=(e-o.L[i-1])/(o.L[i]-o.L[i-1]||1),p=o.P[i-1],q=o.P[i];a.push([ox+p[0]+(q[0]-p[0])*f,oy+p[1]+(q[1]-p[1])*f])}return {a,i:Math.max(0,i-1)}}
  const D=v=>Math.round(v*180/Math.PI)+'°',arc=(cx,cy,r,a,b)=>Array.from({length:41},(_,i)=>{const q=a+(b-a)*i/40;return [cx+r*Math.cos(q),cy+r*Math.sin(q)]}),PI=Math.PI;

  // 一、為什麼要轉彎
  GA.add('whybend',{label:'直走分不出離子，轉彎以後落點不同',vb:[480,330],dur:9,still:.999,
    opts:[{id:'m',items:[['no','不轉彎'],['esa','電場（ESA）'],['mag','磁場']]}],
    steps:s=>s.m==='no'?[[0,'三顆不一樣的離子，都往右直走。'],[.6,'全部打在同一個地方，分不出誰是誰。']]:
      s.m==='esa'?[[0,'ESA：外側是正極板，內側是負極板。正離子一直被推向內側，所以路是彎的。'],[.35,'動能大的跑得快，比較難拉彎，圈比較大。動能小的，圈比較小。'],[.75,'落點不同了。用一條狹縫，就能只留下動能剛好的。']]:
      [[0,'磁場：力永遠和前進方向垂直，只改變方向，不改變快慢。所以路是一段圓弧。'],[.35,'ESA 已經讓動能差不多了。這時重的比較難拉彎，圈比較大；輕的圈比較小。'],[.75,'落點不同了，就能依 m/z 分開。']],
    draw(p,s,h){
      const no=s.m==='no',esa=s.m==='esa',K=['b','g','r'],N=esa?['動能小','剛好','動能大']:['輕','中','重'],R=[100,130,165],x0=120,y0=70,yb=200,u=h.seg(p,.02,.72);let o='';
      if(no){R.forEach((r,i)=>{const e=20+376*u;o+=h.line(20,127+i*3,e,127+i*3,K[i],2.6)+h.dot(e,127+i*3,7,K[i])});
        return o+h.line(404,90,404,170,'k',5)+h.text(404,196,'偵測器','k',16)+(p>.7?h.text(240,250,'同一個落點，分不出來','r',20):'')}
      o+=esa?h.poly(arc(x0,yb,180,-PI/2,0),'r',5)+h.poly(arc(x0,yb,72,-PI/2,0),'b',5)+h.text(292,52,'＋ 正極板','r',16,'start')+h.text(60,186,'− 負極板','b',16,'start')
        :h.area(`M${x0} 30L460 30L460 ${yb}L${x0} ${yb}Z`,'b')+h.text(448,54,'磁場','b',16,'end');
      // 三顆從同一點、同方向進場，只有圈的大小不同；出場後直走
      R.forEach((r,i)=>{const w=PI/2+Math.asin((yb-y0-r)/r),q0=[x0+r*Math.sin(w),yb],tx=q0[0]+90*Math.cos(w)/Math.sin(w),A=100,B=r*w,T=A+B+90/Math.sin(w);
        const pt=t=>{const e=T*t;if(e<=A)return [20+e,y0];if(e<=A+B){const q=(e-A)/r;return [x0+r*Math.sin(q),y0+r-r*Math.cos(q)]}const f=(e-A-B)/(T-A-B);return [q0[0]+(tx-q0[0])*f,yb+90*f]};
        const a=[];for(let j=0;j<=120*u;j++)a.push(pt(j/120));a.push(pt(u));const q=pt(u);o+=h.poly(a,K[i],2.8)+h.dot(...q,7,K[i]);
        if(i===1&&T*u>A+20&&T*u<A+B){const g=(T*u-A)/r,X=-Math.sin(g),Y=Math.cos(g);o+=h.arrow(q[0]+X*9,q[1]+Y*9,q[0]+X*48,q[1]+Y*48,'a',3.4)+h.text(q[0]+X*30+Y*16,q[1]+Y*30-X*16+5,'力','a',17)}
        if(u>=1)o+=h.text(tx,317,N[i],K[i],16)});
      o+=esa?h.line(170,294,228,294,'k',5)+h.line(272,294,320,294,'k',5):h.line(160,295,330,295,'k',3);
      return o}});

  // 二、為什麼會交叉（只看磁場；R＝130，出發方向差 ±5.7°）
  const one=[-.1,.1].map(al=>{const R=130,P=[[0,0,0]],y=-R*Math.tan(-al)*1;P.push([R,y,0]);const n1=P.length-1,q=mag(P,R,y,al,1,R,R),n2=P.length-1;P.push([q[0]+(2*R+26-q[1])/Math.tan(q[2]),2*R+26,0]);return len({P,cut:[n1,n2],t:P[n2][2]})});
  GA.add('whycross',{label:'走外圈的離子在磁場裡路比較長，轉得比較多，所以和內圈的離子交叉',vb:[480,346],dur:11,still:.999,
    steps:[[0,'兩顆一模一樣的離子，只是出發的方向，一顆偏上，一顆偏下。'],[.27,'進磁場。兩顆一樣快，轉的圓一樣大。但走外圈的，在磁場裡走的路比較長。'],[.52,'路長，就多轉幾度。看右邊的角度：外圈轉得多，內圈轉得少。'],[.72,'外圈的被轉向裡面，內圈的還偏向外面。兩條路互相靠近，就交叉了。'],[.9,'過了交叉點，沒有力了，繼續直走，又會分開。']],
    draw(p,s,h){
      const ox=26,oy=62,u=h.clamp(p/.95),R=130,cx=ox+R,cy=oy+R;let o=h.path('M'+[...arc(cx,cy,168,-PI/2,0),...arc(cx,cy,92,0,-PI/2)].map(q=>q.map(v=>v.toFixed(1)).join(' ')).join('L')+'Z','l',1.6)+h.area('M'+[...arc(cx,cy,168,-PI/2,0),...arc(cx,cy,92,0,-PI/2)].map(q=>q.map(v=>v.toFixed(1)).join(' ')).join('L')+'Z','b')+h.text(cx+50,cy-22,'磁場','b',17)+h.text(ox-2,oy+28,'出發','m',15,'start');
      one.forEach((w,i)=>{const k=i?'a':'g',z=upto(w,u,ox,oy),e=z.a[z.a.length-1],in1=w.L[w.cut[0]],in2=w.L[w.cut[1]],c=w.T*u,f=h.clamp((c-in1)/(in2-in1));
        o+=h.poly(z.a,k,3)+h.dot(...e,7,k)+h.text(352,58+i*66,i?'走內圈':'走外圈',k,19,'start')+h.text(352,84+i*66,'轉了 '+D(w.t*f),k,19,'start')});
      if(u>.93)o+=h.circ(ox+2*R,oy+2*R,13,'r','r')+h.text(ox+2*R-24,oy+2*R+6,'交叉','r',18,'end');
      return o}});

  // 三、整台儀器走一遍
  const A={dir:[[-.1,0,'g'],[.1,0,'a']],eng:[[0,.08,'r'],[0,-.08,'b']]},PATH={};Object.entries(A).forEach(([m,v])=>PATH[m]=v.map(([a,e,k])=>({...len(full(a,e)),k})));PATH.both=[...PATH.dir,...PATH.eng];
  GA.add('dfray',{label:'離子走完靜電分析器和磁場，方向誤差聚焦兩次，動能誤差先分開再會合',vb:[480,334],dur:14,still:.999,
    opts:[{id:'m',items:[['dir','只有方向不同'],['eng','只有動能不同'],['both','兩種一起']]}],
    steps:s=>s.m==='dir'?[[0,'同一種離子，動能一樣，只是出發的方向差一點。'],[.06,'進 ESA。走外側的靠近正極板，被推回來，轉得比較多。走內側的轉得比較少。'],[.31,'所以兩條路互相靠近，在狹縫交叉。這是<b>第一次</b>。'],[.4,'過了狹縫沒有力，兩顆直直走，又分開了。看顏色：外側和內側對調。'],[.53,'進磁場。這次換橘色走外圈，路比較長，轉得比較多。'],[.78,'又互相靠近，在出口交叉。這是<b>第二次</b>，收集器就放在這裡。']]:
      s.m==='eng'?[[0,'同一種離子，方向一樣，只是動能差一點。'],[.06,'進 ESA。動能大的比較難拉彎，偏到外側。動能小的偏到內側。'],[.31,'到了狹縫還是<b>分開</b>的。動能大的偏上，動能小的偏下。差太多的會撞到狹縫，被擋掉。'],[.53,'進磁場。動能大的走外圈，動能小的走內圈。'],[.78,'ESA 分開多少，磁場就收回多少，剛好在出口會合。']]:
      [[0,'方向不同的（綠、橘），和動能不同的（紅、藍），一起看。'],[.34,'在狹縫：綠橘交叉了，紅藍還分開。只有方向的誤差消掉。'],[.5,'所以光靠 ESA 還不夠，要再經過磁場。'],[.88,'在出口：四條全部到同一點。方向和動能都聚焦，就叫<b>雙聚焦</b>。']],
    draw(p,s,h){
      const ox=62,oy=222,R=95,l=33.3,y1=oy-l,c1=ox+R,sx=c1+l,c2=sx+R,top=y1-R,fx=c2+R,fy=y1+R,u=h.clamp(p/.92),W=PATH[s.m];
      let o=h.poly(arc(c1,y1,R+24,PI,1.5*PI),'k',4)+h.poly(arc(c1,y1,R-24,PI,1.5*PI),'k',4)+h.text(ox+4,top+4,'＋','r',18)+h.text(c1-34,y1-44,'−','b',20)+h.text(c1-52,top-36,'靜電分析器 ESA','k',16);
      const M=[...arc(c2,y1,R+28,-PI/2,0),...arc(c2,y1,R-28,0,-PI/2)].map(q=>q.map(v=>v.toFixed(1)).join(' ')).join('L');o+=h.area(`M${M}Z`,'b')+h.path(`M${M}Z`,'k',2.4)+h.text(c2+62,top-36,'磁場','k',16);
      o+=h.line(sx,top-36,sx,top-13,'k',4)+h.line(sx,top+13,sx,top+36,'k',4)+h.text(sx,top+56,'狹縫','k',16)+h.dot(ox,oy,6,'k')+h.text(ox,oy+26,'離子源','k',16)+h.rect(fx-17,fy+15,34,13,'k','g')+h.text(fx-26,fy+27,'收集器','k',16,'end');
      W.forEach(w=>{const z=upto(w,u,ox,oy);o+=h.poly(z.a,w.k,2.6)});W.forEach(w=>{const z=upto(w,u,ox,oy);o+=h.dot(...z.a[z.a.length-1],5,w.k)});
      const at=W[0].L[W[0].cut[2]]/W[0].T;
      if(u>=at&&s.m!=='eng')o+=h.circ(sx,top,11,'r','r')+h.text(sx+16,top-20,s.m==='dir'?'第 1 次':'方向 ✓','r',16,'start');
      if(u>=at&&s.m==='eng')o+=h.text(sx+10,top-16,'大','r',16,'start')+h.text(sx+10,top+28,'小','b',16,'start');
      if(u>=.995)o+=h.circ(fx,fy,11,'r','r')+h.text(fx-20,fy+5,s.m==='dir'?'第 2 次':s.m==='eng'?'會合':'方向 ✓　動能 ✓','r',16,'end');
      return o}});
  GA.dfcheck=()=>PATH.both.map(w=>({k:w.k,slit:w.P[w.cut[2]].slice(0,2),end:w.P[w.P.length-1].slice(0,2),t1:D(w.t1),t2:D(w.t2)})).concat(one.map(w=>({t:D(w.t),end:w.P[w.P.length-1]})));
})();
