// Raman 與 MDSC 的動畫
(function(){const S=Math.sin,PI=Math.PI;
GA.add('irraman',{label:'左邊紅外光被分子吸收，右邊雷射拉歪電子雲後散射',vb:[480,330],dur:7,still:.8,
  steps:[[0,'兩道光射向正在振動的分子。'],[.32,'<b>IR</b>：光子被吸收。<b>Raman</b>：電子雲被拉歪，分子到了虛態。'],[.58,'<b>IR</b>：分子留在 v = 1，振動變大。<b>Raman</b>：光又放出來，少了一階能量。']],
  draw(p,s,h){let o='';const inn=h.clamp(p/.32),mid=h.seg(p,.32,.45),out=h.seg(p,.58,.9),vt=s.vt??p*9,ph=vt*2;
    o+=h.text(115,22,'IR：吸收','r',18)+h.text(360,22,'Raman：散射','g',18)+h.line(238,8,238,322,'l',1.5);
    // IR
    const a1=3+8*mid,d1=34+a1*S(vt*2*PI);if(p<.42)o+=h.wave(10+96*h.seg(p,.2,.42)*.9,95,Math.max(12,Math.min(108,12+96*inn)),95,9,34,ph*.6,'r');
    o+=h.spring(140-d1*.7+10,95,140+d1*.7,95,5,7)+h.ball(140-d1*.7,95,'O','b',15)+h.ball(150+d1*.7,95,'C','a',13);
    // Raman
    const pull=mid*(1-out),d2=22+(3+5*out)*S(vt*2*PI);o+=h.ell(365-20*pull,95,56+6*pull,34,'g');
    if(p<.5)o+=h.wave(248,95,248+58*inn,95,8,13,ph,'g');
    if(out>0)o+=h.wave(392,72,392+76*out,72-34*out,8,17,ph*.8,'r');
    o+=h.spring(365-d2+10,95,365+d2-10,95,5,6)+h.ball(365-d2,95,'N','b')+h.ball(365+d2,95,'N','b');
    // 能階
    const lv=(x1,x2,y,t)=>h.line(x1,y,x2,y,'k',2)+h.text(x1-4,y+5,t,'m',14,'end');
    o+=lv(62,215,300,'v = 0')+lv(62,215,266,'v = 1')+lv(296,470,300,'v = 0')+lv(296,470,266,'v = 1')+h.line(296,178,470,178,'g',2,'6 5')+h.text(292,183,'虛態','g',14,'end');
    const e1=h.lerp(300,266,mid);o+=h.arrow(130,300,130,e1,'r')+h.dot(150,e1,7,'r');
    const e2=out>0?h.lerp(178,266,out):h.lerp(300,178,mid);o+=h.arrow(350,300,350,h.lerp(300,178,mid),'g');if(out>0)o+=h.arrow(400,178,400,e2,'r');o+=h.dot(out>0?420:370,e2,7,'r');
    if(mid>.9)o+=h.text(180,289,'ΔE','r',16)+(out>.9?h.text(446,289,'留下 ΔE','r',14):'');
    return o}});
const M={h2:['H₂ 伸縮',0,1],s:['CO₂ 對稱伸縮',0,1],a:['CO₂ 非對稱伸縮',1,0],b:['CO₂ 彎曲',1,0],w:['H₂O 對稱伸縮',1,1]};
GA.add('modes',{label:'分子振動時偶極矩與極化率的變化',vb:[480,300],dur:6,still:.12,
  opts:[{id:'m',items:Object.entries(M).map(([k,v])=>[k,v[0]])}],
  steps:s=>[[0,{h2:'電子雲整個變大又變小，極化率一直在變。兩邊永遠一樣，沒有偶極矩。',s:'兩個 O 一起往外、一起往內。電子雲整個變大變小，偶極矩一直是零。',a:'一鍵變長、一鍵變短，極化率的變化相抵。C 左右跑，偶極矩跟著來回。',b:'往上彎和往下彎互為鏡像，電子雲一樣好拉。偶極矩跟著上下翻。',w:'分子是彎的，沒有對稱中心。偶極矩和極化率都在變，兩種光譜都看得到。'}[s.m]]],
  draw(p,s,h){const q=S(p*4*PI),k=s.m,x=135,y=95;let o='',B=(a,b,c,d)=>h.line(a,b,c,d,'k',2.4);
    if(k==='h2'){const d=27+9*q;o+=h.ell(x,y,60+13*q,36+7*q)+B(x-d,y,x+d,y)+h.ball(x-d,y,'H')+h.ball(x+d,y,'H')}
    if(k==='s'){const d=52+11*q;o+=h.ell(x,y,86+15*q,32+7*q)+B(x-d,y,x+d,y)+h.ball(x-d,y,'O')+h.ball(x,y,'C','a')+h.ball(x+d,y,'O')}
    if(k==='a'){const c=12*q,e=-4*q;o+=h.ell(x-26+c/2,y,54+11*q,31+6*q)+h.ell(x+26+c/2,y,54-11*q,31-6*q)+B(x-52+e,y,x+52+e,y)+h.ball(x-52+e,y,'O')+h.ball(x+c,y,'C','a')+h.ball(x+52+e,y,'O')+(Math.abs(q)>.1?h.arrow(x-30*q,y+58,x+30*q,y+58,'r',3.4):'')}
    if(k==='b'){const c=-13*q,e=8*q;o+=h.ell(x,y,86,33)+h.path(`M${x-52} ${y+e}L${x} ${y+c}L${x+52} ${y+e}`,'k',2.4)+h.ball(x-52,y+e,'O')+h.ball(x,y+c,'C','a')+h.ball(x+52,y+e,'O')+(Math.abs(q)>.1?h.arrow(x+108,y+24*q,x+108,y-24*q,'r',3.4):'')}
    if(k==='w'){const l=1+.17*q;o+=h.ell(x,y+4,62+12*q,42+8*q)+h.path(`M${x-42*l} ${y+26*l}L${x} ${y-14}L${x+42*l} ${y+26*l}`,'k',2.4)+h.ball(x-42*l,y+26*l,'H')+h.ball(x,y-14,'O','r')+h.ball(x+42*l,y+26*l,'H')+h.arrow(x+100,y-22-12*q,x+100,y+22+12*q,'r',3.4)}
    const row=(yy,t,on,c)=>{o+=h.text(278,yy-36,t,c,16,'start')+h.line(278,yy,462,yy,'l',1.5);const g=X=>yy-(on?24*S((X-278)/184*4*PI):0);o+=h.curve(g,278,462,p,c)+h.dot(278+184*p,g(278+184*p),5,c)};
    row(72,'偶極矩',M[k][1],'r');row(168,'極化率',M[k][2],'g');
    const v=(X,t,on,c)=>h.text(X,266,t,c,20,'end')+h.text(X+10,266,on?'看得到':'看不到',on?c:'m',20,'start');
    o+=h.line(14,226,466,226,'l',1.5)+v(120,'IR',M[k][1],'r')+v(340,'Raman',M[k][2],'g');
    return o}});
GA.add('scatter',{label:'Rayleigh、Stokes、anti-Stokes 三種散射的能階變化與光譜',vb:[480,350],dur:9,still:.55,
  opts:[{id:'t',items:[['r','室溫'],['h','高溫']]}],
  steps:s=>[[0,'<b>Rayleigh</b>：回到原位，光的能量不變（彈性）。'],[.334,'<b>Stokes</b>：分子停在 v = 1，光少了 ΔE。'],[.667,s.t==='h'?'<b>Anti-Stokes</b>：從 v = 1 出發，光多了 ΔE。溫度高，v = 1 的分子變多，訊號變強。':'<b>Anti-Stokes</b>：從 v = 1 出發，光多了 ΔE。室溫下 v = 1 的分子很少，所以很弱。']],
  draw(p,s,h){const i=Math.min(2,Math.floor(p*3)),q=p*3-i,hot=s.t==='h';let o='';const y0=188,y1=156,V=i===2?28:60;
    o+=h.line(60,y0,450,y0)+h.line(60,y1,450,y1)+h.text(54,y0+5,'v = 0','m',14,'end')+h.text(54,y1+5,'v = 1','m',14,'end')+h.line(60,V,450,V,'g',2,'6 5')+h.text(54,V+5,'虛態','g',14,'end');
    const n1=hot?4:1;for(let j=0;j<9;j++)o+=h.dot(300+j*16,y0-7,4.5,'m');for(let j=0;j<n1;j++)o+=h.dot(300+j*16,y1-7,4.5,'b');
    const a=i===2?y1:y0,b=i===1?y1:y0,k=['g','r','b'][i],up=h.seg(q,.05,.4),dn=h.seg(q,.5,.85),y=dn>0?h.lerp(V,b,dn):h.lerp(a,V,up);
    if(up>0)o+=h.arrow(120,a,120,h.lerp(a,V,up),'k',3)+h.text(110,112,'進','m',15,'end');if(dn>0)o+=h.arrow(200,V,200,y,k,3.4)+h.text(212,112,'出','m',15,'start');
    o+=h.dot(160,y-7,8,'a')+h.text(255,V-8+(i===2?26:0),['hν','hν − ΔE','hν + ΔE'][i],k,18);
    // 光譜
    const X=[240,130,350],H=[84,46,hot?28:11],K=['g','r','b'],N=['Rayleigh','Stokes','anti-Stokes'];o+=h.arrow(50,318,455,318)+h.text(455,340,'光的能量 →','m',14,'end');
    for(let j=0;j<3;j++){const g=j<i?1:j===i?dn:0;o+=h.line(X[j],318,X[j],318-H[j]*g,K[j],5)+(g>.6?h.text(X[j],312-H[j],N[j],K[j],15):'')}
    return o}});
GA.add('ftir',{label:'干涉儀的移動鏡來回移動，偵測器得到干涉圖',vb:[480,300],dur:7,still:.5,
  steps:[[0,'光先被分光鏡（beam splitter）分成兩半。'],[.25,'移動鏡慢慢走，兩道光走的距離不同，合起來忽強忽弱。'],[.72,'偵測器一次收到<b>所有波長</b>，再用傅立葉轉換（Fourier transform）算出光譜。']],
  draw(p,s,h){let o='';const m=h.lerp(-1,1,p),x=292+34*m;
    o+=h.rect(14,84,52,34,'k','a')+h.text(40,138,'光源','m',15)+h.arrow(68,101,150,101,'k',3)+h.line(140,121,184,79,'b',4)+h.text(140,146,'分光鏡','b',15,'end');
    o+=h.arrow(162,98,162,32,'g',3)+h.line(134,26,190,26,'k',5)+h.text(200,31,'固定鏡','m',15,'start')+h.arrow(168,101,x-6,101,'g',3)+h.line(x,76,x,126,'r',5)+h.text(292,150,'移動鏡','r',15)+h.arrow(262,64,322,64,'r',1.8)+h.arrow(322,64,262,64,'r',1.8);
    o+=h.arrow(162,104,162,172,'r',3)+h.rect(140,176,44,24,'k','g')+h.text(196,194,'偵測器','m',15,'start');
    const g=X=>252-30*Math.exp(-Math.pow((X-240)/62,2))*Math.cos((X-240)/7);o+=h.line(60,252,430,252,'l',1.5)+h.curve(g,60,430,p,'r',2.2,300)+h.dot(60+370*p,g(60+370*p),5,'r')+h.text(430,292,'鏡子的位置','m',14,'end');
    return o}});
GA.add('depol',{label:'對稱與非對稱振動的去偏振比',vb:[480,260],dur:4,still:.12,
  opts:[{id:'m',items:[['s','對稱振動 459 cm⁻¹'],['n','非對稱振動 314 cm⁻¹']]}],
  steps:s=>[[0,s.m==='s'?'四個 Cl 一起進出，偏振幾乎不被打亂，I⊥ 很小：<b>p = 0.005</b>。':'四個 Cl 動得不一致，偏振被打亂，I⊥ 變大：<b>p ≈ 0.75</b>。']],
  draw(p,s,h){const q=S(p*4*PI),sy=s.m==='s',x=130,y=125;let o='';const A=[[0,-1],[-.94,.34],[.94,.34],[.1,.95]],P=i=>{const a=A[i],t=sy?0:.2*q*[1,-1,1,-1][i],r=62+(sy?12*q:0);return [x+(a[0]*Math.cos(t)-a[1]*S(t))*r,y+(a[0]*S(t)+a[1]*Math.cos(t))*r]};
    A.forEach((a,i)=>o+=h.line(x,y,...P(i),'k',2.4));A.forEach((a,i)=>o+=h.ball(...P(i),'Cl','g',15));o+=h.ball(x,y,'C','a',14)+h.text(x,30,'CCl₄','k',17);
    const v=sy?.005:.75;o+=h.line(270,200,450,200,'k')+h.bar(295,60,46,140,'b')+h.bar(380,200-140*v,46,140*v,'r')+h.text(403,190-140*v,sy?'0.005':'0.75','r',15)+h.text(318,222,'I∥ 平行','b',16)+h.text(403,222,'I⊥ 垂直','r',16)+h.text(360,38,'p = I⊥ / I∥','k',18);
    return o}});
GA.add('wavemod',{label:'光的電場乘上變動的極化率，得到三個頻率',vb:[480,390],dur:8,still:.99,
  opts:[{id:'a',items:[['y','極化率會變'],['n','極化率不變']]}],
  steps:s=>[[0,'光的電場來回很快，拉著電子雲一起動。'],[.3,s.a==='y'?'分子在振動，電子雲一下好拉、一下難拉（極化率 α 起伏）。':'如果振動時電子雲一樣好拉，α 就是一條直線。'],[.62,s.a==='y'?'兩個相乘，誘導偶極忽大忽小，放出的光裡面就多了 <b>ν<sub>ex</sub> − ν<sub>v</sub></b> 和 <b>ν<sub>ex</sub> + ν<sub>v</sub></b>。':'放出的光大小不變，只剩 <b>ν<sub>ex</sub></b>，也就是 Rayleigh，沒有 Raman。']],
  draw(p,s,h){let o='';const on=s.a==='y',x0=120,x1=465,w=x1-x0,E=X=>S((X-x0)/w*2*PI*15),al=X=>on?.55*S((X-x0)/w*2*PI*2):0,u=h.clamp(p/.85);
    const row=(y,a,b)=>{o+=h.line(x0,y,x1,y,'l',1.5)+h.text(108,y-3,a,'k',16,'end')+h.text(108,y+16,b,'m',14,'end')};
    row(42,'電場 E','光');row(122,'極化率 α','分子');row(212,'m = αE','誘導偶極');
    o+=h.curve(X=>42-24*E(X),x0,x1,u,'g',2.2,400)+h.curve(X=>122-26*al(X),x0,x1,u,'a',3)+h.curve(X=>212-26*(1+al(X))*E(X),x0,x1,u,'r',2.2,400);
    const g=h.seg(p,.62,.85);o+=h.arrow(60,350,465,350)+h.text(465,374,'頻率 →','m',14,'end');
    [[260,66,'ν<tspan dy="4" font-size="11">ex</tspan>','g','Rayleigh',1],[150,34,'ν<tspan dy="4" font-size="11">ex</tspan><tspan dy="-4"> − ν</tspan><tspan dy="4" font-size="11">v</tspan>','r','Stokes',on],[370,34,'ν<tspan dy="4" font-size="11">ex</tspan><tspan dy="-4"> + ν</tspan><tspan dy="4" font-size="11">v</tspan>','b','anti-Stokes',on]].forEach(([X,H,t,k,n,z])=>{if(z&&g>0)o+=h.line(X,350,X,350-H*g,k,5)+h.text(X,370,t,k,15)+(g>.8?h.text(X,342-H,n,k,15):'')});
    return o}});
GA.add('osc',{label:'簡諧與非簡諧振子的位能曲線和能階',vb:[480,310],dur:5,still:.2,
  opts:[{id:'k',items:[['h','簡諧（理想）'],['a','非簡諧（真實）']]}],
  steps:s=>[[0,s.k==='h'?'理想彈簧：能階<b>等距</b>，拉再長也不會斷。':'真實的鍵：越往上能階<b>越密</b>，能量夠大就會<b>斷鍵</b>（dissociation）。']],
  draw(p,s,h){let o='';const har=s.k==='h',X=r=>60+r*330,U=r=>har?1.0*Math.pow((r-.42)/.36,2):.86*Math.pow(1-Math.exp(-(r-.3)/.155),2),Y=e=>256-e*205;
    o+=h.arrow(50,262,466,262)+h.arrow(50,262,50,20)+h.text(464,284,'鍵長 r','m',15,'end')+h.text(58,28,'能量','m',15,'start');
    const a=[];for(let r=.02;r<=1.2;r+=.006){const u=U(r);if(u<=1.1&&X(r)<455)a.push([X(r),Y(u)])}o+=h.poly(a,'k',2.6);
    const L=har?[.1,.28,.46,.64,.82]:[.1,.27,.415,.535,.63,.705,.76];
    L.forEach((e,i)=>{let r0=null,r1=null;for(let r=.02;r<1.25;r+=.002){if(U(r)<=e){r0??=r;r1=r}}r1=Math.min(r1,1.18);o+=h.line(X(r0),Y(e),X(r1),Y(e),'b',1.8)+(i<3?h.text(X(r1)+8,Y(e)+5,'v = '+i,'b',14,'start'):'');if(i===1){const c=(r0+r1)/2,b=(r1-r0)/2;o+=h.dot(X(c+b*S(p*4*PI)),Y(e),7,'r')}});
    if(!har)o+=h.line(300,Y(.86),455,Y(.86),'r',1.8,'6 5')+h.text(452,Y(.86)-9,'斷鍵','r',16,'end');
    return o}});
GA.add('mdsc',{label:'MDSC 升溫疊加正弦波，把總熱流拆成 reversing 與 nonreversing',vb:[480,430],dur:10,still:.9,
  opts:[{id:'m',items:[['m','MDSC'],['d','傳統 DSC']]}],
  steps:s=>s.m==='d'?[[0,'傳統 DSC 直線升溫，只得到一條總熱流（total heat flow）。'],[.45,'放熱和吸熱都疊在同一條線上，靠很近時很難分開。']]:[[0,'升溫的斜線上<b>加正弦波</b>，溫度一邊上升一邊小幅來回。'],[.1,'約 60 °C：<b>T<sub>g</sub></b> 的階梯只出現在 reversing。'],[.36,'約 135 °C：<b>放熱峰</b>出現在 nonreversing。'],[.72,'約 250 °C：<b>吸熱谷</b>在 reversing。nonreversing 只有一個向上的小峰。']],
  draw(p,s,h){let o='';const md=s.m==='m',u=h.clamp(p/.9),x0=60,x1=462,T=X=>40+(X-x0)/(x1-x0)*250,X=t=>x0+(t-40)/250*(x1-x0);
    o+=h.axes(x0,108,410,96,'時間','溫度')+h.curve(x=>100-(x-x0)/(x1-x0)*76-(md?9*S((x-x0)/11):0),x0,x1,u,md?'r':'b',2.4,300);
    const rv=t=>-9*h.step(t,61,2)-34*h.gauss(t,247,6),nr=t=>34*h.gauss(t,135,7)+8*h.gauss(t,247,6);
    [[60,'60'],[135,'135'],[250,'250 °C']].forEach(([t,l])=>o+=h.line(X(t),146,X(t),398,'l',1.5,'4 5')+h.text(X(t),418,l,'m',14));
    const tr=(y,fn,k,n)=>o+=h.curve(x=>y-fn(T(x)),x0,x1,u,k,2.8,260)+h.text(x0+98,y-12,n,k,15,'start').replace(/x="[^"]*"/,`x="${X(158)}"`);
    if(md){tr(196,nr,'r','Nonreversing');tr(270,t=>nr(t)+rv(t),'k','Total');tr(336,rv,'b','Reversing')}else tr(270,t=>nr(t)+rv(t),'k','Total');
    o+=h.line(X(40+250*u),146,X(40+250*u),398,'a',1.8)+`<text class="fm" font-size="14" text-anchor="middle" transform="rotate(-90 26 270)" x="26" y="270">放熱向上</text>`;
    return o}});
})();

