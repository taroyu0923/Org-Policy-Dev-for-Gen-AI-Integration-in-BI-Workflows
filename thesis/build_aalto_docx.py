"""Build the thesis in the Aalto Word template.

Keeps the template's cover, abstract page, preface, AI statement, abbreviations,
table of contents and appendices. Replaces Chapters 1-6 and the reference list
with the final draft (citations rendered in APA 7 by pandoc). Uses the template's
own styles (Title 1/2/3 (numbered), Body Text, Body text (indented), Caption,
Description of the table) and its table formats.

Run from the repository root:
  python thesis/build_final_draft.py
  pandoc thesis/final_draft_v8.1_2026-12-29.md --citeproc --bibliography literature/references.bib \
      --csl thesis/apa.csl -t json -o thesis/final_draft.ast.json
  python thesis/apa_narrative_and.py thesis/final_draft.ast.json thesis/final_draft.ast.json
  python thesis/build_aalto_docx.py thesis/template/Governance_Seen_from_Below_Aalto_template.docx \
      thesis/final_draft.ast.json thesis/final_draft_v8.1_2026-12-29_Aalto.docx chapters/figures
Open the result in Word and accept "update fields" so the table of contents and page numbers refresh.
"""
import json, re, copy, sys, os
import docx
from docx.shared import Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from lxml import etree
W='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
TPL, AST, OUT, FIGDIR = sys.argv[1:5]
d = docx.Document(TPL)
ast = json.load(open(AST))
kids = list(d.element.body.iterchildren())
txt = lambda k: ''.join(etree._Element.xpath(k, './/text()'))
i_intro = next(i for i,k in enumerate(kids) if txt(k)=='Introduction' and i>40)
i_refs  = next(i for i,k in enumerate(kids) if txt(k)=='References' and i>i_intro)
i_appA  = next(i for i,k in enumerate(kids) if txt(k).startswith('A. Interview protocol'))
# prototype tables (by caption number) and reference paragraph format
protos = {}
for i in range(i_intro, i_refs):
    m = re.match(r'Table (\d\.\d)\.', txt(kids[i]))
    if m: protos[m.group(1)] = copy.deepcopy(kids[i+1])
ref_pPr = copy.deepcopy(kids[i_refs+1].find(W+'pPr'))
anchor = kids[i_refs]
anchor_app = kids[i_appA]
for k in kids[i_intro:i_refs] + kids[i_refs+1:i_appA]:
    k.getparent().remove(k)

def inl(xs, out, it=False, bd=False):
    for x in xs:
        t = x['t']; c = x.get('c')
        if t == 'Str': out.append((c, it, bd))
        elif t in ('Space', 'SoftBreak', 'LineBreak'): out.append((' ', it, bd))
        elif t == 'Emph': inl(c, out, True, bd)
        elif t == 'Strong': inl(c, out, it, True)
        elif t == 'Quoted':
            q = ('“','”') if c[0]['t']=='DoubleQuote' else ('‘','’')
            out.append((q[0], it, bd)); inl(c[1], out, it, bd); out.append((q[1], it, bd))
        elif t == 'Cite': inl(c[1], out, it, bd)
        elif t in ('Link', 'Span'): inl(c[1], out, it, bd)
        elif t == 'Code': out.append((c[1], it, bd))
        elif t in ('Superscript','Subscript','SmallCaps','Underline','Strikeout'): inl(c, out, it, bd)
        elif t == 'Note': pass
        elif t == 'RawInline': pass
        else: raise ValueError(t)
    return out
def runs_text(r): return ''.join(s for s,_,_ in r)
def para(style, runs, before=None):
    before = anchor if before is None else before
    p = d.add_paragraph(style=style)
    # merge runs with equal formatting
    merged = []
    for s, it, bd in runs:
        if merged and merged[-1][1:] == (it, bd): merged[-1] = (merged[-1][0]+s, it, bd)
        else: merged.append((s, it, bd))
    for s, it, bd in merged:
        r = p.add_run(s); r.italic = it or None; r.bold = bd or None
    before.addprevious(p._p); return p
