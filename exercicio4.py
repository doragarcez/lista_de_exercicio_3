"""
4o Sendo a lista carros=[‘Fiat’, ‘Chevrolet’, ‘Ford’, ‘Honda’]
Adicione a marca Jeep na segunda posição da lista
Apague o último registro da lista
Adicione a marca Toyota a última posição da lista
Mostre quantos elementos possui a lista
Ordene a lista
"""

carros= ['Fiat', 'Chevrolet', 'Ford', 'Hondai']

carros.insert(2, 'Jeep')
print(carros)

carros.pop(4)
print(carros)

carros.append('Toyota')
print(carros)

print(len(carros))

carros.sort()
print(carros)