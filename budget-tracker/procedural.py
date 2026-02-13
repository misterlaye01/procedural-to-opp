depenses = []

def ajouter_depense():
    montant = int(input('Montant : '))
    categorie = input('Catégorie : ')
    description = input('Description : ')

    depense = {'montant': montant, 'categorie': categorie, 'description': description}

    depenses.append(depense)
    print('Dépense ajoutée avec succès !\n')

def afficher_depenses():
    if not depenses:
        print('Aucune dépense enregistrée\n')
        return
    
    print('\nListe des dépenses :')
    for i, d in enumerate(depenses, start=1):
        print(f'{i}. {d['montant']} FCFA | {d['categorie']} | {d['description']}')
    print()

def total_depenses():
    total = 0
    for d in depenses:
        total = total + d['montant']
    print(f'Total des dépenses : {total} FCFA\n')

def depenses_par_categorie():
    categorie_recherchee = input('Entrez la catégorie : ')

    trouve = False
    for d in depenses:
        if d['categorie'].lower() == categorie_recherchee.lower():
            print(f'{d['montant']} FCFA | {d['description']}')
            trouve = True
    
    if not trouve:
        print('Aucune dépense dans cette catégorie')
    print()


while True:
    print('1. Ajouter une dépense')
    print('2. Afficher toutes les dépenses')
    print('3. Afficher le total')
    print('4. Afficher par catégorie')
    print('0. Quitter')

    choix = input('Choisissez une option valide : ')

    if choix == '1':
        ajouter_depense()
    elif choix == '2':
        afficher_depenses()
    elif choix == '3':
        total_depenses()
    elif choix == '4':
        depenses_par_categorie()
    elif choix == '0':
        print('Jajeuf !')
        break
    else:
        print('Choix invalide.\n')