import numpy as np
import math

#gerando bits aleatórios

rng = np.random.default_rng(42)

bits = rng.integers(0, 2, size=10000)


#mapeamento antipodal

simbolos = 1 - 2 * bits

#gerar ruído gaussiano

sigma = 1
ruido = rng.normal(0, sigma, size=len(bits))

recebido = simbolos + ruido

#print(" Bits gerados:", bits)
#print(" Símbolos mapeados:", simbolos)
#print(" Ruído gaussiano:", ruido)
#print(" Sinal recebido:", recebido)

bits_decodificados = (recebido < 0).astype(int)

#print(" Bits decodificados:", bits_decodificados)

erros = 0

for i in range(len(bits)):
    if bits[i] != bits_decodificados[i]:
        erros += 1

print(" Número de erros:", erros)
ber = erros / len(bits)
print(" Taxa de erro de bit (BER):", ber)

if sigma == 0:
    ber_teorica = 0.0
else:
    ber_teorica = 0.5 * math.erfc(
        1 / (math.sqrt(2) * sigma)
    )

print(f"BER simulada: {ber:.4f}")
print(f"BER teórica: {ber_teorica:.4f}")

diferenca = abs(ber - ber_teorica)

print(f"Diferença absoluta: {diferenca:.4f}")