def set_cell(cell, text):
    ps = cell.findall(W+'p'); p = ps[0]
    for extra in ps[1:]: cell.remove(extra)
    rs = p.findall(W+'r'); rPr = copy.deepcopy(rs[0].find(W+'rPr')) if rs and rs[0].find(W+'rPr') is not None else None
    for r in p.findall(W+'r') + p.findall(W+'hyperlink'): p.remove(r)
    r = etree.SubElement(p, W+'r')
    if rPr is not None: r.append(rPr)
    t = etree.SubElement(r, W+'t'); t.text = text; t.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
def table(num, rows):
    tb = copy.deepcopy(protos[num]); trs = tb.findall(W+'tr')
    head, body = trs[0], trs[1] if len(trs)>1 else trs[0]
    for tr in trs: tb.remove(tr)
    for ri, row in enumerate(rows):
        tr = copy.deepcopy(head if ri==0 else body); tcs = tr.findall(W+'tc')
        assert len(tcs) == len(row), (num, len(tcs), len(row), row)
        for tc, val in zip(tcs, row): set_cell(tc, val)
        tb.append(tr)
        # keep each row on one page, repeat the header row, and keep the first rows with the caption (27 Dec 2026)
        pr = tr.find(W+'trPr')
        if pr is None:
            pr = etree.Element(W+'trPr'); ex = tr.find(W+'tblPrEx')
            ex.addnext(pr) if ex is not None else tr.insert(0, pr)
        for tag in ['cantSplit'] + (['tblHeader'] if ri == 0 else []):
            if pr.find(W+tag) is None: etree.SubElement(pr, W+tag)
        if ri < 3:
            for pp in tr.iter(W+'p'):
                ppr = pp.find(W+'pPr')
                if ppr is None: ppr = etree.Element(W+'pPr'); pp.insert(0, ppr)
                if ppr.find(W+'keepNext') is None:
                    st_ = ppr.find(W+'pStyle'); kn = etree.Element(W+'keepNext')
                    st_.addnext(kn) if st_ is not None else ppr.insert(0, kn)
    anchor.addprevious(tb)
def cell_text(cell): # pandoc 3 cell: [attr, align, rowspan, colspan, blocks]
    out = []
    for b in cell[4]: out += inl(b['c'], [])
    return runs_text(out).strip()

# APA 7 block quotation (40+ words): whole block indented 0.5 in, no quotation marks,
# same font and spacing as the text (Albert, 21 Dec 2026)
from docx.shared import Pt
from docx.enum.style import WD_STYLE_TYPE
if 'Block quotation' not in [s.name for s in d.styles]:
    bq = d.styles.add_style('Block quotation', WD_STYLE_TYPE.PARAGRAPH)
    bq.base_style = d.styles['Body Text']
    bq.paragraph_format.left_indent = Cm(1.27); bq.paragraph_format.first_line_indent = Cm(0)
    bq.paragraph_format.space_before = Pt(6); bq.paragraph_format.space_after = Pt(6)
