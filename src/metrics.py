
import math
import numpy as np


def calculate_ber(transmitted_bits, received_bits):
    """
    Calcula o número de erros e a taxa de erro de bit (BER).
    """
    if len(transmitted_bits) != len(received_bits):
        raise ValueError("Os vetores devem ter o mesmo tamanho.")

    if len(transmitted_bits) == 0:
        raise ValueError("Os vetores não podem estar vazios.")

    errors = int(np.count_nonzero(transmitted_bits != received_bits))
    ber = errors / len(transmitted_bits)

    return errors, ber


def theoretical_bpsk_ber(sigma):
    """
    Calcula a BER teórica para BPSK em um canal AWGN.
    """
    if sigma < 0 or not math.isfinite(sigma):
        raise ValueError("sigma deve ser finito e não negativo.")

    if sigma == 0:
        return 0.0

    return 0.5 * math.erfc(
        1 / (math.sqrt(2) * sigma)
    )
