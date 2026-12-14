#Exercicio 1
Nome = "Matheus"
Idade = 22
Altura = 1.93
Estudando_Python = True

print(Nome, type(Nome))
print(type(Idade))
print(type(Altura))
print(type(Estudando_Python))

#Exercicio 2

print(str(7) + "9" )

print("Tenho" + "25" + "Anos" )
#Exercicio 3


Idade = int(input("Qual sua Idade: "))
Altura = float(input("Qual sua altura: "))


print(str(Idade) , " :" , type(Idade))
print(str(Altura) ," :" , type(Altura))

estudando = bool(int(input("Está estudando Python? 1 para sim, 0 para não: ")))

print(estudando)


#DESAFIO
Nome = input("Qual seu Nome: ")
Idade = int(input("Qual sua Idade: "))
Altura = float(input("Qual sua altura: "))
Cidade = input("Qual Cidade voce mora: ")
estudando = bool(int(input("Está estudando Redes? 1 para sim, 0 para não: ")))

print("")
print("")
print("Nome: " + str(Nome) +":" + str(type(Nome)))
print("Idade: " +str(Idade) + ":" + str(type(Idade)))
print("Altura: " +str(Altura) +":" + str(type(Altura)))
print("Cidade: " +str(Cidade) +" :" + str(type(Cidade)))
print("Estudando: " +str(estudando)+ ":"+str(type(estudando)))

