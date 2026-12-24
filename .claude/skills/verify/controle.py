#!/usr/bin/env python3
"""Ouvre des pages sur ordinateur (1280 px) et téléphone (375 px), et signale erreurs et débordements.
Usage : controle.py URL [--clics "Swiper,Favoris"] [--sombre] [--sortie dossier]
Besoin : pip install playwright, et Google Chrome (ou « playwright install chromium »)."""
import argparse, os, re, sys, tempfile
from playwright.sync_api import sync_playwright

a = argparse.ArgumentParser()
a.add_argument('urls', nargs='+'); a.add_argument('--clics', default=''); a.add_argument('--sombre', action='store_true')
a.add_argument('--sortie', default=os.path.join(tempfile.gettempdir(), 'verify')); a = a.parse_args()
os.makedirs(a.sortie, exist_ok=True)
souci = False

def ouvrir(p):
    try: return p.chromium.launch(channel='chrome')
    except Exception: return p.chromium.launch()

with sync_playwright() as p:
    nav = ouvrir(p)
    for url in a.urls:
        for nom, larg, haut in (('ordi', 1280, 800), ('tel', 375, 812)):
            tel = nom == 'tel'
            # service worker coupé : sinon une ancienne version en cache peut s'afficher
            ctx = nav.new_context(viewport={'width': larg, 'height': haut}, is_mobile=tel, has_touch=tel, locale='fr-FR',
                                  timezone_id='Europe/Paris', service_workers='block', color_scheme='dark' if a.sombre else 'light')
            page, err = ctx.new_page(), []
            page.on('pageerror', lambda e: err.append(str(e)[:200]))
            page.on('console', lambda m: err.append(m.text[:200]) if m.type == 'error' and 'favicon.ico' not in str(m.location) else None)
            page.goto(url, wait_until='load', timeout=60000); page.wait_for_timeout(3000)
            for i, clic in enumerate([''] + [c.strip() for c in a.clics.split(',') if c.strip()]):
                if clic:
                    try: page.get_by_role('button', name=clic, exact=True).first.click(timeout=5000)
                    except Exception: err.append(f'bouton « {clic} » introuvable ou bloqué')
                    page.wait_for_timeout(1500)
                deborde = page.evaluate('document.documentElement.scrollWidth') - larg
                if deborde > 1: err.append(f'déborde de {deborde} px')
                img = os.path.join(a.sortie, re.sub(r'\W+', '-', f"{url.split('//')[-1]}-{nom}-{i}-{clic}").strip('-') + '.png')
                page.screenshot(path=img)
                print('KO' if err else 'OK', nom, page.url, clic, '|', ' ; '.join(err) or 'aucune erreur', '|', img)
                souci |= bool(err); err.clear()
            ctx.close()
    nav.close()
sys.exit(souci)
