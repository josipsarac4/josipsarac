imena = ["Eugen","Miro", "Stjepan", "Josip", "Toni", "Robert", "Marko", "Ljubo", "Josipa", "Magdalena", "Ivana", "Stipe", "Emanuel", "Petar", "Ivan", "Luka", "Filip", "Lara", "Laura", "Mario", "Ana", "Marija", "Nikolina", "Andrija", "Slaven", "Sebastian", "Marko", "Frano", "Stipan", "Eugen", "Toni", "Dražan", "Matej", "Nives", "Nemanja", "Sara", "Ružica", "Gabrijel", "Darian", "Ivana", "Ivan Stjepan", "Kristian", "Josip", "Tomislav", "Jovan", "Gabrijel", "Mia", "Ante", "Josip", "Ante", "Josip", "Danijel", "Goran", "Zoran Ivan", "Franjo Francisko", "Sergej", "Matej", "Marin", "Sara", "Josip", "Stjepan", "Iva", "Marko", "Sara", "Krešimir", "Magdalena", "Marko", "Mirko", "David", "Ema", "Paul", "Sven", "Natalija", "Petar", "Emanuel", "Helena", "Antonio", "Petar"]

import random

ocjene={}

prolaz=0

for ime in imena:

    ocjena=random.randint(1,5)
    print(ime,'-',ocjena)


    if ocjena in ocjene:
        ocjene[ocjena]+=1

    else:
        ocjene[ocjena]=1

    if ocjena>1:
        prolaz+=1


print("Broj ocjena je:",ocjene)


postotakprolaznosti=(prolaz/len(imena))*100


print("Postotak prolaznosti je:",postotakprolaznosti,"%")

        
