class Depense:
    def __init__(self, montant, categorie, description):
        self.montant = montant
        self.categorie = categorie
        self.description = description
    
    def afficher(self):
        return f'{self.montant} FCFA | {self.categorie} | {self.description}'

class GestionBudget:
    def __init__(self):
        self.depenses = []
        
    def ajouter_depense(self, montant, categorie, description):
        depense = Depense(montant, categorie, description)
        self.depenses.append(depense)
        print('Dépense ajoutée avec succès !\n')
    
    def afficher_depenses(self):
        if not self.depenses:
            print('Aucune dépense enregistrée\n')
            return
        
        for i, d in enumerate(self.depenses, start=1):
            print(f'{i}. {d.afficher()}')
        print()
    
    def total_depenses(self):
        pass

    def depenses_par_categorie(self, categorie):
        trouve = False
        for d in self.depenses:
            if d.categorie.lower() == categorie.lower():
                print(d.afficher())
                trouve = True
        
        if not trouve:
            print('Aucune dépense dans cette catégorie')
        print()


gestion = GestionBudget()

while True:
    print('1. Ajouter une dépense')
    print('2. Afficher toutes les dépenses')
    print('3. Afficher le total')
    print('4. Afficher par catégorie')
    print('0. Quitter')

    choix = input('Choisissez une option valide : ')

    if choix == '1':
        montant = int(input('Montant : '))
        categorie = input('Catégorie : ')
        description = input('Description : ')
        gestion.ajouter_depense(montant, categorie, description)

    elif choix == '2':
        gestion.afficher_depenses()

    elif choix == '3':
        gestion.total_depenses()

    elif choix == '4':
        categorie = input('Entrez la catégorie : ')
        gestion.depenses_par_categorie(categorie)

    elif choix == '0':
        print('Jajeuf !')
        break
    
    else:
        print('Choix invalide.\n')