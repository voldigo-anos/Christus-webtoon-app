#!/usr/bin/env python3
"""Design v2.1 « Christus » : coins ultra-arrondis (bulle), titres serif élégants,
covers très arrondies, version 2.1.0."""
import glob, re
import xml.etree.ElementTree as ET

ROOT = '/home/z/my-project/work/apk_decoded'

# ---------- 1. Coins ultra-arrondis (système M3) ----------
CORNERS = {
    'm3_sys_shape_corner_value_extra_extra_large': '60.0dip',
    'm3_sys_shape_corner_value_extra_large':       '44.0dip',
    'm3_sys_shape_corner_value_extra_large_increased': '48.0dip',
    'm3_sys_shape_corner_value_extra_small':       '16.0dip',
    'm3_sys_shape_corner_value_large':             '30.0dip',
    'm3_sys_shape_corner_value_large_increased':   '34.0dip',
    'm3_sys_shape_corner_value_medium':            '26.0dip',
    'm3_sys_shape_corner_value_small':             '20.0dip',
}
n = 0
for path in glob.glob(f'{ROOT}/res/values*/dimens.xml'):
    with open(path, encoding='utf-8') as f:
        s = f.read()
    for k, v in CORNERS.items():
        s2, c = re.subn(f'<dimen name="{k}">[^<]*</dimen>', f'<dimen name="{k}">{v}</dimen>', s)
        s = s2; n += c
    with open(path, 'w', encoding='utf-8') as f:
        f.write(s)
    ET.parse(path)
print(f'coins arrondis: {n} valeurs')

# ---------- 2. Titres en serif (brand font), corps inchangé ----------
p = f'{ROOT}/res/values/strings.xml'
with open(p, encoding='utf-8') as f:
    s = f.read()
for k, v in {
    'm3_ref_typeface_brand_regular': 'serif',
    'm3_ref_typeface_brand_medium': 'serif',
}.items():
    s, c = re.subn(f'<string name="{k}">[^<]*</string>', f'<string name="{k}">{v}</string>', s)
    print(k, '->', v, f'({c})')
with open(p, 'w', encoding='utf-8') as f:
    f.write(s)
ET.parse(p)

# ---------- 3. Covers / cartes encore plus arrondies (+8dp, un seul passage) ----------
def bump(m):
    return f'app:cardCornerRadius="{float(m.group(1)) + 8:.1f}dip"'

n2 = 0
for path in glob.glob(f'{ROOT}/res/layout*/*.xml'):
    with open(path, encoding='utf-8') as f:
        s = f.read()
    s2 = re.sub(r'app:cardCornerRadius="(\d+\.0)dip"', bump, s)
    if s2 != s:
        n2 += 1
        with open(path, 'w', encoding='utf-8') as f:
            f.write(s2)
        ET.parse(path)
print(f'layouts avec covers arrondies: {n2}')

# ---------- 4. Version 2.1.0 ----------
p = f'{ROOT}/apktool.yml'
with open(p, encoding='utf-8') as f:
    yml = f.read()
yml = yml.replace('versionCode: 2050', 'versionCode: 2051')
yml = yml.replace('versionName: 2.0.0-christus-webtoon', 'versionName: 2.1.0-christus-webtoon')
with open(p, 'w', encoding='utf-8') as f:
    f.write(yml)
print('version -> 2051 / 2.1.0-christus-webtoon')
