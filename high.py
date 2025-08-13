import random

# Images ASCII du pendu pour chaque étape
HANGMAN_PICS = ['''
  +---+
  |   |
      |
      |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
      |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========''']

# Liste des mots pour le jeu (en français)
mots = 'chat chien oiseau poisson souris lapin tigre lion éléphant girafe \
        maison voiture vélo train avion bateau livre table chaise fenêtre \
        soleil lune étoile montagne rivière océan forêt arbre fleur jardin \
        rouge bleu vert jaune orange violet rose noir blanc gris \
        manger boire dormir courir marcher sauter danser chanter rire pleurer'.split()

def choisir_mot_aleatoire(liste_mots):
    """
    Choisit un mot aléatoirement dans la liste donnée.
    """
    index_mot = random.randint(0, len(liste_mots) - 1)
    return liste_mots[index_mot]

def afficher_plateau(lettres_ratees, lettres_correctes, mot_secret):
    """
    Affiche le plateau de jeu avec le pendu, les lettres ratées
    et le mot secret avec les lettres découvertes.
    """
    print(HANGMAN_PICS[len(lettres_ratees)])
    print()
    
    print('Lettres ratées:', end=' ')
    for lettre in lettres_ratees:
        print(lettre, end=' ')
    print()
    
    # Créer les blancs pour le mot secret
    blancs = '_' * len(mot_secret)
    
    # Remplacer les blancs par les lettres correctement devinées
    for i in range(len(mot_secret)):
        if mot_secret[i] in lettres_correctes:
            blancs = blancs[:i] + mot_secret[i] + blancs[i+1:]
    
    # Afficher le mot avec des espaces entre les lettres
    for lettre in blancs:
        print(lettre, end=' ')
    print()

def obtenir_proposition(deja_devinees):
    """
    Demande au joueur de proposer une lettre et vérifie qu'elle est valide.
    Retourne la lettre proposée en minuscule.
    """
    while True:
        print('Proposez une lettre.')
        proposition = input()
        proposition = proposition.lower()
        
        if len(proposition) != 1:
            print('Veuillez entrer une seule lettre.')
        elif proposition in deja_devinees:
            print('Vous avez déjà proposé cette lettre. Choisissez une autre.')
        elif proposition not in 'abcdefghijklmnopqrstuvwxyzàâäéèêëïîôöùûüÿç':
            print('Veuillez entrer une LETTRE.')
        else:
            return proposition

def jouer_encore():
    """
    Demande au joueur s'il veut jouer encore.
    Retourne True s'il répond oui, False sinon.
    """
    print('Voulez-vous jouer encore ? (oui ou non)')
    return input().lower().startswith('o')

def main():
    """
    Fonction principale du jeu.
    """
    print('P E N D U')
    print('=========')
    print()
    
    lettres_ratees = ''
    lettres_correctes = ''
    mot_secret = choisir_mot_aleatoire(mots)
    jeu_termine = False
    
    while True:
        afficher_plateau(lettres_ratees, lettres_correctes, mot_secret)
        
        # Le joueur propose une lettre
        proposition = obtenir_proposition(lettres_ratees + lettres_correctes)
        
        if proposition in mot_secret:
            lettres_correctes = lettres_correctes + proposition
            
            # Vérifier si le joueur a gagné
            toutes_lettres_trouvees = True
            for i in range(len(mot_secret)):
                if mot_secret[i] not in lettres_correctes:
                    toutes_lettres_trouvees = False
                    break
                    
            if toutes_lettres_trouvees:
                print('Bravo ! Le mot secret était "' + mot_secret + '" ! Vous avez gagné !')
                jeu_termine = True
        else:
            lettres_ratees = lettres_ratees + proposition
            
            # Vérifier si le joueur a perdu
            if len(lettres_ratees) == len(HANGMAN_PICS) - 1:
                afficher_plateau(lettres_ratees, lettres_correctes, mot_secret)
                print('Vous n\'avez plus de tentatives !')
                print('Après ' + str(len(lettres_ratees)) + ' lettres ratées et ' + 
                      str(len(lettres_correctes)) + ' lettres correctes, le mot était "' + 
                      mot_secret + '"')
                jeu_termine = True
        
        # Demander si le joueur veut rejouer (seulement si le jeu est terminé)
        if jeu_termine:
            if jouer_encore():
                lettres_ratees = ''
                lettres_correctes = ''
                jeu_termine = False
                mot_secret = choisir_mot_aleatoire(mots)
            else:
                break

# Lancer le jeu
if __name__ == "__main__":
    main()