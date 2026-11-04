import pandas as pd
import numpy as np

# ==================== EXERCICE 1 ====================

# A- Création d'une Series simple et découverte de ses propriétés
notes = pd.Series([14, 17, 11, 16, 9])

print(notes)
print(type(notes))       # Type de l'objet
print(notes.values)     # Valeurs de la Series
print(notes.dtype)      # Type des données
print(notes.index)      # Index de la Series
print(len(notes))       # Nombre d'éléments

# B- Création d'une Series avec des index personnalisés
notes = pd.Series(
    [14, 17, 11, 16, 9],
    index=["Ali", "Sara", "Omar", "Lina", "Yassine"],
    name="Note_Python"
)

print(notes)

# Accès aux éléments avec les index personnalisés (loc)
print("note de Ali est: ", notes.loc["Ali"])
print("note de Lina est: ", notes.loc["Lina"])

# Accès aux éléments avec leurs positions (iloc)
print(notes.iloc[0])
print(notes.iloc[2])
print(notes.iloc[4])

# Création d'une deuxième Series
notes2 = pd.Series([14, 17, 11], index=["Ali", "Sara", "Omar"])


# ==================== EXERCICE 2 ====================

# Opérations arithmétiques sur une Series
print("notes +2 = ", notes + 2)
print("notes * 2 = ", notes * 2)

# Ajout d'un point bonus à chaque note
notes_bonus = notes + 1
print("nouvelle notes augmenté par 1 sont :", notes_bonus)

# Filtrage des notes selon une condition
mask = notes >= 15
print("notes supérior à 15 = ", notes[mask])
print("notes inférieures à 12 = ", notes[notes < 12])

# Calcul de la longueur de la Series et du nombre de notes >= 15
print("longeur du notes = ", len(notes))
print("longeur des notes supérieur où égale à 15 = ", len(notes[mask]))


# ==================== EXERCICE 3 ====================

# Création de deux Series avec des index différents
controle = pd.Series(
    [12, 14, 16, 10],
    index=["Ali", "Sara", "Omar", "Lina"]
)

projet = pd.Series(
    [15, 12, 18, 14],
    index=["Sara", "Omar", "Lina", "Yassine"]
)

# Addition des deux Series : pandas aligne automatiquement les index
resultat = controle + projet
print(resultat)

# Identification des valeurs manquantes
print(resultat.isna())
print(resultat.notna())

# Suppression des valeurs manquantes
print(resultat.dropna())

# Remplacement des valeurs manquantes par 0
print(resultat.fillna(0))


# ==================== EXERCICE 4 ====================

# A- Création d'un DataFrame à partir d'un dictionnaire
data = {
    "Nom": ["Ali", "Sara", "Omar", "Lina", "Yassine",
            "Nora", "Hamza", "Salma"],
    "Age": [21, 22, 20, 23, 21, 22, 20, 23],
    "Filiere": ["MGSI", "MGSI", "GI", "MGSI",
                "GI", "GI", "MGSI", "GI"],
    "Python": [14, 17, 11, 16, 9, 15, 12, 18],
    "Bases_de_donnees": [13, 16, 12, 15, 10, 14, 11, 17]
}

# Attribution d'un index personnalisé à chaque étudiant
df = pd.DataFrame(
    data,
    index=["E01", "E02", "E03", "E04",
           "E05", "E06", "E07", "E08"]
)

print(df)
print(type(df))          # Type de l'objet
print(df.index)         # Index des lignes
print(df.columns)       # Noms des colonnes
print(type(df["Python"]))  # Vérification du type d'une colonne

# B- Création d'un DataFrame à partir d'une liste de dictionnaires
rows = [
    {"Nom": "Ali", "Note": 14},
    {"Nom": "Sara", "Note": 17},
    {"Nom": "Omar"}
]

# Les informations absentes sont automatiquement remplacées par NaN
df_rows = pd.DataFrame(rows)
print(df_rows)

