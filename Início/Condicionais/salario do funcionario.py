
#entrada
nome = input("escreva seu nome:")
cargo = input("escreva qual o seu cargo:")
salario = float(input("qual o seu salario:"))




#processamento 

if salario < 1000 : #true - calcula e exibe o novo salario
    salario = salario * 1.1
    print(nome)
    print(cargo)
    print(salario)

else : #false - exibe salario atual, sem reajuste
    print("salario sem direito a reajuste")
    print("nome")
    print("cargo")
    print("seu salario não terá direiro ao reajuste")

#saída

print(f"seu nome é: {nome}")
print(f"seu cargo é: {cargo}")
print(f"seu salario reajustado é: {salario:.2f}")
print()
