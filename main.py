import random
popica=10;
# nume_mami()
print(pow(popica,100))

def pocanele():
    simboluri=['!','*','$','#','@','&','7']
    spots=[None]*7
    indexi=[0,1,2,3,4,5,6]
    bugetul=input('Introduce-ti bugetul: ')
    bugetul=int(bugetul)
    spatiu=' '
    while(bugetul>0):
        pariu=input('Pariu: ')
        pariu=int(pariu)
        bugetul-=pariu;
        random.shuffle(indexi)
        contor=0
        for index in indexi:
            spots[contor]=simboluri[index]
            print(spots[contor] + spatiu, end='')
            contor+=1


        print('\nContinui?\n')
        val=input('Y/N')
        val.upper()
        if val=='Y':
            continue
        else:
            break

pocanele()



