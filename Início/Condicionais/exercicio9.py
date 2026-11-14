print()
print()
print("***************")
print("***************")
print("*****PYTHON****")
print("**EXERCICIO 9**")
print("***************")
print()
print()

#entrada
salario = float(input("digite o seu salario: R$"))


#processamento
if  salario < 500 : 
    salario = salario * 1.3
else : 
    print("salario sem direito a reajuste")


#saída
print(f"Seu salario será: R${salario:.2f}")



