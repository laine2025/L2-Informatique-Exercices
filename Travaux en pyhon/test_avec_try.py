eleves = []
for i in range(3):
    nom = input("Nom de l'éleve : ")

    while True:
        try:
            moyenne = float(input("Moyenne : "))
            if moyenne < 0 or moyenne > 20:
                print("Une erreur est survenue. La moyenne doit être comprise entre 0 et 20")
            else:
                eleves.append((nom, moyenne))
                break
        except:
            print("Erreur: Veuillez saisir un nombre")

print("\nTous les élèves :")
for e in eleves:
    print(e)

print("\n Elèves admis :")
for nom, moyenne in eleves:
    if moyenne >= 10:
        print(nom)

print("\n Elèves ajournés :")
for nom, moyenne in eleves:
    if moyenne < 10:
        print(nom)
    