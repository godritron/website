# Search-engine and sharing files of godritron.com, generated: run it after a change of the pages or the texts below.
#   python tools/seo.py
# Writes: favicon.ico, assets/icon-{180,192,512}.png, site.webmanifest, robots.txt, sitemap.xml, llms.txt, 404.html, CNAME, .nojekyll,
# assets/og-*.jpg (1200x630 sharing pictures), and the <!-- seo --> block in the <head> of the three pages
# (hreflang, Open Graph, Twitter card, JSON-LD). The language of a page is chosen by ?lang=en|hu (assets/site.js);
# site.js also writes the canonical address: the page itself, with ?lang=hu for the Hungarian one.
import json, os, re, datetime
from PIL import Image, ImageDraw, ImageFont, ImageFilter

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL = 'https://godritron.com'
TODAY = datetime.date.today().isoformat()
EMAIL = 'godritron+info@gmail.com'
FONT = r'C:\Windows\Fonts\segoeuib.ttf'
FONT_R = r'C:\Windows\Fonts\segoeui.ttf'

PAGES = [
  dict(path='/', file='index.html', img=['bim-draw/img/en-main.jpg', 'takepro3d/img/en-3d.jpg'], og='assets/og-godritron.jpg', name='Godritron',
       title={'en': 'Godritron – design software for building and making', 'hu': 'Godritron – tervezőprogramok építéshez és alkotáshoz'},
       desc={'en': 'Godritron makes design programs that run in the browser and on the desktop: BIM Draw, the building information modeler with its plug-in editors, TakePro3D for quantity take-off, the IFC Viewer and the Virtual Tour editor.',
             'hu': 'A Godritron böngészőben és asztali gépen futó tervezőprogramokat készít: a BIM Draw épületinformációs modellezőt a beépülő szerkesztőivel, a TakePro3D mennyiségfelmérőt, az IFC-nézőt és a virtuálistúra-szerkesztőt.'},
       og_sub={'en': 'Design software for building and making', 'hu': ''}),
  dict(path='/bim-draw/', file='bim-draw/index.html', img='bim-draw/img/en-main.jpg', og='assets/og-bim-draw.jpg', name='BIM Draw', app='/bim-draw/app/',
       title={'en': 'BIM Draw – building information modeling in the browser', 'hu': 'BIM Draw – épületinformációs modellezés a böngészőben'},
       desc={'en': 'BIM Draw: plans, sections, elevations, 3D, sheets, schedules, cost and thermal checks in the browser, with four plug-in editors (Parametric 3D, Carpenter, Mesh modeler, 2D CAD) and AI control over MCP.',
             'hu': 'BIM Draw: alaprajzok, metszetek, homlokzatok, 3D, tervlapok, kimutatások, költségbecslés és hőtechnika a böngészőben, négy beépülő szerkesztővel (Parametrikus 3D, Ácsműhely, Hálómodellező, 2D CAD) és MCP-n át AI-vezérléssel.'},
       og_sub={'en': 'Building information modeling in the browser'},
       category='DesignApplication', features=['Floor plans, sections and elevations from one model', '3D view and sheets', 'Schedules, cost estimate and thermal check', 'IFC import and export', 'Plug-in editors: Parametric 3D, Carpenter, Mesh modeler, 2D CAD', 'AI control through MCP and a REST API']),
  dict(path='/takepro3d/', file='takepro3d/index.html', img='takepro3d/img/en-split.jpg', og='assets/og-takepro3d.jpg', name='TakePro3D', app='/takepro3d/app/',
       title={'en': 'TakePro3D – quantity take-off from images, PDF and DXF plans', 'hu': 'TakePro3D – mennyiségfelmérés kép, PDF és DXF tervekről'},
       desc={'en': 'TakePro3D: measure lengths, areas and volumes on image, PDF and DXF plans, see them in 3D, sum them across surveys and export to IFC4, XLSX and HTML. Runs in the browser, controllable by AI over MCP.',
             'hu': 'TakePro3D: hosszak, felületek és térfogatok mérése kép, PDF és DXF terveken, 3D-ben ellenőrizve, felmérésenként összegezve, IFC4, XLSX és HTML kimenettel. Böngészőben fut, MCP-n át AI is vezérelheti.'},
       og_sub={'en': 'Quantity take-off on image, PDF and DXF plans'},
       category='BusinessApplication', features=['Lengths, strip areas, areas, volumes and wall volumes', 'Image, PDF and DXF plans with scale', 'Subtractions such as windows from walls, net in 3D', 'Surveys and summarizers', 'IFC4, XLSX and HTML export', 'AI control through MCP and a REST API']),
  dict(path='/ifc-viewer/', file='ifc-viewer/index.html', img='ifc-viewer/img/en-main.jpg', og='assets/og-ifc-viewer.jpg', name='IFC Viewer', app='/ifc-viewer/app/',
       title={'en': 'IFC Viewer – IFC models in the browser: 3D, plan and section', 'hu': 'IFC néző – IFC-modellek a böngészőben: 3D, alaprajz és metszet'},
       desc={'en': 'IFC Viewer: open IFC models in the browser and see them in 3D, plan and section; search, measure, quantity collectors and properties. The model never leaves your computer.',
             'hu': 'IFC néző: IFC-modellek megnyitása a böngészőben, 3D-ben, alaprajzban és metszetben; keresés, mérés, mennyiség-gyűjtők és tulajdonságok. A modell nem hagyja el a gépedet.'},
       og_sub={'en': 'IFC models in the browser: 3D, plan and section'},
       category='DesignApplication', features=['IFC and .frag files, several at once', '3D, 2D plan and 2D vertical section with movable planes', 'Free clipping planes', 'Spatial tree, categories and search', 'Measurements: dimensions, lengths, areas', 'Quantity collectors from IFC quantities or the geometry', 'Attributes, property sets and quantities']),
  dict(path='/virtual-tour/', file='virtual-tour/index.html', img='virtual-tour/img/en-tour.jpg', og='assets/og-virtual-tour.jpg', name='Virtual Tour', app='/virtual-tour/app/',
       title={'en': 'Virtual Tour – virtual tours from 360° photos', 'hu': 'Virtuális túra – túrák 360°-os fotókból'},
       desc={'en': 'Virtual Tour: build virtual tours from 360° photos on floor plans, link them into walkways, and publish them on any web host. Editor and viewer in the browser.',
             'hu': 'Virtuális túra: túrák 360°-os fotókból alaprajzokon, átjárókkal összekötve, bármilyen webtárhelyre feltölthetően. Szerkesztő és megjelenítő a böngészőben.'},
       og_sub={'en': 'Virtual tours from 360° photos'},
       category='MultimediaApplication', features=['360° photos: JPG, PNG, WebP, AVIF, HDR, EXR and Insta360 .insp', 'Grids and floor plans in 3D', 'Links between the spheres, north and direction', 'Blur brush', 'Tour viewer with compass map and plan', 'Export as a zip that runs on any web host']),
]

