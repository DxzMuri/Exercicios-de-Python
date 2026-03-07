alternativa = int( input("digite o seu numero para converter \n 1-numero binario \n 2-numero decimal \n 3-numero hexadecimal\n") )



if alternativa == 1:
    binario = int(input("digite o seu numero binario"))
    print(f"Seu numero inteiro em binario é:")


elif alternativa == 2:
    octal = int(input("digite o seu numero octal"))
    print(f"Seu numero Octadecimal é:{octal/100}")

elif alternativa == 3:
    hexadecimal = int(input("digite o seu numero hexadecimal"))
    print(f"Seu numero binario é:{hexadecimal/100} ")


else: print("digite entre os numeros de 1 a 3!")










