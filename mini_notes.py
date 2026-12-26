SEUIL = 10
MAX_NOTES = 10


def saisir_notes():
    notes = []

    while len(notes) < MAX_NOTES:
        entree = input("Entrez une note ou 'stop' : ").strip()
        if entree.lower() == "stop":
            break
        try:
            note = float(entree)
        except ValueError:
            print("Valeur incorrecte, merci d'entrer un nombre.")
            continue
        if note < 0 or note > 20:
            print("La note doit être entre 0 et 20.")
            continue
        notes.append(note)
    else:
        print(f"Limite de {MAX_NOTES} notes atteinte.")

    return notes


def calculer_mention(moyenne):
    if moyenne >= 16:
        return "Très bien"
    elif moyenne >= 14:
        return "Bien"
    elif moyenne >= 12:
        return "Assez bien"
    elif moyenne >= SEUIL:
        return "Passable"
    return "Insuffisant"


def main():
    notes = saisir_notes()

    if not notes:
        print("Aucune note saisie.")
        return

    for index, note in enumerate(notes, start=1):
        statut = "Admis" if note >= SEUIL else "Refusé"
        print(f"Étudiant {index} : note {note} → {statut}")

    moyenne = sum(notes) / len(notes)
    print(f"Moyenne : {moyenne:.2f}")
    print(f"Mention : {calculer_mention(moyenne)}")


if __name__ == "__main__":
    main()
