import json, re, sys, html, urllib.parse
import os as _os; sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from guides_data import GUIDES

ROOT = sys.argv[1] if len(sys.argv) > 1 else _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', 'public')
SITE = 'https://sheket-9a9a.web.app'
import datetime as _dt; _d = _dt.date.today(); DATE_ISO, DATE_HE = _d.isoformat(), _d.strftime('%d.%m.%Y')
tpl = open(f'{ROOT}/guides/eilat-packing-list/index.html', encoding='utf-8').read()
style = re.search(r'<style>.*?</style>', tpl, re.S).group(0)
head_fonts = re.search(r'<link rel="preconnect".*?rel="stylesheet">', tpl).group(0)
header = re.search(r'<header>.*?</header>', tpl, re.S).group(0)
footer = re.search(r'<footer>.*?</footer>', tpl, re.S).group(0)
e = html.escape

SHARE_CSS = '.wa{display:flex;align-items:center;justify-content:center;gap:8px;border:2px solid var(--g);color:var(--g);text-decoration:none;font-weight:700;border-radius:16px;padding:12px;margin:-12px 0 28px}'

def share_block(title, url):
    txt = f'מצאתי מדריך שימושי: {title} 🧳\n{url}'
    href = 'https://wa.me/?text=' + urllib.parse.quote(txt)
    return (f'<a class="wa" href="{e(href)}" target="_blank" rel="noopener">'
            '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="M8.6 13.5l6.8 4M15.4 6.5l-6.8 4"/></svg>'
            'שלחו את המדריך לחברים לטיול</a>')

def all_guides():
    """existing (from guides index) + new, as (slug,title,desc)"""
    idx = open(f'{ROOT}/guides/index.html', encoding='utf-8').read()
    out = []
    for m in re.finditer(r'<li><a href="/guides/([^/]+)/">([^<]+)</a> – ([^<]+)</li>', idx):
        out.append((m.group(1), html.unescape(m.group(2)), html.unescape(m.group(3))))
    have = {s for s, _, _ in out}
    for g in GUIDES:
        if g['slug'] not in have:
            out.append((g['slug'], g['title'], g['desc']))
    return out

def page(g, related):
    url = f"{SITE}/guides/{g['slug']}/"
    ld = [
        {"@context": "https://schema.org", "@type": "Article", "headline": g['h1'], "description": g['desc'], "inLanguage": "he", "url": url,
         "image": f"{SITE}/og.png", "dateModified": DATE_ISO, "author": {"@type": "Organization", "name": "Sheket"},
         "publisher": {"@type": "Organization", "name": "Sheket", "logo": {"@type": "ImageObject", "url": f"{SITE}/icon-512.png"}}},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Sheket", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": "מדריכי אריזה", "item": f"{SITE}/guides/"},
            {"@type": "ListItem", "position": 3, "name": g['h1'], "item": url}]},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in g['faq']]}]
    secs = ''.join(f'<h2>{e(h)}</h2><ul>' + ''.join(f'<li>{e(i)}</li>' for i in items) + '</ul>' for h, items in g['sections'])
    faq = '<h2>שאלות ותשובות</h2>' + ''.join(f'<h3>{e(q)}</h3><p>{e(a)}</p>' for q, a in g['faq'])
    rel = ''.join(f'<li><a href="/guides/{s}/">{e(t)}</a></li>' for s, t, _ in related)
    return f'''<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(g['title'])} | Sheket – שקט</title>
<meta name="description" content="{e(g['desc'])}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#2B8A3E">
<link rel="icon" href="/icon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:type" content="article"><meta property="og:site_name" content="Sheket – שקט">
<meta property="og:title" content="{e(g['h1'])}"><meta property="og:description" content="{e(g['desc'])}">
<meta property="og:image" content="{SITE}/og.png"><meta property="og:url" content="{url}"><meta property="og:locale" content="he_IL">
<meta name="twitter:card" content="summary_large_image">
{head_fonts}
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
{style}
</head>
<body>
{header}
<main>
<nav class="bc" aria-label="פירורי לחם"><a href="/">Sheket</a> › <a href="/guides/">מדריכי אריזה</a> › {e(g['h1'])}</nav>
<article>
<h1>{e(g['h1'])}</h1>
<p class="short"><b>בקצרה:</b> {e(g['short'])}</p>
<p class="upd">עודכן לאחרונה: {DATE_HE} · נכתב על ידי צוות Sheket</p>
<p class="lead">{e(g['lead'])}</p>
<a class="cta" href="/">בנו רשימה אישית בחינם<span>לפי היעד, מזג האוויר והנוסעים – 3 דקות ב&thinsp;5 צעדים</span></a>
{secs}{faq}
<div class="tip"><b>טיפ:</b> {e(g['tip'])}</div>
<a class="cta" href="/">לרשימת האריזה שלכם<span>Sheket מחשב כמויות לכל נוסע, בחינם</span></a>
</article>
<div class="rel"><h2>עוד מדריכים</h2><ul>{rel}</ul></div>
</main>
{footer}
<script src="/stats.js" defer></script>
</body>
</html>
'''

