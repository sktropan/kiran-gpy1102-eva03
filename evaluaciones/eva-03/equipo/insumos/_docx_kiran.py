"""Utilidades de estilo Kiran para python-docx (mismo sistema que el guion de Giannina):
Times New Roman 12, títulos navy con línea inferior, tablas con encabezado navy, ámbar como acento."""
import re
from docx import Document
from docx.shared import Pt, Cm, RGBColor, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

NAVY = RGBColor(0x10, 0x26, 0x3D); AMBER = RGBColor(0xE5, 0x9A, 0x24); AMBER_INK = RGBColor(0x8A, 0x52, 0x08)
GRAY = RGBColor(0x55, 0x55, 0x55); CAP = RGBColor(0x44, 0x44, 0x44)
TNR = 'Times New Roman'

def _font(run, name=TNR, size=12, bold=None, italic=None, color=None):
    run.font.name = name; run.font.size = Pt(size)
    rpr = run._element.get_or_add_rPr(); rf = rpr.find(qn('w:rFonts'))
    if rf is None: rf = OxmlElement('w:rFonts'); rpr.insert(0, rf)
    for a in ('w:ascii', 'w:hAnsi', 'w:cs', 'w:eastAsia'): rf.set(qn(a), name)
    if bold is not None: run.bold = bold
    if italic is not None: run.italic = italic
    if color is not None: run.font.color.rgb = color

def _shade_run(run, fill='F3E2C0'):
    rpr = run._element.get_or_add_rPr(); shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear'); shd.set(qn('w:color'), 'auto'); shd.set(qn('w:fill'), fill); rpr.append(shd)

def _pbdr(p, side, sz, color, space=6):
    ppr = p._p.get_or_add_pPr(); b = ppr.find(qn('w:pBdr'))
    if b is None: b = OxmlElement('w:pBdr'); ppr.append(b)
    e = OxmlElement(f'w:{side}'); e.set(qn('w:val'), 'single'); e.set(qn('w:sz'), str(sz)); e.set(qn('w:space'), str(space)); e.set(qn('w:color'), color); b.append(e)

def _cell_shade(cell, fill):
    tcpr = cell._tc.get_or_add_tcPr(); shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear'); shd.set(qn('w:color'), 'auto'); shd.set(qn('w:fill'), fill); tcpr.append(shd)

MARK = re.compile(r'(\[(?:PENDIENTE|POR CONFIRMAR|BORRADOR|PROPUESTA)[^\]]*\])')
BOLD = re.compile(r'(\*\*[^*]+\*\*)')

def add_rich(p, text, size=12, color=None, bold=False, italic=False):
    """Texto con **negrita** y marcadores [PENDIENTE ...]/[POR CONFIRMAR ...]/[BORRADOR ...] en ámbar."""
    text = text.replace('`', '')
    for chunk in MARK.split(text):
        if not chunk: continue
        if MARK.fullmatch(chunk):
            r = p.add_run(chunk); _font(r, 'Arial', size - 2, True, False, AMBER_INK); _shade_run(r); continue
        for part in BOLD.split(chunk):
            if not part: continue
            b = part.startswith('**') and part.endswith('**')
            r = p.add_run(part[2:-2] if b else part); _font(r, TNR, size, bold or b, italic, color)
    return p

