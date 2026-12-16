from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
BASE = Path(__file__).resolve().parent
FIG = BASE / "figures"
FIG.mkdir(exist_ok=True)
# 1. Chargement des données
ds = pd.read_csv(
    BASE / "etudiants_mgsi.csv",
    encoding="utf-8",
    sep=";",
    na_values=["?", "NA", "-"],
    parse_dates=["Date"]
)
print("--- Données originales ---")
print(ds)
# 2. Tableau de qualité
qualite = pd.DataFrame({
    "Nombre de valeurs manquantes": ds.isna().sum(),
    "Pourcentage de valeurs manquantes": (
        ds.isna().mean() * 100
    ).round(2)
})
print("--- Tableau de qualité ---")
print(qualite)
# 3. Moyenne et médiane des notes par classe
indicateurs = (
    ds.groupby("Classe", dropna=False)
    .agg(
        Effectif=("Id", "count"),
        Note_Moyenne=("Note", "mean"),
        Note_Mediane=("Note", "median")
    )
    .round(2)
)
print("--- Indicateurs par classe ---")
print(indicateurs)
# 4. Création de la colonne Resultat
ds["Resultat"] = np.select(
    [
        ds["Note"].isna(),
        ds["Note"] >= 10
    ],
    [
        "Non évalué",
        "Admis"
    ],
    default="Ajourné"
)
print("--- Résultats des étudiants ---")
print(ds[["Id", "Note", "Resultat"]])
# 5. Création du DataFrame nettoyé
columns = ["Age", "Note", "Heures"]
ds_netoy = ds.copy()
for col in columns:
    ds_netoy[col] = ds_netoy[col].fillna(
        ds_netoy[col].median()
    )
print("--- DataFrame nettoyé ---")
print(ds_netoy)
print("--- Valeurs manquantes après nettoyage ---")
print(ds_netoy[columns].isna().sum())
# 6. Graphique : moyenne des notes par classe
moy_classe = ds.groupby("Classe")["Note"].mean()
plt.figure(figsize=(8, 5))
plt.bar(
    moy_classe.index,
    moy_classe.values,
    color="teal"
)
plt.xlabel("Classe")
plt.ylabel("Moyenne des notes")
plt.title("Moyenne des notes par classe")
plt.tight_layout()
plt.savefig(FIG / "moyenne_par_classe.png", dpi=360)
plt.show()
# 7. Graphique : distribution des notes
plt.figure(figsize=(8, 5))
plt.hist(
    ds["Note"].dropna(),
    bins=range(0, 21, 5),
    edgecolor="white"
)
plt.xlabel("Note / 20")
plt.ylabel("Nombre d'étudiants")
plt.title("Distribution des notes")
plt.tight_layout()
plt.savefig(FIG / "distribution_notes.png", dpi=360)
plt.show()
# 8. Graphique : relation entre Heures et Note
plt.figure(figsize=(8, 5))
plt.scatter(
    ds["Heures"],
    ds["Note"],
    color="teal"
)
plt.xlabel("Heures de travail")
plt.ylabel("Note / 20")
plt.title("Relation entre les heures de travail et les notes")
plt.tight_layout()
plt.savefig(FIG / "relation_heures_notes.png", dpi=360)
plt.show()
# 9. Exportation du DataFrame nettoyé en CSV
ds_netoy.to_csv(
    BASE / "DataFrame_nettoye.csv",
    index=False,
    encoding="utf-8"
)
# 10. Exportation des indicateurs par classe en JSON
indicateurs.to_json(
    BASE / "indicateurs_classe.json",
    orient="index",
    force_ascii=False,
    indent=4
)
# 11. Réimportation du fichier CSV
ds_verif = pd.read_csv(
    BASE / "DataFrame_nettoye.csv",
    parse_dates=["Date"]
)
# 12. Réimportation du fichier JSON
indicateurs_json = pd.read_json(
    BASE / "indicateurs_classe.json",
    orient="index"
)
# 13. Comparaison des dimensions
print("--- Vérification des fichiers générés ---")
print("Dimensions du DataFrame original :", ds.shape)
print("Dimensions du CSV réimporté :", ds_verif.shape)
print("Dimensions des indicateurs :", indicateurs.shape)
print("Dimensions du JSON réimporté :", indicateurs_json.shape)
print(
    "CSV identique en dimensions :",
    ds.shape == ds_verif.shape
)
print(
    "JSON identique en dimensions :",
    indicateurs.shape == indicateurs_json.shape
)
