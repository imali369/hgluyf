"""باركود واتساب للفحص المجاني: pip install segno pillow ثم python3 build.py"""
import os
from urllib.parse import quote
import segno
from PIL import Image, ImageDraw

os.chdir(os.path.dirname(os.path.abspath(__file__)))
PHONE = "966547616551"
# الرسالة قصيرة عمدًا: كل كلمة زيادة تكثّف الباركود وتصعّب مسحه
MSG = "السلام عليكم، أبي فحص واستشارة مجانًا لحصاني: تنفس، قلب، أعصاب، هيكل، أسنان، قوائم"
URL = f"https://wa.me/{PHONE}?text={quote(MSG)}"

if __name__ == "__main__":
    q = segno.make(URL, error="m", boost_error=False)
    q.save("barcode.png", border=4, scale=16)
    n = q.symbol_size(border=4)[0]
    DPI = 600; mm = DPI / 25.4
    W, H = round(210 * mm), round(297 * mm)

    def code(size_mm):
        k = round(size_mm * mm / n)  # بكسلات صحيحة لكل مربع حتى تبقى الحواف حادة
        return Image.open("barcode.png").convert("1").resize((n * k, n * k), Image.NEAREST)

    one = Image.new("1", (W, H), 1); c = code(170)
    one.paste(c, ((W - c.width) // 2, (H - c.height) // 2)); one.save("print-a4-single.pdf", resolution=DPI)

    sheet = Image.new("1", (W, H), 1); c = code(64); cw, ch = W / 3, H / 4
    for i in range(3):
        for j in range(4):
            sheet.paste(c, (round(i * cw + (cw - c.width) / 2), round(j * ch + (ch - c.height) / 2)))
    d = ImageDraw.Draw(sheet); t = round(2.5 * mm)
    for i in (1, 2):
        for j in (1, 2, 3):  # علامات قص صغيرة عند الزوايا فقط
            x, y = round(i * cw), round(j * ch)
            d.line((x - t, y, x + t, y), 0, 3); d.line((x, y - t, x, y + t), 0, 3)
    sheet.save("print-a4-12cards.pdf", resolution=DPI)
    print(q.designator, n, "modules; card module mm:", round(c.width / n / mm, 2))
