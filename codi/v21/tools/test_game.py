#!/usr/bin/env python3
"""Prova automàtica del joc (dist/) amb Chrome sense finestra.

Serveix dist/ en local, desvia el three.js del CDN cap a tools/test_deps/node_modules
(l'entorn de proves no té accés al CDN) i comprova, en ordinador i en mòbil:
  - el menú es carrega sense errors a la consola;
  - cada capítol (1-8) arrenca sense errors;
  - el quadern s'obre.
Desa captures a build/captures/.

Ús: python3 tools/test_game.py [hd|mobil|tots]
"""
import functools, http.server, os, sys, threading
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, 'dist')
THREE = os.path.join(ROOT, 'tools', 'test_deps', 'node_modules', 'three')
SHOTS = os.path.join(ROOT, 'build', 'captures')
CDN = 'https://cdn.jsdelivr.net/npm/three@0.160.0/'


def serve():
    h = functools.partial(http.server.SimpleHTTPRequestHandler, directory=DIST)
    h.log_message = lambda *a: None
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), h)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv.server_address[1]


def route_cdn(route):
    rel = route.request.url[len(CDN):]
    path = os.path.join(THREE, rel)
    if os.path.isfile(path):
        route.fulfill(path=path, content_type='application/javascript')
    else:
        route.abort()


def run(mode, port, browser):
    os.makedirs(SHOTS, exist_ok=True)
    mobile = mode == 'mobil'
    ctx = browser.new_context(viewport={'width': 844, 'height': 390} if mobile else {'width': 1280, 'height': 760},
                              has_touch=mobile, is_mobile=mobile, device_scale_factor=1)
    ctx.add_init_script(f"localStorage.setItem('granota-lite','{'1' if mobile else '0'}')")
    page = ctx.new_page()
    errors, fetched = [], []
    page.on('console', lambda m: m.type == 'error' and 'ERR_FAILED' not in m.text and errors.append(m.text))
    page.on('console', lambda m: m.type == 'error' and print('   consola:', m.text[:160]))
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.on('requestfinished', lambda r: '/models/' in r.url and fetched.append(r.url.split('/')[-2] + '/' + r.url.split('/')[-1]))
    page.route(CDN + '**', route_cdn)
    page.route('https://fonts.googleapis.com/**', lambda r: r.abort())
    page.goto(f'http://127.0.0.1:{port}/index.html')
    page.wait_for_function("!document.querySelector('#menuActions').disabled", timeout=60000)
    page.wait_for_timeout(1500)
    page.screenshot(path=os.path.join(SHOTS, f'{mode}_menu.png'))
    ok = True
    print(f'[{mode}] menú: models carregats a l\'inici = {len(fetched)}, errors = {len(errors)}')
    for ep in range(1, 9):
        before = len(errors)
        page.evaluate(f"document.querySelector('[data-ep=\"{ep}\"]').click()")
        page.wait_for_timeout(3500)
        page.screenshot(path=os.path.join(SHOTS, f'{mode}_cap{ep}.png'))
        new = errors[before:]
        ok &= not new
        print(f'[{mode}] capítol {ep}: {"OK" if not new else "ERRORS: " + " | ".join(new[:3])}')
    before = len(errors)
    page.keyboard.press('Escape')
    page.evaluate("document.querySelector('#openQ').click()")
    page.wait_for_function("!document.querySelector('#quadern').classList.contains('hidden')", timeout=60000)
    page.wait_for_timeout(2500)
    page.screenshot(path=os.path.join(SHOTS, f'{mode}_quadern.png'))
    new = errors[before:]
    ok &= not new
    print(f'[{mode}] quadern: {"OK" if not new else "ERRORS: " + " | ".join(new[:3])}')
    dirs = sorted(set(f.split('/')[0] for f in fetched))
    print(f'[{mode}] carpetes de models usades: {dirs} · models baixats: {len(fetched)}')
    ctx.close()
    return ok


if __name__ == '__main__':
    which = sys.argv[1] if len(sys.argv) > 1 else 'tots'
    port = serve()
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome',
                              args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'])
        res = [run(m, port, b) for m in (['hd', 'mobil'] if which == 'tots' else [which])]
        b.close()
    print('RESULTAT:', 'TOT OK' if all(res) else 'HI HA ERRORS')
    sys.exit(0 if all(res) else 1)
