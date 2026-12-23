"""与第一章一致的题目提示、插入符号与检查按钮。"""
from html import escape


def controls(keys, note='', *, symbols=''):
    if any(k.startswith(('(', '[')) or k in ('empty', '∅') for k in keys):
        note = '区间请写出两端的括号。'
        if not symbols:
            for symbol, tokens in [('∞', ('∞', 'inf')), ('∪', ('∪', 'U')), ('∅', ('∅', 'empty'))]:
                if any(t in key for key in keys for t in tokens):
                    symbols += symbol
    if any(k in ('是','否') for k in keys):
        symbols = '是否'
    if any(k in ('<','>','≤','≥','=') for k in keys):
        symbols = symbols or '<≤>≥'
    hint = f'<div class="note">{note}</div>' if note else ''
    palette = ''
    if symbols:
        buttons = ''.join(f'<button type="button" data-insert="{escape(s)}">{escape(s)}</button>' for s in symbols)
        palette = f'<div class="palette" role="group" aria-label="插入符号">{buttons}</div>'
    return (hint + palette + '<div class="marking"><button type="submit">检查本题</button>'
            '<span role="status" aria-live="polite"></span></div>')
