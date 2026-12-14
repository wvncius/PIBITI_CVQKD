
"""Ponto de entrada da simulação básica BPSK em canal BI-AWGN."""

import numpy as np

if __package__:
    from .modulation import generate_bits, bpsk_modulate
    from .channel import awgn_channel
    from .detection import bpsk_demodulate
    from .metrics import calculate_ber, theoretical_bpsk_ber
else:
    # Compatibilidade com: python src/main.py
    from modulation import generate_bits, bpsk_modulate
    from channel import awgn_channel
    from detection import bpsk_demodulate
    from metrics import calculate_ber, theoretical_bpsk_ber


def run_simulation(n_bits=10_000, sigma=1.0, seed=42):
    """Executa uma simulação e retorna seus principais resultados."""

    if not isinstance(n_bits, int) or isinstance(n_bits, bool) or n_bits <= 0:
        raise ValueError("n_bits deve ser um inteiro positivo.")

    rng = np.random.default_rng(seed)

    # 1. Geração dos bits
    bits = generate_bits(n_bits, rng)

    # 2. Modulação BPSK
    symbols = bpsk_modulate(bits)

    # 3. Transmissão pelo canal BI-AWGN
    received = awgn_channel(symbols, sigma, rng)

    # 4. Demodulação
    decoded_bits = bpsk_demodulate(received)

    # 5. Cálculo das métricas
    errors, simulated_ber = calculate_ber(bits, decoded_bits)
    theoretical_ber = theoretical_bpsk_ber(sigma)

    return {
        "n_bits": n_bits,
        "sigma": float(sigma),
        "seed": seed,
        "errors": errors,
        "simulated_ber": simulated_ber,
        "theoretical_ber": theoretical_ber,
        "absolute_difference": abs(simulated_ber - theoretical_ber),
    }


def main():
    """Executa a configuração padrão e apresenta os resultados."""

    results = run_simulation()

    print("Número de bits:", results["n_bits"])
    print("Número de erros:", results["errors"])
    print("Taxa de erro de bit (BER):", results["simulated_ber"])
    print(f"BER simulada: {results['simulated_ber']:.4f}")
    print(f"BER teórica: {results['theoretical_ber']:.4f}")
    print(f"Diferença absoluta: {results['absolute_difference']:.4f}")


if __name__ == "__main__":
    main()
