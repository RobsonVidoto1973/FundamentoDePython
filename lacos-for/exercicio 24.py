# Faça um programa que imprima na tela a tabuada de um número qualquer escolhido pelo usuário


#entrada
numero = int(input("digitte um numero: "))

#processamento
print(f"tabuada do {numero}")

print()
for x in range(1, 11) :
    print(f"{numero} x {x} = {numero * x}")
