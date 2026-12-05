"""
Exercice 2 — Prédire avant d'exécuter
Prévoir les quatre lignes affichées par les appels à tester().
"""

def tester(valeur):
    try:
        resultat = 100 // int(valeur)
    except ValueError:
        print("A", end=" ")
        resultat = -1
    except ZeroDivisionError:
        print("B", end=" ")
        resultat = 0
    else:
        print("C", end=" ")
    finally:
        print("D", end=" ")
    return resultat


if __name__ == "__main__":
    print(tester("7"))
    print(tester("0"))
    print(tester("sept"))
    print(tester("-3"))

    # Résultats attendus :
    # C D 14
    # B D 0
    # A D -1
    # C D -34