def llms_full_entry(g):
    url = f"{SITE}/guides/{g['slug']}/"
    s = f"\n## {g['title']}\nURL: {url}\nבקצרה: {g['short']}\n{g['lead']}\n"
    for h, items in g['sections']:
        s += f"### {h}\n" + ''.join(f"- {i}\n" for i in items)
    s += ''.join(f"**{q}** {a}\n" for q, a in g['faq'])
    return s

if __name__ == '__main__':
    import os
    guides = all_guides()
    new = [g for g in GUIDES if not os.path.exists(f"{ROOT}/guides/{g['slug']}/index.html")]
    for g in new:
        others = [x for x in guides if x[0] != g['slug']]
        newer = [x for x in others if x[0] in {n['slug'] for n in GUIDES}]
        related = (newer[:2] + [x for x in others if x not in newer][:3])
        os.makedirs(f"{ROOT}/guides/{g['slug']}", exist_ok=True)
        open(f"{ROOT}/guides/{g['slug']}/index.html", 'w', encoding='utf-8').write(page(g, related))
    # share button + css on every guide page (idempotent)
    for slug, title, _ in guides:
        p = f"{ROOT}/guides/{slug}/index.html"
        s = open(p, encoding='utf-8').read()
        if 'class="wa"' not in s:
            s = s.replace('</style>', SHARE_CSS + '</style>', 1)
            marker = '<a class="cta" href="/">לרשימת האריזה שלכם'
            assert s.count(marker) == 1, slug
            s = s.replace(marker, share_block(title, f"{SITE}/guides/{slug}/") + '\n' + marker)
            open(p, 'w', encoding='utf-8').write(s)
    # guides index list
    p = f"{ROOT}/guides/index.html"; s = open(p, encoding='utf-8').read()
    for g in new:
        li = f'<li><a href="/guides/{g["slug"]}/">{e(g["title"])}</a> – {e(g["desc"])}</li>'
        s = s.replace('</li></ul><div class="tip">', '</li>' + li + '</ul><div class="tip">', 1)
    s = re.sub(r'עודכן לאחרונה: [\d.]+', f'עודכן לאחרונה: {DATE_HE}', s)
    open(p, 'w', encoding='utf-8').write(s)
    # sitemap
    p = f"{ROOT}/sitemap.xml"; s = open(p, encoding='utf-8').read()
    for g in new:
        u = f"{SITE}/guides/{g['slug']}/"
        if u not in s:
            s = s.replace(f'  <url><loc>{SITE}/about/</loc>', f'  <url><loc>{u}</loc><lastmod>{DATE_ISO}</lastmod><changefreq>monthly</changefreq><priority>0.7</priority></url>\n  <url><loc>{SITE}/about/</loc>', 1)
    s = s.replace(f'<loc>{SITE}/guides/</loc><lastmod>2026-12-01', f'<loc>{SITE}/guides/</loc><lastmod>{DATE_ISO}')
    open(p, 'w', encoding='utf-8').write(s)
    # llms.txt + llms-full.txt
    p = f"{ROOT}/llms.txt"; s = open(p, encoding='utf-8').read().rstrip('\n') + '\n'
    for g in new:
        s += f"- [{g['title']}]({SITE}/guides/{g['slug']}/): {g['desc']}\n"
    open(p, 'w', encoding='utf-8').write(s)
    p = f"{ROOT}/llms-full.txt"; s = open(p, encoding='utf-8').read().rstrip('\n') + '\n'
    for g in new:
        s += llms_full_entry(g)
    open(p, 'w', encoding='utf-8').write(s)
    print('new pages:', [g['slug'] for g in new], 'total guides:', len(guides))
