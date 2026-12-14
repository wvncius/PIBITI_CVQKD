import math
import numpy as np


def calculate_ber(transmitted_bits, received_bits):
    """
    Calcula o número de erros e a taxa de erro de bit (BER).
    """
    errors = int(np.count_nonzero(transmitted_bits != received_bits))
    ber = errors / len(transmitted_bits)

    return errors, ber


def theoretical_bpsk_ber(sigma):
    """
    Calcula a BER teórica para BPSK em um canal AWGN.
    """
    if sigma == 0:
        return 0.0

    return 0.5 * math.erfc(1 / (math.sqrt(2) * sigma))