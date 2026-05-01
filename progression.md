# Progression — 2026-04-30

## Accompli aujourd'hui

1. **Environnement configuré** — CLAUDE.md créé avec le profil Mohamed (data pro Power BI, apprentissage agents IA, Windows + Python), préférences mémorisées pour les prochaines sessions.

2. **Données importées** — `clients_data.csv` (30 lignes) copié depuis `C:\Users\DELL` vers `C:\projets\mon-agent`.

3. **Audit qualité** — 8 types de problèmes identifiés : doublons, nom manquant, emails invalides, téléphones mal formatés, date invalide/future, âge incohérent, code postal hors plage, salaires aberrants.

4. **Pipeline de nettoyage** — Script `nettoyer.py` développé avec validation sur chaque champ (regex téléphone/email, plage code postal 01000–98999, salaire ≤ 500 000 €, date non future).

5. **Données propres produites** — `clients_nettoye.csv` généré : 17 lignes valides conservées sur 30 (13 lignes supprimées, toutes justifiées).

## Prochaines étapes

1. **Rapport HTML interactif** — Générer un dashboard style Power BI à partir de `clients_nettoye.csv` (répartition par ville, tranche de salaire, âge) avec Plotly.

2. **Premier agent IA** — Créer un agent capable de répondre à des questions sur les données clients en langage naturel (ex. : "Quel est le salaire moyen à Lyon ?").

3. **Enrichissement des données** — Ajouter des colonnes calculées utiles (tranche d'âge, région à partir du code postal, ancienneté client).

4. **Automatisation du nettoyage** — Rendre `nettoyer.py` générique pour traiter n'importe quel CSV entrant, pas seulement clients.

5. **Déploiement local** — Packager l'agent + rapport HTML dans une interface simple (Streamlit ou Flask) utilisable sans ligne de commande.
