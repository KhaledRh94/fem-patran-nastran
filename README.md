# Analyses éléments finis – MSC Patran / Nastran

![Patran/Nastran](https://img.shields.io/badge/MSC-Patran%20%2F%20Nastran-c8102e) ![Python](https://img.shields.io/badge/Python-validation-3776AB?logo=python&logoColor=white) ![IPSA](https://img.shields.io/badge/IPSA-M%C3%A9422%20Calcul%20des%20structures-0b3d91)

Deux travaux pratiques de **calcul de structures par la méthode des éléments finis (MEF)**. On y trouve la préparation du modèle sous **Patran**, la résolution sous **Nastran**, le post-traitement des résultats et leur **validation par des solutions analytiques**, recalculées en Python.

> Projets académiques, cours Mé422 *Calcul numérique en mécanique des structures*, IPSA (mars 2026). Réalisés par Khaled Rahmani et Mohammed Ziani.

| TP | Sujet | Points clés |
|---|---|---|
| [TP3](#tp3--convergence-au-maillage-hex--tet) | Ferrure en acier sous flexion et sous pression | HEX8 / HEX20 / TET4 / TET10, étude de convergence |
| [TP4](#tp4--analyse-thermique-et-thermomécanique) | Dilatation thermique, conduction et convection | Écart de 0,03 % à 1,5 % avec la théorie |

---

## TP3 – Convergence au maillage HEX / TET

Une ferrure (chape) en acier (E = 210 GPa, ν = 0,3, R₀,₂ = 235 MPa) est encastrée d'un côté et chargée au niveau de l'alésage, en **flexion** puis en **pression**. Quatre types d'éléments sont comparés, chacun avec trois tailles de maille : a = 0,5 ; 0,25 ; 0,125.

<p align="center">
  <img src="tp3-convergence-maillage/figures/geometrie_maillage.png" width="40%" alt="Géométrie et maillage">
  <img src="tp3-convergence-maillage/figures/hex20_von_mises_flexion.png" width="55%" alt="Von Mises HEX20">
</p>

<p align="center"><img src="tp3-convergence-maillage/figures/convergence_maillage.png" width="90%" alt="Convergence au maillage"></p>

**Ce qu'il faut retenir :**
- Le **déplacement** converge vite quel que soit l'élément. La **contrainte maximale**, concentrée au bord du trou, dépend beaucoup de la formulation.
- **HEX20** est déjà convergé sur le maillage grossier. Les éléments linéaires ont besoin d'un maillage bien plus fin.
- **TET4** sous-estime fortement la contrainte en flexion. C'est l'effet de *shear locking* : l'élément linéaire est trop raide et ne reproduit pas une déformée courbe.
- La contrainte au bord du trou dépasse R₀,₂ en flexion : la pièce est **sous-dimensionnée** pour ce cas de charge. En pression, elle reste dans le domaine élastique.

Données : [`data/convergence_flexion.csv`](tp3-convergence-maillage/data/convergence_flexion.csv) (valeurs maximales relevées dans Patran) · Rapport : [PDF](tp3-convergence-maillage/rapport/Rapport_TP3_Patran.pdf)

---

## TP4 – Analyse thermique et thermomécanique

### 1. Tube en aluminium chauffé (encastré-libre)
<p align="center">
  <img src="tp4-thermomecanique/figures/cylindre_deplacement_105C.png" width="48%" alt="Déplacement thermique">
  <img src="tp4-thermomecanique/figures/cylindre_contrainte_105C.png" width="48%" alt="Contrainte thermique">
</p>

L'allongement libre vaut u = α·ΔT·L. Le seuil d'écart de température qui amènerait la contrainte bloquée E·α·ΔT à R₀,₂ est **ΔT = 93,4 °C**. Le tube a été simulé à 105 °C puis à 120 °C, soit au-delà de ce seuil.

### 2. Mur plan : conduction puis convection
La température de la face extérieure, calculée analytiquement à partir de l'égalité φ_cond = φ_conv, vaut **117,9 °C**. Le modèle éléments finis donne **118 °C**.

<p align="center"><img src="tp4-thermomecanique/figures/mur_temperature.png" width="60%" alt="Champ de température"></p>

### 3. Mur composite de four (alumine, kaolin, briques)
Calcul de l'épaisseur d'isolant nécessaire (e₂ = **38,7 cm**) et de la température extérieure, en 1D puis en 3D.

<p align="center">
  <img src="tp4-thermomecanique/figures/mur_composite_3d.png" width="40%" alt="Mur composite 3D">
  <img src="tp4-thermomecanique/figures/mur_composite_profil.png" width="55%" alt="Profil de température">
</p>

### Validation analytique

| Cas | Analytique | Éléments finis | Écart |
|---|---|---|---|
| Allongement du tube à 105 °C | 0,663 mm | 0,673 mm | 1,5 % |
| Allongement du tube à 120 °C | 0,780 mm | 0,792 mm | 1,5 % |
| Température de surface du mur | 117,86 °C | 118 °C | 0,12 % |
| Température extérieure du four | 61,08 °C | 61,1 °C | 0,03 % |

Rapport : [PDF](tp4-thermomecanique/rapport/Rapport_TP4_Patran.pdf)

---

## Reproduire les figures et les vérifications

```bash
pip install -r requirements.txt
python scripts/convergence_tp3.py   # courbes de convergence TP3
python scripts/validation_tp4.py    # comparaison EF / analytique TP4
```

## Structure
```
├── tp3-convergence-maillage/   # données, figures et rapport du TP3
├── tp4-thermomecanique/        # figures et rapport du TP4
└── scripts/                    # post-traitement et validation en Python
```

**Outils :** MSC Patran · MSC Nastran · Python (NumPy, Matplotlib)
