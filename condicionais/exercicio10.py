print()
print()
print("***************")
print("exercicio 10")
print("***************")

#entrada
preçoCompra = float(input("digite o valor de compra do produto: "))
percentualAplicado = float(input("digite o percentual a ser aplicado: "))


#processamento
preçoVenda = (preçoCompra + (preçoCompra * percentualAplicado / 100))
print()


if percentualAplicado <50 :
    print("percentual inferior a 50% - o produto será vendido com margem pequena de lucro")


#saida

print(f"preço de venda será :{preçoVenda}")







