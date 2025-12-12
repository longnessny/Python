#!/usr/bin/env python3
to25 = int(input(f"Insira um número menor que 25: "))
if to25 > 25:
    print("Error \n")
while to25 <= 25:
    print (f"Dentro do loop, minha variável é {to25}")
    to25 +=1