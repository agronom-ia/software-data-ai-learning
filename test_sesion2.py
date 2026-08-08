# Archivo de prueba para la clase Parcela
import pytest
from sesion2 import Parcela

@pytest.fixture
def parcela():
    p = Parcela("Parcela 1", "Maíz", 100)
    p.agregar_produccion(50)
    p.agregar_produccion(30)
    return p

def test_calcular_produccion_total(parcela):
    assert parcela.calcular_produccion_total() == 80

def test_produccion_promedio(parcela):
    assert parcela.produccion_promedio() == 40

def test_rendimiento(parcela):
    assert parcela.calcular_rendimiento() == pytest.approx(0.8)

def test_parcela_sin_producciones():
    parcela2 = Parcela("Parcela 2", "Café", 500)
    assert parcela2.calcular_produccion_total() == 0
    assert parcela2.produccion_promedio() is None
    assert parcela2.calcular_rendimiento() == 0
    assert parcela2.tiene_registros() is False

def test_parcela_area_negativa():
    with pytest.raises(ValueError):
        Parcela("Parcela 3", "Trigo", -10)

def test_parcela_area_no_numerica():
    with pytest.raises(TypeError, match="El área de la parcela debe ser un número"):
        Parcela("Parcela 4", "Arroz", "grande")

def test_agregar_produccion_negativa(parcela):
    with pytest.raises(ValueError, match="La producción debe ser un número no negativo"):
        parcela.agregar_produccion(-5)

def test_agregar_produccion_no_numerica(parcela):
    with pytest.raises(TypeError, match="La producción debe ser un valor numérico"):
        parcela.agregar_produccion("mucho")

def test_parcela_area_cero():
    with pytest.raises(ValueError):
        Parcela("Parcela 5", "Soja", 0)
