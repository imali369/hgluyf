"""بوستران A5 على ورقة A4 بالعرض: pip install pypdf ثم python3 two_up.py (بعد render.js)"""
import os
from pypdf import PdfReader, PdfWriter, Transformation
from pypdf.generic import DecodedStreamObject, NameObject
os.chdir(os.path.dirname(os.path.abspath(__file__)))
MM = 72 / 25.4; W, H = 297 * MM, 210 * MM
src = PdfReader("poster-a4.pdf").pages[0]
k = min(W / 2 / float(src.mediabox.width), H / float(src.mediabox.height))
out = PdfWriter(); page = out.add_blank_page(W, H)
for i in (0, 1):
    page.merge_transformed_page(src, Transformation().scale(k).translate(i * W / 2, 0))
# علامتا قص قصيرتان أعلى وأسفل المنتصف
t = DecodedStreamObject()
t.set_data(f"q 0.4 w 0.5 G {W/2:.2f} 0 m {W/2:.2f} {6*MM:.2f} l {W/2:.2f} {H:.2f} m {W/2:.2f} {H-6*MM:.2f} l S Q".encode())
marks = PdfWriter().add_blank_page(W, H); marks[NameObject("/Contents")] = t
page.merge_page(marks)
page.compress_content_streams()
out.write("poster-2-per-a4.pdf")
