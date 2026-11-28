#programa viagem ao parque

print()
print("|++++++++++++++++|")
print("| EXERCÍCIO MENU |")
print("|     Viagem     |")
print("|    ao parque   |")
print("|++++++++++++++++|")
print()

print("MENU")
print("\t1) Carro próprio")
print("\t2) Uber")
print("\t3) Carona")
print("\t4) Metrô")
print("\t5) Motocicleta")
print("\t6) Nenhuma das opções")
print()
opçao = int(input("Digite a opção que será melhor para você ir ao parque: "))

if opçao == 1 :
     print ("Você escolheu ir com carro próprio")

elif opçao == 2:
    print("Você escolheu ir de Uber")   

elif opçao == 3:
    print("Você escolheu ir de Carona")

elif opçao == 4:
    print("Você resolveu ir de Metrô")

elif opçao == 5:
    print("Você decidiu ir de Motocicleta")       
    
else :
    print("Nenhuma das opções me satisfaz")