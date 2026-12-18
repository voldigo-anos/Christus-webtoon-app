<p align="center">
  <img src="logo-kotatsu-christus.png" width="140" alt="Logo Christus Webtoon"/>
</p>

# 📖 Christus Webtoon

> **Mon app de webtoons avec mon propre style** — bleu royal, or et serif.  
> Une app Android unique, basée sur le moteur open-source Kotatsu, avec la source **Ortega Scans** intégrée.

<p align="center">
  <a href="apk/Christus-Webtoon-2.3.0.apk"><img src="https://img.shields.io/badge/⬇️_TÉLÉCHARGER_L'APK-2.3.0_(20_Mo)-D4AF37?style=for-the-badge&labelColor=1565C0" alt="Télécharger l'APK"/></a>
</p>
<p align="center">
  <i>👆 Clique sur le bouton doré ci-dessus pour télécharger l'application</i>
</p>

---

## ✨ Mon style signature

Comme **WEBTOON** a son vert et **Webcomics** son jaune, **Christus Webtoon a son or** 🏆 :

| Élément | Style Christus |
|---|---|
| 🟡 **Couleur de marque** | Tous les titres de manga en **or** (bronze doré en clair, or pur `#D4AF37` en sombre) |
| 🍃 **Covers** | Forme de **« feuille » asymétrique** (coins opposés 36dp / 12dp) — signature unique |
| 🔍 **Barre de recherche** | Pilule **bleu royal** avec texte blanc et « Rechercher… » doré |
| 🫧 **Formes** | Coins ultra-arrondis partout (jusqu'à 60dp) — style bulle |
| ✒️ **Typographie** | Titres en **serif élégant** (style livre), corps du texte sans-serif |
| 🧭 **Navigation** | Barre flottante en pilule crème + or (clair) / navy + or (sombre) |
| 🌙 **Thème sombre** | Nuit bleutée `#0F1420` avec boutons **or** — assorti au logo (croix dorée + livre ouvert) |

## 📲 Installation

1. **Télécharge l'APK** avec le bouton doré en haut de cette page
2. Si une ancienne version est installée : **désinstalle-la d'abord**
3. Autorise l'installation de « sources inconnues » (l'alerte Play Protect est normale pour un APK re-signé)
4. Installe et profite ! 🎉

> ⚠️ L'app est **indépendante** (identifiant `fr.christus.kotatsu`) : elle s'installe à côté de n'importe quelle autre app de lecture, sans conflit.

## 🚀 Fonctionnalités

- 📚 Lecteur de webtoons/mangas complet (mode lecture, favoris, historique, téléchargement hors-ligne)
- 🇫🇷 Source **Ortega Scans** (https://ortegascans.fr) intégrée dans la section France
- 🌐 Toutes les sources du moteur Kotatsu conservées
- 🔄 Import/export de backup
- 🏷️ Branding 100 % « Christus Webtoon » (interface, notifications, widgets)
- ℹ️ Écran « À propos » avec contacts et mode d'emploi

## 🛠️ Comment c'est fait

Le projet consiste à **personnaliser un fork de Kotatsu** (désassemblé avec `apktool`, modifié, puis reconstruit et signé). Les scripts Python dans [`scripts/`](scripts/) automatisent chaque étape :

| Script | Ce qu'il fait |
|---|---|
| `palette_christus.py` | Palette bleu royal + or (thème clair et sombre), thème par défaut |
| `rebrand_christus.py` | Rebranding complet « Mouhahaha🌝🌚 » → « Christus Webtoon » (35 fichiers de traductions) |
| `design_v21.py` | Coins bulle (60dp), titres serif, covers arrondies |
| `style_unique_v22.py` | Covers « feuille » asymétriques, barre de recherche bleu royal + or |
| `signature_v23.py` | Couleur signature or sur tous les titres + gros en-têtes 24sp |
| `make_icons.py` | Icônes de l'app générées depuis le logo |

**Pipeline de build** : `apktool d` → modification des ressources (layouts, styles, couleurs) → `apktool b` → ajout des classes → signature `uber-apk-signer` (v1 + v2 + v3).

## 📝 Journal des versions

| Version | Changements |
|---|---|
| **2.3.0** | Signature « or partout » : titres dorés, en-têtes serif 24sp |
| 2.2.0 | Covers « feuille » asymétriques, barre de recherche bleu royal + indice doré |
| 2.1.0 | Coins bulle jusqu'à 60dp, titres en serif |
| 2.0.0 | Palette Christus (bleu royal + or), branding complet, écran À propos |
| 1.x | Première version indépendante avec Ortega Scans |

## 📬 Contact

- **Développeur** : Tinsou Christ, alias **Christus**
- 💬 WhatsApp : [wa.me/+2250546841168](https://wa.me/+2250546841168)
- 📧 Gmail : voldigoanos295@gmail.com

---

<p align="center">
  <sub>Fait avec 💛 et ❤️ pour mes frères qui aiment les webtoons.<br/>
  Basé sur le projet open-source <a href="https://github.com/kotatsuapp/kotatsu">Kotatsu</a> — merci aux développeurs originaux.</sub>
</p>