noindent_next = False
prev = 'head'; last_caption = None; chapter = 0; in_app = False
for b in ast['blocks']:
    t, c = b['t'], b.get('c')
    if t == 'Header':
        lvl, text = c[0], runs_text(inl(c[2], []))
        if lvl == 1:
            if text == 'References': continue
            if re.match(r'^[C-Z]\. ', text):  # new appendix after the template's A and B
                anchor = d.element.body.find(W+'sectPr'); in_app = True
                h = next(p for p in d.paragraphs if p.text.startswith('B. Consent form') and p.style.name.startswith('Title'))
                p = para('Title 1 (letters)', [(text, False, False)])
                p._p.replace(p._p.find(W+'pPr'), copy.deepcopy(h._p.find(W+'pPr')))
                # table of contents: copy the entry of Appendix B to the end
                sdt = [s_ for s_ in d.element.body.iter(W+'sdt') if any('PAGEREF' in (i.text or '') for i in s_.iter(W+'instrText'))][0]
                ent = [q for q in sdt.iter(W+'p') if any('PAGEREF' in (i.text or '') for i in q.iter(W+'instrText'))]
                new = copy.deepcopy(next(q for q in ent if ''.join(t_.text or '' for t_ in q.iter(W+'t')).startswith('B. Consent form')))
                name = '_TocAppendix' + text[0]
                for hl in new.iter(W+'hyperlink'): hl.set(W+'anchor', name)
                for it_ in new.iter(W+'instrText'): it_.text = ' PAGEREF %s \\h ' % name
                ts = [t_ for t_ in new.iter(W+'t')]; ts[0].text = text
                ent[-1].addnext(new); prev = 'head'; continue
            chapter += 1; para('Title 1 (numbered)', [(re.sub(r'^Chapter \d+ ', '', text), False, False)])
        else:
            para('Title %d (numbered)' % lvl, [(re.sub(r'^\d+(\.\d+)+\s+', '', text), False, False)])
        prev = 'head'
    elif t == 'Para':
        r = inl(c, []); s = runs_text(r)
        if in_app and re.match(r'^Table [C-Z]\.\d\. ', s):
            cp = para('Caption', r); cp.paragraph_format.keep_with_next = True; cp.paragraph_format.space_before = Pt(12); last_caption = 'app'; prev = 'cap'
        elif re.match(r'^Table \d\.\d\. ', s):
            cp = para('Caption', r); cp.paragraph_format.keep_with_next = True; cp.paragraph_format.space_before = Pt(12); last_caption = s.split('.')[0][6:] + '.' + s.split('.')[1]; prev = 'cap'
        elif s.startswith('Note.'):
            r = [('Note.', True, False)] + [(x[0][5:] if i==0 else x[0], x[1], x[2]) for i,x in enumerate(r)]
            r = [x for x in r if x[0]]
            para('Description of the table', r); prev = 'note'
        else:
            para('Body Text' if prev == 'head' or noindent_next else 'Body text (indented)', r); prev = 'body'; noindent_next = False
    elif t == 'BlockQuote':
        for qb in c:
            if qb['t'] == 'Para': para('Block quotation', inl(qb['c'], []))
        prev = 'quote'
    elif t == 'Div' and 'noindent' in c[0][1]:
        for qb in c[1]:
            if qb['t'] == 'Para': para('Body Text', inl(qb['c'], []))
        prev = 'body'
    elif t == 'BulletList':
        # APA 7 bulleted list: bullet at 0.63 cm, text at 1.27 cm (hanging), same font and spacing
        for k, item in enumerate(c):
            r = inl(item[0]['c'], []); s = runs_text(r)
            rq = re.match(r'^(Main question|SQ\d)', s)
            p = para('Body Text', r if rq else [('•\t', False, False)] + r)
            pf = p.paragraph_format
            pf.left_indent = Cm(1.27); pf.first_line_indent = Cm(0 if rq else -0.63)
            if not rq: pf.tab_stops.add_tab_stop(Cm(1.27))
            pf.space_before = Pt(6) if k == 0 else Pt(0); pf.space_after = Pt(6) if k == len(c) - 1 else Pt(0)
        prev = 'list'
    elif t == 'Table':
        num = re.match(r'Table (\d\.\d)', last_caption_full).group(1) if False else last_caption
        thead = c[3][1]; tbodies = c[4]
        rows = [[cell_text(cl) for cl in row[1]] for row in thead]
        for tbd in tbodies:
            rows += [[cell_text(cl) for cl in row[1]] for row in tbd[3]]
        if num == 'app':  # five columns, same format as Table 4.1, own widths
            table('4.1', rows); tb = anchor.getprevious(); w = [520, 2150, 2050, 2050, 1280]
            for g, v in zip(tb.find(W+'tblGrid').findall(W+'gridCol'), w): g.set(W+'w', str(v))
            for tr in tb.findall(W+'tr'):
                for tc, v in zip(tr.findall(W+'tc'), w):
                    tw = tc.find(W+'tcPr/'+W+'tcW')
                    if tw is not None: tw.set(W+'w', str(v)); tw.set(W+'type', 'dxa')
        else: table(num, rows)
        prev = 'table'
    elif t == 'Figure':
        cap = runs_text(inl(c[1][1][0]['c'], [])) if c[1][1] else ''
        img = c[2][0]['c'][0]['c'][2][0]
        path = os.path.join(FIGDIR, os.path.basename(img))
        p = para('Body Text', [])
        p.paragraph_format.keep_with_next = True
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        if os.path.exists(path): p.add_run().add_picture(path, width=Cm(14))
        else: p.add_run('[Insert ' + cap.split('.')[0] + ' here: the image that you create with chapters/figures/code/make_figures.py]').italic = True
        para('Caption', [(cap, False, False)]); prev = 'fig'
    elif t == 'Div':  # references
        for entry in c[1]:
            for blk in entry['c'][1]:
                p = para('Body Text', inl(blk['c'], []), before=anchor_app)
                old = p._p.find(W+'pPr'); p._p.replace(old, copy.deepcopy(ref_pPr))
    else:
        raise ValueError(t)
