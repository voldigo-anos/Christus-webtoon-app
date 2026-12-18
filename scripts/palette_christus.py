#!/usr/bin/env python3
"""Palette « Christus » : bleu royal + or (thème par défaut, palette totoro_*),
splash personnalisé, et patch du thème par défaut (DEFAULT au lieu de MONET)."""
import xml.etree.ElementTree as ET

ROOT = '/home/z/my-project/work/apk_decoded'

# ---------- Palette claire (ivoire royal + bleu royal + or) ----------
LIGHT = {
    'totoro_background':        '#fffbf8f0',
    'totoro_error':             '#ffba1a1a',
    'totoro_errorContainer':    '#ffffdad6',
    'totoro_inverseOnSurface':  '#fff7f4ea',
    'totoro_inversePrimary':    '#ffd4af37',   # or du thème sombre
    'totoro_inverseSurface':    '#ff302f2c',
    'totoro_onBackground':      '#ff1b1c1e',
    'totoro_onError':           '#ffffffff',
    'totoro_onErrorContainer':  '#ff93000a',
    'totoro_onPrimary':         '#ffffffff',
    'totoro_onPrimaryContainer':'#ff002f66',
    'totoro_onPrimaryFixed':    '#ff002f66',
    'totoro_onPrimaryFixedVariant':'#ff0d47a1',
    'totoro_onSecondary':       '#ffffffff',
    'totoro_onSecondaryContainer':'#ff4a3d15',
    'totoro_onSecondaryFixed':  '#ff2f2710',
    'totoro_onSecondaryFixedVariant':'#ff4a3d15',
    'totoro_onSurface':         '#ff1b1c1e',
    'totoro_onSurfaceVariant':  '#ff48453c',
    'totoro_onTertiary':        '#ffffffff',
    'totoro_onTertiaryContainer':'#ff2e2600',
    'totoro_onTertiaryFixed':   '#ff2e2600',
    'totoro_onTertiaryFixedVariant':'#ff8a6d00',
    'totoro_outline':           '#ff79766c',
    'totoro_outlineVariant':    '#ffcac6ba',
    'totoro_primary':           '#ff1565c0',   # bleu royal
    'totoro_primaryContainer':  '#ffd8e7ff',
    'totoro_primaryFixed':      '#ffd8e7ff',
    'totoro_primaryFixedDim':   '#ffa7c8ff',
    'totoro_scrim':             '#ff000000',
    'totoro_secondary':         '#ff506078',
    'totoro_secondaryContainer':'#fff0e6cf',   # crème doré
    'totoro_secondaryFixed':    '#fff0e6cf',
    'totoro_secondaryFixedDim': '#ffd8caa6',
    'totoro_surface':           '#fffbf8f0',
    'totoro_surfaceBright':     '#fffbf8f0',
    'totoro_surfaceContainer':  '#fff3efe4',
    'totoro_surfaceContainerHigh':'#ffede9de',
    'totoro_surfaceContainerHighest':'#ffe7e3d8',
    'totoro_surfaceContainerLow':'#fff7f4ea',
    'totoro_surfaceContainerLowest':'#ffffffff',
    'totoro_surfaceDim':        '#ffdcd8cc',
    'totoro_surfaceVariant':    '#ffe6e2d9',
    'totoro_tertiary':          '#ff8a6d00',   # or profond
    'totoro_tertiaryContainer': '#fff2e0b0',
    'totoro_tertiaryFixed':     '#fff2e0b0',
    'totoro_tertiaryFixedDim':  '#ffdcc384',
}

