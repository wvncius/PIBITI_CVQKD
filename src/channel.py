
import numpy as np


def awgn_channel(signal, sigma, rng):
    """
    Adiciona ruído gaussiano branco ao sinal transmitido.
    """
    noise = rng.normal(0, sigma, size=len(signal))
    received = signal + noise

    return received
