"""
Exercice 4 — Calculer l'indice de masse corporelle (IMC).
IMC = poids en kg / (taille en mètre ** 2).
"""

def calculer_imc(poids_kg, taille_m):
    if poids_kg <= 0:
        raise ValueError("Le poids doit être strictement positif.")
    if not 0.5 <= taille_m <= 2.5:
        raise ValueError(
            "La taille doit être comprise entre 0,5 m et 2,5 m. "
            "Saisissez la taille en mètres, par exemple 1.75."
        )

    return poids_kg / (taille_m ** 2)


if __name__ == "__main__":
    tests = [(70, 1.75), (70, 175), (-2, 1.6), (54, 1.62)]

    for poids, taille in tests:
        try:
            imc = calculer_imc(poids, taille)
        except ValueError as erreur:
            print(f"Erreur pour ({poids}, {taille}) : {erreur}")
        else:
            print(f"IMC pour ({poids}, {taille}) : {imc:.1f}")
