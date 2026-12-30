import numpy as np
import pytest
from scipy import stats

from modelo.aceptacion_rechazo import CUADRATICA, CUADRATICA_MEJOR, LINEAL, simular

PROBLEMAS = [LINEAL, CUADRATICA, CUADRATICA_MEJOR]


@pytest.mark.parametrize("problema", PROBLEMAS)
def test_la_envolvente_cubre_la_distribucion_objetivo(problema):
    for x in np.linspace(0, 1, 101):
        assert problema.f(x) <= problema.m * problema.g(x) + 1e-12


@pytest.mark.parametrize("problema", PROBLEMAS)
def test_eficiencia_cercana_a_la_teorica(problema):
    resultado = simular(problema, 10_000, 42)
    assert resultado.aceptados + resultado.rechazados == 10_000
    assert resultado.eficiencia == pytest.approx(problema.eficiencia_teorica, abs=2)


@pytest.mark.parametrize("problema, acumulada", [
    (LINEAL, lambda x: x**2), (CUADRATICA, lambda x: x**3), (CUADRATICA_MEJOR, lambda x: x**3)])
def test_la_muestra_sigue_la_distribucion_objetivo(problema, acumulada):
    muestra = simular(problema, 10_000, 42).aceptados_x
    assert stats.kstest(muestra, acumulada).pvalue > 0.01


def test_misma_semilla_mismo_resultado():
    a, b = simular(LINEAL, 500, 7), simular(LINEAL, 500, 7)
    assert np.array_equal(a.aceptados_x, b.aceptados_x)


def test_n_invalido_lanza_error():
    with pytest.raises(ValueError):
        simular(LINEAL, 0, 42)
