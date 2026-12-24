#!/usr/bin/env python3
"""Genere les pages du site ALRYCK a partir de src.html (une adresse par page)."""
import os, re
src = open('src.html', encoding='utf-8').read()
PAGES = {
  '': 'Annuaire ALRYCK',
  'prestataires': 'Espace prestataire \u2013 ALRYCK',
  'notre-histoire': 'Notre histoire \u2013 ALRYCK',
  'blog': 'Blog \u2013 ALRYCK',
  'videos': 'Vid\u00e9os \u2013 ALRYCK',
  'annuaire': 'Annuaire ALRYCK',
}
for path, title in PAGES.items():
    html = re.sub(r'<title>.*?</title>', '<title>%s</title>' % title, src, count=1)
    d = path or '.'
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(html)
open('404.html', 'w', encoding='utf-8').write(
  '<!doctype html><meta charset="utf-8"><meta name="robots" content="noindex"><title>Page introuvable</title>'
  '<meta http-equiv="refresh" content="0;url=/"><a href="/">Retour \u00e0 l\'accueil</a>')
print('ok', list(PAGES))
