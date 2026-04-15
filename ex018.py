import math

angulo = float(input("Digite um angulo:"))

sen = math.sin(math.radians(angulo))

cos = math.cos(math.radians(angulo))

tan = math.tan(math.radians(angulo))

print(f"O seno do angulo {angulo} é {sen:.2f}")

print(f"O cosseno do angulo {angulo} é {cos:.2f}")

print(f"A tangente do angulo {angulo} é {tan:.2f}")