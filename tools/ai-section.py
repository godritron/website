# The "AI control" section of the landing pages (bim-draw, takepro3d), English and Hungarian: the bridge diagram, the four steps, what the AI can do.
# Run it after a change of the texts below: python tools/ai-section.py   (it replaces the <section id="ai"> of both pages)
import re, sys
import os
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APPS = {
  'bim-draw': dict(app='BIM Draw', bridge='bim-bridge', file='bridge.mjs', port=7788,
     app_sub={'en': ['in the browser or', 'the desktop app'], 'hu': ['böngészőben vagy', 'asztali alkalmazásként']},
     app_more={'en': '+ the four plug-in editors', 'hu': '+ a négy beépülő szerkesztő'},
     mcp_extra={'en': '', 'hu': ''}),
  'takepro3d': dict(app='TakePro3D', bridge='takepro3d bridge', file='cli.mjs', port=7421,
     app_sub={'en': ['in the browser or', 'the desktop app'], 'hu': ['böngészőben vagy', 'asztali alkalmazásként']},
     app_more={'en': 'all 44 commands', 'hu': 'mind a 44 parancs'},
     mcp_extra={'en': ' or HTTP', 'hu': ' vagy HTTP'}),
}
T = {
 'en': dict(ai='AI assistant', ai_sub=['Claude Desktop, Claude Code', 'or any MCP client'], sc='Scripts, programs', sc_sub='curl, Python, Excel …',
            br_sub=['Node.js program', 'on your own computer', 'downloaded from the app'], key='asks for its key',
            mcp='MCP (stdio{x})', mcp2='tools ↔ results', rest='REST API', rest2='HTTP + key', ws='WebSocket', ws2='the app connects out, with the key',
            local='Everything runs on your computer: the bridge listens only on 127.0.0.1, nothing is sent to a server.',
            aria='The AI client talks MCP to the bridge on your computer; the app connects to the bridge over WebSocket.'),
 'hu': dict(ai='AI-asszisztens', ai_sub=['Claude Desktop, Claude Code', 'vagy bármely MCP-kliens'], sc='Szkriptek, programok', sc_sub='curl, Python, Excel …',
            br_sub=['Node.js program', 'a saját gépeden', 'az appból letöltve'], key='kulcsot kér',
            mcp='MCP (stdio{x})', mcp2='eszközök ↔ eredmények', rest='REST-API', rest2='HTTP + kulcs', ws='WebSocket', ws2='az app csatlakozik ki, kulccsal',
            local='Minden a gépeden fut: a híd csak a 127.0.0.1 címen hallgat, semmi nem megy szerverre.',
            aria='Az AI-kliens MCP-n beszél a gépeden futó híddal; az app WebSocketen csatlakozik a hídhoz.'),
}
def svg(k, L):
    a, t = APPS[k], T[L]
    o = [f'<svg class="flow" data-l="{L}" viewBox="0 0 1100 360" role="img" aria-label="{t["aria"]}">',
         '<defs><marker id="fa-%s" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="currentColor"/></marker></defs>' % L]
    def box(x, y, w, h, cls, title, lines, extra=''):
        o.append(f'<g class="fb {cls}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12"/>')
        cx = x + w / 2
        o.append(f'<text x="{cx}" y="{y + 34}" class="ft">{title}</text>')
        for i, l in enumerate(lines):
            o.append(f'<text x="{cx}" y="{y + 60 + i * 20}" class="fs">{l}</text>')
        if extra: o.append(f'<text x="{cx}" y="{y + h - 16}" class="fk">{extra}</text>')
        o.append('</g>')
    box(10, 30, 240, 130, 'ai', t['ai'], t['ai_sub'])
    box(10, 210, 240, 100, 'sc', t['sc'], [t['sc_sub']])
    box(430, 30, 240, 280, 'br', a['bridge'], [a['file']] + t['br_sub'] + ['127.0.0.1:%d' % a['port']], '🔑 ' + t['key'])
    box(850, 80, 240, 180, 'app', a['app'], a['app_sub'][L], a['app_more'][L])
    def arrow(x1, y1, x2, y2, l1, l2):
        o.append(f'<path class="fl" d="M{x1} {y1} L{x2} {y2}" marker-start="url(#fa-{L})" marker-end="url(#fa-{L})"/>')
        mx = (x1 + x2) / 2
        o.append(f'<text x="{mx}" y="{y1 - 12}" class="fa">{l1}</text><text x="{mx}" y="{y1 + 24}" class="fs">{l2}</text>')
    arrow(256, 95, 424, 95, t['mcp'].format(x=a['mcp_extra'][L]), t['mcp2'])
    arrow(256, 260, 424, 260, t['rest'], t['rest2'])
    arrow(676, 170, 844, 170, t['ws'], '')
    o.append(f'<text x="760" y="196" class="fs"><tspan x="760">{t["ws2"].split(", ")[0]},</tspan><tspan x="760" dy="18">{t["ws2"].split(", ")[1]}</tspan></text>')
    o.append(f'<text x="550" y="345" class="fs">{t["local"]}</text></svg>')
    return ''.join(o)