# AI statement: one sentence on the figures, after the ATLAS.ti line
for p in ([] if any('created Figures 2.1 and 2.2' in q.text for q in d.paragraphs) else d.paragraphs):
    if p.text.startswith('ATLAS.ti 26.2 was used with its built-in AI features turned off.'):
        new = copy.deepcopy(p._p); p._p.addnext(new)
        from docx.text.paragraph import Paragraph
        np_ = Paragraph(new, p._parent)
        for r in np_.runs[1:]: r._r.getparent().remove(r._r)
        np_.runs[0].text = 'I created Figures 2.1 and 2.2 myself by running that Python code; no AI tool generated the figure images.'
        break
# Do not ask Word to refresh fields on opening: the cached TOC page numbers are written by
# update_toc_pages.py from a render; refreshing in Word stays possible (Update Field).
st = d.settings.element
for u in st.findall(W+'updateFields'): st.remove(u)
# Give every built heading the _Toc bookmark that the template's TOC entry points to,
# so that Word can find the page when the TOC is updated (Albert, 21 Dec 2026).
body = d.element.body
def ptext(p): return ''.join(p.itertext())
norm = lambda s: re.sub(r'\s+', ' ', re.sub(r'^(?:[A-Z]\.\s+|\d+(?:\.\d+)*\s+)', '', re.sub(r'\s+', ' ', s).strip())).strip().lower()
toc = [s for s in body.iter(W+'sdt') if 'PAGEREF' in ''.join(s.itertext()) or any('PAGEREF' in (i.text or '') for i in s.iter(W+'instrText'))][0]
have = {b.get(W+'name') for b in body.iter(W+'bookmarkStart')}
entries = []
for p in toc.iter(W+'p'):
    ins = [i.text for i in p.iter(W+'instrText') if i.text and 'PAGEREF' in i.text]
    if not ins: continue
    name = re.search(r'PAGEREF (\S+)', ins[0]).group(1)
    # entry title = text before the page-number field result
    t_before = ''
    for el in p.iter():
        if el.tag == W+'instrText' and el.text and 'PAGEREF' in el.text: break
        if el.tag == W+'t': t_before += el.text or ''
        if el.tag == W+'tab': t_before += ' '
    entries.append((name, norm(t_before)))
heads = [p._p for p in d.paragraphs if p.style.name.startswith('Title')]
bid = max([int(b.get(W+'id')) for b in body.iter(W+'bookmarkStart')] + [0]) + 1
hi = 0; added = 0; missing = []
for name, title in entries:
    if name in have: continue
    k = hi
    while k < len(heads) and norm(ptext(heads[k])) != title and not norm(ptext(heads[k])).startswith(title[:30]): k += 1
    if k == len(heads): missing.append(title); continue
    p = heads[k]; hi = k + 1
    bs = etree.Element(W+'bookmarkStart'); bs.set(W+'id', str(bid)); bs.set(W+'name', name)
    be = etree.Element(W+'bookmarkEnd'); be.set(W+'id', str(bid)); bid += 1
    ppr = p.find(W+'pPr'); (ppr.addnext(bs) if ppr is not None else p.insert(0, bs)); p.append(be); added += 1
print('TOC bookmarks added:', added, '| not matched:', missing)
# one blank line (12 pt) before and after every title and subtitle (Albert, 21 Dec 2026)
from docx.shared import Pt
for s in d.styles:
    if s.type == 1 and s.name.startswith('Title '):
        s.paragraph_format.space_before = Pt(12); s.paragraph_format.space_after = Pt(12)
        s.paragraph_format.keep_with_next = True
for p in d.paragraphs:
    if p.style.name.startswith('Title '):
        p.paragraph_format.space_before = None; p.paragraph_format.space_after = None
d.save(OUT); print('saved', OUT)
