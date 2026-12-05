"""
Exercice 3 — Calculer une moyenne malgré les valeurs invalides.
Renvoie (moyenne, nombre_de_rejets). Si aucune valeur n'est valide,
la moyenne renvoyée est None.
"""

def moyenne_valide(valeurs):
    somme = 0.0
    nombre_valides = 0
    nombre_rejets = 0

    for valeur in valeurs:
        try:
            nombre = float(valeur)
        except (ValueError, TypeError):
            nombre_rejets += 1
        else:
            somme += nombre
            nombre_valides += 1

    if nombre_valides == 0:
        return None, nombre_rejets

    return somme / nombre_valides, nombre_rejets


if __name__ == "__main__":
    donnees = ["12", "15.5", "abc", "", "18", None]
    print(moyenne_valide(donnees))
