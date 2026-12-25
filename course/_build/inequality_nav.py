"""第七章独立课件共用的页头。"""
from html import escape


def header(label, title):
    return f'''<header><strong>{escape(label)} · {escape(title)}</strong>
<nav aria-label="课程导航"><a href="index.html">本章目录</a>
<button type="button" id="cover" onclick="location.hash='p1'">封面</button>
<a hidden id="guide" href="?teacher#teacher" target="_blank" rel="noopener"></a></nav></header>'''


HEADER_CSS = """
#deck header{display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:10px;padding:10px 3vw;font-size:14px;line-height:1.5}
#deck header nav{display:flex;align-items:center;gap:10px;white-space:nowrap}
#deck header button{padding:8px 13px;border-radius:8px}
@media(max-width:720px){
 #deck header{padding:8px 12px;gap:6px}
 #deck header nav{gap:8px;font-size:13px}
 #deck header button{padding:6px 10px}
}
@media(max-width:380px){
 #deck header{font-size:12px;padding:7px 8px}
 #deck header nav{font-size:12px;gap:6px}
 #deck header button{padding:5px 7px}
}
@media(max-height:740px){
 #deck header{padding-block:6px}
}
"""
