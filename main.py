import csv 



def load_data():
    seances = []
    with open("data.csv", "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)

        for row in reader:
            seance = {
                "journee": row["journee"],
                "type_seance": row["type_seance"],
                "exercices": row["exercices"].split("|"),
                "reps": row["reps"].split("|"),
                "poids": row["poids"].split("|"),
                "recup": row["recup"]
            }
            seances.append(seance)
    return seances



def display_seance(seance):
    print(f"{seance['journee']} - {seance['type_seance']}")
    print("Exercices :", ", ".join(seance["exercices"]))
    print("Reps :", ", ".join(seance["reps"]))
    print("Poids :", ", ".join(seance["poids"]))
    print("Récup :", seance["recup"])
    print()



def display_all_seances(seances):
    for seance in seances:
        display_seance(seance)

    


def search_by_day(seances, jour):
    for seance in seances:
        if seance["journee"].lower() == jour.lower():
            display_seance(seance)
            return
    print("Aucune séance trouvée pour la journée : ", jour)



def add_seance():
    journee = input("Entrez la journée :  ")
    type_seance = input("Entrez le type de séance :  ")
    exercices = input ("Entrez les exercices (séparés par des |) :  ")
    reps = input("Entrez les reps (séparés par des |) :  ")
    poids = input("Entrez les poids (séparés par des |):  ")
    recup = input("Entrez temps de récupération :")

    with open("data.csv", "a", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([journee, type_seance, exercices, reps, poids, recup])

    print("Séance ajoutée avec succès !")



def main():
    while True:
        print("\n--- FITNESS STATS ---")
        print("1. Afficher toutes les séances")
        print("2. Rechercher une séance par journée")
        print("3. Ajouter une séance")
        print("4. Quitter")

        choix = input("Choisissez une option : ")

        if choix == "1":
            seances = load_data()
            display_all_seances(seances)

        elif choix == "2":
            seances = load_data()
            jour = input("Entrez une journée à rechercher : ")
            search_by_day(seances, jour)

        elif choix == "3":
            add_seance()

        elif choix == "4":
            print("À bientôt !")
            break

        else:
            print("Choix invalide, recommence.")
    


if __name__ == "__main__":
    main()
