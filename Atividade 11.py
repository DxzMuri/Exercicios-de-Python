import random
import  sys

numeros = int(input("pense em um numero aleatorio entre 1 e 5!\n "))

maquina = random.randint(1, 5)

if numeros > 5:
    sys.exit("o seu numero é maior que 5, tente novamente!")


print(f"o numero que a maquina escolheu foi.... {maquina} ")

if numeros == maquina:
    print("voce acertou!!!!")
else: print("voce errou!!!!")