# ---------- Palette sombre (nuit bleutée + or) ----------
NIGHT = {
    'totoro_background':        '#ff0f1420',
    'totoro_error':             '#ffffb4ab',
    'totoro_errorContainer':    '#ff93000a',
    'totoro_inverseOnSurface':  '#fff7f4ea',
    'totoro_inversePrimary':    '#ff1565c0',   # bleu royal du thème clair
    'totoro_inverseSurface':    '#ffe4e2d9',
    'totoro_onBackground':      '#ffe4e2d9',
    'totoro_onError':           '#ff690005',
    'totoro_onErrorContainer':  '#ffffdad6',
    'totoro_onPrimary':         '#ff231a00',
    'totoro_onPrimaryContainer':'#fff2df9e',
    'totoro_onSecondary':       '#ff241d08',
    'totoro_onSecondaryContainer':'#fff2e4c2',
    'totoro_onSurface':         '#ffe4e2d9',
    'totoro_onSurfaceVariant':  '#ffcbc7bb',
    'totoro_onTertiary':        '#ff00325f',
    'totoro_onTertiaryContainer':'#ffd3e3ff',
    'totoro_outline':           '#ff959187',
    'totoro_outlineVariant':    '#ff48453c',
    'totoro_primary':           '#ffd4af37',   # or
    'totoro_primaryContainer':  '#ff3e3100',
    'totoro_secondary':         '#ffd5c9a8',
    'totoro_secondaryContainer':'#ff3e3722',
    'totoro_surface':           '#ff0f1420',
    'totoro_surfaceBright':     '#ff3b414f',
    'totoro_surfaceContainer':  '#ff171d2b',
    'totoro_surfaceContainerHigh':'#ff222836',
    'totoro_surfaceContainerHighest':'#ff2d3342',
    'totoro_surfaceContainerLow':'#ff131824',
    'totoro_surfaceContainerLowest':'#ff0a0e16',
    'totoro_surfaceDim':        '#ff0f1420',
    'totoro_surfaceVariant':    '#ff48453c',
    'totoro_tertiary':          '#ffa8c8ff',   # accent bleu clair
    'totoro_tertiaryContainer': '#ff234a8a',
    'totoro_tertiaryFixed':     '#ffd3e3ff',
    'totoro_tertiaryFixedDim':  '#ffa8c8ff',
}
# la nuit n'a pas primaryFixed/onPrimaryFixed dans le bloc d'origine
NIGHT_EXTRA = {
    'totoro_onPrimaryFixed':    '#ff231a00',
    'totoro_onPrimaryFixedVariant':'#ff3e3100',
    'totoro_onSecondaryFixed':  '#ff241d08',
    'totoro_onSecondaryFixedVariant':'#ff3e3722',
    'totoro_onTertiaryFixed':   '#ff2e2600',
    'totoro_onTertiaryFixedVariant':'#ff8a6d00',
    'totoro_secondaryFixed':    '#fff2e4c2',
    'totoro_secondaryFixedDim': '#ffd5c9a8',
}

def patch_colors(path, palette, extra=None):
    with open(path, encoding='utf-8') as f:
        lines = f.readlines()
    n = 0
    seen = set()
    out = []
    for line in lines:
        done = False
        for name, val in palette.items():
            if f'name="{name}"' in line:
                line = f'    <color name="{name}">{val}</color>\n'
                seen.add(name); n += 1; done = True
                break
        out.append(line)
    # couleurs manquantes -> insérer avant </resources>
    missing = (extra or {})
    if missing:
        add = ''.join(f'    <color name="{k}">{v}</color>\n' for k, v in missing.items() if k not in seen)
        text = ''.join(out).replace('</resources>', add + '</resources>')
        out = text.splitlines(keepends=True)
        n += len(missing) - sum(1 for k in missing if k in seen)
    with open(path, 'w', encoding='utf-8') as f:
        f.writelines(out)
    print(f'{path.split("/res/")[-1]}: {n} couleurs')
    ET.parse(path)

patch_colors(f'{ROOT}/res/values/colors.xml', LIGHT)
patch_colors(f'{ROOT}/res/values-night/colors.xml', NIGHT, NIGHT_EXTRA)

# ---------- couleur splash ----------
with open(f'{ROOT}/res/values/colors.xml', encoding='utf-8') as f:
    c = f.read()
if 'christus_splash' not in c:
    c = c.replace('</resources>', '    <color name="christus_splash">#ff0f1420</color>\n</resources>')
    with open(f'{ROOT}/res/values/colors.xml', 'w', encoding='utf-8') as f:
        f.write(c)
    print('christus_splash ajoutée')

# ---------- splash Android 12+ : fond navy + texte doré ----------
for p in [f'{ROOT}/res/values-v31/styles.xml', f'{ROOT}/res/values-night-v31/styles.xml']:
    with open(p, encoding='utf-8') as f:
        s = f.read()
    s = s.replace('@color/m3_sys_color_dynamic_light_surface', '@color/christus_splash')
    s = s.replace('@color/m3_sys_color_dynamic_dark_surface', '@color/christus_splash')
    with open(p, 'w', encoding='utf-8') as f:
        f.write(s)
    print('splash:', p.split('/res/')[-1])
    ET.parse(p)

# ---------- BaseActivity : thème par défaut = Christus (DEFAULT), jamais MONET ----------
ba = f'{ROOT}/smali/org/koitharu/kotatsu/core/ui/BaseActivity.smali'
with open(ba, encoding='utf-8') as f:
    smali = f.read()
old = '''.line 42
    .line 43
    .line 44
    .line 45
    invoke-static {}, Lcom/google/android/material/color/DynamicColors;->isDynamicColorAvailable()Z

    .line 46
    .line 47
    .line 48
    move-result v3

    if-eqz v3, :cond_0

    .line 48'''
new = '''.line 42
    .line 43
    .line 44
    .line 45
    invoke-static {}, Lcom/google/android/material/color/DynamicColors;->isDynamicColorAvailable()Z

    .line 46
    .line 47
    .line 48
    move-result v3

    goto/16 :cond_0

    .line 48'''
if old in smali:
    smali = smali.replace(old, new, 1)
    with open(ba, 'w', encoding='utf-8') as f:
        f.write(smali)
    print('BaseActivity: thème par défaut -> Christus (palette unique)')
else:
    print('AVERTISSEMENT: bloc BaseActivity introuvable !')
