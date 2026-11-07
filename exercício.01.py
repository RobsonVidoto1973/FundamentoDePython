#1. Receba a idade em anos e imprima em meses, dias, horas e minutos



# números, textos e booleanos
# entrada
idade = int(input("digite a idade: "))


# processamento
idadeEmMeses = idade * 12
idadeEmDias = idade * 365
idadeEmHoras = idade * 365 * 24
idadeEmMinutos = idade * 365 * 24 * 60


#  saída
print () 
print (f"idade em meses é: {idadeEmMeses} meses")
print (f"idade em dias é: {idadeEmDias} dias")
print (f"idade em horas é: {idadeEmHoras} horas")
print (f"idade em minutos é: {idadeEmMinutos} minutos")
