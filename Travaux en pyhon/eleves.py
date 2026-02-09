eleves = []
for i in range(3):
    nom = input("Nom de l'éleve : ")

    while True:
        try:
            moyenne = float(input("Moyenne : "))
            
            if 0 <= moyenne <= 20:
                eleves.append((nom, moyenne))
                break
            else:
                print("Une erreur est survenue. La moyenne doit être comprise entre 0 et 20")
        except:
            print("Erreur: Veuillez saisir un nombre")

print("\nTous les élèves :")
for e in eleves:
    print(e)

print("\nElèves admis :")
for nom, moyenne in eleves:
    if moyenne >= 10:
        print(nom)

print("\nElèves ajournés :")
for nom, moyenne in eleves:
    if moyenne < 10:
        print(nom)
         
        