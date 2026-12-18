#!/usr/bin/env python3
"""Signature « Christus » v2.3 (comme WEBTOON avec son vert) :
une couleur de marque — l'OR — sur tous les titres et légendes :
- légendes des grilles de covers en or/bronze
- titres des listes en or/bronze
- gros en-têtes de sections en serif or/bronze plus grand (24sp)
- version 2.3.0"""
import glob, re
import xml.etree.ElementTree as ET

ROOT = '/home/z/my-project/work/apk_decoded'
TITLE = '@color/christus_title'

# ---------- 1. Couleur signature ----------
for path, color in [(f'{ROOT}/res/values/colors.xml', '#ffb8860b'),      # bronze doré lisible sur ivoire
                    (f'{ROOT}/res/values-night/colors.xml', '#ffd4af37')]: # or pur sur nuit
    with open(path, encoding='utf-8') as f:
        s = f.read()
    if 'christus_title' not in s:
        s = s.replace('</resources>', f'    <color name="christus_title">{color}</color>\n</resources>')
        with open(path, 'w', encoding='utf-8') as f:
            f.write(s)
        ET.parse(path)
        print(f'{path.split("/")[-2]}: christus_title = {color}')

# ---------- 2. Légendes des grilles de covers ----------
p = f'{ROOT}/res/values/styles.xml'
with open(p, encoding='utf-8') as f:
    s = f.read()
s2, n = re.subn(r'(<style name="Widget.Kotatsu.MangaGridTitle" parent="">.*?)<item name="android:textColor">\?android:textColorPrimary</item>',
                r'\1<item name="android:textColor">' + TITLE + '</item>', s, flags=re.S)
print(f'grille: textColor legende -> or ({n})')
s = s2

# ---------- 3. Gros en-têtes de sections : serif, or, 24sp ----------
m = re.search(r'<style name="TextAppearance.M3.Sys.Typescale.TitleLarge"[^>]*>.*?</style>', s, re.S)
block = m.group(0)
block2 = block.replace('<item name="android:textSize">22.0sp</item>', '<item name="android:textSize">24.0sp</item>')
block2 = block2.replace('</style>', f'    <item name="android:textColor">{TITLE}</item>\n    </style>')
s = s.replace(block, block2)
print('TitreLarge: 24sp + or')

# ---------- 4. Titres des listes (item_*_title) ----------
n3 = 0
for path in glob.glob(f'{ROOT}/res/layout*/item_*.xml'):
    with open(path, encoding='utf-8') as f:
        t = f.read()
    def add_color(mm):
        global n3
        tag = mm.group(0)
        if 'android:textColor' in tag or 'OnCover' in tag:
            return tag
        n3 += 1
        return tag.replace('android:id="@id/textView_title"',
                           'android:textColor="' + TITLE + '" android:id="@id/textView_title"', 1)
    t2 = re.sub(r'<TextView[^>]*android:id="@id/textView_title"[^>]*>', add_color, t)
    if t2 != t:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(t2)
        ET.parse(path)
print(f'titres de listes colores: {n3}')

with open(p, 'w', encoding='utf-8') as f:
    f.write(s)
ET.parse(p)

# ---------- 5. Version 2.3.0 ----------
p = f'{ROOT}/apktool.yml'
with open(p, encoding='utf-8') as f:
    yml = f.read()
yml = yml.replace('versionCode: 2052', 'versionCode: 2053')
yml = yml.replace('versionName: 2.2.0-christus-webtoon', 'versionName: 2.3.0-christus-webtoon')
with open(p, 'w', encoding='utf-8') as f:
    f.write(yml)
print('version -> 2053 / 2.3.0-christus-webtoon')