def p(*a): return os.path.join(SITE, *a)
def write(rel, text):
    with open(p(rel), 'w', encoding='utf-8', newline='\n') as f: f.write(text)

# ---------------------------------------------------------------- the icon (the same drawing as assets/logo.svg)
def logo(size):
    S = 1024; k = S / 64
    g = Image.new('RGB', (S, S))
    px = g.load()
    a, b = (0x63, 0x66, 0xf1), (0x17, 0x69, 0xaa)
    for y in range(S):
        for x in range(0, S):
            t = (x + y) / (2 * S)
            px[x, y] = tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))
    m = Image.new('L', (S, S), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, S - 1, S - 1], radius=14 * k, fill=255)
    im = Image.new('RGBA', (S, S), (0, 0, 0, 0)); im.paste(g, (0, 0), m)
    d = ImageDraw.Draw(im); w = round(3.5 * k)
    P = lambda *pts: [(x * k, y * k) for x, y in pts]
    d.polygon(P((32, 12), (50, 22), (50, 42), (32, 52), (14, 42), (14, 22)), outline='white', width=w)
    inner = Image.new('RGBA', (S, S), (0, 0, 0, 0)); di = ImageDraw.Draw(inner)
    di.line(P((14, 22), (32, 32), (50, 22)), fill='white', width=w, joint='curve'); di.line(P((32, 32), (32, 52)), fill='white', width=w)
    inner.putalpha(inner.getchannel('A').point(lambda v: v * 3 // 4))
    im = Image.alpha_composite(im, inner)
    return im.resize((size, size), Image.LANCZOS)

big = logo(512)
big.save(p('assets', 'icon-512.png'))
logo(192).save(p('assets', 'icon-192.png'))
# the touch icon gets no transparent corners (iOS rounds it itself)
t = Image.new('RGB', (180, 180), (0x63, 0x66, 0xf1)); l180 = logo(180); t.paste(l180, (0, 0), l180); t.save(p('assets', 'icon-180.png'))
big.save(p('favicon.ico'), sizes=[(16, 16), (32, 32), (48, 48)])

# ---------------------------------------------------------------- the sharing pictures (1200 x 630)
def og(page):
    W, H = 1200, 630
    im = Image.new('RGB', (W, H), (15, 23, 42))
    imgs = page['img'] if isinstance(page['img'], list) else [page['img']]
    for i, src in enumerate(imgs):   # several pictures side by side, each showing its left part
        shot = Image.open(p(src)).convert('RGB'); w = W // len(imgs)
        sh = H; sw = round(shot.width * H / shot.height)
        im.paste(shot.resize((sw, sh), Image.LANCZOS).crop((0, 0, w, H)) if len(imgs) > 1 else shot.resize((W, round(shot.height * W / shot.width)), Image.LANCZOS).crop((0, 0, W, H)), (i * w, 0))
    band = Image.new('RGBA', (W, 210), (15, 23, 42, 236))
    im = im.convert('RGBA'); im.alpha_composite(band, (0, H - 210))
    d = ImageDraw.Draw(im)
    ic = logo(110); im.alpha_composite(ic, (56, H - 160))
    d.text((190, H - 170), page['name'], font=ImageFont.truetype(FONT, 64), fill='white')
    d.text((192, H - 88), page['og_sub']['en'], font=ImageFont.truetype(FONT_R, 34), fill=(203, 213, 225))
    d.text((W - 56, H - 40), 'godritron.com', font=ImageFont.truetype(FONT_R, 24), fill=(148, 163, 184), anchor='rs')
    im.convert('RGB').save(p(page['og']), quality=86, optimize=True)
for pg in PAGES: og(pg)

# ---------------------------------------------------------------- the files of the site
write('site.webmanifest', json.dumps({
    'name': 'Godritron', 'short_name': 'Godritron', 'start_url': '/', 'display': 'browser', 'background_color': '#ffffff', 'theme_color': '#4f46e5',
    'icons': [{'src': '/assets/icon-192.png', 'sizes': '192x192', 'type': 'image/png'}, {'src': '/assets/icon-512.png', 'sizes': '512x512', 'type': 'image/png'}]}, indent=2) + '\n')
write('robots.txt', f'''# godritron.com
User-agent: *
Allow: /
# the embedded diagram is part of the BIM Draw page
Disallow: /bim-draw/diagram.html
# the assets of the web apps (the apps themselves stay reachable)
Disallow: /bim-draw/app/assets/
Disallow: /takepro3d/app/assets/
Disallow: /ifc-viewer/app/wasm/

Sitemap: {URL}/sitemap.xml
''')
def alt(path):
    return ''.join(f'\n    <xhtml:link rel="alternate" hreflang="{h}" href="{URL}{path}{q}"/>' for h, q in (('en', ''), ('hu', '?lang=hu'), ('x-default', '')))
urls = []
for pg in PAGES:
    for q, pr in (('', '1.0' if pg['path'] == '/' else '0.9'), ('?lang=hu', '0.8')):
        urls.append(f'''  <url>
    <loc>{URL}{pg['path']}{q}</loc>
    <lastmod>{TODAY}</lastmod>
    <priority>{pr}</priority>{alt(pg['path'])}
    <image:image><image:loc>{URL}/{pg['og']}</image:loc></image:image>
  </url>''')
for pg in PAGES:
    if pg.get('app'): urls.append(f'  <url>\n    <loc>{URL}{pg["app"]}</loc>\n    <lastmod>{TODAY}</lastmod>\n    <priority>0.6</priority>\n  </url>')
write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n' + '\n'.join(urls) + '\n</urlset>\n')
write('llms.txt', f'''# Godritron

> Godritron makes design programs that run in the browser and on the desktop. The projects stay on the user's computer. BIM Draw and TakePro3D can be controlled by AI assistants through a local bridge program (MCP and a REST API).

## Programs

- [BIM Draw]({URL}/bim-draw/): {PAGES[1]['desc']['en']} Open it: {URL}/bim-draw/app/
- [TakePro3D]({URL}/takepro3d/): {PAGES[2]['desc']['en']} Open it: {URL}/takepro3d/app/
- [IFC Viewer]({URL}/ifc-viewer/): {PAGES[3]['desc']['en']} Open it: {URL}/ifc-viewer/app/ (sample model: {URL}/ifc-viewer/sample-house.ifc)
- [Virtual Tour]({URL}/virtual-tour/): {PAGES[4]['desc']['en']} Open it: {URL}/virtual-tour/app/ (sample tour: {URL}/virtual-tour/app/#/tour?tour=../demo/tour.json)

## AI control

- BIM Draw: download the bridge in the app (settings → remote control), `npm install`, `node bridge.mjs serve`; MCP: `claude mcp add bim-draw -- node bridge.mjs mcp`. Details: {URL}/bim-draw/#ai
- TakePro3D: download the bridge in the app (API window), `npm install`, `node cli.mjs`; MCP: `claude mcp add takepro3d -- node mcp-stdio.mjs`. Details: {URL}/takepro3d/#ai

## Contact

- Szeged, Hungary · {EMAIL}
- Hungarian pages: add ?lang=hu to any address.
''')
write('CNAME', 'godritron.com\n')
write('.nojekyll', '')
write('404.html', f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page not found – Godritron</title>
<meta name="title-en" content="Page not found – Godritron">
<meta name="title-hu" content="Az oldal nem található – Godritron">
<meta name="robots" content="noindex">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/assets/logo.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/site.css">
<script src="/assets/site.js"></script>
</head>
<body>
<header class="top"><div class="wrap">
  <a class="brand" href="/"><img src="/assets/logo.svg" alt="" width="30" height="30">Godritron</a>
  <div class="lang"><button data-set="en">EN</button><button data-set="hu">HU</button></div>
</div></header>
<main class="wrap hero" style="min-height:50vh">
  <h1><span data-l="en">This page is not here</span><span data-l="hu">Ez az oldal nincs meg</span></h1>
  <p class="lead"><span data-l="en">The address may have changed. The programs:</span><span data-l="hu">Lehet, hogy megváltozott a cím. A programok:</span></p>
  <div class="actions"><a class="btn" href="/bim-draw/">BIM Draw</a> <a class="btn ghost" href="/takepro3d/">TakePro3D</a> <a class="btn ghost" href="/ifc-viewer/">IFC Viewer</a> <a class="btn ghost" href="/virtual-tour/">Virtual Tour</a> <a class="btn ghost" href="/">godritron.com</a></div>
</main>
<footer><div class="wrap">© 2026 Godritron · <a href="mailto:{EMAIL}">{EMAIL}</a></div></footer>
</body>
</html>
''')

# ---------------------------------------------------------------- the <head> of the pages
ORG = {'@type': 'Organization', '@id': URL + '/#org', 'name': 'Godritron', 'url': URL + '/', 'logo': URL + '/assets/icon-512.png', 'email': EMAIL,
       'address': {'@type': 'PostalAddress', 'addressLocality': 'Szeged', 'addressCountry': 'HU'}}
def esc(s): return s.replace('&', '&amp;').replace('"', '&quot;').replace('<', '&lt;')
for pg in PAGES:
    u = URL + pg['path']
    if pg['path'] == '/':
        ld = [ORG, {'@type': 'WebSite', '@id': URL + '/#site', 'url': URL + '/', 'name': 'Godritron', 'inLanguage': ['en', 'hu'], 'publisher': {'@id': URL + '/#org'}}]
    else:
        ld = [{'@type': 'SoftwareApplication', 'name': pg['name'], 'url': u, 'installUrl': URL + pg['app'], 'applicationCategory': pg['category'],
               'operatingSystem': 'Web browser, Windows', 'description': pg['desc']['en'], 'featureList': pg['features'], 'inLanguage': ['en', 'hu'],
               'image': URL + '/' + pg['og'], 'screenshot': URL + '/' + pg['img'], 'publisher': ORG},
              {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Godritron', 'item': URL + '/'},
                                                              {'@type': 'ListItem', 'position': 2, 'name': pg['name'], 'item': u}]}]
    up = '../' if pg['path'] != '/' else ''
    head = f'''<!-- seo: generated by tools/seo.py -->
<meta name="description-en" content="{esc(pg['desc']['en'])}">
<meta name="description-hu" content="{esc(pg['desc']['hu'])}">
<link rel="alternate" hreflang="en" href="{u}">
<link rel="alternate" hreflang="hu" href="{u}?lang=hu">
<link rel="alternate" hreflang="x-default" href="{u}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="author" content="Godritron">
<meta name="theme-color" content="#4f46e5">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="apple-touch-icon" href="/assets/icon-180.png">
<link rel="manifest" href="/site.webmanifest">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Godritron">
<meta property="og:url" content="{u}">
<meta property="og:title" content="{esc(pg['title']['en'])}">
<meta property="og:description" content="{esc(pg['desc']['en'])}">
<meta property="og:image" content="{URL}/{pg['og']}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{esc(pg['title']['en'])}">
<meta property="og:locale" content="en_US">
<meta property="og:locale:alternate" content="hu_HU">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(pg['title']['en'])}">
<meta name="twitter:description" content="{esc(pg['desc']['en'])}">
<meta name="twitter:image" content="{URL}/{pg['og']}">
<script type="application/ld+json">{json.dumps({'@context': 'https://schema.org', '@graph': ld}, ensure_ascii=False)}</script>
<!-- /seo -->
'''
    f = p(pg['file']); s = open(f, encoding='utf-8').read()
    s = re.sub(r'<!-- seo: generated.*?<!-- /seo -->\n', '', s, flags=re.S)
    s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{esc(pg["desc"]["en"])}">', s)
    s = s.replace('<link rel="stylesheet"', head + '<link rel="stylesheet"', 1)
    open(f, 'w', encoding='utf-8', newline='').write(s)
print('ok:', ', '.join(pg['file'] for pg in PAGES))
