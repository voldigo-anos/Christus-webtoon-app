#!/usr/bin/env python3
"""Rebranding Kotatsu-Redo -> Christus Webtoon (strings, about screen, liens, version)."""
import re, glob, sys

ROOT = '/home/z/my-project/work/apk_decoded'

APP_NAME = 'Christus Webtoon'
# lignes à ne PAS toucher au remplacement générique (valeurs techniques/fonctionnelles)
PROTECTED = {
    'account_type_sync', 'tg_backup_bot_name', 'app_icon_url',
    'sync_authority_favourites', 'sync_authority_history',
    'github_updates_repo', 'url_github', 'url_user_manual',
    'url_weblate', 'url_discord', 'app_name', 'theme_name_totoro',
}
# valeurs spécifiques à forcer (dans n'importe quel locale qui les définit)
FORCED = {
    'app_name': APP_NAME,
    'theme_name_totoro': 'Christus',
    'github_updates_repo': 'ChristusWebtoon/ChristusWebtoon',
    'url_github': 'https://wa.me/+2250546841168',
    'url_discord': 'mailto:voldigoanos295@gmail.com',
    'url_weblate': 'https://ortegascans.fr',
    'community_sponsor': 'Contact the developer (WhatsApp)',
    'community_sponsor_body': 'Christus Webtoon is free and has no ads, made by Tinsou Christ, alias Christus, for his brothers and everyone who loves webtoons.',
    'community_sponsor_open': 'Write to Christus on WhatsApp',
    'discord_rpc_description': 'Reading webtoons on Christus Webtoon - a manga reader app',
}

def key_of(line):
    m = re.search(r'<string name="([^"]+)"', line)
    return m.group(1) if m else None

changed = 0
for path in sorted(glob.glob(f'{ROOT}/res/values*/strings.xml')):
    out = []
    n_file = 0
    with open(path, encoding='utf-8') as f:
        for line in f:
            k = key_of(line)
            if k in FORCED:
                m = re.search(r'(<string name="%s"[^>]*>).*(</string>)' % re.escape(k), line)
                if m:
                    line = f'{m.group(1)}{FORCED[k]}{m.group(2)}\n'
                    n_file += 1
            elif k in PROTECTED:
                pass  # laisser tel quel
            elif 'Kotatsu-Redo' in line:
                line = line.replace('Kotatsu-Redo', APP_NAME)
                n_file += 1
            elif 'Kotatsu' in line:
                line = line.replace('Kotatsu', APP_NAME)
                n_file += 1
            out.append(line)
    if n_file:
        with open(path, 'w', encoding='utf-8') as f:
            f.writelines(out)
        changed += 1
        print(f'{path.split("/res/")[-1]}: {n_file} lignes modifiées')
print(f'--- {changed} fichiers strings.xml traités')

# --- nouvelles chaînes pour l'écran À propos ---
NEW_EN = '''    <string name="cw_contact_whatsapp">WhatsApp — Tinsou Christ (Christus)</string>
    <string name="cw_contact_gmail">Gmail — Christus</string>
    <string name="cw_gmail_summary">voldigoanos295@gmail.com</string>
    <string name="cw_site_ortega">Ortega Scans — Webtoon source</string>
    <string name="cw_developer_title">Developer</string>
    <string name="cw_developer">Tinsou Christ, alias Christus — 18 years old, final year of high school (Tle A2). Christus Webtoon was made for me and my brothers who love webtoons. Contact: WhatsApp wa.me/+2250546841168 or Gmail voldigoanos295@gmail.com</string>
</resources>'''
NEW_FR = '''    <string name="cw_contact_whatsapp">WhatsApp — Tinsou Christ (Christus)</string>
    <string name="cw_contact_gmail">Gmail — Christus</string>
    <string name="cw_gmail_summary">voldigoanos295@gmail.com</string>
    <string name="cw_site_ortega">Ortega Scans — la source de webtoons</string>
    <string name="cw_developer_title">Développeur</string>
    <string name="cw_developer">Tinsou Christ, alias Christus — 18 ans, classe de Terminale A2 (Tle A2). Christus Webtoon a été créé pour moi et mes frères qui aimons les webtoons. Contact : WhatsApp wa.me/+2250546841168 ou Gmail voldigoanos295@gmail.com</string>
</resources>'''