# ---------------------------------------------------------------- the whole AI section
STEPS = {
 'bim-draw': {
  'en': dict(h='Let an AI assistant draw with you', p='BIM Draw can be controlled by AI assistants through a small bridge program that runs on your computer. The AI client talks to the bridge over the Model Context Protocol (MCP), scripts over a REST API; the app itself connects to the bridge, so it works in the browser too.',
     steps=[('Download the bridge', 'In BIM Draw: the “AI control” button of the top bar → Download the bridge (zip). Needs Node.js 18+. It is always the version that belongs to the app.', ''),
            ('Start it', 'In its folder. It keeps running and prints the key and a link that opens BIM Draw connected. With Claude Code you can skip this: Claude starts it.', 'npm install\nnode bridge.mjs serve'),
            ('Connect', '“AI control” → Connect. BIM Draw gets the key from the running bridge by itself, and the dot of the button turns green. If the browser asks whether the page may reach the local network, allow it.', ''),
            ('Add it to the AI client', 'The MCP server starts the bridge by itself if it is not running.', 'claude mcp add bim-draw --\n  node bridge.mjs mcp')],
     key=('Where is the key (token)? The bridge makes it at its first start and keeps it in ', '%USERPROFILE%\\.bim-bridge-token', ' (Windows) or ', '~/.bim-bridge-token', ' (macOS, Linux); ', 'node bridge.mjs token', ' prints it with the link.'),
     can='What the AI can do', items=['read the model: elements, levels, materials, schedules', 'draw and change walls, slabs, roofs, stairs, openings, columns, beams, rooms', 'switch views, set the camera, take screenshots', 'open the plug-in editors and use their tools', 'undo and redo every step']),
  'hu': dict(h='Rajzoljon veled egy AI-asszisztens', p='A BIM Draw-t AI-asszisztensek vezérelhetik egy kis híd-programon keresztül, amely a saját gépeden fut. Az AI-kliens a Model Context Protocolon (MCP), a szkriptek REST-API-n beszélnek a híddal; az app maga csatlakozik a hídhoz, így böngészőben is működik.',
     steps=[('Töltsd le a hidat', 'A BIM Draw-ban: a felső sáv „AI-vezérlés” gombja → A bridge letöltése (zip). Node.js 18+ kell hozzá. Mindig az apphoz tartozó változat.', ''),
            ('Indítsd el', 'A mappájában. Futva marad, és kiírja a kulcsot és egy linket, amely a BIM Draw-t kapcsolódva nyitja meg. A Claude Code-dal ez kimaradhat: a Claude maga indítja.', 'npm install\nnode bridge.mjs serve'),
            ('Kapcsolódj', '„AI-vezérlés” → Kapcsolódás. A BIM Draw magától elkéri a kulcsot a futó bridge-től, és a gomb pontja zöld lesz. Ha a böngésző megkérdezi, hogy az oldal elérheti-e a helyi hálózatot, engedélyezd.', ''),
            ('Add hozzá az AI-klienshez', 'Az MCP-szerver magától elindítja a hidat, ha még nem fut.', 'claude mcp add bim-draw --\n  node bridge.mjs mcp')],
     key=('Hol a kulcs (token)? A bridge az első indításkor készíti el, és itt tartja: ', '%USERPROFILE%\\.bim-bridge-token', ' (Windows), illetve ', '~/.bim-bridge-token', ' (macOS, Linux); a ', 'node bridge.mjs token', ' a linkkel együtt kiírja.'),
     can='Mit tud az AI', items=['olvassa a modellt: elemek, szintek, anyagok, kimutatások', 'falakat, födémeket, tetőket, lépcsőket, nyílásokat, oszlopokat, gerendákat, helyiségeket rajzol és módosít', 'nézetet vált, kamerát állít, képet készít', 'megnyitja a beépülő szerkesztőket és használja az eszközeiket', 'minden lépés visszavonható']),
 },
 'takepro3d': {
  'en': dict(h='Let an AI assistant do the counting', p='Every function of TakePro3D is available to AI assistants through a small bridge program that runs on your computer. The AI client talks to the bridge over the Model Context Protocol (MCP), scripts over a REST API; the app itself connects to the bridge, so it works in the browser too.',
     steps=[('Download the bridge', 'In TakePro3D: the “AI control” button of the top bar → Download bridge (zip). Needs Node.js 18+ and nothing else. It is always the version that belongs to the app.', ''),
            ('Start it', 'In its folder. It keeps running and prints the token and a link that opens TakePro3D connected. With Claude Code you can skip this: Claude starts it.', 'node cli.mjs'),
            ('Connect', '“AI control” → Connect. TakePro3D gets the token from the running bridge by itself, and the dot of the button turns green. If the browser asks whether the page may reach the local network, allow it.', ''),
            ('Add it to the AI client', 'MCP over stdio, or over HTTP at the bridge’s /mcp address.', 'claude mcp add takepro3d --\n  node mcp-stdio.mjs')],
     key=('Where is the token? The bridge makes it at its first start and keeps it in ', '%USERPROFILE%\\.takepro3d\\api-token', ' (Windows) or ', '~/.takepro3d/api-token', ' (macOS, Linux); ', 'node cli.mjs token', ' prints it with the link.'),
     can='What the AI can do', items=['import image, PDF and DXF plans, scale them, read their points and lines', 'draw and change elements, subtractions, slopes and offsets', 'make surveys and summarizers, switch the net calculation', 'switch views, take screenshots', 'save the project, export IFC4, XLSX and HTML']),
  'hu': dict(h='Számoljon helyetted egy AI-asszisztens', p='A TakePro3D minden funkciója elérhető AI-asszisztensek számára egy kis híd-programon keresztül, amely a saját gépeden fut. Az AI-kliens a Model Context Protocolon (MCP), a szkriptek REST-API-n beszélnek a híddal; az app maga csatlakozik a hídhoz, így böngészőben is működik.',
     steps=[('Töltsd le a hidat', 'A TakePro3D-ben: a felső sáv „AI-vezérlés” gombja → Híd letöltése (zip). Node.js 18+ kell hozzá, más nem. Mindig az apphoz tartozó változat.', ''),
            ('Indítsd el', 'A mappájában. Futva marad, és kiírja a tokent és egy linket, amely a TakePro3D-t kapcsolódva nyitja meg. A Claude Code-dal ez kimaradhat: a Claude maga indítja.', 'node cli.mjs'),
            ('Kapcsolódj', '„AI-vezérlés” → Kapcsolódás. A TakePro3D magától elkéri a tokent a futó bridge-től, és a gomb pontja zöld lesz. Ha a böngésző megkérdezi, hogy az oldal elérheti-e a helyi hálózatot, engedélyezd.', ''),
            ('Add hozzá az AI-klienshez', 'MCP stdio-n, vagy HTTP-n a híd /mcp címén.', 'claude mcp add takepro3d --\n  node mcp-stdio.mjs')],
     key=('Hol a token? A bridge az első indításkor készíti el, és itt tartja: ', '%USERPROFILE%\\.takepro3d\\api-token', ' (Windows), illetve ', '~/.takepro3d/api-token', ' (macOS, Linux); a ', 'node cli.mjs token', ' a linkkel együtt kiírja.'),
     can='Mit tud az AI', items=['kép, PDF és DXF terveket tölt be, méretarányt ad, kiolvassa a pontjaikat és vonalaikat', 'elemeket, kivonásokat, dőléseket és eltolásokat rajzol és módosít', 'felméréseket és összegzőket készít, váltja a nettó számítást', 'nézetet vált, képet készít', 'menti a projektet, IFC4, XLSX és HTML kimenetet készít']),
 },
}
import html
for k in APPS:
    f = os.path.join(SITE, k, 'index.html')
    s = open(f, encoding='utf-8').read()
    i = s.index('<section id="ai" class="wrap">'); j = s.index('</section>', i) + len('</section>')
    def lang(L):
        d = STEPS[k][L]
        cards = ''.join(f'<div class="card step"><span class="num">{n + 1}</span><h3>{html.escape(a)}</h3><p>{html.escape(b)}</p>' + (f'<pre>{html.escape(c)}</pre>' if c else '') + '</div>' for n, (a, b, c) in enumerate(d['steps']))
        items = ''.join(f'<li>{html.escape(x)}</li>' for x in d['items'])
        keyhelp = ''.join(html.escape(x) if n % 2 == 0 else f'<code>{html.escape(x)}</code>' for n, x in enumerate(d['key']))
        return (f'<div data-l="{L}"><h2>{html.escape(d["h"])}</h2><p class="lead">{html.escape(d["p"])}</p>'
                f'<figure class="flowfig">{svg(k, L).replace(f" data-l=\"{L}\"", "")}</figure>'
                f'<div class="grid g4">{cards}</div><p class="keyhelp">{keyhelp}</p><h3 style="margin-top:28px">{html.escape(d["can"])}</h3><ul class="can">{items}</ul></div>')
    sec = ('<section id="ai" class="wrap">\n    <span class="tag"><span data-l="en">AI control</span><span data-l="hu">AI-vezérlés</span></span>\n    '
           + lang('en') + '\n    ' + lang('hu') + '\n  </section>')
    s = s[:i] + sec + s[j:]
    open(f, 'w', encoding='utf-8', newline='').write(s)
    print(k, 'section ok')
