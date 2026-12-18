# Scripts de personnalisation

Ces scripts Python automatisent la personnalisation du fork. Ils modifient un
projet **désassemblé avec apktool** (`apktool d app.apk -o apk_decoded`).

- Chaque script attend le dossier décodé dans `../work/apk_decoded/` (adapter la
  variable `ROOT` en tête de script si besoin).
- Après modification : `apktool b apk_decoded -o out.apk`, puis re-signer avec
  `uber-apk-signer`.
- `check_refs.py` et `test_payload_scan.py` servent à vérifier le rebranding et
  l'intégrité des ressources après chaque étape.

Ordre historique d'application : `palette_christus` → `rebrand_christus` →
`make_icons` → `design_v21` → `style_unique_v22` → `signature_v23`.
