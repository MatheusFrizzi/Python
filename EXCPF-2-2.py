#Exercicio 1

print(" EXERCICIO 1")
print("\n ")

temperatura = int(input("Qual a temperatura atual em Graus Celsius? "))

if temperatura >= 80:
    print("ALERTA: temperatura elevada!")
else:
    print("Temperatura normal")

#Exercicio 2
print("\n EXERCICIO 2")
print("\n ")

TempAumentado = int(input("Qual a temperatura atual em Graus Celsius? "))


while TempAumentado < 80:
    print("Monitorando equipamento... " , TempAumentado )
    TempAumentado+= 5

print("ALERTA: temperatura elevada! " , TempAumentado )


#Exercicio 3
print("\n EXERCICIO 3")
print("\n ")

Sensores = ["Sensor 01", "Sensor 02", "Sensor 03" , "Sensor 04" ]

for sensor in Sensores:
    print("Verificando " + sensor )


#Exercicio 4
print("\n EXERCICIO 4")
print("\n ")

equipamentos = [
    {"nome": "Equipamento 01", "temperatura": 25},
    {"nome": "Equipamento 02", "temperatura": 32},
    {"nome": "Equipamento 03", "temperatura": 28},
    {"nome": "Equipamento 04", "temperatura": 35}
]

for equipamento in equipamentos:
    if equipamento["temperatura"] > 30:
        print(equipamento["nome"] + " - ALERTA")
    else:
        print(equipamento["nome"] + " - OK")


#Exercicio 5
print("\n EXERCICIO 5")
print("\n ")
equipamentos = [
    {"nome": "Equipamento 01", "temperatura": 25},
    {"nome": "Equipamento 02", "temperatura": 32},
    {"nome": "Equipamento 03", "temperatura": 28},
    {"nome": "Equipamento 04", "temperatura": 35}
]

for equipamento in equipamentos:
    if equipamento["temperatura"] > 30:
        print(equipamento["nome"] + " - ALERTA")
    else:
        print(equipamento["nome"] + " - NORMAL")


#Exercicio 6
print("\n EXERCICIO 6")
print("\n ")

equipamentos = [
    {"nome": "Servidor 01", "temperatura": 25, "umidade": 50, "status": ""},
    {"nome": "Servidor 02", "temperatura": 32, "umidade": 55, "status": ""},
    {"nome": "Servidor 03", "temperatura": 27, "umidade": 75, "status": ""},
    {"nome": "Servidor 04", "temperatura": 28, "umidade": 60, "status": ""},
    {"nome": "Servidor 05", "temperatura": 35, "umidade": 80, "status": ""}
]

for equipamento in equipamentos:
    if equipamento["temperatura"] > 30 or equipamento["umidade"] > 70:
        equipamento["status"] = "ALERTA"
    else:
        equipamento["status"] = "NORMAL"

    print(equipamento["nome"] + " - " + equipamento["status"])
