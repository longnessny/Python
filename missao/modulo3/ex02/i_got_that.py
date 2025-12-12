#!/usr/bin/env python3
entrada = str(input(f"What you gotta say?: ")) #Recebe o que o usuário digita.
while entrada: #loop que para quando o usuário digita STOP.
    if entrada == "STOP": 
        break
    entrada = str(input("I got that! Anything else?: "))
