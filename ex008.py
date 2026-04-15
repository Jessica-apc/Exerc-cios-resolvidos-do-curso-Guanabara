medida = float(input("Digite uma medida em metros:"))
km = medida / 10
hm = medida / 100
dam = medida / 10
dm = medida * 10
cm = medida * 100
mm = medida * 1000

print(f"Valor em centímetros é de {cm}")
print(f"Valor em milímetros é de {mm}")
print(f"Valor em quilômetros é de {km}")
print(f"Valor em hectômetro é de {hm}")
print(f"Valor em decâmetro é de {dam}")
print(f"Valor em decimetro é de {dm}")
