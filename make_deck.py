"""Create a tiny, self-contained five-page PDF deck using only Python stdlib."""
from pathlib import Path

W, H = 960, 540
slides = [
    ("ShiftRelay", "Leave the shift. Not the loose ends.", "A voice-first handover assistant for small teams", "01  /  THE IDEA"),
    ("A fragile moment", "The last five minutes of a shift carry a lot.", "A supplier promise. A stock gap. A noisy fridge.\nOne rushed note can hide several different follow-ups.", "02  /  THE PROBLEM"),
    ("One note → a clear handover", "Capture naturally. See what carries over.", "Speak or type  →  review suggested actions  →  pass on a simple plan\n\nEach suggestion shows a category, a suggested owner, and a due window.", "03  /  THE EXPERIENCE"),
    ("People stay in control", "No action is saved without an explicit review.", "Inspect the note and every suggested follow-up.\nConfirm to save locally. Copy or share a tidy summary.\nEnglish + தமிழ் interface.", "04  /  THE TRUST BOUNDARY"),
    ("A working prototype, honestly scoped", "Local deterministic demo. No Gemini API connected.", "Next: connect Gemini for structured extraction, show uncertainty and source context,\nand keep the same human review and confirmation step.\n\nShiftRelay  ·  A calmer change of shift", "05  /  NEXT")
]
def esc(s): return s.replace('\\','\\\\').replace('(','\\(').replace(')','\\)')
def rgb(c): return ' '.join(f'{v:.3f}' for v in c)
def content(slide):
    title, sub, body, kicker = slide
    c=[]
    def rect(x,y,w,h,color): c.append(f'{rgb(color)} rg {x} {y} {w} {h} re f')
    def txt(x,y,size,s,color=(.10,.25,.22),font='F1'):
        c.append(f'{rgb(color)} rg BT /{font} {size} Tf {x} {y} Td ({esc(s)}) Tj ET')
    rect(0,0,W,H,(.965,.973,.953));rect(0,0,15,H,(.08,.34,.28));rect(680,0,280,H,(.90,.94,.90))
    txt(64,490,11,kicker,(.38,.52,.45),'F2')
    txt(64,390,41,title,(.10,.25,.22),'F2')
    txt(64,335,22,sub,(.31,.48,.39),'F1')
    yy=258
    for para in body.split('\n'):
        if not para: yy-=16;continue
        txt(64,yy,15,para,(.34,.43,.39)); yy-=27
    # abstract relay mark and three connected handoff nodes
    rect(731,319,125,125,(.86,.92,.86))
    txt(766,356,54,'S',(0.08,.34,.27),'F2')
    txt(827,400,21,'+',(.83,.45,.27),'F2')
    c.append(f'{rgb((.55,.68,.57))} RG 714 279 m 864 279 l S')
    for x in (724,790,856):
        c.append(f'{rgb((.35,.57,.43))} rg {x} 272 14 14 re f')
    txt(714,230,10,'CAPTURE     REVIEW      RELAY',(.39,.51,.44),'F2')
    txt(64,38,10,'SHIFTRELAY  /  PRODUCT CONCEPT',( .47,.56,.50),'F2')
    txt(886,38,10,kicker[:2],(.47,.56,.50),'F2')
    return '\n'.join(c).encode('latin-1','replace')

objs=[]
def add(v): objs.append(v);return len(objs)
font1=add(b'<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>')
font2=add(b'<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold >>')
pages=[]
for s in slides:
    stream=content(s)
    sid=add(b'<< /Length '+str(len(stream)).encode()+b' >>\nstream\n'+stream+b'\nendstream')
    pid=add(f'<< /Type /Page /Parent 0 0 R /MediaBox [0 0 {W} {H}] /Resources << /Font << /F1 {font1} 0 R /F2 {font2} 0 R >> >> /Contents {sid} 0 R >>'.encode())
    pages.append(pid)
# page tree object is created and page parent references are patched
kids=' '.join(f'{p} 0 R' for p in pages)
rootpages=add(f'<< /Type /Pages /Kids [{kids}] /Count {len(pages)} >>'.encode())
for p in pages: objs[p-1]=objs[p-1].replace(b'/Parent 0 0 R',f'/Parent {rootpages} 0 R'.encode())
root=add(f'<< /Type /Catalog /Pages {rootpages} 0 R >>'.encode())
pdf=bytearray(b'%PDF-1.4\n%\xe2\xe3\xcf\xd3\n'); offsets=[0]
for i,o in enumerate(objs,1):
    offsets.append(len(pdf));pdf.extend(f'{i} 0 obj\n'.encode()+o+b'\nendobj\n')
xref=len(pdf);pdf.extend(f'xref\n0 {len(objs)+1}\n0000000000 65535 f \n'.encode())
for off in offsets[1:]: pdf.extend(f'{off:010d} 00000 n \n'.encode())
pdf.extend(f'trailer\n<< /Size {len(objs)+1} /Root {root} 0 R >>\nstartxref\n{xref}\n%%EOF\n'.encode())
Path(__file__).with_name('ShiftRelay_Deck.pdf').write_bytes(pdf)
