"""TP4 – Validation analytique des calculs thermiques Patran/Nastran.

Compare les résultats éléments finis du rapport aux solutions analytiques :
  1. dilatation libre d'un tube en aluminium encastré-libre ;
  2. température de surface d'un mur (conduction + convection) ;
  3. mur composite de four (3 couches en série).

Usage : python scripts/validation_tp4.py
"""


def ecart(ef, analytique):
    return abs(ef - analytique) / abs(analytique) * 100


print("=== Exercice 1 : tube en dilatation libre ===")
E, alpha, L, R02 = 70e9, 13e-6, 0.6, 85e6
for t_final, u_ef in [(105, 6.73e-4), (120, 7.92e-4)]:
    dT = t_final - 20
    u = alpha * dT * L
    print(f"T = {t_final} °C : u analytique = {u * 1e3:.3f} mm | "
          f"u EF = {u_ef * 1e3:.3f} mm | écart = {ecart(u_ef, u):.1f} %")
dT_lim = R02 / (E * alpha)
print(f"ΔT limite si la dilatation était bloquée (σ = E·α·ΔT = R0,2) : {dT_lim:.1f} °C")

print("\n=== Exercice 2 : mur plan, conduction + convection ===")
T1, lam, e, h, T_inf = 350.0, 1.2, 0.15, 20.0, 25.0
T2 = (lam / e * T1 + h * T_inf) / (h + lam / e)
flux = h * (T2 - T_inf)
print(f"T2 analytique = {T2:.2f} °C | T2 EF = 118 °C | écart = {ecart(118, T2):.2f} %")
print(f"Densité de flux φ = {flux:.0f} W/m²")

print("\n=== Exercice 3 : mur composite de four ===")
Ti, Ta, Tb = 982.0, 938.0, 138.0
e1, l1, l2, e3, l3 = 0.15, 1.62, 0.23, 0.225, 1.39
R1, R3 = e1 / l1, e3 / l3
phi = (Ti - Ta) / R1
e2 = l2 * (Ta - Tb) / phi
Te = Tb - phi * R3
print(f"Flux traversant φ = {phi:.0f} W/m²")
print(f"Épaisseur de kaolin e2 = {e2 * 100:.1f} cm")
print(f"Température extérieure Te analytique = {Te:.2f} °C | EF = 61.1 °C | "
      f"écart = {ecart(61.1, Te):.2f} %")
