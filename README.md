<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0d1117,50:16213e,100:2a4d8f&height=200&section=header&text=Veille%20technologique%20%E2%80%94%20IA%20agentique%20%26%20MCP&fontSize=32&fontColor=ffffff&fontAlignY=38&desc=Risques%20de%20s%C3%A9curit%C3%A9%20des%20assistants%20de%20codage%20IA%20%7C%20Veille%20automatis%C3%A9e%20FR%20%2F%20EN&descSize=16&descAlignY=58&descColor=a8dadc" />

![Python](https://img.shields.io/badge/PYTHON-3776AB?style=for-the-badge&logo=python&logoColor=white)
![GitLab CI](https://img.shields.io/badge/GITLAB_CI-FC6D26?style=for-the-badge&logo=gitlab&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLITE-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![Claude API](https://img.shields.io/badge/CLAUDE_API-D97757?style=for-the-badge&logo=anthropic&logoColor=white)
![NVD](https://img.shields.io/badge/NVD_%2F_GHSA-CVE-1a1a2e?style=for-the-badge)

![Efrei](https://img.shields.io/badge/Efrei_Bordeaux-Mastère_Cybersécurité-purple?style=flat-square)
![Type](https://img.shields.io/badge/Type-Veille_technologique_(C18)-orange?style=flat-square)
![Langues](https://img.shields.io/badge/Sources-FR_%2B_EN-blue?style=flat-square)
![Status](https://img.shields.io/badge/Status-Terminé-success?style=flat-square)

</div>

---

## 🎯 Objectif

Rapport de veille technologique accompagné du système de veille qui l'a produit. La veille porte sur les **risques de sécurité des assistants de codage IA agentiques** (GitHub Copilot, Cursor, Claude Code…) et de l'**écosystème MCP** (Model Context Protocol), pour le compte de *Kelvane Software*, un éditeur SaaS français **fictif**.

> **Question de veille :** l'entreprise doit-elle laisser des agents de codage IA et des serveurs MCP intervenir sur son code source, ses chaînes CI/CD et ses environnements cloud, et sous quels contrôles hiérarchisés, compte tenu de ce que les preuves récentes établissent réellement ?

Le livrable attendu est une **décision argumentée** (autoriser, restreindre ou interdire certains usages, avec des contrôles mesurables), pas une liste d'articles.

---

## 📄 Le rapport

<div align="center">

![Aperçu du rapport](docs/assets/apercu-rapport.png)

[![Rapport EN](https://img.shields.io/badge/📕_Rapport-English_(39_p.)-2a4d8f?style=for-the-badge)](rapport/Rapport_veille_EN.pdf)
[![Rapport FR](https://img.shields.io/badge/📗_Rapport-Français_(43_p.)-16213e?style=for-the-badge)](rapport/Rapport_veille_FR.pdf)

</div>

| Partie | Contenu |
| :--- | :--- |
| 1. Synthèse | Question, constats, niveau de risque, décision et premières priorités |
| 2. Périmètre | Organisation fictive, question de veille, objectifs, hypothèses H1 à H3 |
| 3. Méthodologie | Plan de veille, collecte et ajustements, évaluation, rôle de l'IA, limites |
| 4. Diffusion | Destinataires, bulletin hebdomadaire, alertes, capitalisation |
| 5. Constats | Cinq constats, comparaison des sources francophones et anglophones, verdict sur les hypothèses |
| 6. Impact | Actifs, chemins d'exposition, scénarios, conséquences (NIS 2, RGPD) |
| 7. Recommandations | Décision par usage, neuf actions hiérarchisées, indicateurs, perspectives |
| Annexes A à J | Sources, lexique, journal des ajustements, fiche type, bulletin, alerte, historique, matrice de preuves, références, failles |

La version anglaise est la version de référence ; la version française est une traduction de lecture (annexes laissées en anglais).

---

## ⚙️ Fonctionnement de la veille

<div align="center">

<img src="docs/assets/schema-veille.png" width="720" alt="Schéma de fonctionnement de la veille" />

</div>

| Phase | Ce qui se passe | Où regarder |
| :--- | :--- | :--- |
| 1. Collecter | 30 collecteurs (25 flux RSS/Atom + NVD, GitHub Advisories, arXiv, Hacker News, Google Actualités), toutes les 3 h sur GitLab CI | [`config/sources.yaml`](config/sources.yaml), [`.gitlab-ci.yml`](.gitlab-ci.yml) |
| 2. Filtrer | Règle bilingue : au moins un terme « outillage IA » **et** un terme « risque » (28 + 40 termes), fiabilité a priori par source | [`config/keywords.yaml`](config/keywords.yaml) |
| 3. Qualifier | Un modèle de langage rédige une fiche à partir du texte récupéré ; le programme vérifie chaque citation et chaque CVE dans la source | [`data/sheets/`](data/sheets) |
| 4. Décider | Relecture humaine : chaque fiche est approuvée ou rejetée ; seules les fiches approuvées alimentent le rapport | [`data/matrix.md`](data/matrix.md), [`data/bibliography.md`](data/bibliography.md) |
| 5. Diffuser et capitaliser | Bulletin hebdomadaire et alertes sur les actifs de l'entreprise ; journal daté de chaque ajustement | [`data/digests/`](data/digests), [`docs/adjustment_log.md`](docs/adjustment_log.md) |

<details>
<summary>📸 Exécutions planifiées sur GitLab CI</summary>
<br>

![Pipelines GitLab](docs/assets/pipelines-gitlab.png)

</details>

---

## 📊 Chiffres clés (au 08/11/2026)

| Indicateur | Valeur |
| :--- | :--- |
| Période de veille active | 19/10/2026 → 09/11/2026 |
| Collecteurs | 30 (13 flux FR, 12 flux EN, 5 interfaces de recherche) |
| Exécutions planifiées | 161, avec 83 échecs de collecteurs sur 4 811 exécutions (1,7 %), aucune exécution interrompue |
| Éléments vus / pertinents | 6 195 / 773 (537 EN, 236 FR) |
| Fiches de source | 64 rédigées, 59 relues : 39 approuvées, 20 rejetées |
| Citations vérifiées dans la source | 253 / 253 sur les fiches approuvées |
| Ajustements consignés | 26 entrées datées dans le journal |

---

## 🔍 Principaux constats

- **Le maillon faible est la couche tierce autour de l'agent, pas le modèle** : serveurs MCP, passerelles, SDK, extensions, skills et paquets présentent des failles classiques (autorisation manquante, SSRF, traversée de chemin, réglages par défaut dangereux).
- **L'injection de prompt est un amplificateur crédible**, mais les preuves ne la montrent pas comme le vecteur dominant (hypothèse H1 partiellement confirmée).
- **Les contrôles aident, leurs réglages par défaut ne suffisent pas** : confirmation humaine désactivable par l'agent, contournement de bac à sable, scanners de skills contournables.
- **Sources FR et EN complémentaires** : les agences françaises fixent des principes, les sources techniques anglophones donnent les conditions exactes d'exploitation.

**Décision proposée :** autoriser les assistants en mode assisté sous conditions, limiter serveurs MCP, extensions et skills à une liste d'autorisation, et interdire pour l'instant l'autonomie sur la production, les secrets CI/CD et les environnements clients.

---

## 🗂️ Structure du dépôt

```
.
├── rapport/            Rapport final (PDF, EN et FR)
├── src/veille/         Code du système de veille (CLI « veille »)
│   ├── collectors.py   Flux RSS/Atom et interfaces NVD, GitHub, arXiv, HN, Google Actualités
│   ├── score.py        Filtre bilingue et score de pertinence
│   ├── sheets.py       Fiches de source, vérification des citations, preuves
│   ├── digest.py       Bulletin hebdomadaire et alertes
│   └── render.py       Rendu des fiches, matrice et bibliographie
├── config/             Sources, lexique bilingue, actifs déclenchant une alerte
├── data/               Données produites par la veille (éléments, fiches, bulletins, matrice)
├── docs/               Cadrage, plan de diffusion, maintenance, journal des ajustements
├── scripts/            Publication des données par le robot de collecte
└── .gitlab-ci.yml      Collecte planifiée (toutes les 3 h)
```

---

## 🚀 Utilisation

```bash
uv sync                               # installer les dépendances (Python ≥ 3.11)
cp .env.example .env                  # ANTHROPIC_API_KEY, seulement pour rédiger des fiches

uv run veille import                  # reconstruire la base SQLite depuis data/
uv run veille collect --days 2        # lancer une collecte
uv run veille stats                   # entonnoir de la veille
uv run veille digest --days 7         # générer le bulletin hebdomadaire
uv run veille autosheet --max 2       # faire rédiger des fiches (API, plafond de coût)
uv run veille review <url> approved   # approuver ou rejeter une fiche
uv run veille matrix && uv run veille bib   # matrice de preuves et bibliographie
```

La planification tourne sur GitLab CI (`43 */3 * * *`, Europe/Paris) avec une variable masquée `PUSH_TOKEN`. La collecte s'est arrêtée le 10/11/2026, à la fin de la veille.

---

## 🔒 Ce qui n'est pas publié ici

- **Les instantanés de preuves** (`data/evidence/`) : ce sont des copies de textes tiers conservées uniquement pour vérifier les citations ; ils restent hors de ce dépôt public. Les fiches publiées ne contiennent que de courtes citations, avec leur source.
- **La base SQLite** et le fichier **`.env`** (clé d'API), exclus par le `.gitignore`.

---

## 🤖 Usage de l'IA

Un modèle de langage est utilisé comme **assistant, jamais comme source** : il rédige les brouillons de fiches à partir du texte téléchargé et traduit les fiches pour la lecture. Chaque citation est vérifiée par programme dans la source, chaque fiche est relue et approuvée à la main, et chaque appel au modèle est consigné dans [`data/prompt_log.jsonl`](data/prompt_log.jsonl). Les scripts ont été écrits avec un assistant de codage IA ; les choix de conception (sources, critères, seuils, plateforme) ont été faits ou validés à la main.

---

## 🔗 Contexte

Projet académique — **Veille technologique (compétence C18)**
Mastère Cybersécurité, Réseaux & Cloud — *Efrei Bordeaux (2025-2027)*

L'entreprise *Kelvane Software* est fictive et ne renvoie à aucune organisation réelle.

---

<div align="center">

[![Portfolio](https://img.shields.io/badge/Portfolio-00f2ff?style=for-the-badge&logo=firefox&logoColor=black)](https://kim-san04.github.io) [![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/hakim-sawadogo) [![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Kim-San04)

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:2a4d8f,50:16213e,100:0d1117&height=80&section=footer" />

</div>