class Doc:
    def __init__(self, header_text):
        self.d = Document(); self.tn = 0; self.fn = 0
        st = self.d.styles['Normal']; st.font.name = TNR; st.font.size = Pt(12)
        st.element.rPr.rFonts.set(qn('w:eastAsia'), TNR)
        s = self.d.sections[0]
        s.page_width, s.page_height = Emu(7560310), Emu(10692130)
        for m in ('left_margin', 'right_margin', 'top_margin', 'bottom_margin'): setattr(s, m, Cm(2.5))
        s.different_first_page_header_footer = True
        hp = s.header.paragraphs[0]; r = hp.add_run(header_text); _font(r, TNR, 9, color=GRAY)
        fp = s.footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = fp.add_run('Kiran · '); _font(r, TNR, 9, color=GRAY)
        r = fp.add_run(); _font(r, TNR, 9, color=NAVY)
        for t, txt in (('begin', None), (None, 'PAGE'), ('end', None)):
            if t:
                e = OxmlElement('w:fldChar'); e.set(qn('w:fldCharType'), t); r._r.append(e)
            else:
                e = OxmlElement('w:instrText'); e.set(qn('xml:space'), 'preserve'); e.text = txt; r._r.append(e)

    def _p(self, align=None, before=0, after=6, line=1.5, indent=None):
        p = self.d.add_paragraph(); pf = p.paragraph_format
        pf.space_before = Pt(before); pf.space_after = Pt(after); pf.line_spacing = line
        if align: p.alignment = align
        if indent is not None: pf.left_indent = Cm(indent)
        return p

    def bar(self, fill, h=6):
        t = self.d.add_table(rows=1, cols=1); t.alignment = WD_TABLE_ALIGNMENT.CENTER
        c = t.cell(0, 0); _cell_shade(c, fill); c.paragraphs[0].paragraph_format.space_after = Pt(0)
        r = c.paragraphs[0].add_run(' '); r.font.size = Pt(h)

    def cover(self, logo, label, title, sub1, sub2, team, owner_line):
        self.bar('10263D', 10); self._p(after=2); self.bar('E59A24', 3)
        for _ in range(2): self._p(after=0)
        p = self._p(WD_ALIGN_PARAGRAPH.CENTER, after=4); p.add_run().add_picture(str(logo), width=Cm(3.2))
        p = self._p(WD_ALIGN_PARAGRAPH.CENTER, after=0); r = p.add_run('KIRAN'); _font(r, 'Arial', 28, True, color=NAVY)
        p = self._p(WD_ALIGN_PARAGRAPH.CENTER, after=14); r = p.add_run('Visibilidad que mantiene la energía activa.'); _font(r, TNR, 13, False, True, NAVY)
        p = self._p(WD_ALIGN_PARAGRAPH.CENTER, after=2); r = p.add_run(label); _font(r, 'Arial', 11, True, color=AMBER)
        p = self._p(WD_ALIGN_PARAGRAPH.CENTER, after=4); r = p.add_run(title); _font(r, TNR, 16, True, color=NAVY)
        p = self._p(WD_ALIGN_PARAGRAPH.CENTER, after=4); r = p.add_run(sub1); _font(r, TNR, 11, color=GRAY)
        p = self._p(WD_ALIGN_PARAGRAPH.CENTER, after=12); add_rich(p, sub2, 12, NAVY)
        self.table(['Equipo', 'Rol en el piloto'], team, caption=None, widths=(7, 8))
        self._p(after=10)
        for line in ('GPY1102 Gestión de Proyectos de Software  ·  Docente: Juan Bautista Sáez Fernández',
                     'Duoc UC · Sede Puente Alto · jornada vespertina · Sección: 001-V'):
            p = self._p(WD_ALIGN_PARAGRAPH.CENTER, after=0); r = p.add_run(line); _font(r, TNR, 10, color=GRAY)
        p = self._p(WD_ALIGN_PARAGRAPH.CENTER, before=8); r = p.add_run(owner_line); _font(r, TNR, 10, False, True, GRAY)
        self.pagebreak()

    def pagebreak(self):
        self.d.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

    def h1(self, text):
        p = self._p(before=14, after=8, line=1.15); _pbdr(p, 'bottom', 8, '10263D')
        r = p.add_run(text); _font(r, TNR, 13, True, False, NAVY); p.paragraph_format.keep_with_next = True

    def h2(self, text):
        p = self._p(before=10, after=4, line=1.15); add_rich(p, text, 12, NAVY, True); p.paragraph_format.keep_with_next = True

    def para(self, text, **kw):
        p = self._p(align=WD_ALIGN_PARAGRAPH.JUSTIFY); add_rich(p, text, 12, **kw); return p

    def quote(self, text, label=None):
        """Bloque con línea ámbar a la izquierda (como el guion de Giannina)."""
        p = self._p(indent=0.6, after=6); _pbdr(p, 'left', 18, 'E59A24', 10)
        if label:
            m = MARK.search(label)
            if m: add_rich(p, f'**{label[:m.start()].strip()}** {m.group(1)} ', 12)
            else: add_rich(p, f'**{label}** ', 12)
        add_rich(p, text, 12); return p

    def bullets(self, items):
        for it in items:
            p = self._p(indent=0.6, after=3, line=1.3); p.paragraph_format.first_line_indent = Cm(-0.45)
            add_rich(p, '•  ' + it, 12)

    def caption(self, text, kind='Tabla'):
        if kind == 'Tabla': self.tn += 1; n = self.tn
        else: self.fn += 1; n = self.fn
        p = self._p(WD_ALIGN_PARAGRAPH.CENTER, before=2, after=10, line=1.0)
        r = p.add_run(f'{kind} {n}. '); _font(r, TNR, 9, False, True, CAP)
        add_rich(p, text, 9, CAP, italic=True)

    def table(self, head, rows, caption='', widths=None, size=10):
        t = self.d.add_table(rows=1, cols=len(head)); t.style = 'Table Grid'; t.alignment = WD_TABLE_ALIGNMENT.CENTER
        for i, h in enumerate(head):
            c = t.rows[0].cells[i]; _cell_shade(c, '10263D'); p = c.paragraphs[0]
            r = p.add_run(h); _font(r, TNR, size, True, color=RGBColor(0xFF, 0xFF, 0xFF))
        for k, row in enumerate(rows):
            cells = t.add_row().cells
            for i, v in enumerate(row):
                p = cells[i].paragraphs[0]; p.paragraph_format.space_after = Pt(0); add_rich(p, str(v), size)
                if k % 2 == 1: _cell_shade(cells[i], 'F7F3EA')
        if widths:
            for row in t.rows:
                for i, w in enumerate(widths): row.cells[i].width = Cm(w)
        if caption is not None and caption != '': self.caption(caption)
        return t

    def figure(self, path, caption, width_cm=16):
        p = self._p(WD_ALIGN_PARAGRAPH.CENTER, before=4, after=2); p.add_run().add_picture(str(path), width=Cm(width_cm))
        self.caption(caption, 'Figura')

    def save(self, path): self.d.save(str(path))
