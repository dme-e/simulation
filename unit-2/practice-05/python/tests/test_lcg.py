"""Tests for the linear congruential generator (LCG) and period analysis."""

import pytest

from src.controlador.controlador import ControladorLCG
from src.modelo.lcg import (
    ConfiguracionLCG,
    GeneradorLCG,
    cumple_hull_dobell,
    periodo_empirico,
)

A = 1664525
C = 1013904223
M = 2**32
SEMILLA = 12345


def test_primer_valor_sigue_la_recurrencia_del_lcg():
    generador = GeneradorLCG(ConfiguracionLCG(A, C, M, SEMILLA))

    primer_valor = generador.siguiente()

    assert primer_valor.x == (A * SEMILLA + C) % M


def test_valores_normalizados_estan_en_el_intervalo_cero_uno():
    generador = GeneradorLCG(ConfiguracionLCG(A, C, M, SEMILLA))

    for valor in generador.generar(1000):
        assert 0.0 <= valor.u < 1.0
        assert valor.u == valor.x / M


def test_misma_semilla_produce_la_misma_secuencia():
    primera = GeneradorLCG(ConfiguracionLCG(A, C, M, SEMILLA)).generar(50)
    segunda = GeneradorLCG(ConfiguracionLCG(A, C, M, SEMILLA)).generar(50)

    assert [v.x for v in primera] == [v.x for v in segunda]


def test_otra_semilla_produce_otra_secuencia():
    con_12345 = GeneradorLCG(ConfiguracionLCG(A, C, M, 12345)).generar(20)
    con_2026 = GeneradorLCG(ConfiguracionLCG(A, C, M, 2026)).generar(20)

    assert [v.x for v in con_12345] != [v.x for v in con_2026]


def test_generar_devuelve_exactamente_la_cantidad_pedida():
    generador = GeneradorLCG(ConfiguracionLCG(A, C, M, SEMILLA))

    assert len(generador.generar(10_000)) == 10_000


@pytest.mark.parametrize(
    "a, c, m, semilla",
    [
        (A, C, 0, SEMILLA),        # modulo cero
        (A, C, -5, SEMILLA),       # modulo negativo
        (A, C, M + 1, SEMILLA),    # modulo mayor que 2^32
        (A, C, M, -1),             # semilla negativa
        (A, C, M, M),              # semilla fuera de [0, m)
    ],
)
def test_configuracion_invalida_lanza_error(a, c, m, semilla):
    with pytest.raises(ValueError):
        ConfiguracionLCG(a, c, m, semilla)


def test_hull_dobell_acepta_los_parametros_de_la_guia():
    assert cumple_hull_dobell(A, C, M) is True


def test_hull_dobell_rechaza_multiplicador_que_no_cumple_a_menos_uno():
    # a - 1 = 1 no es divisible por 2: no hay periodo completo.
    assert cumple_hull_dobell(2, C, M) is False


def test_hull_dobell_rechaza_incremento_no_coprimo_con_modulo():
    # c = 2 comparte el factor 2 con m = 2^4.
    assert cumple_hull_dobell(5, 2, 16) is False


def test_periodo_completo_para_modulo_16():
    assert periodo_empirico(5, 1, 16, 0) == 16


def test_periodo_completo_para_modulo_256_con_parametros_de_la_guia():
    a_reducido = A % 256
    c_reducido = C % 256

    assert periodo_empirico(a_reducido, c_reducido, 256, SEMILLA % 256) == 256


def test_periodo_corto_para_parametros_inadecuados():
    # 1 -> 5 -> 9 -> 13 -> 1: periodo 4.
    assert periodo_empirico(5, 0, 16, 1) == 4


def test_multiplicador_uno_sin_incremento_no_avanza():
    assert periodo_empirico(1, 0, 16, 3) == 1


def test_comparacion_con_java_cuenta_coincidencias(tmp_path):
    controlador = ControladorLCG(ConfiguracionLCG(A, C, M, SEMILLA), 50)
    valores = controlador.generar_secuencia()
    ruta = tmp_path / "java.csv"
    controlador.exportar_csv(valores, ruta)

    filas, coinciden = controlador.comparar_con_java(valores, ruta)

    assert len(filas) == 20
    assert coinciden == 50
