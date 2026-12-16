from pathlib import Path
import sqlite3
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
# Define BASE directory
BASE = Path(__file__).resolve().parent
df = pd.read_csv(
    BASE / "etudiants_mgsi.csv",
    sep=";",
    encoding="utf-8",
    na_values=["?", "NA", "-"],
    parse_dates=["Date"]
)
print(df.head(4))
print(df.shape)
print(df.dtypes)
print(df.tail(3))
print(df.columns)
print(df.dtypes)
df.info() 
df.describe()
print("les étudiants du MGSI-1:\n", df[df["Classe"] == "MGSI-A"])
#Exercice 2 – Passer du CSV à Excel, JSON et SQLite
# Étape 1 – Préparer les trois formats à partir de df
df.to_excel(BASE / "notes.xlsx", sheet_name="MGSI", index=False)

df.to_json(BASE / "notes.json", orient="records",
force_ascii=False, date_format="iso")
with sqlite3.connect(BASE / "ecole.db") as cn:
  df.to_sql("etudiants", cn, if_exists="replace", index=False)
# Étape 2 – Réimporter et vérifier
a = pd.read_excel(BASE / "notes.xlsx", sheet_name="MGSI")
b = pd.read_json(BASE / "notes.json", orient="records")
with sqlite3.connect(BASE / "ecole.db") as cn:
  c = pd.read_sql("SELECT * FROM etudiants", cn)
print(a.shape, b.shape, c.shape)
with sqlite3.connect(BASE / "ecole.db") as cn:
  c_b = pd.read_sql("SELECT * FROM etudiants WHERE Classe = 'MGSI-B'", cn)
print(df["Date"].dtype)
print("les etudiants du MGSI-B", c_b)
print("Type Date dans Excel :", a["Date"].dtype)
print("Type Date dans JSON :", b["Date"].dtype)
print("Type Date dans SQLite :", c["Date"].dtype)
c["Date"] = pd.to_datetime(c["Date"])
print("Type Date dans SQLite :", c["Date"].dtype)
# Exercice 3 – Exporter les résultats avec des paramètres adaptés
# Étape 1 – Créer les fichiers de sortie
df.to_csv(
    BASE / "export_mgsi.csv",
    sep=";",
    index=False,
    encoding="utf-8"
)
df.to_excel(
    BASE / "export_mgsi.xlsx",
    sheet_name="Donnees",
    index=False
)
df.to_json(
    BASE / "export_mgsi.json",
    orient="records",
    force_ascii=False
)
# 1. Afficher les dimensions du DataFrame
print("Dimensions du DataFrame original :", df.shape)
# 2. Relire le CSV exporté et comparer les dimensions
df_csv = pd.read_csv(
    BASE / "export_mgsi.csv",
    sep=";",
    encoding="utf-8"
)
print("Dimensions du CSV relu :", df_csv.shape)

print("Dimensions identiques :", df.shape == df_csv.shape)
# 3. Refaire un export CSV avec index=True
df.to_csv(
    BASE / "export_mgsi_index.csv",
    sep=";",
    index=True,
    encoding="utf-8"
)
df_index = pd.read_csv(
    BASE / "export_mgsi_index.csv",
    sep=";",
    encoding="utf-8"
)
print("Dimensions du CSV avec index :", df_index.shape)
print(df_index.head())
# 4. Renommer la feuille Excel Donnees en Notes
from openpyxl import load_workbook
fichier = BASE / "export_mgsi.xlsx"
wb = load_workbook(fichier)
ws = wb["Donnees"]
ws.title = "Notes"
wb.save(fichier)
print("Nom de la feuille Excel :", wb.sheetnames)
# Exercice 4 – Transformer les colonnes d’un DataFrame
# Étape 1 – Travailler sur une copie
travail = df.copy()
travail["Admis"] = travail["Note"] >= 10
travail["Note_100"] = travail["Note"] * 5
travail = travail.rename(columns={"Heures": "Heures_Travail"})
print(travail[["Id", "Note", "Admis", "Note_100"]].head())
travail["Bonus"] = (travail["Note"] + 2).clip(upper=20)
travail["Age"] = travail["Age"].astype("Int64")
travail = travail.drop(columns=["Note_100"])
print(travail[["Id", "Note", "Admis", "Bonus", "Age"]].head())
print("les collones du travail", travail.columns)
print("les collones du df", df.columns)
travail["Admis"] = (
    (travail["Note"] >= 10)
    .mask(travail["Note"].isna(), pd.NA)
    .astype("boolean")
)
# Exercice 5 – Gérer les lignes, les index et le tri
# Étape 1 – Ajouter une ligne avec concat
ajout = pd.DataFrame([{
"Id": "E025", "Nom": "Reda", "Classe": "MGSI-B",
"Age": 22, "Note": 15, "Heures": 13,
"Date": pd.Timestamp("2026-10-05")
}])
lignes = pd.concat([df, ajout], ignore_index=True)
print(lignes.tail(2))
print(lignes.shape)
admis = df[df["Note"] >= 10]

tri = admis.sort_values(
    by="Note",
    ascending=False
)

print(tri.head(5))
print(lignes.shape)
lignes = lignes.drop(index=24)
admis = df[df["Note"] >= 10].sort_values("Note", ascending = False).head(5)
print(admis)
admis = df[df["Note"] >= 10]

tri = admis.sort_values(
    by="Note",
    ascending=False
)
print(tri.head(5))
admis = admis.reset_index(drop = True)
tri = df.sort_values(by=["Classe", "Note"],
ascending=[True, False])
print(tri[["Id", "Classe", "Note"]].head(8))
# Exercice 6 – Calcul vectorisé, map et apply
# Partie A – Calculs élément par élément
calc = df.copy()
calc["Notes_majeurés"] = (calc["Note"] + 1 ).clip(upper = 20)
calc["Classes_Code"] = calc["Classe"].map({"MGSI-A": 1, "MGSI-B": 2, "MGSI-C": 3}) 
calc["Charge"] = calc["Heures"] / 5 
def mention(note):
  if pd.isna(note) :
    return "Non renseignee"
  elif note >= 14:
    return "Bien"
  elif note >= 10:
    return "Passable"
  else:
    return "Insuffisant"
calc["Mention"] = calc["Note"].apply(mention)
def situation(ligne):
    if pd.isna(ligne["Note"]) or pd.isna(ligne["Heures"]):
        return "A examiner"
    return "Alerte" if ligne["Note"] < 10 else "OK"
#Exercice 7 – Détecter et quantifier les valeurs manquantes
#Étape 1 – Produire un état de qualité.
print(df.isna().sum())
print((100 * df.isna().mean()).round(1))
incompletes = df[df.isna().any(axis=1)]
print(incompletes[["Id", "Age", "Note", "Heures"]])
print("Le nombre total de cellules manquantes = ", df.isna().sum().sum())
notes_manquants = df.loc[df["Note"].isna(), ["Nom", "Id"]]
print("les noms et identifiants des étudiants ayant une note manquante\n", notes_manquants[["Nom", "Id"]])
recap = pd.DataFrame({
  "Nombre_NA" : df.isna().sum() , 
  "Pourcentage_NA ": (df.isna().mean()*100).round(1)
  })
print(recap)

