

#print(10 == 10)
#print(10 > 11)
#print(10 < 11)
#print(10 <= 15)
#print(10 >= 15)
#print("Mel" == "Mel")


#Condicionais

#if
#print(bool(1))

#if 10 != 10 :
 #   print("entrou no if.")

#elif 10 == 10:
#    print("Entrou no elif!")

#else:
#    print("Nao entrou")


idade = int(input("Qual sua idade? "))
acompanhante = int(input("Tem acompanhante? 1- Sim  0- Não: "))

if idade >= 18:
    print("Pode entrar sem acompanhante")
    
elif idade < 18 and bool(acompanhante) == True:
    print("Pode entrar com acompanhante")
else:
    print("Nao pode entrar")