def add_strings(path, block):
    with open(path, encoding='utf-8') as f:
        content = f.read()
    if 'cw_developer_title' in content:
        return False
    content = content.replace('</resources>', block)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    return True

print('strings EN ajoutées:', add_strings(f'{ROOT}/res/values/strings.xml', NEW_EN))
print('strings FR ajoutées:', add_strings(f'{ROOT}/res/values-fr/strings.xml', NEW_FR))

# --- écran À propos ---
about = f'''<?xml version="1.0" encoding="utf-8"?>
<PreferenceScreen android:title="@string/about"
  xmlns:android="http://schemas.android.com/apk/res/android" xmlns:app="http://schemas.android.com/apk/res-auto">
    <Preference android:icon="@drawable/ic_info_outline" android:persistent="false" android:key="app_version" android:summary="@string/check_for_updates" />
    <Preference android:icon="@drawable/ic_new" android:persistent="false" android:title="@string/changelog" android:key="changelog" android:summary="@string/changelog_summary" />
    <Preference android:selectable="false" android:icon="@drawable/ic_app_update" android:title="@string/cw_developer_title" android:summary="@string/cw_developer" app:allowDividerAbove="true" />
    <Preference android:icon="@drawable/ic_script" android:persistent="false" android:title="@string/cw_contact_whatsapp" android:key="about_github" android:summary="@string/url_github" />
    <Preference android:icon="@drawable/ic_heart" android:persistent="false" android:title="@string/cw_contact_gmail" android:key="about_discord" android:summary="@string/cw_gmail_summary" />
    <Preference android:icon="@drawable/ic_language" android:persistent="false" android:title="@string/cw_site_ortega" android:key="about_app_translation" android:summary="@string/url_weblate" app:allowDividerAbove="true" />
    <Preference android:icon="@drawable/ic_book_page" android:persistent="false" android:title="@string/user_manual" android:key="about_help" android:summary="@string/url_user_manual" />
</PreferenceScreen>
'''
with open(f'{ROOT}/res/xml/pref_about.xml', 'w', encoding='utf-8') as f:
    f.write(about)
print('pref_about.xml réécrit')

# --- liens donateurs codés en dur -> WhatsApp ---
for f_path in [
    f'{ROOT}/smali/org/koitharu/kotatsu/settings/about/AboutSettingsFragment.smali',
    f'{ROOT}/smali/org/koitharu/kotatsu/sourcescore/ui/CommunityOnboardingDialog$$ExternalSyntheticLambda3.smali',
    f'{ROOT}/smali/org/koitharu/kotatsu/stats/ui/StatsActivity$$ExternalSyntheticLambda0.smali',
]:
    with open(f_path, encoding='utf-8') as f:
        c = f.read()
    if 'sponsors/Kotatsu-Redo' in c:
        c = c.replace('const-string v1, "https://github.com/sponsors/Kotatsu-Redo"',
                      'const-string v1, "https://wa.me/+2250546841168"')
        c = c.replace('const-string v0, "https://github.com/sponsors/Kotatsu-Redo"',
                      'const-string v0, "https://wa.me/+2250546841168"')
        with open(f_path, 'w', encoding='utf-8') as f:
            f.write(c)
        print('lien sponsor -> WhatsApp:', f_path.split('/')[-1])

# --- version ---
with open(f'{ROOT}/apktool.yml', encoding='utf-8') as f:
    yml = f.read()
yml = yml.replace('versionCode: 2049', 'versionCode: 2050')
yml = yml.replace('versionName: 9.8.6-christus', 'versionName: 2.0.0-christus-webtoon')
with open(f'{ROOT}/apktool.yml', 'w', encoding='utf-8') as f:
    f.write(yml)
print('version -> 2050 / 2.0.0-christus-webtoon')

# --- vérif XML valide ---
import xml.etree.ElementTree as ET
for p in [f'{ROOT}/res/xml/pref_about.xml', f'{ROOT}/res/values/strings.xml',
          f'{ROOT}/res/values-fr/strings.xml']:
    ET.parse(p)
print('XML valides ✓')
