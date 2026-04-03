import requests
import pandas as pd
import sqlite3

# 1. TÉLÉCHARGEMENT DES DONNÉES
print(" Téléchargement des données...")
url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
response = requests.get(url)

with open("titanic.csv", "wb") as f:
    f.write(response.content)
print(" Données téléchargées !")

# 2. CHARGEMENT ET NETTOYAGE
print("\n Nettoyage des données...")
df = pd.read_csv("titanic.csv")

print(f"Nombre de lignes avant nettoyage : {len(df)}")

# Supprimer les lignes avec des valeurs manquantes
df = df.dropna(subset=["Age", "Embarked"])

# Garder seulement les colonnes utiles
df = df[["PassengerId", "Survived", "Pclass", "Name", "Sex", "Age", "Fare"]]

print(f"Nombre de lignes après nettoyage : {len(df)}")
print(" Données nettoyées !")

# 3. STOCKAGE DANS LA BASE DE DONNÉES
print("\n Stockage dans la base de données...")
conn = sqlite3.connect("titanic.db")
df.to_sql("passagers", conn, if_exists="replace", index=False)
conn.close()
print("Données stockées dans titanic.db !")

# 4. VÉRIFICATION
print("\n Aperçu des données :")
conn = sqlite3.connect("titanic.db")
result = pd.read_sql("SELECT * FROM passagers LIMIT 5", conn)
conn.close()
print(result)

print("\n Pipeline terminé avec succès !")
# 5. ANALYSE STATISTIQUE
print("\n Analyse des données :")
conn = sqlite3.connect("titanic.db")
df = pd.read_sql("SELECT * FROM passagers", conn)
conn.close()

taux_survie = df["Survived"].mean() * 100
print(f"Taux de survie global : {taux_survie:.1f}%")

survie_par_sexe = df.groupby("Sex")["Survived"].mean() * 100
print(f"\nTaux de survie par sexe :")
print(survie_par_sexe)

survie_par_classe = df.groupby("Pclass")["Survived"].mean() * 100
print(f"\nTaux de survie par classe :")
print(survie_par_classe)
# 6. VISUALISATION
import matplotlib.pyplot as plt

print("\n Création des graphiques...")

fig, axes = plt.subplots(1, 3, figsize=(15, 5))
fig.suptitle("Analyse des survivants du Titanic", fontsize=16)

# Graphique 1 — Survie global
axes[0].bar(["Décédés", "Survivants"],
            [len(df[df["Survived"]==0]), len(df[df["Survived"]==1])],
            color=["#e74c3c", "#2ecc71"])
axes[0].set_title("Survie globale")
axes[0].set_ylabel("Nombre de passagers")

# Graphique 2 — Survie par sexe
survie_sexe = df.groupby("Sex")["Survived"].mean() * 100
axes[1].bar(survie_sexe.index, survie_sexe.values,
            color=["#e74c3c", "#2ecc71"])
axes[1].set_title("Taux de survie par sexe")
axes[1].set_ylabel("Taux de survie (%)")

# Graphique 3 — Survie par classe
survie_classe = df.groupby("Pclass")["Survived"].mean() * 100
axes[2].bar(["1ère classe", "2ème classe", "3ème classe"],
            survie_classe.values,
            color=["#2ecc71", "#f39c12", "#e74c3c"])
axes[2].set_title("Taux de survie par classe")
axes[2].set_ylabel("Taux de survie (%)")

plt.tight_layout()
plt.savefig("analyse_titanic.png")
plt.show()

print(" Graphique sauvegardé : analyse_titanic.png")