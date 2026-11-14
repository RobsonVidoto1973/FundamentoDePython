#operadores logicos
#and
#or
#not

idade = int(input("Qual a sua idade? "))
ingresso = input("Você tem ingresso? s/n ")


#conjulgar com o perador and

if not(idade >= 18 or ingresso == "s") :
    print ("Seja bem-vindo à festa")

else : 
    print ("Você não pode entrar na festa")
