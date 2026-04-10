"""
8o Dada a lista valores=[1, 2, 3, 4, 5, 6, 7, 8], crie uma lista apenas com os valores pares
"""

valores = [1,2,3,4,5,6,7,8]
valores_par = []
i = 0

for i in valores:
    if i % 2 == 0:
        valores_par.append(i)

print(valores_par)
print(valores)