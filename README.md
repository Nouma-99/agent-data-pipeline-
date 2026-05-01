# Pipeline Data Clients — Agent IA de bout en bout

> Nettoyage automatique de données + dashboard interactif, piloté par un agent IA en langage naturel.

---

## Le problème

Un fichier CSV de 30 clients contenait de nombreuses erreurs de qualité :
doublons, emails malformés, numéros de téléphone invalides, dates de naissance futures,
salaires aberrants, codes postaux hors plage, âges incohérents.

Sans traitement, ces données ne peuvent pas être analysées de façon fiable.

**Objectif :** construire un pipeline data complet — audit, nettoyage, visualisation —
en pilotant un agent IA par instructions en langage naturel, sans écrire le code manuellement.

---

## L'approche : un agent IA comme assistant data

Ce projet a été réalisé avec **Claude Code**, un agent IA développé par Anthropic
(la société derrière le modèle de langage Claude).

### Qu'est-ce que Claude Code ?

Claude Code est un assistant IA qui s'intègre directement dans le terminal du développeur.
Au lieu de chercher des solutions sur Google, d'écrire du code à la main ou de copier-coller
depuis Stack Overflow, on décrit ce qu'on veut en français :

> *"Audite le CSV et liste tous les problèmes de qualité"*  
> *"Écris un script Python qui nettoie chaque type d'erreur avec un rapport"*  
> *"Génère un dashboard HTML interactif style Power BI avec Plotly"*

L'agent comprend le contexte, lit les fichiers, écrit le code, l'exécute et corrige
les erreurs — en autonomie. C'est un nouveau paradigme de travail pour les professionnels data :
**on pilote la logique, l'IA s'occupe de l'implémentation**.

---

## La démarche

### Étape 1 — Audit qualité

Analyse exploratoire du fichier source `clients_data.csv` (30 lignes).
L'agent a identifié 8 catégories de problèmes :

| # | Type de problème | Exemples |
|---|---|---|
| 1 | Doublons | Même client inscrit deux fois |
| 2 | Nom manquant | Champ critique vide |
| 3 | Email invalide | Sans `@`, domaine absent |
| 4 | Téléphone mal formaté | Pas 10 chiffres, ne commence pas par 0 |
| 5 | Date de naissance invalide | Date future, format incorrect |
| 6 | Âge incohérent | Valeur négative ou > 100 ans |
| 7 | Code postal hors plage | Hors de la plage 01000–98999 |
| 8 | Salaire aberrant | Valeur négative ou > 500 000 € |

### Étape 2 — Nettoyage automatisé

L'agent a produit `nettoyer.py` : un script Python qui applique une règle de validation
pour chaque champ, avec rapport de nettoyage détaillé.

**Résultat : 17 lignes valides conservées sur 30 — 13 lignes supprimées, toutes justifiées.**

### Étape 3 — Dashboard interactif

L'agent a généré `generate_dashboard.py` qui produit un fichier HTML autonome
avec trois visualisations Plotly et quatre KPI cards, sans serveur ni dépendance externe.

---

## Résultats

| Indicateur | Valeur |
|---|---|
| Clients après nettoyage | 17 |
| Salaire moyen | ~48 500 € |
| Âge moyen | ~37 ans |
| Villes représentées | 11 |

### Dashboard (extrait)

- **KPI cards** — Total clients · Salaire moyen · Âge moyen · Nb villes
- **Répartition par ville** — Qui vient d'où (Paris, Lyon, Toulouse…)
- **Tranches de salaire** — Distribution en 6 tranches de 10 k€
- **Pyramide des âges** — Répartition par décennie

> Toutes les visualisations sont interactives : zoom, hover, export PNG.

---

## Fichiers du projet

```
mon-agent/
├── clients_data.csv          ← Données source brutes (30 lignes, non nettoyées)
├── nettoyer.py               ← Script de nettoyage (8 règles de validation)
├── clients_nettoye.csv       ← Données propres (17 lignes)
├── generate_dashboard.py     ← Générateur du dashboard HTML
├── dashboard_clients.html    ← Dashboard final (ouvrir dans un navigateur)
└── README.md                 ← Ce fichier
```

---

## Stack technique

| Outil | Rôle |
|---|---|
| Python 3 | Langage principal |
| pandas | Manipulation et nettoyage des données |
| Plotly | Visualisations interactives |
| HTML/CSS | Mise en page du dashboard |
| Claude Code (Anthropic) | Agent IA qui pilote l'ensemble du pipeline |

---

## Ce que ce projet démontre

- **Maîtrise d'un workflow data de bout en bout** : ingestion → qualité → nettoyage → visualisation
- **Adoption des outils IA nouvelle génération** pour accélérer le travail data
- **Pensée analytique** : définir des règles métier claires avant d'automatiser
- **Autonomie technique** : pipeline 100 % local, aucune dépendance cloud

---

*Réalisé par Mohamed — Data Professional · Apprentissage Agents IA · Mai 2026*
