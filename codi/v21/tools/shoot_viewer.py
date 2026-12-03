#!/usr/bin/env python3
"""Fa una captura de la pàgina de models (tools/viewer/models.html) per revisar-los."""
import functools, http.server, os, shutil, sys, threading
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TMP = os.path.join(ROOT, 'build', 'viewer')
THREE = os.path.join(ROOT, 'tools', 'test_deps', 'node_modules', 'three')
CDN = 'https://cdn.jsdelivr.net/npm/three@0.160.0/'
shutil.rmtree(TMP, ignore_errors=True)
os.makedirs(TMP)
shutil.copy(os.path.join(ROOT, 'tools', 'viewer', 'models.html'), os.path.join(TMP, 'index.html'))
shutil.copytree(os.path.join(ROOT, 'dist', 'models'), os.path.join(TMP, 'models'))
h = functools.partial(http.server.SimpleHTTPRequestHandler, directory=TMP)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Q, directory=TMP))
threading.Thread(target=srv.serve_forever, daemon=True).start()
q = sys.argv[1] if len(sys.argv) > 1 else 'hd'
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'])
    pg = b.new_page(viewport={'width': 1400, 'height': 900})
    errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.on('console', lambda m: m.type == 'error' and 'ERR_FAILED' not in m.text and errs.append(m.text))
    pg.route(CDN + '**', lambda r: r.fulfill(path=os.path.join(THREE, r.request.url[len(CDN):]), content_type='application/javascript'))
    pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/index.html')
    if q == 'mobil':
        pg.click('[data-q=mobil]')
    pg.wait_for_function("document.getElementById('status').textContent.includes('models')", timeout=120000)
    pg.screenshot(path=os.path.join(ROOT, 'build', f'viewer_{q}.png'), full_page=True)
    print(pg.inner_text('#status'), '| errors:', errs[:3])
    b.close()
