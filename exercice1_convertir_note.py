"""
Exercice 1 — Convertir une note
Accepte un nombre avec un point ou une virgule et des espaces autour.
Renvoie un float si la note est comprise entre 0 et 20, sinon None.
"""

def convertir_note(texte):
    try:
        note = float(texte.strip().replace(",", "."))
    except (ValueError, AttributeError):
        print(f"Note invalide : {texte!r}. Entrez un nombre.")
        return None
    else:
        if 0 <= note <= 20:
            return note
        print("La note doit être comprise entre 0 et 20.")
        return None


if __name__ == "__main__":
    tests = ["15,5", "abc", "21", "-0.5", " 12 "]
    for texte in tests:
        print(f"{texte!r} -> {convertir_note(texte)}")
