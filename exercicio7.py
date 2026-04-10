"""
7o Tendo a lista valores=[1, 1, 2, 2, 3, 4, 8, 9, 9], crie uma lista sem que os valores
apareçam duplicados
"""
valores = [1, 1, 2, 2, 3, 4, 8, 9, 9]
i = 0
valores_oficial= []

for i in valores:
    if i not in valores_oficial:
        valores_oficial.append(i)

print(valores_oficial)
print(valores)