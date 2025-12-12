#!/usr/bin/env python3
numero1 = int(input(f"Digite o primeiro número: "))
numero2 = int(input(f"Digite o segundo número: "))
mult = numero1 * numero2
print (f"{numero1} x {numero2} = {mult}")
if mult > 0: 
    print("O resultado é positivo")
elif mult < 0:
     print (" O resultado é negativo")
else:
     print (f"{mult} = O resultado é igual a zero")
    