# Création d'un DataFrame à partir d'un tableau NumPy
matrice = np.array([[21, 14], [22, 17], [20, 11]])

df_np = pd.DataFrame(
    matrice,
    columns=["Age", "Python"],
    index=["Ali", "Sara", "Omar"]
)

print(df_np)


# ==================== EXERCICE 5 ====================

# Affichage des premières et dernières lignes du DataFrame
print(df.head(3))
print(df.tail(2))

# Informations générales sur le DataFrame
print(df.shape)       # Dimensions : nombre de lignes et de colonnes
print(df.dtypes)      # Types de données de chaque colonne
df.info()             # Informations détaillées sur le DataFrame

# Statistiques descriptives des colonnes numériques
print(df.describe())

# Calcul des statistiques de la colonne Python
print(df["Python"].mean())  # Moyenne
print(df["Python"].min())   # Minimum
print(df["Python"].max())   # Maximum


# ==================== EXERCICE 6 ====================

# Sélection d'une seule colonne
print(df["Python"])

# Sélection de plusieurs colonnes
print(df[["Nom", "Python"]])

# Sélection des lignes avec iloc (positions numériques)
print(df.iloc[0])
print(df.iloc[0:3])

# Sélection avec loc (index et noms des colonnes)
print(df.loc["E04", "Python"])

# Sélection avec iloc (position de la ligne et de la colonne)
print(df.iloc[3, 3])

# Filtrage des étudiants ayant une note Python >= 15
print(df[df["Python"] >= 15])

# Filtrage avec deux conditions (ET)
print(df[(df["Age"] >= 22) & (df["Python"] >= 15)])

# Filtrage avec deux conditions (OU)
print(df[(df["Filiere"] == "MGSI") | (df["Python"] >= 17)])


# ==================== EXERCICE 7 ====================

# Création d'une copie du DataFrame pour conserver l'original
df_incomplet = df.copy()

# Introduction de valeurs manquantes (NaN)
df_incomplet.loc["E03", "Python"] = np.nan
df_incomplet.loc["E06", "Bases_de_donnees"] = np.nan

# Identification des valeurs manquantes
print(df_incomplet.isna())
print(df_incomplet.isna().sum())  # Nombre de valeurs manquantes par colonne

# Remplacement des valeurs manquantes par la moyenne de chaque colonne
df_moyenne = df_incomplet.fillna({
    "Python": df_incomplet["Python"].mean(),
    "Bases_de_donnees": df_incomplet["Bases_de_donnees"].mean()
})

# Vérification après le remplacement
print(df_moyenne.isna().sum())


# ==================== EXERCICE 8 ====================

# 1- Contrôle initial du DataFrame

# Affichage des cinq premières lignes
print("Aperçu des 5 premières lignes :")
print(df.head())

# Affichage des dimensions du DataFrame
print("les dimensions ", df.shape)

# Vérification du type de l'objet
print("le type des valeurs: ", type(df))

# Affichage des statistiques descriptives
print("\nStatistiques descriptives :")
print(df.describe())

# 2- Sélection des étudiants de MGSI ayant une note Python >= 15
print(
    "les noms des étudiants ans lesquels leurs notes en python dépassent 15",
    df[(df["Python"] >= 15) & (df["Filiere"] == "MGSI")]
)

# 3- Sélection des étudiants ayant une note Python <= 12
print(
    "les noms des étudiants dont la note de Python est inférieure à 12",
    df[(df["Python"] <= 12)]
)

# 4- Calcul de la moyenne de chaque étudiant
df["Moyenne"] = (df["Python"] + df["Bases_de_donnees"]) / 2

# Sélection des étudiants ayant une moyenne >= 15
print(
    "les noms des étudiants ans lesquels leurs notes moyennes dépassent 15",
    df["Moyenne"] >= 15
)

# 5- Statistiques descriptives de la colonne Moyenne
print("\nStatistiques descriptives du Moyenne :")
print(df["Moyenne"].describe())