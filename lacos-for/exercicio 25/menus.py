# criar um menu de opções
    #Escolha uma opção:
    #  1) SOMA TOTAL
    #  2) TABUADA        
#desenhe o menu


print()
print("|++++++++++++++++|")
print("| EXERCICIO MENU |")
print("|++++++++++++++++|")
print()

print("Escolha uma opção:")
print("\t 1) soma total")
print("\t 2) tabuada")   
opçao = int(input("opçao: "))

if opçao == 1 :
    print ("você escolheu a opçao 1")
    total = 0

    for x in range(1, 4) :
        n = int(input("digite um numero: "))
        total = total + n

    print()
    print(f"Soma total: {total}")


   
else :
    print("você escolheu a opçao2")
    for tabuada in range(1, 11) :
        print(f"tabuada do {tabuada}")

        print(f"{tabuada} x 1 = {tabuada*1}")
        print(f"{tabuada} x 2 = {tabuada*2}")
        print(f"{tabuada} x 3 = {tabuada*3}")
        print(f"{tabuada} x 4 = {tabuada*4}")
        print(f"{tabuada} x 5 = {tabuada*5}")
        print(f"{tabuada} x 6 = {tabuada*6}")
        print(f"{tabuada} x 7 = {tabuada*7}")
        print(f"{tabuada} x 8 = {tabuada*8}")
        print(f"{tabuada} x 9 = {tabuada*9}")
        print(f"{tabuada} x 10 = {tabuada*10}")