valor_produto = float(input("Digite o valor do produto sem desconto:"))
desconto = valor_produto * 0.05
valor_final = valor_produto - desconto
print(f"Valor do produto sem o desconto de 5% é de {valor_produto:.2f}")
print(f"Valor do produto com 5% de desconto é de {valor_final:.2f}")
