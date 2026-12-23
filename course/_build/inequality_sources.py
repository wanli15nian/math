"""Supplementary exercises, translated from OpenStax Intermediate Algebra 1e."""
ROOT = 'https://math.libretexts.org/Bookshelves/Algebra/Intermediate_Algebra_1e_%28OpenStax%29/'
LINEAR = '02%3A_Solving_Linear_Equations/'
SECTIONS = {
    '2.6': LINEAR + '2.06%3A_Solve_Linear_Inequalities/2.6E%3A_Exercises',
    '2.7': LINEAR + '2.07%3A_Solve_Compound_Inequalities/2.7E%3A_Exercises',
    '2.8': LINEAR + '2.08%3A_Solve_Absolute_Value_Inequalities/2.8E%3A_Exercises',
    '4.8': '04%3A_Systems_of_Linear_Equations/4.08%3A_Graphing_Systems_of_Linear_Inequalities/4.8E%3A_Exercises',
    '9.9': '09%3A_Quadratic_Equations_and_Functions/909%3A_Solve_Quadratic_Inequalities',
}
ABS = ('《3 绝对值不等式》第 1 页', 'https://www.mianfeiwendang.com/doc/80b9e322df8764c450834931')


def openstax(section):
    return ('OpenStax · Intermediate Algebra 1e §' + section, ROOT + SECTIONS[section])


def web_link(p):
    name, url = p['web']
    return (f'<a href="{url}" target="_blank" rel="noopener">{name} · {p["source"]} ↗</a>')
