def saudação ()








opção = -1

while opção != 0 :
    print("menu")
    print("\t1) somar")
    print("\t2) subtrair")
    print("\t3 multiplicar")
    print("\t4 dividir")
    print("\t0 sair")
    opção = int(input("opção: "))

    if opção == 0:
        print("finalizando o programa")
    
    elif opção == 1:
        print("soma")
        n1 = float(input("digite o primeiro numero: "))
        n2 = float(input("digite o segundo numero: "))
        print(f"resultado da soma: {resultado:}")
    
    elif opção == 2:
        print("subtração")
        n1 = float(input("digite o primeiro numero: "))
        n2 = float(input("digite o segundo numero: "))
        resultado = n1 - n2
    
    elif opção == 3:
        print("multiplicação")
        n1 = float(input("digite o primeiro numero: "))
        n2 = float(input("digite o segundo numero: "))
        resultado = n1 * n2
    
    elif opção == 4:
        print("divisão")
        n1 = float(input("digite o primeiro numero: "))
        n2 = float(input("digite o segundo numero: "))
        resultado = n1 / n2
    
    else:
        print("opção invalida")
