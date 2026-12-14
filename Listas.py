#Lista

compras = ["arroz", "feijao", "cafe", "acucar", "leite", 23 ]

print(compras[0])

compras.append("mel")

print(compras)

compras.pop(2)
compras.remove("arroz")
print(compras)

#Dicionario

pessoa = {
    "nome": "Ana",
    "idade": 28,
    "cargo": "Desenvolvedora",
    "cidade": "Salvador"
}

print(pessoa["cidade"])
pessoa["cidade"] = "SaoPaulo"
print(pessoa)