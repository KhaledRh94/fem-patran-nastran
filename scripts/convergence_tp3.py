"""TP3 – Étude de convergence au maillage (ferrure en flexion, Patran/Nastran).

Trace le déplacement et la contrainte de Von Mises maximaux en fonction de la
taille d'élément a, pour les éléments HEX8, HEX20, TET4 et TET10.

Usage : python scripts/convergence_tp3.py
"""
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

TP = Path(__file__).resolve().parents[1] / "tp3-convergence-maillage"
data = np.genfromtxt(TP / "data" / "convergence_flexion.csv", delimiter=",",
                     names=True, dtype=None, encoding="utf-8")

styles = {"HEX8": ("#1f5fa8", "o--"), "HEX20": ("#1f5fa8", "o-"),
          "TET4": ("#e07b00", "s--"), "TET10": ("#e07b00", "s-")}

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.2))
for elem, (color, style) in styles.items():
    d = data[data["element"] == elem]
    ax1.plot(d["taille_a"], d["deplacement_max_e4"], style, color=color, label=elem)
    ax2.plot(d["taille_a"], d["von_mises_max_e3"], style, color=color, label=elem)

for ax, titre, ylabel in [
    (ax1, "Déplacement maximal", "u_max (×10⁻⁴)"),
    (ax2, "Contrainte de Von Mises maximale", "σ_VM max (×10³)"),
]:
    ax.set_xlabel("Taille d'élément a")
    ax.set_ylabel(ylabel)
    ax.set_title(titre)
    ax.invert_xaxis()  # maillage de plus en plus fin vers la droite
    ax.grid(alpha=0.3)
    ax.legend()

fig.suptitle("Convergence au maillage – éléments linéaires (pointillés) vs quadratiques (traits pleins)")
fig.tight_layout()
out = TP / "figures" / "convergence_maillage.png"
fig.savefig(out, dpi=150)
print(f"Figure enregistrée : {out}")
