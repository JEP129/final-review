(function(){
// 各圖的曲線與末端圓點都取自同一個時間參數，允許橫軸隨樣品溫度變化。
function trace(h,p,X,Y,k,w=3,dash=''){
  const n=Math.max(1,Math.ceil(p*220)), pts=[];
  for(let i=0;i<=n;i++){const t=p*i/n;pts.push([X(t),Y(t)])}
  return (dash?h.path('M'+pts.map(a=>a.map(v=>v.toFixed(1)).join(' ')).join('L'),k,w,'stroke-dasharray="'+dash+'"'):h.poly(pts,k,w))
    +h.dot(X(p),Y(p),4.7,k);
}
function pan(h,x,y,k,level){
  return h.poly([[x-30,y-20],[x-23,y],[x+23,y],[x+30,y-20]],'k',2.5)
    +(level?h.bar(x-21,y-level-2,42,level,k):'');
}

GA.add('tga',{label:'樣品失重後遮光片偏移，線圈拉回橫樑，補償電流換算為質量',vb:[480,366],dur:13,still:.57,
  steps:[[0,'樣品盤放在爐內，其餘天平機構和爐子隔熱。兩顆光電二極體受光相同。'],
    [.16,'樣品變輕，左端上翹，橫樑右端帶著遮光片往下移。'],
    [.32,'下方光路被擋住，兩顆光電二極體產生的電流不再相等。'],
    [.46,'放大器 G 把訊號送到磁鐵 F 內的線圈 E。磁力把右端往上拉，橫樑逐漸回到水平。'],
    [.72,'現在兩邊又一樣亮了。維持水平仍需要補償電流，換算後就知道樣品少了多少質量。']],
  draw(p,s,h){
    const lost=h.seg(p,.16,.32),current=t=>h.seg(t,.46,.72),i=current(p);
    const tilt=h.seg(p,.21,.36)-i,beam=x=>132+(x-166)*.1*tilt;
    const y=beam(64)-48,sh=57+10*tilt,coil=beam(376)+30,blocked=h.clamp((sh-58)/5);
    let o=h.rect(12,9,104,94,'r','a',10)+h.text(64,32,'加熱爐','r',17)
      +h.line(64,y,64,beam(64))+pan(h,64,y,'b',16-10*lost)+h.text(105,69,'B','k',15)
      +h.line(15,113,117,113,'m',1.5,'5 5')+h.text(126,118,'隔熱','m',15,'start')
      +h.line(53,132,392,132,'m',1.4,'6 5')+h.path('M166 132L154 151H178Z','k',2)
      +h.line(48,beam(48),376,beam(376),'k',5)+h.dot(166,132,5,'k')
      +h.line(48,beam(48),48,beam(48)+34)+h.dot(48,beam(48)+39,9,'m')
      +h.text(68,174,'配重 C','m',15,'start')+h.text(178,175,'橫樑 A','k',17);
    // 光路的上下兩束在遮光片位置分開。下束的透射量與下方偵測器同步。
    o+=h.text(189,28,'燈','a')+h.text(265,28,'遮光片','k')
      +h.line(190,57,330,41,'a',4)+h.line(190,57,266,66,'a',4)
      +h.line(266,66,330,73,'a',4*(1-blocked))+h.dot(190,57,10,'a')
      +h.line(266,sh+6,266,beam(266),'m',1.5,'3 4')+h.bar(259,sh-6,14,12,'k')
      +h.circ(330,41,10,'b')+h.dot(330,41,7,'a')
      +h.circ(330,73,10,'b')+h.dot(330,73,7*(1-blocked),'a')
      +h.text(330,105,'雙光電二極體 D','b',15)
      +h.poly([[341,41],[357,41],[357,48],[380,48]],'b',2)
      +h.poly([[341,73],[357,73],[357,66],[380,66]],'b',2-.9*blocked)
      +h.rect(380,34,88,46,'g','g',7)+h.text(424,63,'放大器 G','g',16)
      +h.poly([[424,80],[424,94],[402,94],[402,coil],[390,coil]],i?'g':'m',1.5+2*i);
    o+=h.line(376,beam(376),376,coil)+h.path('M345 156V205H407V156','m',9);
    for(let j=-2;j<=2;j++)o+=h.line(363,coil+j*5,389,coil+j*5,i?'g':'k',3.5);
    o+=h.text(326,174,'線圈 E','g',16,'end')+h.text(326,202,'磁鐵 F','m',16,'end')
      +h.arrow(441,198,441,198-67*i,'g',4)+h.line(12,221,468,221,'l',1.6);
    const X=t=>226+222*t,Y=t=>262+52*current(t);
    o+=h.text(97,255,'線圈補償電流','g',17)+h.rect(24,270,146,16,'l')
      +h.bar(26,272,142*i,12,'g')+h.text(97,315,'H、I 換算質量','k',16)
      +h.arrow(177,279,207,279,'g')+h.axes(222,335,244,98,'溫度')+h.text(277,245,'J　質量','m',16)
      +trace(h,p,X,Y,'b');
    return o;
  }});

GA.add('dta',{label:'同爐加熱時樣品結晶超前、熔化落後，溫差對樣品溫度作圖',vb:[480,378],dur:14,still:.77,
  steps:[[0,'同爐升溫。右圖的兩條線重合，樣品和參考物同溫，下圖溫差為零。'],
    [.14,'結晶放熱，樣品溫度先升高。樣品減參考物是正值，下圖往上畫。'],
    [.29,'結晶放出的熱逐漸散去，參考物的溫度追上樣品。'],
    [.50,'兩條線再度重合，溫差回到零。'],
    [.59,'熔化吸熱，樣品溫度暫停上升，參考物繼續升溫。溫差為負，下圖往下畫。'],
    [.77,'熔化結束，樣品重新升溫，逐漸追上參考物。'],
    [.93,'上圖橫軸是時間，下圖橫軸是樣品溫度。熔化時樣品溫度不變，所以下谷左側很陡。']],
  draw(p,s,h){
    // 限制結晶後的下降斜率，確保 Ts 不倒退。熔化時 Ts 固定，Tr 上升使 ΔT 下降。
    const Tr=t=>t,Ts=t=>t<.59?t+.135*(h.seg(t,.14,.29)-h.seg(t,.29,.50)):
      t<.77?.59:t-.18*(1-h.seg(t,.77,.93));
    const dt=t=>Ts(t)-Tr(t),v=dt(p),k=v>0?'r':v<0?'b':'g';
    let o=h.rect(12,12,185,182,'a','a',16)+h.text(104,36,'同一座加熱爐','k',17)
      +h.text(61,62,'樣品 Ts','r',16)+h.text(148,62,'參考 Tr','b',16);
    [[61,Ts(p),'r'],[148,Tr(p),'b']].forEach(([x,t,c])=>{
      o+=h.rect(x-11,73,22,72,c,'',9)+h.bar(x-6,134-55*t,12,55*t+5,c)
        +pan(h,x,167,c,9)+h.dot(x,168,4,c);
    });
    o+=h.spring(33,182,176,182,14,4,'a')+h.axes(230,172,235,132,'時間','溫度')
      +h.line(239,17,266,17,'r',3)+h.text(274,23,'Ts','r',17,'start')
      +h.line(328,17,355,17,'b',3,'5 4')+h.text(362,23,'Tr','b',17,'start');
    const X=t=>235+215*t,TY=t=>162-117*t;
    o+=trace(h,p,X,t=>TY(Ts(t)),'r',4)+trace(h,p,X,t=>TY(Tr(t)),'b',2.7,'6 6');
    o+=h.line(14,208,466,208,'l',1.5)+h.text(19,235,'ΔT = Ts − Tr','k',19,'start')
      +h.text(456,235,v>0?'結晶　Ts &gt; Tr':v<0?'熔化　Ts &lt; Tr':'同溫　Ts = Tr',k,18,'end')
      +h.arrow(85,348,85,246)+h.arrow(85,292,466,292)+h.text(74,261,'放熱 ＋','r',16,'end')
      +h.text(74,297,'0','m',16,'end')+h.text(74,340,'吸熱 −','b',16,'end')
      +h.text(460,369,'樣品溫度 Ts','m',16,'end');
    const TX=t=>90+358*Ts(t),Y=t=>292-285*dt(t);
    o+=trace(h,p,TX,Y,'g')+h.dot(TX(p),Y(p),5,k);
    return o;
  }});

// 鏈段先能移動，再排成晶區，熔化後解開。斷鏈的位置固定，拖曳時可逐格重看。
function chains(h,p,air){
  const mobile=h.seg(p,.065,.14),order=h.seg(p,.2,.3)-h.seg(p,.4,.51);
  const broken=h.seg(p,.875,.996),oxidized=air?h.seg(p,.66,.76):0;
  let o='';
  for(let row=0;row<4;row++){
    const points=[];
    for(let j=0;j<=30;j++){
      const phase=j*.74+row*2.1+mobile*p*31;
      const dx=4*Math.cos(phase*.75)*(1-order),dy=11*Math.sin(phase)+4*Math.cos(phase*1.8+row);
      points.push([31+6.45*j+dx+(Math.floor(j/8)-1.5)*6*broken,
        285+21*row+(1-order)*dy+order*2*(j%2?1:-1)+broken*5*Math.sin(row+Math.floor(j/8))]);
    }
    const k=['b','g','a','b'][row];
    if(!broken)o+=h.poly(points,k,3);
    else for(let j=0;j<=24;j+=8)o+=h.poly(points.slice(j,j+8),k,3);
    if(oxidized)for(const j of [5+row,20-row])o+=h.dot(...points[j],4*oxidized,'r');
  }
  return o;
}
GA.add('thermogram',{label:'高分子升溫時的 DTA 曲線與鏈段變化，切換空氣或氮氣比較氧化峰',vb:[480,386],dur:19,still:.998,
  opts:[{id:'gas',items:[['air','空氣'],['n2','氮氣']]}],
  steps:s=>[[0,'室溫下，玻璃態的高分子鏈段不易移動。先看縱軸，放熱向上，吸熱向下。'],
    [.065,'到達玻璃轉移溫度，鏈段開始能動。熱容改變，基線往下移一階，沒有峰。'],
    [.19,'結晶時，鏈段逐漸排整齊並放出熱，畫出向上的峰。'],
    [.32,'結晶完成，曲線回到新的基線，晶區仍排得整齊。'],
    [.39,'熔化要吸熱，曲線向下凹。晶區逐漸散開，鏈段恢復無序。'],
    [.54,'熔化結束，曲線回到基線。接下來看有沒有氧氣。'],
    [.64,s.gas==='air'?'空氣中，樣品和氧反應放熱，出現向上的氧化峰。切到氮氣比較同一段。':'氮氣中沒有氧化峰。照講義的 No oxidation，沿基線畫水平虛線。'],
    [.875,'高溫使長鏈斷成小段。第 21 頁的分解向下畫，實際方向取決於反應。']],
  draw(p,s,h){
    const air=s.gas==='air',X=t=>64+382*t;
    const peak=(t,a,b,c)=>h.seg(t,a,b)-h.seg(t,b,c);
    const Y=t=>106+17*h.seg(t,.065,.14)-55*peak(t,.19,.272,.313)
      +65*peak(t,.39,.456,.54)-(air?91*peak(t,.64,.748,.823):0)
      +18*h.seg(t,.875,.912)+19*h.seg(t,.912,.95)+23*h.seg(t,.95,1);
    let o=h.arrow(52,216,52,23)+h.arrow(52,216,467,216)
      +h.text(25,33,'放熱','r',16)+h.text(25,121,'ΔT','k',18)+h.text(25,203,'吸熱','b',16)
      +h.text(461,238,'溫度','m',16,'end')+h.text(57,238,'室溫','m',15,'start');
    // 氮氣在氧化區只畫虛線，空氣則保留虛線作為對照。
    if(p>(air?.84:.64))o+=h.line(X(.64),123,X(Math.min(p,.875)),123,'m',2,'6 5');
    if(air||p<=.64)o+=trace(h,p,X,Y,'k',3);
    else{
      o+=h.curve(x=>Y((x-64)/382),64,X(.64),1,'k',3,156);
      if(p>.875)o+=h.curve(x=>Y((x-64)/382),X(.875),X(p),1,'k',3,50);
      o+=h.dot(X(p),Y(p),5,'g');
    }
    if(p>=.065)o+=h.text(90,89,'Tg','g',18);
    if(p>=.19)o+=h.text(161,51,'Tc 結晶','r',17);
    if(p>=.39)o+=h.text(238,208,'Tm 熔化','b',16);
    if(p>=.64){
      if(air)o+=h.text(349,20,'氧化','r',17);
      if(!air||p>.84)o+=h.text(349,148,'No oxidation','m',15);
    }
    if(p>=.875)o+=h.text(435,110,'分解','b',16);
    const [title,detail,k]=p<.065?['玻璃態','鏈段不易移動','m']:
      p<.19?['Tg　玻璃轉移','鏈段開始移動','g']:
      p<.39?['Tc　結晶','鏈段排列整齊','r']:
      p<.64?['Tm　熔化','晶區散開','b']:
      p<.875?(air?['氧化放熱','紅點標出氧化處','r']:['沒有氧化峰','曲線沿虛線走平','g']):
      ['高溫分解','長鏈斷成小段','b'];
    return o+h.line(12,251,468,251,'l',1.6)+chains(h,p,air)
      +h.text(352,288,air?'空氣中':'氮氣中','m',16)
      +h.text(352,326,title,k,21)+h.text(352,358,detail,'k',17);
  }});

GA.add('dsc',{label:'同一次熔化，功率補償式維持同溫，熱通量式從康銅盤兩側溫差換算熱流',vb:[480,378],dur:11,still:.52,
  opts:[{id:'mode',items:[['power','功率補償式'],['flux','熱通量式']]}],
  steps:s=>s.mode==='power'?[
    [0,'兩個小加熱器各自供電。鉑電阻溫度計監測兩邊，讓樣品和參考物一起升溫。'],
    [.28,'樣品開始熔化。樣品側加熱器多補功率，兩邊的溫度仍然一樣。'],
    [.52,'補償功率差最大時，吸熱谷最深。接著樣品需要的額外功率逐漸變小。'],
    [.76,'熔化結束，兩邊所需功率又相同，曲線回到基線。']
  ]:[
    [0,'一座爐子加熱共用的康銅盤，熱由盤傳給樣品和參考物。'],
    [.28,'熔化要吸熱，樣品溫度落後。盤下的熱電偶偵測到兩邊有溫差。'],
    [.52,'把溫差換算成熱流差，畫出同一個吸熱谷。這時樣品側溫度較低。'],
    [.76,'熔化結束，兩邊溫差消失，熱流差回到基線。']
  ],
  draw(p,s,h){
    const power=s.mode==='power',melt=t=>h.seg(t,.28,.52)-h.seg(t,.52,.76),q=melt(p);
    let o=h.text(119,24,'樣品 Ts','r',17)+h.text(361,24,'參考物 Tr','b',17)
      +h.text(240,55,power||!q?'Ts = Tr':'Ts &lt; Tr','k',19);
    const tempS=p-(power?0:.155*q);
    [119,361].forEach((x,j)=>{
      const c=j?'b':'r',t=j?p:tempS;
      o+=h.rect(x-69,38,138,15,'l')+h.bar(x-67,40,24+t*109,11,c);
    });
    if(power){
      o+=h.rect(26,174,428,30,'m','b',6)+h.text(240,195,'控溫熱沉','k',16)
        +h.text(240,105,'鉑電阻','k',16)+h.text(240,127,'測溫','k',16);
      [119,361].forEach((x,j)=>{
        const extra=j?0:q;
        o+=h.rect(x-67,72,134,102,'m','a',9)+pan(h,x,106,j?'b':'r',10)
          +h.dot(x,111,4,'k')+h.spring(x-53,153,x+53,153,9,6,'a');
        for(const d of [-30,0,30])o+=h.arrow(x+d,141,x+d,125-13*extra,'r',2+extra*2);
      });
    }else{
      o+=h.rect(26,71,428,133,'m','a',10)+h.text(240,99,'康銅盤','g',17)
        +h.path('M27 127H74L86 108H152L164 127H316L328 108H394L406 127H453','g',5)
        +h.spring(56,186,424,186,24,5,'a')+h.text(240,169,'單一加熱爐','k',16);
      [119,361].forEach((x,j)=>{
        o+=pan(h,x,106,j?'b':'r',10)+h.dot(x,114,5,'k')
          +h.poly([[x-7,147],[x,114],[x+7,147]],'k',1.8)
          +h.text(x,165,'熱電偶','m',15);
        const dir=j?-1:1;
        o+=h.arrow(x-dir*79,116,x-dir*52,116,'r',j?2.6:2.6+q*3);
      });
    }
    o+=h.line(12,217,468,217,'l',1.6)+h.text(108,245,power?'各自供應的功率':'熱電偶測得的溫度','k',16);
    [0,1].forEach(j=>{
      const y=265+j*34,c=j?'b':'r';
      const width=power?55+(j?0:68*q):24+99*(j?p:tempS);
      o+=h.text(49,y+11,j?'參考':'樣品',c,15,'end')+h.rect(56,y-2,132,16,'l')+h.bar(58,y,width,12,c);
    });
    o+=h.text(108,351,power?'量補償功率差':'溫差換算熱流差','k',16)
      +h.arrow(198,286,224,286,'g')+h.axes(239,346,223,110,'溫度','熱流差')
      +h.line(243,271,453,271,'l',1.6,'5 4')+h.text(448,258,'放熱向上','m',15,'end')
      +trace(h,p,t=>245+203*t,t=>271+57*melt(t),'b');
    return o;
  }});

GA.add('calib',{label:'先無盤測基線，再以銦校正熱流和溫度，從 PET 熔化峰面積求結晶度',vb:[480,388],dur:20,still:.97,
  steps:[[0,'兩邊都不放盤，先記下整段溫區的基線斜率和偏移。'],
    [.14,'把儲存的基線從後續量測中扣除，圖中示範扣除的效果。'],
    [.23,'樣品盤放已知質量的銦，另一邊放空參考盤。銦熔化吸熱，曲線往下。'],
    [.41,'用銦的已知熔化熱對照藍色面積，求出儀器常數。'],
    [.50,'用同一次量測的熔化起始溫度對準銦的已知熔點，校正溫度軸。'],
    [.6,'把銦換成 PET。量熔化谷與基線之間的面積，取正值。'],
    [.78,'峰面積乘上儀器常數，再除以樣品質量，得到每克熔化焓 42.0 J/g。'],
    [.86,'完全結晶的 PET 每克需要 140 J。樣品只需要其中三成，所以結晶度是 30.0%。']],
  draw(p,s,h){
    const base=p<.23,indium=!base&&p<.6,result=p>=.86;
    const title=base?'① 無盤基線':indium?(p<.5?'② 銦校正熱流':'③ 銦校正溫度'):result?'④ PET 結晶度':'④ PET 熔化峰面積';
    let o=h.text(240,25,title,'k',20);
    [124,356].forEach((x,j)=>{
      const label=base?'無盤':j?'空參考盤':indium?'銦':'PET';
      o+=h.text(x,51,label,j?'m':'b',16)+h.rect(x-59,83,118,9,'m','a');
      if(!base)o+=pan(h,x,82,'b',j?0:12);
    });
    const u=base?h.clamp(p/.14):indium?h.clamp((p-.23)/.18):h.clamp((p-.6)/.18);
    const X=t=>72+367*t,zero=161,bg=t=>-16-25*t;
    const mid=indium?.46:.58,spread=indium?.065:.105;
    const Y=t=>base?zero+bg(t)*(1-h.seg(p,.14,.2)):zero+(indium?70:57)*h.gauss(t,mid,spread);
    o+=h.arrow(60,246,458,246)+h.arrow(60,246,60,107)
      +h.text(46,121,'熱流','k',16,'end')+h.text(458,268,'溫度','m',16,'end')
      +h.line(68,zero,449,zero,'m',1.5,'6 5');
    if(base&&p>=.14)o+=h.line(X(0),zero+bg(0),X(1),zero+bg(1),'m',1.5,'5 5');
    if(!base){
      let d='M'+X(0)+' '+zero;
      for(let j=0;j<=100;j++){
        const t=j*u/100;
        d+='L'+X(t).toFixed(1)+' '+Y(t).toFixed(1);
      }
      o+=h.area(d+'L'+X(u)+' '+zero+'Z','b');
      if(indium&&p>=.50){
        // 高斯峰前緣反曲點的切線與基線相交於 mid - 2σ。
        const x=X(mid-2*spread);
        o+=h.line(x,zero,X(mid-.45*spread),zero+1.55*70*Math.exp(-.5),'a',2)
          +h.line(x,zero,x,246,'a',1.8,'4 4')+h.dot(x,zero,4,'a')
          +h.text(x,142,'熔化起點','a',16)+h.text(x,267,'銦的已知熔點','a',16);
      }else o+=h.text(257,136,indium?'銦熔化吸熱':'PET 熔化吸熱','b',17);
    }
    o+=trace(h,u,X,Y,base?'g':'b')+h.line(12,280,468,280,'l',1.5);
    if(result){
      o+=h.text(113,306,'完全結晶','m',16,'end')+h.bar(125,294,218,13,'m')+h.text(357,306,'140 J/g','m',16,'start')
        +h.text(113,333,'樣品','b',16,'end')+h.bar(125,321,218*.3,13,'b')+h.text(203,333,'42.0 J/g','b',16,'start')
        +h.text(240,371,'42.0 ÷ 140 = 0.300 = 30.0%','g',22);
    }else{
      const [a,b]=base?['兩側都不放盤',p<.14?'記下基線的斜率與偏移':'後續量測扣掉這條基線']:
        indium?(p<.50?['銦的已知熔化熱 ÷ 峰面積',p<.41?'藍色區域是熔化峰面積':'得到儀器常數（cell constant）']:
          ['用銦的熔點校正溫度軸','較寬的溫區要用多種標準品']):
          ['峰面積 × 儀器常數 ÷ 樣品質量',p<.78?'計算每克 PET 吸收的熱量':'PET 每克熔化焓 = 42.0 J/g'];
      o+=h.text(240,318,a,'k',19)+h.text(240,358,b,'g',18);
    }
    return o;
  }});
})();

