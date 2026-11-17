
import numpy as np


def bpsk_demodulate(received):
    """
    Realiza a demodulação BPSK por decisão de limiar zero.

    Valor recebido >= 0 -> bit 0
    Valor recebido < 0  -> bit 1
    """
    return (received < 0).astype(int)
