"""APA 7: in a narrative citation the last author is joined with "and", not "&".

pandoc/citeproc writes "Haag & Eckhardt (2017) define"; this changes only citations whose
author stands in the sentence. Usage: python thesis/apa_narrative_and.py in.ast.json out.ast.json
"""
import json, sys
a = json.load(open(sys.argv[1])); n = 0
def fix(xs):
    global n
    for x in xs:
        if x['t'] == 'Str' and x['c'].startswith('('): return False
        if x['t'] == 'Str' and x['c'] == '&': x['c'] = 'and'; n += 1
        elif isinstance(x.get('c'), list) and x['t'] in ('Link', 'Span'):
            if fix(x['c'][1]) is False: return False
def walk(o):
    if isinstance(o, dict):
        if o.get('t') == 'Cite' and o['c'][0][0]['citationMode']['t'] == 'AuthorInText': fix(o['c'][1])
        else: [walk(v) for v in o.values()]
    elif isinstance(o, list): [walk(v) for v in o]
walk(a['blocks']); json.dump(a, open(sys.argv[2], 'w'), ensure_ascii=False); print('narrative "&" -> "and":', n)
