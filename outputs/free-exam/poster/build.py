"""البوستر: pip install segno ثم python3 build.py ثم node render.js
ظل الحصان: PhyloPic b302ceef-072c-471c-bc7d-164c428dd57a برخصة CC0"""
import base64, os, re
from urllib.parse import quote
import segno
os.chdir(os.path.dirname(os.path.abspath(__file__)))
URL = "https://wa.me/966547616551?text=" + quote("السلام عليكم، أبي موعد فحص لحصاني")
G, SAND, GOLD, MUTE = "#123A2C", "#F1E8D6", "#D9971E", "#4A6358"

q = segno.make(URL, error="m", boost_error=False)
qr = q.svg_inline(border=0, dark="#000", omitsize=True)

def b64(f): return base64.b64encode(open("fonts/" + f, "rb").read()).decode()
AR, LA = "U+0600-06FF,U+0750-077F,U+FB50-FDFF,U+FE70-FEFF,U+200C-200F", "U+0000-00FF"
def face(fam, w, f, r): return f"@font-face{{font-family:{fam};font-weight:{w};src:url(data:font/woff2;base64,{b64(f)});unicode-range:{r}}}"
F = "".join(face("Alex", w, f"alexandria-arabic-{w}-normal.woff2", AR) for w in (700, 800))
for w in (400, 600):
    for s, r in (("arabic", AR), ("latin", LA)): F += face("Plex", w, f"ibm-plex-sans-arabic-{s}-{w}-normal.woff2", r)

svg = open("horse.svg").read()
vb = [float(x) for x in re.search(r'viewBox="([^"]+)"', svg).group(1).split()]
paths = "".join(f'<path d="{d}"/>' for d in re.findall(r'<path[^>]*?\sd="([^"]+)"', svg, re.S))
tr = re.search(r'<g[^>]*transform="([^"]+)"', svg)
horse = f'<g transform="{tr.group(1)}">{paths}</g>' if tr else paths

# لوحة الفحص بالمليمتر
W, H, HW = 210, 130, 88
s = HW / vb[2]; HH = vb[3] * s; X0 = (W - HW) / 2; Y0 = (H - HH) / 2
UP, DN, LW = 23, H - 23, 50
COLS = (43, 105, 167)
PTS = [  # العنوان، التفاصيل، النقطة على الحصان، العمود، فوق؟
 ("الجهاز العصبي", "الاتزان وتناسق الحركة", .865, .085, 2, 1),
 ("الجهاز التنفسي", "الرئتان ومعدل التنفس", .53, .40, 1, 1),
 ("الجهاز الهيكلي", "الظهر والمفاصل والعضلات", .23, .33, 0, 1),
 ("الأسنان", "الزوايا الحادة والإطباق", .955, .265, 2, 0),
 ("القلب", "النبض وانتظام الضربات", .625, .51, 1, 0),
 ("القوائم", "الأوتار والحوافر والمشي", .155, .77, 0, 0),
]
g, lab = "", ""
for t, d, fx, fy, c, up in PTS:
    x, y, cx = X0 + fx * HW, Y0 + fy * HH, COLS[c]; sy = UP if up else DN
    a, b = cx - LW / 2, cx + LW / 2; ex = min(max(x, a), b)  # الخط يميل إلى طرف عنوانه بدل ما يلتصق بجاره
    g += f'<path d="M{x:.2f} {y:.2f}L{ex:.2f} {sy}M{a:.2f} {sy}H{b:.2f}"/>'
    pos = f"bottom:{H - sy}mm" if up else f"top:{sy}mm"
    lab += f'<div class="lb" style="left:{cx - LW/2}mm;{pos}"><b>{t}</b><span>{d}</span></div>'
dots = "".join(f'<circle cx="{X0+p[2]*HW:.2f}" cy="{Y0+p[3]*HH:.2f}" r="1.9"/>' for p in PTS)
panel = f'''<div class="panel"><svg viewBox="0 0 {W} {H}"><g fill="{SAND}" transform="translate({X0} {Y0}) scale({s}) translate({-vb[0]} {-vb[1]})">{horse}</g>
<g stroke="{GOLD}" stroke-width=".45" fill="none">{g}</g><g fill="{GOLD}" stroke="{G}" stroke-width=".8">{dots}</g></svg>{lab}</div>'''

css = F + f"""@page{{size:210mm 297mm;margin:0}}*{{box-sizing:border-box;margin:0}}
html{{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
body{{width:210mm;height:297mm;direction:rtl;font-family:Plex;color:{G};background:#fff;display:flex;flex-direction:column;overflow:hidden}}
header{{height:98mm;padding:13mm 16mm 0}}
.who{{font-size:14pt;line-height:1.4}}.who b{{font-weight:600}}.who span{{color:{MUTE};margin-right:3mm}}
h1{{font-family:Alex;font-weight:800;font-size:45pt;line-height:1.5;margin-top:2.5mm}}
.sub{{font-size:17pt;line-height:1.5;margin-top:1mm}}
.panel{{position:relative;width:210mm;height:{H}mm;background:{G};flex:none}}.panel svg{{position:absolute;inset:0;width:100%;height:100%}}
.lb{{position:absolute;width:{LW}mm;padding:1.6mm 0;text-align:center;color:#fff;white-space:nowrap}}
.lb b{{display:block;font-family:Alex;font-weight:700;font-size:14.5pt;line-height:1.5}}.lb span{{display:block;font-size:11.5pt;line-height:1.5;color:{SAND}}}
footer{{flex:1;display:flex;align-items:center;gap:12mm;padding:0 16mm}}
.qr{{width:51mm;height:51mm;flex:none}}.qr svg{{display:block;width:100%;height:100%}}
.cta{{font-family:Alex;font-weight:800;font-size:21pt;line-height:1.45}}
.nx{{font-size:14pt;line-height:1.5;margin-top:.5mm}}
.ph{{display:block;direction:ltr;text-align:right;font-weight:600;font-size:25pt;line-height:1.3;margin-top:2mm}}
.fee{{font-size:11.5pt;line-height:1.5;color:{MUTE};margin-top:2.5mm}}"""
open("poster.html", "w").write(f'''<!doctype html><html lang="ar" dir="rtl"><meta charset="utf-8"><title>فحص واستشارة مجانًا لحصانك</title><style>{css}</style><body>
<header><div class="who"><b>د. علي جاسم النجار</b> <span>طبيب بيطري للخيل الرياضية</span></div>
<h1>فحص واستشارة<br>مجانًا لحصانك</h1><p class="sub">لجميع الخيول، وخصوصًا الرياضية. أفحصه من أسنانه إلى حوافره،<br>وأقول لك بصراحة وش لقيت ووش يحتاج.</p></header>
{panel}<footer><div class="qr">{qr}</div><div><p class="cta">امسح وراسلني واتساب</p><p class="nx">ونحدّد موعد يناسبك</p><span class="ph">054 761 6551</span><p class="fee">المجاني هو الفحص والاستشارة. أي خدمة غيرها برسوم.</p></div></footer></body></html>''')
print(q.designator)
