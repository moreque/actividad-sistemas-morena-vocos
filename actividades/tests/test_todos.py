import sys
import os
import pytest

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from app.sistema import dividir, promedio, calcular_total

#dividir
def test_dividir_ok():
    assert dividir(10, 2) == 5

def test_dividir_por_cero_error():
    with pytest.raises(ZeroDivisionError):
        dividir(10, 0)

@pytest.mark.parametrize("a, b, esperado", [
    (10, 2, 5),
    (20, 5, 4)
])
def test_dividir_parametrizado(a, b, esperado):
    assert dividir(a, b) == esperado





#Promedio
@pytest.mark.parametrize("lista, esperado", [
    ([1, 2, 3], 2)
])
def test_promedio_parametrizado(lista, esperado):
    assert promedio(lista) == esperado

def test_promedio_lista_vacia():
    with pytest.raises(ZeroDivisionError):
        promedio([])



#Calcular_total
@pytest.mark.parametrize("precios, esperado", [
    ([10, 20, 30], 60),  
    ([], 0)              
])
def test_calcular_total_casos_validos(precios, esperado):
    assert calcular_total(precios) == esperado


def test_calcular_total_error():
    
    with pytest.raises(TypeError):
        calcular_total([10, "hola", 30])
