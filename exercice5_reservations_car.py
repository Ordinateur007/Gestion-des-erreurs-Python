"""
Exercice 5 — Réservations du car.
Une demande non positive est ignorée (ValueError).
Une demande supérieure au nombre de places libres est refusée
(PlacesInsuffisantesError).
"""

class PlacesInsuffisantesError(Exception):
    """Exception levée lorsque le car n'a pas assez de places."""


def reserver(places_libres, demande):
    if demande <= 0:
        raise ValueError("La demande doit être strictement positive.")

    if demande > places_libres:
        raise PlacesInsuffisantesError(
            f"{demande} place(s) demandée(s), mais seulement "
            f"{places_libres} place(s) disponible(s)."
        )

    return places_libres - demande


if __name__ == "__main__":
    places_libres = 15
    demandes = [4, 0, 6, 8, 5]
    reservations_acceptees = 0

    for demande in demandes:
        try:
            places_libres = reserver(places_libres, demande)
        except ValueError as erreur:
            print(f"Demande de {demande} : ignorée — {erreur}")
        except PlacesInsuffisantesError as erreur:
            print(f"Demande de {demande} : refusée — {erreur}")
        else:
            reservations_acceptees += 1
            print(f"Demande de {demande} : acceptée.")

    print("\nBilan :")
    print(f"{reservations_acceptees} réservations acceptées, "
          f"{places_libres} place libre.")
