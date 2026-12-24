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
# Fiches prestataires faites a la main : adresse -> (titre, description)
FICHES = {
  'prestataires/lalize-reception': ("L'Alizé Réception \u2013 Salle de réception à Vitrolles | ALRYCK",
     "Salle de réception et traiteur à Vitrolles depuis 2007. Salle climatisée et modulable, jardin arboré, terrasse ombragée, parking privé gratuit. Jusqu'à 170 convives."),
  'prestataires/chateau-d-alpheran': ("Château d'Alphéran \u2013 Lieu de réception près d'Aix-en-Provence | ALRYCK",
     "Château du XVIIe siècle à Puyricard, près d'Aix-en-Provence : orangeraie, cour d'honneur, jardins et piscine avec vue sur la Sainte-Victoire. Jusqu'à 120 personnes."),
}
for path,(t,d) in FICHES.items():
    PAGES[path] = (t,d)
for path, title in PAGES.items():
    desc = None
    if isinstance(title, tuple): title, desc = title
    html = re.sub(r'<title>.*?</title>', '<title>%s</title>' % title, src, count=1)
    if desc: html = html.replace('</title>', '</title><meta name="description" content="%s">' % desc.replace('"','&quot;'), 1)
    d = path or '.'
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(html)
open('404.html', 'w', encoding='utf-8').write(
  '<!doctype html><meta charset="utf-8"><meta name="robots" content="noindex"><title>Page introuvable</title>'
  '<meta http-equiv="refresh" content="0;url=/"><a href="/">Retour \u00e0 l\'accueil</a>')
print('ok', list(PAGES))
