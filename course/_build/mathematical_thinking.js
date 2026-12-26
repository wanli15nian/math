// The shared deck supplies navigation and SVG primitives.
(() => {
  if (one('#deck').hidden) return;
  const rad = deg => deg * Math.PI / 180;
  const degree = a => fmt(a)+'°';
  const pale='#bdd5ca';
  const polar = (deg,r=118) => [210 + r*Math.cos(rad(deg)),160 - r*Math.sin(rad(deg))];
  const put = (sel,html,desc) => {
    const svg=one(sel);
    svg.innerHTML=html;
    if(desc) svg.setAttribute('aria-label',desc);
  };
  function axes(names=true){
    return line(34,160,389,160,grey,1.35)+line(210,302,210,17,grey,1.35)
      +path('M381 156L389 160L381 164M206 25L210 17L214 25',grey,1.35)
      +(names?label(399,165,'x')+label(226,22,'y'):'');
  }
  const unit = () => '<circle cx="210" cy="160" r="118" fill="#eaf3ec" stroke="#91b6a8" stroke-width="1.8"/>'+axes(false);
  function arc(from,to,r,color,width=3){
    if(from===to)return '';
    const pts=[], n=Math.ceil(Math.abs(to-from)/4);
    for (let k=0;k<=n;k++) pts.push(polar(from+(to-from)*k/n,r));
    const end=pts[n], dir=rad(to)+(to>from?Math.PI/2:-Math.PI/2);
    const wing=a=>[end[0]-9*Math.cos(dir+a),end[1]+9*Math.sin(dir+a)];
    return path('M'+pts.join('L'),color,width)+(Math.abs(from-to)<15?'':path('M'+wing(.52)+'L'+end+'L'+wing(-.52),color,width));
  }
  const ray=(a,c,w=2.6)=>line(210,160,...polar(a),c,w)+dot(...polar(a),c,6.5);
  const selectValue=(attr,n)=>document.querySelectorAll('['+attr+']').forEach(b=>b.setAttribute('aria-pressed',Number(b.getAttribute(attr))===n));
  function angle(){
    const a=+one('#angle').value, [x,y]=polar(a), c=Math.cos(rad(a)),s=Math.sin(rad(a));
    const first=a%360===60||a===420, second=a===120;
    const sign = Math.abs(c)<1e-9 ? '终点在纵轴上，横坐标为 0。' :
      (c<0?'终点在纵轴左侧，余弦为负。':'终点在纵轴右侧，余弦为正。');
    one('#sign').textContent = a===420?'比 60° 多转一圈，终点没有变化。':a===-60?'顺时针转 60°，纵坐标变成负数。':sign;
    const exact=first||second||a===-60;
    const pair=exact?(second?'−1/2':'1/2')+'，'+(a<0?'−':'')+'√3/2':fmt(c)+'，'+fmt(s);
    const desc='P '+(exact||a%90===0?'=':'≈')+' ('+pair+')';
    one('#coords').textContent=desc;
    one('#degrees').value=degree(a);
    selectValue('data-angle',a);
    let html=unit()+'<path d="M210 160L'+x+' 160L'+x+' '+y+'Z" fill="#b5dcc8" opacity=".65"/>';
    if (Math.min(Math.abs(x-210),Math.abs(y-160))>17){
      const dx=10*Math.sign(210-x), dy=10*Math.sign(y-160);
      html+=path('M'+(x+dx)+' 160v'+dy+'h'+(-dx),grey,1.5);
    }
    if(Math.abs(a)>=360)html+=arc(0,360,48,green,1.8);
    html+=arc(0,a%360,33,orange,2.3)+line(210,160,x,160,green,5)+line(x,160,x,y,orange,5)
      +ray(a,ink)+label(...polar(a,141).map((v,k)=>v+6*k),'P',ink,20);
    put('#circle',html,degree(a)+'，'+desc);
  }
  one('#angle').oninput=angle;
  document.querySelectorAll('[data-angle]').forEach(b=>b.onclick=()=>{one('#angle').value=b.dataset.angle;angle()});
  angle();
  put('#twice',unit()+line(...polar(120),...polar(60),grey,1.6,true)+ray(60,green)+ray(120,orange)
    +arc(0,60,65,green)+arc(60,120,65,orange)+label(291,45,'P',green,24)+label(128,45,'Q',orange,24)
    +label(291,119,'60°',green)+label(210,81,'60°',orange)+label(343,184,'(1, 0)'));
  put('#square',axes()+path('M90 16 Q210 304 330 16',green,3.5)+line(36,216,386,216,orange,3.2)
    +label(345,64,'y = x²',green,22)+label(330,244,'y = −1',orange,22)+dot(210,160,green)+label(191,184,'0'));
  let count=0;
  function quarter(){
    const names=['1','i','−1','−i'],k=count%4;
    let html=unit();
    for(let j=0;j<4;j++){
      const [x,y]=polar(90*j,142);
      html+=dot(...polar(90*j),grey,5)+label(x,y+7,names[j],j===k?orange:ink,24);
      if(j<Math.min(4,count)) html+=arc(j*90,j*90+85,90,j===(count-1)%4?orange:green,2.5);
    }
    const msg='已乘 '+count+' 次，当前为 '+names[k];
    put('#quarter',html+ray(k*90,orange,3.6),msg);
    one('#product').textContent=msg;
  }
  one('#multiply').onclick=()=>{count++;quarter()};
  one('#restart').onclick=()=>{count=0;quarter()};
  quarter();
  put('#halves',unit()+ray(60,ink)+ray(30,green)+ray(210,orange)+label(307,39,'60° / 420°',ink,20)
    +label(345,92,'30°',green,22)+label(74,244,'210°',orange,22));
  // Oblique projection of (r cos θ, r sin θ, θ). Draw strips from bottom to top.
  function surface(id,active){
    const front=id==='#hero', base=352, cx=184;
    const point=(t,r=1,flat=false)=>[cx+134*r*Math.cos(rad(t)),(flat?base:279-(t-60)*.239)-37*r*Math.sin(rad(t))];
    const curve=(a,b,r,flat=false)=>{
      const pts=[];
      for(let j=0;j<=60;j++)pts.push(point(a+(b-a)*j/60,r,flat).map(x=>x.toFixed(2)));
      return pts.join('L');
    };
    const turns=[60,420,780], bottom=point(60,1,true);
    let html='<ellipse cx="184" cy="352" rx="144" ry="39.76" fill="#edf2ea" stroke="#94aa9f"/>'+
      line(23,base,345,base,pale)+line(cx,399,cx,10,grey,1.1,true)+line(cx,base,...bottom,ink,2);
    for(let a=-90;a<990;a+=15){
      const hue=(1+Math.sin(rad(a+35)))/2;
      const color='hsl(163 39% '+(65+hue*19)+'%)';
      html+='<path d="M'+curve(a,a+15,1.06)+'L'+curve(a+15,a,.085)+'Z" fill="'+color+'" stroke="'+color+'" stroke-width=".65"/>';
      if(a%30===0)html+=line(...point(a,.085),...point(a,1.06),'#549e8c',.65);
      for(const r of [.085,.36,.68,1.06])html+=path('M'+curve(a,a+15,r),r>1?green:'#589987',r>1?1.8:.7);
    }
    html+=line(...point(780),...bottom,ink,1.7,true);
    for(const a of turns){
      const [x,y]=point(a), accent=a===active||front;
      html+=line(x+8,y,332,y,grey,1.2)+dot(x,y,accent?orange:green,accent?8:5)+label(375,y+7,degree(a),accent?orange:ink,22);
    }
    html+=dot(...bottom,ink,7)+label(366,base-4,'投影',grey,16);
    put(id,html,'累计角度为 60°、420° 和 780° 的三个点投影在同一位置。');
  }
  surface('#hero',60);
  let level=0;
  function lift(){
    const a=60+360*level;
    one('#up').disabled=level===2;one('#down').disabled=level===0;
    one('#liftReadout').innerHTML='<p>曲面上的点　(1, <b class="y">'+degree(a)+'</b>)</p><p>平面上的投影　(1/2, √3/2)</p>';
    surface('#helix',a);
  }
  one('#up').onclick=()=>{level++;lift()};
  one('#down').onclick=()=>{level--;lift()};
  lift();
  const roots=[[-180,'1 − √3 i'],[180,'1 + √3 i'],[540,'−2']];
  function branch(a){
    let html=unit();
    selectValue('data-start',a);
    for(const [start,value] of roots){
      const deg=start/3,c=start===a?orange:grey;
      const caption=degree(deg);
      html+=ray(deg,c,start===a?4:1.6)+label(deg===180?52:305,deg===180?149:deg>0?42:292,caption,c,21);
      if(a===start)one('#branch').innerHTML='<p>'+degree(a)+' ÷ 3 = '+caption+'</p><p>立方根　<b class="y">'+value+'</b></p>';
    }
    put('#cube',html,'当前选中的立方根辐角为'+degree(a/3));
  }
  document.querySelectorAll('[data-start]').forEach(b=>b.onclick=()=>branch(Number(b.dataset.start)));
  branch(540);
})();
