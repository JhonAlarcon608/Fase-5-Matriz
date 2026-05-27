recursos = [
    ["Ana", 8, 9, 8, 8, 7],
    ["Luis", 10, 9, 10, 9, 8],
    ["Carlos", 7, 8, 7, 6, 8],
    ["Marta", 9, 9, 9, 8, 10]
]

def calcular(r):
    total = sum(r[1:])
    if total > 40:
        return total, "Sobretiempo"
    else:
        return total, "Estándar"

for r in recursos:
    total, tipo = calcular(r)
    print(r[0], total, tipo)