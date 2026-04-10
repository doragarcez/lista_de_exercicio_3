"""
6o Dada a lista valores=[10, 20, 30, 40, 50], remova os valores maiores que 30 com apenas
um comando
"""

valores = [10, 20, 30, 40, 50]
i = 0

while i < len(valores):
    if valores[i] > 30:
        valores.pop(i)
    else:
        i+= 1

print(valores)