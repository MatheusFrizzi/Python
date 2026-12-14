#Desafio 1

Ana  =   {
    "nome": "Ana", 
          "idade": 28, 
          "cargo": "Desenvolvedora"
          }

Carlos = {
    "nome": "Carlos", 
    "idade": 31, 
    "cargo": "Analista"
}

Bia = {
    "nome": "Bia", 
    "idade": 25, 
    "cargo": "Estagiária"

}

Pessoas = [(Ana), (Carlos), (Bia)]

print(Pessoas[0])

print(Pessoas[0]["nome"])
print(Pessoas[1]["cargo"])
print(Pessoas[2]["idade"])


#Desafio 2
produto = {
    "nome": "Teclado",
    "preço": 120.50,
    "categoria": "Periféricos",
    "estoque": 10
}


produtos = [
    produto,
    {
        "nome": "Mouse",
        "preço": 85.00,
        "categoria": "Periféricos",
        "estoque": 15
    },
    {
          "nome": "Monitor",
          "preço": 899.90,
          "categoria": "Monitores",
          "estoque": 5
      },
]



print("\nNome do primeiro produto:", produtos[0]["nome"])


print("\nPreço do segundo produto:", produtos[1]["preço"])


produtos[2]["estoque"] = 9


print("\nLista de produtos atualizada:")
print(produtos)
