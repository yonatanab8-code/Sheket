"""Sheket ad template (1080x1350): background photo + headline (or thought bubble)
+ vertical agency credit "יונתן ע." top-left + slogan bottom-right + logo with
"רשימת אריזה חכמה" bottom-left.

Usage: python3 make_html.py spec.json   -> writes <out>.html next to each output
and prints "<html> <out>" lines for render.js.
spec item: {"bg": "bg/1.png", "out": "out/x.jpg", "slogan": "...",
            "headline": "..." (optional),
            "bubble": {"text": "...", "top": 90, "right": 120, "width": 620,
                       "tail_x": 560, "tail_y": 420} (optional),
            "credit_dark": true  (optional, for light backgrounds)}
Needs Heebo.ttf next to this file (Google Fonts, OFL)."""
import base64, html, json, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
FONT = HERE / 'Heebo.ttf'
ICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><rect width="512" height="512" rx="112" fill="#2B8A3E"/>'
        '<path d="M200 150v-30a20 20 0 0 1 20-20h72a20 20 0 0 1 20 20v30" fill="none" stroke="#fff" stroke-width="26" stroke-linecap="round"/>'
        '<rect x="118" y="150" width="276" height="270" rx="44" fill="#fff"/>'
        '<path d="M190 290l45 45 92-100" fill="none" stroke="#2B8A3E" stroke-width="34" stroke-linecap="round" stroke-linejoin="round"/>'
        '<circle cx="392" cy="150" r="46" fill="#D6336C"/></svg>')
W, H = 1080, 1350


def bubble_html(b):
    top, right, width = b.get('top', 90), b.get('right', 110), b.get('width', 640)
    tx, ty = b.get('tail_x', 560), b.get('tail_y', 420)  # where the trail points (page coords)
    # three shrinking circles from the bubble's lower edge toward (tx, ty)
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
    bg = spec['bg']
    b64 = base64.b64encode(pathlib.Path(bg).read_bytes()).decode()
    mime = 'png' if bg.lower().endswith('png') else 'jpeg'
    headline = spec.get('headline', '')
    head = f'<h1>{html.escape(headline)}</h1>' if headline else ''
    bub = bubble_html(spec['bubble']) if spec.get('bubble') else ''
    return f'''<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><style>
@font-face{{font-family:H;src:url("file://{FONT}");font-weight:100 900}}
*{{margin:0;box-sizing:border-box}}
body{{width:{W}px;height:{H}px;overflow:hidden;font-family:H;position:relative;background:#111}}
.bg{{position:absolute;inset:0;background:url(data:image/{mime};base64,{b64}) center/cover}}
.st{{position:absolute;left:0;right:0;top:0;height:460px;background:linear-gradient(rgba(0,0,0,.5),rgba(0,0,0,0))}}
.sb{{position:absolute;left:0;right:0;bottom:0;height:380px;background:linear-gradient(rgba(0,0,0,0),rgba(0,0,0,.75))}}
h1{{position:absolute;top:84px;right:80px;left:130px;color:#fff;font-weight:900;font-size:104px;line-height:1.02;letter-spacing:-1.5px;text-shadow:0 4px 28px rgba(0,0,0,.5);text-wrap:balance}}
.bubble{{position:absolute;background:#fff;color:#1d1d1d;font-weight:800;font-size:66px;line-height:1.12;padding:40px 52px;border-radius:120px/90px;text-align:center;text-wrap:balance;box-shadow:0 10px 40px rgba(0,0,0,.28)}}
.dots i{{position:absolute;background:#fff;border-radius:50%;box-shadow:0 6px 20px rgba(0,0,0,.25)}}
.credit{{position:absolute;top:60px;left:34px;writing-mode:vertical-rl;transform:rotate(180deg);color:rgba(255,255,255,.9);font-weight:500;font-size:22px;letter-spacing:7px;text-shadow:0 1px 6px rgba(0,0,0,.7)}}
.credit.dark{{color:rgba(0,0,0,.62);text-shadow:none}}
.slogan{{position:absolute;right:64px;bottom:64px;color:#fff;font-weight:800;font-size:62px;line-height:1.05;text-shadow:0 3px 16px rgba(0,0,0,.5)}}
.slogan span{{display:block;height:8px;background:#D6336C;border-radius:4px;margin-top:12px;width:60%}}
.brand{{position:absolute;left:56px;bottom:58px;display:flex;align-items:center;gap:18px;direction:ltr}}
.brand svg{{width:92px;height:92px;filter:drop-shadow(0 4px 14px rgba(0,0,0,.45))}}
.brand b{{display:block;color:#fff;font-weight:800;font-size:46px;line-height:1}}
.brand em{{display:block;font-style:normal;color:#DDF2E1;font-weight:500;font-size:25px;margin-top:6px;direction:rtl;text-align:left}}
</style></head><body><div class="bg"></div>{'<div class="st"></div>' if headline else ''}<div class="sb"></div>{head}{bub}
<div class="credit{' dark' if spec.get('credit_dark') else ''}">יונתן ע.</div><div class="slogan">{html.escape(spec['slogan'])}<span></span></div>
<div class="brand">{ICON}<div><b>Sheket</b><em>רשימת אריזה חכמה</em></div></div></body></html>'''


if __name__ == '__main__':
    for s in json.load(open(sys.argv[1])):
        f = pathlib.Path(s['out']).with_suffix('.html').resolve()
        f.write_text(page(s), encoding='utf-8')
        print(f, pathlib.Path(s['out']).resolve())
