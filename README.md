# 🚢 Pipeline de données — Analyse Titanic

## Description
Pipeline ETL automatisé pour analyser les données des passagers du Titanic.

## Ce que fait ce projet
- 📥 Téléchargement automatique des données depuis internet
- 🧹 Nettoyage et transformation des données avec Pandas
- 💾 Stockage dans une base de données SQLite
- 📊 Analyse statistique et visualisation

## Technologies utilisées
- Python
- Pandas
- SQLite
- Matplotlib
- Requests

## Résultats
- Taux de survie global : 40.4%
- Les femmes ont survécu à 75% vs 20% pour les hommes
- La 1ère classe avait 65% de survie vs 24% en 3ème classe

## Comment lancer le projet
```bash
pip install pandas requests matplotlib
python pipeline.py
```