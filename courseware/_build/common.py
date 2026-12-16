from pathlib import Path
import json,html,math,re
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'courseware'
def S(kind,title,body,art=''):
 return dict(kind=kind,title=title,body=body,art=art)
def Q(text,keys,solution,h1,h2,source='新增题：依据本课定义与考纲设计',mistake='检查定义的适用条件和运算符号。',pre='本课定义和前面的结论',purpose='运用概念，独立说明理由'):
 return dict(kind='练习',title='独立练习',text=text,keys=[str(k) if not isinstance(k,dict) else k for k in keys],solution=solution,hints=[h1,h2],source=source,mistake=mistake,pre=pre,purpose=purpose)
def T(*accepted):return dict(type='text',accept=list(accepted))
def I(s):return dict(type='interval',value=s)
def E(s):return dict(type='expression',value=s)
def L(slug,title,sub,ids,pre,goal,pages,discussion):
 return dict(slug=slug,title=title,sub=sub,ids=ids,pre=pre,goal=goal,pages=pages,discussion=discussion)
def chapter(n,slug,title,en):return dict(n=n,slug=f'{n:02d}-{slug}',title=title,en=en,lessons=[],papers=[])
def plot(curves,xr=(-3,3),yr=(-3,6),points=(),extra='',caption='',equal=False):
 w,h=600,330;left,right,top,bottom=46,20,20,35
 if equal:w,h=430,430;left,right,top,bottom=45,20,20,45
 X=lambda x:left+(x-xr[0])/(xr[1]-xr[0])*(w-left-right)
 Y=lambda y:h-bottom-(y-yr[0])/(yr[1]-yr[0])*(h-top-bottom)
 s=[f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{html.escape(caption)}"><title>{html.escape(caption)}</title><defs><clipPath id="graphClip"><rect x="{left}" y="{top}" width="{w-left-right}" height="{h-top-bottom}"/></clipPath></defs>']
 for x in range(math.ceil(xr[0]),math.floor(xr[1])+1):
  s.append(f'<path d="M{X(x):.1f},{top}V{h-bottom}" stroke="#e3e9e3"/><text x="{X(x):.1f}" y="{h-12}" text-anchor="middle" font-size="12">{x}</text>')
 for y in range(math.ceil(yr[0]),math.floor(yr[1])+1):
  s.append(f'<path d="M{left},{Y(y):.1f}H{w-right}" stroke="#e3e9e3"/><text x="{left-8}" y="{Y(y)+4:.1f}" text-anchor="end" font-size="12">{y}</text>')
 if yr[0]<=0<=yr[1]:s.append(f'<path d="M{left},{Y(0)}H{w-right}" stroke="#38534e"/>')
 if xr[0]<=0<=xr[1]:s.append(f'<path d="M{X(0)},{top}V{h-bottom}" stroke="#38534e"/>')
 colors=['#147d73','#b6582d','#6b55a0','#507faf','#853f68']
 labels=[]
 for i,(label,f) in enumerate(curves):
  seg=[];last=None
  for j in range(501):
   x=xr[0]+(xr[1]-xr[0])*j/500
   try:y=f(x)
   except (ValueError,ZeroDivisionError):last=None;continue
   if not math.isfinite(y) or y<yr[0]-2 or y>yr[1]+2:last=None;continue
   seg.append(('L' if last is not None and abs(y-last)<(yr[1]-yr[0])/2 else 'M')+f'{X(x):.2f},{Y(y):.2f}');last=y
  s.append(f'<path clip-path="url(#graphClip)" d="{" ".join(seg)}" stroke="{colors[i%5]}" stroke-width="2.6" fill="none"/>')
  labels.append(f'<span style="color:{colors[i%5]}">{label}</span>')
 for x,y,label in points:
  s.append(f'<circle cx="{X(x)}" cy="{Y(y)}" r="4" fill="#193f39"/><text x="{X(x)+7}" y="{Y(y)-8}" font-size="14">{label}</text>')
 s.append(extra+'</svg>')
 return '<figure>'+''.join(s)+'<figcaption>'+'　'.join(labels)+'</figcaption></figure>'
def region():
 return '''<figure><svg viewBox="0 0 540 320" role="img" aria-label="x大于等于0，y大于等于0，x加y小于4；不要的区域涂阴影，斜边为虚线"><defs><pattern id="hatch" width="9" height="9" patternUnits="userSpaceOnUse"><path d="M0 9L9 0" stroke="#acb9b2"/></pattern></defs><rect x="30" y="20" width="480" height="270" fill="url(#hatch)"/><path d="M110 250L350 250L110 50Z" fill="#fffef9"/><path d="M40 250H490M110 285V20" fill="none" stroke="#34534b" stroke-width="2"/><path d="M62 10L398 290" stroke="#15786b" stroke-width="3" stroke-dasharray="8 6"/><g font-size="17" fill="#234c43"><text x="90" y="272">O</text><text x="345" y="274">4</text><text x="85" y="55">4</text><text x="492" y="247">x</text><text x="120" y="25">y</text><text x="146" y="211">保留区域</text><text x="310" y="91">不要的区域</text><text x="280" y="164">x + y = 4</text></g></svg><figcaption>边界 x = 0、y = 0 取实线；x + y = 4 不包含在解集中，取虚线。</figcaption></figure>'''
def vec_art():
 return '''<figure><svg viewBox="0 0 540 230" role="img" aria-label="向量首尾相接，AB加BC等于AC"><defs><marker id="arrow" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto"><path d="M0 0L7 3L0 6" fill="#167b6e"/></marker></defs><g stroke="#167b6e" stroke-width="3" fill="none" marker-end="url(#arrow)"><path d="M65 175L300 175"/><path d="M300 175L440 55"/><path d="M65 175L440 55"/></g><g font-size="20"><text x="42" y="202">A</text><text x="295" y="202">B</text><text x="449" y="53">C</text><text x="175" y="203">a</text><text x="390" y="139">b</text><text x="210" y="106">a + b</text></g></svg></figure>'''
