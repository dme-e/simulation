"""Linear congruential generator (LCG) model.

The recurrence is X(n+1) = (a * X(n) + c) mod m, and the normalized
value is U(n) = X(n) / m.
"""

from __future__ import annotations

from dataclasses import dataclass
from math import gcd
from typing import Iterator, Optional

# The Java implementation uses unsigned 64-bit arithmetic that is exact only
# for moduli up to 2^32, so the same limit is enforced here for parity.
MAX_MODULO = 2**32


@dataclass(frozen=True)
class ConfiguracionLCG:
    """Immutable, validated parameters of an LCG."""

    a: int  # multiplier
    c: int  # increment
    m: int  # modulus
    semilla: int  # initial value X(0)

    def __post_init__(self) -> None:
        if not 1 <= self.m <= MAX_MODULO:
            raise ValueError(f"El modulo debe estar en [1, 2^32]; recibido {self.m}")
        if not 0 <= self.semilla < self.m:
            raise ValueError(
                f"La semilla debe estar en [0, m); recibido {self.semilla}"
            )
        if self.a < 0 or self.c < 0:
            raise ValueError("El multiplicador y el incremento no pueden ser negativos")


@dataclass(frozen=True)
class ValorLCG:
    """One generated value: the integer state and its normalized version."""

    indice: int
    x: int
    u: float


class GeneradorLCG:
    """Stateful generator that produces the LCG sequence one value at a time."""

    def __init__(self, configuracion: ConfiguracionLCG) -> None:
        self._config = configuracion
        self._estado = configuracion.semilla
        self._indice = 0

    @property
    def configuracion(self) -> ConfiguracionLCG:
        return self._config

    def siguiente(self) -> ValorLCG:
        """Advance the recurrence and return the new value."""
        self._estado = (self._config.a * self._estado + self._config.c) % self._config.m
        self._indice += 1
        return ValorLCG(
            indice=self._indice,
            x=self._estado,
            u=self._estado / self._config.m,
        )

    def generar(self, cantidad: int) -> list[ValorLCG]:
        """Return the next `cantidad` values of the sequence."""
        return list(self.iterar(cantidad))

    def iterar(self, cantidad: int) -> Iterator[ValorLCG]:
        for _ in range(cantidad):
            yield self.siguiente()


def cumple_hull_dobell(a: int, c: int, m: int) -> bool:
    """Return True when (a, c, m) gives a full period of length m (Hull-Dobell).

    Conditions: gcd(c, m) == 1; a - 1 divisible by every prime factor of m;
    and a - 1 divisible by 4 when m is divisible by 4.
    """
    if gcd(c, m) != 1:
        return False

    factores_primos = _factores_primos(m)
    if any((a - 1) % p != 0 for p in factores_primos):
        return False

    if m % 4 == 0 and (a - 1) % 4 != 0:
        return False
    return True


def periodo_empirico(a: int, c: int, m: int, semilla: int) -> Optional[int]:
    """Count the steps until the sequence returns to its seed.

    Returns None when the seed is not revisited within m steps, which can
    only happen when the state space is traversed without cycling back.
    The method iterates at most m steps, so use it with small moduli.
    """
    configuracion = ConfiguracionLCG(a, c, m, semilla)
    generador = GeneradorLCG(configuracion)
    for paso in range(1, m + 1):
        if generador.siguiente().x == semilla:
            return paso
    return None


def _factores_primos(n: int) -> list[int]:
    factores: list[int] = []
    divisor = 2
    while divisor * divisor <= n:
        if n % divisor == 0:
            factores.append(divisor)
            while n % divisor == 0:
                n //= divisor
        divisor += 1
    if n > 1:
        factores.append(n)
    return factores
