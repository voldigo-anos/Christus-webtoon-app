#!/usr/bin/env python3
"""Style UI unique « Christus » v2.2 :
- covers asymétriques « feuille » (impossible dans l'original)
- barre de recherche bleu royal + indice doré
- version 2.2.0"""
import re
import xml.etree.ElementTree as ET

ROOT = '/home/z/my-project/work/apk_decoded'

def edit_style_block(path, style_name, replacements, insert_after_open=None):
    """Applique des remplacements dans le bloc d'un style précis."""
    with open(path, encoding='utf-8') as f:
        s = f.read()
    m = re.search(r'(<style name="%s"[^>]*>)(.*?)(</style>)' % re.escape(style_name), s, re.S)
    if not m:
        print(f'INTROUVABLE: {style_name}')
        return
    block = m.group(2)
    n = 0
    for old, new in replacements:
        block2, c = re.subn(old, new, block, flags=re.S)
        if c:
            block = block2; n += c
    if insert_after_open:
        block = '\n' + insert_after_open + block
        n += 1
    s = s[:m.start(2)] + block + s[m.end(2):]
    with open(path, 'w', encoding='utf-8') as f:
        f.write(s)
    ET.parse(path)
    print(f'{style_name}: {n} modifications')

# ---------- 1. Covers asymétriques « feuille » ----------
COVERS = {
    'ShapeAppearanceOverlay.Kotatsu.Cover':        ('36.0dip', '12.0dip'),
    'ShapeAppearanceOverlay.Kotatsu.Cover.Large':  ('44.0dip', '16.0dip'),
    'ShapeAppearanceOverlay.Kotatsu.Cover.Medium': ('20.0dip', '8.0dip'),
    'ShapeAppearanceOverlay.Kotatsu.Cover.Small':  ('14.0dip', '6.0dip'),
}
for name, (big, small) in COVERS.items():
    edit_style_block(
        f'{ROOT}/res/values/styles.xml', name,
        [(r'<item name="cornerSize">[^<]*</item>',
          f'<item name="cornerSizeTopLeft">{big}</item>'
          f'<item name="cornerSizeBottomRight">{big}</item>'
          f'<item name="cornerSizeTopRight">{small}</item>'
          f'<item name="cornerSizeBottomLeft">{small}</item>')],
    )

# ---------- 2. Couleurs de la barre de recherche ----------
p = f'{ROOT}/res/values/colors.xml'
with open(p, encoding='utf-8') as f:
    c = f.read()
if 'christus_searchbar' not in c:
    c = c.replace('</resources>',
        '    <color name="christus_searchbar">#ff1565c0</color>\n'
        '    <color name="christus_on_searchbar">#ffffffff</color>\n'
        '    <color name="christus_hint_searchbar">#ffdcc384</color>\n</resources>')
    with open(p, 'w', encoding='utf-8') as f:
        f.write(c)
    print('couleurs searchbar clair ajoutées')
p = f'{ROOT}/res/values-night/colors.xml'
with open(p, encoding='utf-8') as f:
    c = f.read()
if 'christus_searchbar' not in c:
    c = c.replace('</resources>',
        '    <color name="christus_searchbar">#ff234a8a</color>\n'
        '    <color name="christus_on_searchbar">#ffffffff</color>\n'
        '    <color name="christus_hint_searchbar">#ffd4af37</color>\n</resources>')
    with open(p, 'w', encoding='utf-8') as f:
        f.write(c)
    print('couleurs searchbar sombre ajoutées')

# ---------- 3. Barre de recherche : fond bleu royal, texte blanc, indice or ----------
edit_style_block(
    f'{ROOT}/res/values/styles.xml', 'Widget.Material3.SearchBar',
    [(r'<item name="backgroundTint">\?colorSurfaceContainerHigh</item>',
      '<item name="backgroundTint">@color/christus_searchbar</item>')],
)
edit_style_block(
    f'{ROOT}/res/values/styles.xml', 'TextAppearance.Material3.SearchBar',
    [(r'<item name="android:textColor">\?colorOnSurface</item>',
      '<item name="android:textColor">@color/christus_on_searchbar</item>'),
     (r'<item name="android:textColorHint">\?colorOnSurfaceVariant</item>',
      '<item name="android:textColorHint">@color/christus_hint_searchbar</item>')],
)
edit_style_block(
    f'{ROOT}/res/values/styles.xml', 'ThemeOverlay.Material3.Search',
    [(r'<item name="colorControlNormal">\?colorOnSurfaceVariant</item>',
      '<item name="colorControlNormal">@color/christus_on_searchbar</item>'),
     (r'<item name="actionMenuTextColor">\?colorOnSurfaceVariant</item>',
      '<item name="actionMenuTextColor">@color/christus_on_searchbar</item>')],
)

# ---------- 4. Version 2.2.0 ----------
p = f'{ROOT}/apktool.yml'
with open(p, encoding='utf-8') as f:
    yml = f.read()
yml = yml.replace('versionCode: 2051', 'versionCode: 2052')
yml = yml.replace('versionName: 2.1.0-christus-webtoon', 'versionName: 2.2.0-christus-webtoon')
with open(p, 'w', encoding='utf-8') as f:
    f.write(yml)
print('version -> 2052 / 2.2.0-christus-webtoon')
