"""
LIVRABLE — Atelier 1 : la saisie fiable des livraisons
Yonnee Express

Ce programme permet de saisir de 1 à 20 livraisons, de vérifier chaque
information, de calculer les frais et d'afficher un récapitulatif.

Règles :
- Médina : 1000 F ; Plateau : 1500 F ; Yoff : 2000 F
- Parcelles : 2000 F ; Pikine : 2500 F
- Supplément de 500 F si le poids dépasse 5 kg
- Valeur du colis : de 500 F à 500 000 F
- Date au format JJ/MM/AAAA, non située dans le futur
"""

from datetime import date, datetime


# ---------------------------------------------------------------------
# Étape 1 — Règles de Yonnee Express (constantes)
# ---------------------------------------------------------------------

TARIFS = {
    "Médina": 1000,
    "Plateau": 1500,
    "Yoff": 2000,
    "Parcelles": 2000,
    "Pikine": 2500,
}

SUPPLEMENT_LOURD = 500
POIDS_LOURD = 5
MONTANT_MIN = 500
MONTANT_MAX = 500_000


# ---------------------------------------------------------------------
# Étape 2 — Lire un entier compris entre deux bornes
# ---------------------------------------------------------------------

def lire_entier(question, minimum, maximum):
    """Redemande la saisie jusqu'à obtenir un entier dans les bornes."""
    while True:
        texte = input(question).strip()

        try:
            nombre = int(texte)
        except ValueError:
            print(f"« {texte} » n'est pas un nombre entier.")
            continue

        if not minimum <= nombre <= maximum:
            print(f"Veuillez saisir un nombre entre {minimum} et {maximum}.")
            continue

        return nombre


# ---------------------------------------------------------------------
# Étape 3 — Vérifier et lire la valeur du colis
# ---------------------------------------------------------------------

def verifier_montant(montant):
    """
    Vérifie la valeur du colis.
    Lève ValueError si le montant est hors limites ; ne fait aucun affichage.
    """
    if not MONTANT_MIN <= montant <= MONTANT_MAX:
        raise ValueError(
            f"le montant doit être entre {MONTANT_MIN} et {MONTANT_MAX} F"
        )
    return montant


def lire_montant(question):
    """Lit un montant en autorisant les espaces comme séparateurs de milliers."""
    while True:
        texte = input(question).strip()
        texte_sans_espaces = texte.replace(" ", "")

        try:
            montant = int(texte_sans_espaces)
            return verifier_montant(montant)
        except ValueError as erreur:
            print(f"Montant refusé ({erreur}).")


# ---------------------------------------------------------------------
# Étape 4 — Lire et vérifier le poids
# ---------------------------------------------------------------------

def lire_poids(question):
    """Accepte un poids positif écrit avec un point ou une virgule."""
    while True:
        texte = input(question).strip()

        try:
            poids = float(texte.replace(",", "."))
        except ValueError:
            print(f"« {texte} » n'est pas un poids valide.")
            continue

        if poids <= 0:
            print("Le poids doit être positif.")
            continue

        return poids


# ---------------------------------------------------------------------
# Étape 5 — Lire et vérifier la date
# ---------------------------------------------------------------------

def lire_date(question):
    """Lit une date réelle au format JJ/MM/AAAA qui n'est pas dans le futur."""
    while True:
        texte = input(question).strip()

        try:
            jour = datetime.strptime(texte, "%d/%m/%Y").date()
        except ValueError:
            print(
                "Date invalide : utilisez le format JJ/MM/AAAA "
                "(par exemple 18/10/2026)."
            )
            continue

        if jour > date.today():
            print("Date invalide : la date d'une livraison ne peut pas être dans le futur.")
            continue

        return jour


# ---------------------------------------------------------------------
# Étape 6 — Lire le quartier et calculer les frais
# ---------------------------------------------------------------------

def lire_quartier(question):
    """Reconnaît un quartier sans tenir compte des majuscules/minuscules."""
    while True:
        texte = input(question).strip()

        for quartier in TARIFS:
            if texte.casefold() == quartier.casefold():
                return quartier

        quartiers_possibles = ", ".join(TARIFS)
        print(
            "Quartier non desservi. Quartiers possibles : "
            f"{quartiers_possibles}"
        )


def frais_livraison(quartier, poids):
    """
    Calcule les frais de livraison.
    Lève ValueError si le poids n'est pas positif et KeyError si le quartier
    n'est pas desservi.
    """
    if poids <= 0:
        raise ValueError("Le poids doit être positif.")

    tarif = TARIFS[quartier]  # KeyError si le quartier n'existe pas

    if poids > POIDS_LOURD:
        tarif += SUPPLEMENT_LOURD

    return tarif


# ---------------------------------------------------------------------
# Étape 7 — Saisir, ranger et afficher les livraisons
# ---------------------------------------------------------------------

def saisir_livraison():
    """Demande les quatre informations et renvoie une livraison sous forme de dictionnaire."""
    print("\n--- Nouvelle livraison ---")

    jour = lire_date("Date (JJ/MM/AAAA) : ")
    quartier = lire_quartier("Quartier : ")
    poids = lire_poids("Poids (kg) : ")
    montant = lire_montant("Valeur du colis (F) : ")
    frais = frais_livraison(quartier, poids)

    return {
        "date": jour,
        "quartier": quartier,
        "poids": poids,
        "montant": montant,
        "frais": frais,
    }


def afficher(livraison):
    """Affiche une livraison sur une ligne avec les alignements demandés."""
    quartier = livraison["quartier"]
    print(
        f"  {livraison['date']:%d/%m/%Y} | "
        f"{quartier:<9} | "
        f"{livraison['poids']:>4.1f} kg | "
        f"colis {livraison['montant']:>7} F | "
        f"frais {livraison['frais']} F"
    )


def main():
    """Fonction principale : saisie des livraisons et récapitulatif."""
    print("=== Yonnee Express : saisie des livraisons ===")

    nombre = lire_entier(
        "Nombre de livraisons à saisir (1 à 20) : ",
        1,
        20,
    )

    livraisons = []

    for numero in range(1, nombre + 1):
        print(f"\n--- Livraison {numero} ---")
        livraisons.append(saisir_livraison())

    print("\nRécapitulatif :")
    total_frais = 0

    for livraison in livraisons:
        afficher(livraison)
        total_frais += livraison["frais"]

    print(f"\nTotal des frais : {total_frais} F")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nSaisie interrompue.")
