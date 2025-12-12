#!/usr/bin/env python3
numero = 0 #Váriável que define a taboada

while numero <=10: #início do laço de repetição
    multiplicador = 0 #Variável que será multiplicada pela tabuada
    print(f"Tabela de {numero}: ", end=" ") #Aqui o print exibe a taboada atual que está multiplicando  

    while multiplicador <= 10: #Aqui o multipicador repete o laço 10 vezes antes de passar para a pŕoxima taboada
        print(numero * multiplicador, end=" ") 
        multiplicador +=1
    numero +=1
    print(" ")