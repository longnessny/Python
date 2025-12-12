#!/usr/bin/env python3

numeros = [2, 8, 9, 48, 8, 22, -12, 2]
numeros_att = []
cinco = 5
print(numeros)
for n in numeros:
        if n > cinco:
         numeros_att.append(n + 2)
rm_duplicadas = set(numeros_att)
print(rm_duplicadas)