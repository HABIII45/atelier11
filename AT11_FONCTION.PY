liste_depense=[] #variable globale
def ajouter_depense():
    while True:
        montant=int(input("saisir le montant de la depense : "))
        break
    while True:
        categorie=input("saisir  la categorie de cette depense : ")        
        if categorie.isalpha():
            categorie=categorie
            break
        else:
            print("les chaines sont uniquement autorisés")
    while  True:
        description=input("saisir la description de cette depense : ")        
       
        break
        
    dict_depense={'montant':montant,'categorie':categorie,'description':description}
    print(f"voici ce que vous avez enregistré: pour la depense {montant}, pour la categorie {categorie}, et pour la description{description}") 
    return liste_depense.append(dict_depense)
     
#ajouter_depense()

def somme_depense(liste_depense):
   if not liste_depense:
       return 0
   else:
           somme_depense=sum(dep['montant']for dep in liste_depense)
           print("voici la somme des depenses",somme_depense)
           return somme_depense
           
       

def depense_parcategorie(liste_depense):
    for categorie in liste_depense:
         categories= categorie["categorie"]
         montant_reel = categorie["montant"]
         print(f"voici les depenses {montant_reel} en rapport avec cette categorie {categories}")
         
        
while True:
    print ("======gestion des depenses=====")
    print("1.ajouter une depense")
    print("2.calculer la somme des depenses")
    print("3.Afficher les depenses par categories")
    print("4.Quitter")
    
    choix=input("faire un choix ")
    if choix=='1':
        ajouter_depense()
    elif choix=='2':
        somme_depense(liste_depense)
    elif choix=="3":
        depense_parcategorie(liste_depense)
    elif choix=="4":
        print("fin du programme")
        break
    else:
        print("choix invalide")    