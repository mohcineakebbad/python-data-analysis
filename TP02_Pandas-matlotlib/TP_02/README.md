# TP 02 : Pandas et Matplotlib

Manipulation, nettoyage, export et visualisation des données d’étudiants MGSI (24 étudiants, 3 classes : MGSI-A, MGSI-B et MGSI-C).

## Prérequis

Python 3 et les bibliothèques suivantes :

```bash
pip install pandas numpy matplotlib seaborn openpyxl
```

`sqlite3` et `pathlib` sont inclus avec Python.

## Exécution

Depuis le dossier `Pandas-matlotlib` :

```bash
python TP02_Pandas.py
python dashboard_mgsi.py
```

`dashboard_mgsi.py` affiche trois graphiques : fermez chaque fenêtre pour continuer l’exécution. Les scripts écrasent les fichiers de sortie existants.

## Données source

`etudiants_mgsi.csv` : séparateur `;`, encodage UTF-8. Les valeurs `?`, `NA` et `-` sont lues comme manquantes.

| Colonne | Description |
|---|---|
| `Id` | Identifiant de l’étudiant |
| `Nom` | Nom |
| `Classe` | MGSI-A, MGSI-B ou MGSI-C |
| `Age` | Âge |
| `Note` | Note sur 20 |
| `Heures` | Heures de travail |
| `Date` | Date (AAAA-MM-JJ) |

## `TP02_Pandas.py` : les exercices

1. **Chargement et exploration** : `head`, `tail`, `shape`, `dtypes`, `info`, `describe`, filtrage d’une classe.
2. **Formats** : export vers Excel, JSON et SQLite, réimport et vérification des types de dates.
3. **Paramètres d’export** : CSV avec et sans index, renommage de la feuille Excel en `Notes`.
4. **Transformation de colonnes** : `Admis`, `Note_100`, `Bonus`, renommage, conversion et suppression.
5. **Lignes, index et tri** : `concat`, `drop`, `reset_index`, `sort_values`.
6. **Calcul vectorisé, `map` et `apply`** : note majorée, code de classe, charge, mention.
7. **Valeurs manquantes** : nombre et pourcentage par colonne, lignes incomplètes.

## `dashboard_mgsi.py` : tableau de bord

- Produit un tableau de qualité des données.
- Calcule l’effectif, la moyenne et la médiane des notes par classe.
- Ajoute la colonne `Resultat` : `Admis` (note ≥ 10), `Ajourné` ou `Non évalué`.
- Remplace les valeurs manquantes de `Age`, `Note` et `Heures` par la médiane dans une copie nettoyée. `Resultat`, les indicateurs et les graphiques reposent sur les données d’origine.
- Trace les graphiques, exporte les résultats puis vérifie leurs dimensions.

## Résultats

| Classe | Effectif | Note moyenne | Note médiane |
|---|---|---|---|
| MGSI-A | 8 | 12,43 | 13,0 |
| MGSI-B | 8 | 13,14 | 14,0 |
| MGSI-C | 8 | 12,50 | 12,5 |

Les colonnes `Age`, `Note` et `Heures` contiennent chacune 2 valeurs manquantes (8,33 %), soit 6 cellules au total.

## Fichiers générés

| Fichier | Script | Contenu |
|---|---|---|
| `notes.xlsx`, `notes.json`, `ecole.db` | `TP02_Pandas.py` | Données en Excel (feuille `MGSI`), JSON et SQLite (table `etudiants`) |
| `export_mgsi.csv`, `.xlsx`, `.json` | `TP02_Pandas.py` | Exports paramétrés |
| `export_mgsi_index.csv` | `TP02_Pandas.py` | CSV avec index (une colonne de plus) |
| `DataFrame_nettoye.csv` | `dashboard_mgsi.py` | Données nettoyées |
| `indicateurs_classe.json` | `dashboard_mgsi.py` | Indicateurs par classe |
| `figures/moyenne_par_classe.png` | `dashboard_mgsi.py` | Diagramme en barres |
| `figures/distribution_notes.png` | `dashboard_mgsi.py` | Histogramme des notes |
| `figures/relation_heures_notes.png` | `dashboard_mgsi.py` | Nuage de points heures / notes |

## Remarque

SQLite ne possède pas de type date natif : la colonne `Date` est relue comme du texte et doit être reconvertie avec `pd.to_datetime`.

## Auteur

*Nom, prénom et filière à compléter.*
