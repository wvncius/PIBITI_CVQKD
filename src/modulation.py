
import numpy as np


def generate_bits(n_bits, rng):
    """
    Gera uma sequência aleatória de bits.
    """
    return rng.integers(0, 2, size=n_bits)


def bpsk_modulate(bits):
    """
    Realiza a modulação BPSK utilizando mapeamento antipodal.

    Bit 0 -> +1
    Bit 1 -> -1
    """
    return 1 - 2 * bits