// 考卷上要畫的能階圖：照講義 CH5 p.9（Fig. 18-3），標籤用英文
GA.add('ramandraw',{label:'一步一步畫出 Rayleigh、Stokes、anti-Stokes 的能階圖，標籤用英文',vb:[480,326],dur:15,still:.999,
  steps:[[0,'① 先畫四條橫線，標 0、1、2、3。這是分子平常的振動能階，0 和 1 的差是 ΔE。'],[.2,'② 上面畫兩條虛線，寫 virtual states。虛態不是真正的能階，所以畫虛線。'],
    [.36,'③ Rayleigh：從 0 上去，回到 0。'],[.54,'④ Stokes：從 0 上去，只回到 1，放出的光少了 ΔE。'],[.72,'⑤ Anti-Stokes：從 1 上去，回到 0，放出的光多了 ΔE。'],[.92,'完成。蓋住圖，自己畫一次。']],
  draw(p,s,h){
    const Y=[272,242,216,192],on=(a,b)=>p>=a?(p<b?'r':'k'):'';let o='';
    const g=h.seg(p,0,.12);Y.forEach((y,i)=>o+=h.line(112,y,112+328*g,y,'k',i?2:3.2)+h.text(104,y+5,i,'k',15,'end'));
    o+=['Ground','electronic','state'].map((t,i)=>h.text(6,216+18*i,t,'k',15,'start')).join('');
    if(p>.12)o+=h.arrow(452,257,452,243,'k',1.6)+h.arrow(452,257,452,271,'k',1.6)+h.text(459,262,'ΔE','k',14,'start');
    if(p>=.2)o+=h.line(112,96,440,96,on(.2,.36),2,'7 6')+h.line(112,66,440,66,on(.2,.36),2,'7 6')+h.text(6,78,'Virtual',on(.2,.36),15,'start')+h.text(6,96,'states',on(.2,.36),15,'start');
    [[.36,.54,150,0,0,96,'Rayleigh','hν','g'],[.54,.72,262,0,1,96,'Stokes','hν − ΔE','r'],[.72,.92,374,1,0,66,'Anti-Stokes','hν + ΔE','b']].forEach(([a,b,x,f,t,v,n,e,k])=>{
      if(p<a)return;const u=h.seg(p,a,a+.07),d=h.seg(p,a+.08,a+.15);
      o+=h.arrow(x,Y[f],x,h.lerp(Y[f],v,u),'k',2.6);if(d>0)o+=h.arrow(x+30,v,x+30,h.lerp(v,Y[t],d),k,3.4);
      o+=h.text(x+15,297,n,k,16)+h.text(x+15,317,e,k,15)});
    return o}});
