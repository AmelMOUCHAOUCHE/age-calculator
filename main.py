"""Programme qui demande ton prénom et ton âge, 
affiche si tu peux voter, 
et calcule dans combien d'années tu auras 100 ans.
"""

print("Bonjour ! Quel est ton prénom ?")
prenom = input()
if prenom == "":
    print("Tu n'as pas entré de prénom !")
    prenom = input("Quel est ton prénom ?")
print(f"Bonjour {prenom}! Quel âge as-tu ?")
age = int(input())
if age < 0:
    print("Tu n'as pas entré un âge valide !")
    age = int(input("Quel âge as-tu ?"))
    

if age >= 18:
    print("Tu peux voter !")
else:
    print("Tu ne peux pas voter !")

reste = 100-age
print(f"Dans {reste} ans tu auras 100 ans!")
