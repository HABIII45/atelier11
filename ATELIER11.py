#Dans la vie quotidienne comme en entreprise, il est essentiel de suivre ses
# dépenses afin de mieux gérer son budget.
#Dans cet atelier, vous êtes chargé.e de développer un mini-projet en 
# Python permettant d’enregistrer et de consulter des dépenses à partir du terminal.
#Ce projet se réalise uniquement en Python, sans interface graphique, 
# en utilisant les bases du langage déjà vues.
#Fonctionnalités attendues
#Ajouter une dépense :
#montant
#catégorie
#description
#Afficher la liste de toutes les dépenses
#Calculer et afficher le total des dépenses
#Afficher les dépenses par catégorie


liste_depense=[]

nbre_depense=input("quel est le nombre de depense que vous souhaitez enregistrer? : ")
if nbre_depense.isnumeric():
    nbre_depense=int(nbre_depense)
else:
    print("veuillez saisir que des nombres positifs")
for i in range(nbre_depense):
    print(f"ajouter votre {i+1} dépense")
    montant=input(f"saisir le montant")
    if montant.isnumeric():
      montant=int(montant)
    else:
     print("veuillez saisir que des nombres positifs")
     
    categorie=input("parmi ces categories mentionnées choisir 1,2 ou 3:\n"
                    "1.ALIMENTATION.\n"
                     "2.HABIBAT.\n"
                     "3.HABILLEMENT\n")
    if categorie=='1':
        print("vous avez choisi la categorie ALIMENTATION")
    elif categorie=='2':
        print("vous avez choisi la categorie HABITAT")
    elif categorie=='3':
        print("vous avez choisi la categorie HABILLEMENT")
    else:
        print("choix indisponible veuillez reessayer svp")
        categorie=input("parmi Les categories  choisir 1,2 ou 3:\n")
    description=input("faire une petite description ")
    maliste_depense={"montants":montant,"categorie":categorie,"description":description
                    }
  

    
    liste_depense.append(maliste_depense)
   
print(liste_depense)

somme_depense=sum(dep['montants']for dep in liste_depense)
print("voici la somme totale des depenses:",somme_depense)
print("Affichage des dépenses par catégorie")



print("Affichage des dépenses par catégorie :")

for depenses in liste_depense:
   
    categories= depenses["categorie"]
    montant_reel = depenses["montants"]
    
    print(f"pour le choix {categories} vous avez effectué une depense de {montant_reel}CFA")