// 考卷上要畫的 DTA 圖：標籤全用英文，形狀照講義 CH6 p.21
GA.add('dtadraw',{label:'一步一步畫出結晶高分子的 DTA 曲線，標籤用英文',vb:[480,282],dur:17,still:.999,
  steps:[[0,'① 先畫座標軸。縱軸 ΔT，上面寫 Exothermic，下面寫 Endothermic，橫軸寫 Temperature。'],
    [.145,'② Tg：往下一小階，不要畫成尖峰。'],[.268,'③ 結晶：峰朝上。'],[.436,'④ 熔化：峰朝下。'],
    [.604,'⑤ 氧化：峰朝上。峰的下面加一條平線，標 No oxidation。'],[.79,'⑥ 分解：最後往下掉。'],[.95,'完成。蓋住圖，自己畫一次。']],
  draw(p,s,h){
    const X=t=>60+400*t,t=h.clamp((p-.1)/.84),pk=(u,m,w)=>h.gauss(u,m,w);
    const Y=x=>{const u=(x-60)/400;return 118+17*h.seg(u,.06,.13)-60*pk(u,.28,.026)+70*pk(u,.48,.026)-93*pk(u,.69,.026)+(u>.84?60*(u-.84)/.16+3*Math.sin((u-.84)*150)*Math.min(1,(u-.84)*30):0)};
    const sub=(a,b)=>`${a} (T<tspan dy="4" font-size="11">${b}</tspan><tspan dy="-4">)</tspan>`,on=(a,b)=>p>=a?(p<b?'r':'k'):'';
    const L=(a,b,x,y,q,an='middle')=>on(a,b)?h.text(x,y,q,on(a,b),15,an):'';
    let o=h.arrow(44,135,44,14)+h.arrow(44,135,44,250)+h.line(44,256,464,256)+h.text(20,140,'ΔT','k',17)
      +h.text(52,22,'Exothermic','k',15,'start')+h.text(52,246,'Endothermic','k',15,'start')+h.text(464,275,'Temperature','k',15,'end');
    if(t>0)o+=h.curve(Y,60,X(t),1,'b',3,220);
    if(p<.94&&t>0)o+=h.dot(X(t),Y(X(t)),5,'r');
    if(p>=.145)o+=h.arrow(106,152,100,134,on(.145,.268),1.8);
    o+=L(.145,.268,112,167,'Glass')+L(.145,.268,112,184,sub('transition','g'))
      +L(.268,.436,172,66,sub('Crystallization','c'))+L(.436,.604,252,226,sub('Melting','m'))+L(.604,.79,336,34,'Oxidation');
    if(p>=.74)o+=h.line(300,135,374,135,on(.604,.79),2)+h.text(336,155,'No oxidation',on(.604,.79),15);
    return o+L(.79,.95,470,222,'Decomposition','end');
  }});
