import random
from typing import List

class Personnage:
    def __init__(self, nom: str, vie: int, arme: Arme=None):
        self.nom: str = nom
        self.vie: int = vie
        self.arme: Arme = arme

    def __str__(self):
        if self.arme:
            return f"\n===========\nNom du combattant: {self.nom}\nPV: {self.vie}\nArme: {self.arme}\n==========="
        else:
            return f"\n===========\nNom du combattant: {self.nom}\nPV: {self.vie}==========="
    
    def affichier(self):
        print(self) # Force __str__
    
    def attaquer(self, cible: Personnage):
        if self.arme is not None:
            cible.vie -= self.arme.degats
        else: # Attaque de base
            cible.vie -= 10 
    
    def soigner(self):
        self.vie += 5
    
    def est_vivant(self):
        if self.vie > 0:
            return True
        return False

class Arme:
    def __init__(self, nom: str, degats: int):
        self.nom: str = nom
        self.degats: int = degats
    
    def __str__(self):
        return f"{self.nom} - {self.degats} Dégats"


p1 = Personnage("Arthur", 100, Arme("Grosse Hache", 15))
p2 = Personnage("John", 100, Arme("Petite épée", 15))

print(p1, p2)

# Test de combat aléatoire
while p1.est_vivant() and p2.est_vivant():
    random_list:List[Personnage] = [p1, p2]
    random.shuffle(random_list)
    random_list[0].attaquer(random_list[1])

if p1.est_vivant():
    print(f"{p1.nom} a gagné le combat !")
else:
    print(f"{p2.nom} a gagné le combat !")