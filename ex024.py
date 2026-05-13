cidade = input("Digite o nome da cidade: ").strip().lower()
if cidade.find("santo") == 0: #Aqui estamos vereficando se a palavra se encontra no começo da string
    print("A cidade começa com 'Santo'")
else:
    print("A cidade não começa com 'Santo'")

