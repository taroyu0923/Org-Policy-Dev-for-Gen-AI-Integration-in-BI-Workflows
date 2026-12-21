"""Write correct page numbers into the cached table of contents of a .docx.

Renders the file with LibreOffice (real fonts must be installed), finds the page of each
heading in the PDF and replaces the cached PAGEREF numbers in the TOC. Usage:
  python thesis/update_toc_pages.py in.docx out.docx
"""
import re, subprocess, sys, tempfile, zipfile, os, shutil
src, dst = sys.argv[1:3]
tmp = tempfile.mkdtemp()
shutil.copy(src, os.path.join(tmp, 'in.docx'))
subprocess.run(['soffice', '--headless', '--convert-to', 'pdf', '--outdir', tmp, os.path.join(tmp, 'in.docx')], capture_output=True, timeout=600)
pdf = os.path.join(tmp, 'in.pdf')
N = int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', pdf], capture_output=True, text=True).stdout).group(1))
pages = [re.sub(r'\s+', ' ', subprocess.run(['pdftotext', '-f', str(i), '-l', str(i), pdf, '-'], capture_output=True, text=True).stdout) for i in range(1, N + 1)]
z = zipfile.ZipFile(src); x = z.read('word/document.xml').decode('utf-8')
s = [m for m in re.finditer(r'<w:sdt>.*?</w:sdt>', x, re.S) if 'PAGEREF' in m.group(0)][0].group(0)
toc_page = [i for i, p in enumerate(pages) if 'Table of contents' in p][0]
txt = lambda p: ''.join(re.findall(r'<w:t[^>]*>([^<]*)</w:t>', p))
def setnum(p, n):
    a = p.rfind('w:fldCharType="separate"'); b = p.find('w:fldCharType="end"', a); first = [True]
    def f(m):
        if first[0]: first[0] = False; return m.group(1) + str(n) + '</w:t>'
        return m.group(1) + '</w:t>'
    return p[:a] + re.sub(r'(<w:t[^>]*>)[^<]*</w:t>', f, p[a:b]) + p[b:]
out = s; last = toc_page + 1; missing = []; n = 0
for p in re.findall(r'<w:p[ >].*?</w:p>', s, re.S):
    if 'PAGEREF' not in p: continue
    a = p.rfind('w:fldCharType="separate"'); title = txt(p[:a])
    m = re.match(r'^(\d+(?:\.\d+)*)?(.*)$', title.strip()); no, name = m.group(1) or '', re.sub(r'\s+', ' ', m.group(2).strip())
    found = None
    for i in range(last, N):
        if (no and re.search(r'(^|\s)' + re.escape(no) + r'\s+' + re.escape(name[:18]), pages[i])) or (not no and name[:25] in pages[i]):
            found = i + 1; break
    if not found: missing.append(title); continue
    last = found - 1; out = out.replace(p, setnum(p, found), 1); n += 1
zo = zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED)
for it in z.infolist():
    zo.writestr(it, x.replace(s, out).encode('utf-8') if it.filename == 'word/document.xml' else z.read(it.filename))
zo.close()
print(f'{N} pages; {n} TOC entries updated; not found: {missing}')
