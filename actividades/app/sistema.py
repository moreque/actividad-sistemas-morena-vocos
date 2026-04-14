# =========================
# SISTEMA PARA TESTEAR
# =========================

def dividir(a, b):
    # debe fallar con división por cero
    return a / b

def promedio(lista):
    #no controla lista vacía
    return sum(lista) / len(lista)

def calcular_total(precios):
    #no valida datos inválidos
    total = 0
    for p in precios:
        total += p
    return total