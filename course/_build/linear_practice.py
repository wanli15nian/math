"""一次不等式课件共用的数据结构和数轴插图。"""


class LinearDeck:
    chapter = 7
    category = '分类题型'
    pause_between_groups = True
    show_topics = False
    styles = ('inequalities.css', 'linear.css')

    def __init__(self, slug, title, english, description, art):
        self.slug, self.title, self.english = slug, title, english
        self.description, self.art = description, art
        self.groups, self.pages, self.questions = [], [], []
        self.slides = [dict(kind='封面', id=1, title=title)]

    def group(self, title, principle, example, use, warning):
        if self.groups and self.pause_between_groups:
            pause = dict(kind='休息', title='休息', id=len(self.slides)+1)
            self.slides.append(pause)
            self.pages.append(pause)
        self.groups.append(title)
        self.pages.append(dict(kind='组', title=title, group=len(self.groups),
                               guide=(principle, example, use, warning)))

    def lesson(self, title, en, body, graph='', *, layout=''):
        p = dict(kind='知识点', title=title, en=en, body=body, illustration=graph,
                 diagram='', layout=layout, group=len(self.groups), id=len(self.slides)+1)
        self.pages.append(p)
        self.slides.append(p)

    def ask(self, source, target, prompt, keys, answer, proof, *, hard=False, formula='', **origin):
        num = len(self.questions) + 1
        assert prompt.count('?') == len(keys.split())
        assert prompt.count('{式}') == int(bool(formula))
        q = dict(kind='练习', num=num, title=f'第 {num:02} 题', group=len(self.groups),
                 id=len(self.slides)+1, source=source, target=target, level='难' if hard else '简单',
                 prompt=prompt, keys=keys.split(), choices=None, answer=answer, proof=proof,
                 formula=formula, **origin)
        self.pages.append(q)
        self.slides.append(q)
        self.questions.append(q)

    def toc(self):
        if hasattr(self, 'contents'):
            return ''.join(f'<a href="#p{page}"><small>{i:02}</small>{name}</a>'
                           for i,(page,name) in enumerate(self.contents,1))
        links = []
        if self.show_topics:
            links.extend(f'<a class="topic" href="#p{p["id"]}">{p["title"]}<small>第 {p["id"]} 页</small></a>'
                         for p in self.slides if p['kind'] == '知识点')
        for i, title in enumerate(self.groups, 1):
            qs = [p for p in self.questions if p['group'] == i]
            span = f'{qs[0]["num"]:02}'
            if len(qs) > 1:
                span += f'–{qs[-1]["num"]:02}'
            if self.show_topics:
                links.append(f'<a class="topic practice" href="#p{qs[0]["id"]}">{title}<small>第 {span} 题</small></a>')
            else:
                links.append(f'<a href="#p{qs[0]["id"]}"><small>{i:02}</small>第 {span} 题</a>')
        return ''.join(links)


def number_line(label):
    ticks = ''.join(f'<path d="M{x} 151v12" stroke="#55716d" stroke-width="2"/>'
                    f'<text x="{x}" y="195">{i}</text>' for i,x in enumerate(range(50,411,45)))
    return f'''<figure><svg viewBox="0 0 460 240" role="img" aria-label="实数区间">
        <g font-family="Cambria Math,serif" fill="#163d36" text-anchor="middle" font-size="22">
        <text x="230" y="57" font-size="36" font-style="italic">{label}</text>
        <path d="M20 157H442l-10 -6m10 6-10 6" fill="none" stroke="#55716d" stroke-width="2"/>
        {ticks}<path d="M95 102V157M320 102V157" stroke="#699187" stroke-dasharray="4 4"/>
        <path d="M95 102H320" stroke="#006950" stroke-width="6"/>
        <circle cx="95" cy="102" r="8" fill="white" stroke="#006950" stroke-width="3"/>
        <circle cx="320" cy="102" r="8" fill="#006950"/></g></svg></figure>'''
