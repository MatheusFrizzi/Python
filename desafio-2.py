print("=== Bem-vindo(a) à entrevista! ===")
print("Vamos conversar um pouco para conhecer você melhor.\n")

nome = input("Qual é o seu nome? ")
area_interesse = input("Qual área você gostaria de trabalhar ou estudar?:  ")
comida_favorita = input("Qual é a sua comida favorita?:  ")
hobbies = input("O que você gosta de fazer no tempo livre?:  ")
disponibilidade = input("Qual período você tem disponível?: ")
Nivel = input("Você já teve contato com programação?:  ")


print("\n========== RESUMO DA ENTREVISTA ==========")
print(f"Nome: {nome}")
print(f"Área de interesse: {area_interesse}")
print(f"Comida favorita: {comida_favorita}")
print(f"Hobbies: {hobbies}")
print(f"Disponibilidade: {disponibilidade}")
print(f"Historico programação: {Nivel}")
print("==========================================")
print(f"Obrigado por participar, {nome}!")

