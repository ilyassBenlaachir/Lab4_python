seuil = 10

try:
    note = float(input("Entrez la note de l'étudiant : "))
except ValueError:
    print("Saisie invalide.")
    exit(1)

if note < 0 or note > 20:
    print("Note hors plage (0 à 20).")
elif note >= seuil:
    print("Admis")
else:
    print("Refusé")
