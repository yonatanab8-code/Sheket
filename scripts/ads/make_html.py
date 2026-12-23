"""Sheket ad template (1080x1350).

Standing layout (his preferences): agency credit "יונתן עבאדי" written vertically
at top-left (bold enough to survive 4K upscaling); headline (or thought bubble)
top-right; slogan bottom-right; bottom-left: logo + "Sheket" + product definition
"רשימת אריזה חכמה", with a small packshot (the app on a phone) next to the logo.
No quotation marks or niqqud in the copy unless he asks.

Usage: python3 make_html.py spec.json   -> writes <out>.html next to each output
and prints "<html> <out>" lines for render.js.
spec item: {"bg": "bg/1.png", "out": "out/x.jpg", "slogan": "...",
            "headline": "..." (optional),
            "bubble": {"text": "...", "top": 90, "right": 120, "width": 620,
                       "tail_x": 560, "tail_y": 420} (optional),
            "credit_dark": true  (optional, for light backgrounds),
            "packshot": "packshot.png" (optional; phone screen image)}
Needs Heebo.ttf next to this file (Google Fonts, OFL)."""
import base64, html, json, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
FONT = HERE / 'Heebo.ttf'
CREDIT = 'יונתן עבאדי'
ICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><rect width="512" height="512" rx="112" fill="#2B8A3E"/>'
        '<path d="M200 150v-30a20 20 0 0 1 20-20h72a20 20 0 0 1 20 20v30" fill="none" stroke="#fff" stroke-width="26" stroke-linecap="round"/>'
        '<rect x="118" y="150" width="276" height="270" rx="44" fill="#fff"/>'
        '<path d="M190 290l45 45 92-100" fill="none" stroke="#2B8A3E" stroke-width="34" stroke-linecap="round" stroke-linejoin="round"/>'
        '<circle cx="392" cy="150" r="46" fill="#D6336C"/></svg>')
W, H = 1080, 1350


def data_uri(path):
    p = pathlib.Path(path)
    mime = 'png' if p.suffix.lower() == '.png' else 'jpeg'
    return f'data:image/{mime};base64,' + base64.b64encode(p.read_bytes()).decode()


def bubble_html(b):
    top, right, width = b.get('top', 90), b.get('right', 110), b.get('width', 640)
    tx, ty = b.get('tail_x', 560), b.get('tail_y', 420)
    bx = W - right - width * 0.55
    by = top + b.get('height_est', 230)
    dots = ''
    for i, r in enumerate((26, 18, 11)):
        f = (i + 1) / 4
        x, y = bx + (tx - bx) * f, by + (ty - by) * f
        dots += f'<i style="left:{x - r:.0f}px;top:{y - r:.0f}px;width:{2 * r}px;height:{2 * r}px"></i>'
    return (f'<div class="bubble" style="top:{top}px;right:{right}px;width:{width}px">{html.escape(b["text"])}</div>'
            f'<div class="dots">{dots}</div>')


def page(spec):
    headline = spec.get('headline', '')
    head = f'<h1>{html.escape(headline)}</h1>' if headline else ''
    bub = bubble_html(spec['bubble']) if spec.get('bubble') else ''
    pack = (f'<div class="phone"><img src="{data_uri(spec["packshot"])}"></div>' if spec.get('packshot') else '')
    return f'''<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><style>
@font-face{{font-family:H;src:url("file://{FONT}");font-weight:100 900}}
*{{margin:0;box-sizing:border-box}}
body{{width:{W}px;height:{H}px;overflow:hidden;font-family:H;position:relative;background:#111}}
.bg{{position:absolute;inset:0;background:url({data_uri(spec['bg'])}) center/cover}}
.st{{position:absolute;left:0;right:0;top:0;height:460px;background:linear-gradient(rgba(0,0,0,.5),rgba(0,0,0,0))}}
.sb{{position:absolute;left:0;right:0;bottom:0;height:400px;background:linear-gradient(rgba(0,0,0,0),rgba(0,0,0,.78))}}
h1{{position:absolute;top:84px;right:80px;left:150px;color:#fff;font-weight:900;font-size:104px;line-height:1.02;letter-spacing:-1.5px;text-shadow:0 4px 28px rgba(0,0,0,.5);text-wrap:balance}}
.bubble{{position:absolute;background:#fff;color:#1d1d1d;font-weight:800;font-size:66px;line-height:1.12;padding:40px 52px;border-radius:120px/90px;text-align:center;text-wrap:balance;box-shadow:0 10px 40px rgba(0,0,0,.28)}}
.dots i{{position:absolute;background:#fff;border-radius:50%;box-shadow:0 6px 20px rgba(0,0,0,.25)}}
.credit{{position:absolute;top:56px;left:30px;writing-mode:vertical-rl;transform:rotate(180deg);color:#fff;font-weight:700;font-size:30px;letter-spacing:4px;text-shadow:0 1px 8px rgba(0,0,0,.75)}}
.credit.dark{{color:#1d1d1d;text-shadow:0 0 6px rgba(255,255,255,.6)}}
.slogan{{position:absolute;right:60px;bottom:64px;color:#fff;font-weight:800;font-size:60px;line-height:1.05;text-shadow:0 3px 16px rgba(0,0,0,.5)}}
.slogan span{{display:block;height:8px;background:#D6336C;border-radius:4px;margin-top:12px;width:60%}}
.brand{{position:absolute;left:44px;bottom:54px;display:flex;align-items:flex-end;gap:16px;direction:ltr}}
.brand .logo{{display:flex;align-items:center;gap:14px;padding-bottom:6px}}
.brand svg{{width:84px;height:84px;filter:drop-shadow(0 4px 14px rgba(0,0,0,.45))}}
.brand b{{display:block;color:#fff;font-weight:800;font-size:42px;line-height:1}}
.brand em{{display:block;font-style:normal;color:#DDF2E1;font-weight:600;font-size:24px;margin-top:6px;direction:rtl;text-align:left}}
.phone{{width:88px;height:178px;border-radius:18px;background:#111;padding:5px;box-shadow:0 8px 24px rgba(0,0,0,.55),0 0 0 2px rgba(255,255,255,.25)}}
.phone img{{width:100%;height:100%;object-fit:cover;object-position:top;border-radius:13px;display:block}}
</style></head><body><div class="bg"></div>{'<div class="st"></div>' if headline else ''}<div class="sb"></div>{head}{bub}
<div class="credit{' dark' if spec.get('credit_dark') else ''}">{CREDIT}</div>
<div class="slogan">{html.escape(spec['slogan'])}<span></span></div>
<div class="brand">{pack}<div class="logo">{ICON}<div><b>Sheket</b><em>רשימת אריזה חכמה</em></div></div></div></body></html>'''


if __name__ == '__main__':
    for s in json.load(open(sys.argv[1])):
        f = pathlib.Path(s['out']).with_suffix('.html').resolve()
        f.write_text(page(s), encoding='utf-8')
        print(f, pathlib.Path(s['out']).resolve())
