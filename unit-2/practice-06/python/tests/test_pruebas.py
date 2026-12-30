import pytest
from scipy import stats

from src.modelo.lcg import CONFIGURACIONES, ConfiguracionLCG, generar
from src.modelo.pruebas import chi_cuadrado, decision, kolmogorov_smirnov

NUMEROS = generar(CONFIGURACIONES[0], 10_000)


def test_primer_numero_sigue_la_recurrencia():
    assert NUMEROS[0] == (1664525 * 12345 + 1013904223) % 2**32 / 2**32


def test_chi_cuadrado_coincide_con_scipy():
    resultado = chi_cuadrado(NUMEROS)
    referencia = stats.chisquare(resultado.observadas)
    assert sum(resultado.observadas) == 10_000
    assert resultado.estadistico == pytest.approx(referencia.statistic)
    assert resultado.valor_p == pytest.approx(referencia.pvalue)


def test_ks_coincide_con_scipy():
    resultado = kolmogorov_smirnov(NUMEROS)
    referencia = stats.kstest(NUMEROS, "uniform", method="asymp")
    assert resultado.estadistico == pytest.approx(referencia.statistic)
    assert resultado.valor_p == pytest.approx(referencia.pvalue, abs=0.01)


def test_detecta_una_muestra_no_uniforme():
    muestra = [u**2 for u in NUMEROS]
    assert decision(chi_cuadrado(muestra).valor_p) == "Se rechaza H0"
    assert decision(kolmogorov_smirnov(muestra).valor_p) == "Se rechaza H0"


def test_semilla_fuera_de_rango_lanza_error():
    with pytest.raises(ValueError):
        ConfiguracionLCG("mala", 5, 1, 16, 16)
