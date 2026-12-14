# Catálogo Inicial de Requisitos

**Projeto:** Módulos de Software para Simulador CV-QKD — Reconciliação de Informação  
**Repositório:** `PIBITI_CVQKD`  
**Branch de referência:** `organizacao-inicial`  
**Versão do documento:** 1.0 — dezembro de 2026  
**Status:** catálogo inicial; requisitos sujeitos a revisão durante a definição e implementação dos módulos.

---

## 1. Objetivo

Este documento registra os requisitos iniciais do simulador e organiza as responsabilidades previstas para seus módulos. O catálogo parte do estado observado no repositório `organizacao-inicial` e da delimitação registrada em `docs/fluxo_reconciliacao.tex` e `docs/glossario.tex`.

O projeto possui uma cadeia computacional básica para geração de bits, mapeamento antipodal BPSK, transmissão por canal BI-AWGN, detecção dura e avaliação da taxa de erro de bit (BER). A extensão relacionada à reconciliação com códigos LDPC está em fase de especificação e estudo: os conceitos de matriz de paridade, síndrome, grafo de Tanner, LLR, BP e Min-Sum aparecem na documentação, mas ainda não correspondem a um decodificador implementado no código desta branch.

Assim, cada requisito recebe uma situação para distinguir funcionalidades existentes de funcionalidades planejadas.

## 2. Escopo e delimitação

### 2.1 Escopo contemplado

O escopo inicial contempla:

1. geração de sequências binárias;
2. mapeamento antipodal BPSK, com a convenção \(0 \mapsto +1\) e \(1 \mapsto -1\);
3. simulação do canal BI-AWGN;
4. detecção dura por limiar zero;
5. cálculo da BER simulada e comparação com a expressão teórica utilizada no modelo BPSK/AWGN;
6. preparação da arquitetura para o cálculo de LLRs e para a futura reconciliação baseada em LDPC;
7. documentação e testes dos módulos.

### 2.2 Fora do escopo já implementado

Os itens abaixo são extensões planejadas e não devem ser apresentados como funcionalidades concluídas:

- implementação de decodificador LDPC por Belief Propagation (BP);
- implementação de decodificador Min-Sum;
- construção computacional do grafo de Tanner;
- integração de um decodificador LDPC à cadeia principal;
- comparação experimental entre BP e Min-Sum;
- implementação completa da reconciliação multidimensional utilizada em sistemas CV-QKD.

A simulação BPSK/BI-AWGN é uma base binária de estudo e validação. Isoladamente, ela não representa a implementação completa de um protocolo CV-QKD nem de sua reconciliação multidimensional.

## 3. Convenções e parâmetros

Para evitar ambiguidades entre módulos, adotam-se inicialmente as seguintes convenções:

| Elemento | Convenção |
|---|---|
| Bits | Vetor binário \(b_i \in \{0,1\}\) |
| Mapeamento BPSK | \(x_i = 1 - 2b_i\) |
| Ruído | Variável gaussiana de média zero |
| Canal | \(y_i = x_i + z_i\) |
| Parâmetro `sigma` no código atual | Desvio-padrão do ruído, usado em `rng.normal(0, sigma, ...)` |
| Variância do ruído | \(\sigma^2\) |
| Detecção dura | \(\hat b_i=1\) se \(y_i<0\); caso contrário, \(\hat b_i=0\) |
| LLR | \(L_i = \ln(P(b_i=0\mid y_i)/P(b_i=1\mid y_i))\) |
| Sinal da LLR | Valor positivo favorece bit 0; valor negativo favorece bit 1 |
| Síndrome | \(\mathbf{s}=H\hat{\mathbf b}^{T}\pmod 2\) |

Para a convenção BPSK antipodal e bits equiprováveis, a expressão de referência da LLR de canal é:

\[
L_i^{\mathrm{canal}} = \frac{2y_i}{\sigma^2}.
\]

Nesta expressão, \(\sigma\) representa o desvio-padrão do ruído; portanto, o denominador é a variância. O cálculo da LLR exige variância positiva. O caso sem ruído (`sigma = 0`), aceito pela simulação básica, deverá ser tratado separadamente e não deverá ser passado diretamente para uma divisão por \(\sigma^2\).

A matriz de paridade \(H\) deverá ser binária, com dimensão \(m \times n\), em que \(n\) corresponde ao número de bits da palavra considerada e \(m\) ao número de verificações de paridade.

## 4. Requisitos funcionais

Os requisitos funcionais descrevem comportamentos que o simulador deverá oferecer. A situação indica se o comportamento já está presente no código desta branch.

| ID | Requisito | Situação |
|---|---|---|
| RF-01 | Gerar uma sequência pseudoaleatória de \(n\) bits, permitindo o uso de um gerador aleatório controlado por semente. | Implementado em `src/modulation.py` |
| RF-02 | Mapear os bits para símbolos BPSK antipodais segundo \(0\mapsto+1\) e \(1\mapsto-1\). | Implementado em `src/modulation.py` |
| RF-03 | Adicionar ruído gaussiano de média zero e desvio-padrão configurável ao sinal transmitido. | Implementado em `src/channel.py` |
| RF-04 | Recuperar uma estimativa binária por decisão dura com limiar zero. | Implementado em `src/detection.py` |
| RF-05 | Calcular a quantidade de bits errados e a BER entre a sequência transmitida e a estimada. | Parcial: o cálculo está em `src/main.py`; `src/metrics.py` está vazio |
| RF-06 | Calcular a BER teórica de referência para o modelo BPSK em canal AWGN utilizado na simulação. | Parcial: expressão presente em `src/main.py` |
| RF-07 | Calcular a LLR de canal para cada observação recebida, usando a convenção de sinal definida neste documento. | Planejado |
| RF-08 | Receber ou definir uma matriz de paridade binária \(H\), verificando sua dimensão e seus valores. | Planejado |
| RF-09 | Calcular a síndrome de uma estimativa binária por \(H\hat{\mathbf b}^{T}\pmod 2\). | Planejado |
| RF-10 | Construir as vizinhanças dos nós variáveis e dos nós de verificação a partir dos elementos não nulos de \(H\). | Planejado |
| RF-11 | Executar atualizações de mensagens do algoritmo BP, respeitando a exclusão da mensagem recebida do próprio destinatário. | Planejado |
| RF-12 | Executar atualizações de mensagens do algoritmo Min-Sum, respeitando a mesma topologia definida por \(H\). | Planejado |
| RF-13 | Calcular LLRs posteriores e produzir uma estimativa binária a partir do sinal das LLRs. | Planejado |
| RF-14 | Verificar a síndrome após cada estimativa e encerrar quando ela for nula ou quando o limite de iterações for atingido. | Planejado |
| RF-15 | Informar o resultado da decodificação, incluindo estimativa, síndrome, número de iterações e indicação de convergência. | Planejado |

### 4.1 Observações sobre os requisitos funcionais

- RF-05 e RF-06 estão atualmente concentrados em `src/main.py`. A separação em funções reutilizáveis de `src/metrics.py` é necessária para completar a modularização.
- RF-07 deverá receber o vetor de observações e o desvio-padrão do ruído. O módulo deverá rejeitar ou tratar explicitamente `sigma <= 0`, evitando divisão indefinida.
- RF-08 e RF-09 são pré-requisitos para testar as restrições de paridade antes de integrar um decodificador.
- RF-11 e RF-12 são alternativas de algoritmo de decodificação; não é necessário implementá-las simultaneamente para validar inicialmente a estrutura de dados e a síndrome.
- Uma síndrome nula indica que as verificações de paridade foram satisfeitas. Ela não comprova, isoladamente, que a palavra original transmitida foi recuperada.

## 5. Requisitos não funcionais

| ID | Requisito | Critério inicial |
|---|---|---|
| RNF-01 — Reprodutibilidade | Permitir repetição de uma simulação com a mesma semente e os mesmos parâmetros. | Uma execução repetida deve gerar os mesmos vetores e métricas, quando utilizado o mesmo ambiente e gerador. |
| RNF-02 — Modularidade | Manter separadas as responsabilidades de modulação, canal, detecção, métricas, LLR e LDPC. | Cada módulo deve expor funções com entradas e saídas documentadas. |
| RNF-03 — Validação de entradas | Verificar dimensões, tipos e domínios dos parâmetros recebidos pelas funções. | Entradas incompatíveis devem produzir erro explícito e compreensível. |
| RNF-04 — Clareza numérica | Documentar a diferença entre desvio-padrão \(\sigma\) e variância \(\sigma^2\). | Nomes de parâmetros e documentação devem indicar qual grandeza é utilizada. |
| RNF-05 — Testabilidade | Permitir testes unitários dos módulos sem depender da execução integral de `main.py`. | Os testes devem chamar diretamente as funções de cada módulo. |
| RNF-06 — Documentação | Registrar objetivo, convenções, entradas, saídas e limitações de cada funcionalidade. | A documentação deve distinguir o que está implementado do que está planejado. |
| RNF-07 — Dependências | Manter as dependências externas declaradas em `requirements.txt`. | Uma instalação a partir do arquivo deve disponibilizar as bibliotecas necessárias ao código. |
| RNF-08 — Integração contínua | Automatizar verificações relevantes do projeto no GitHub Actions. | O workflow deverá compilar os documentos LaTeX e, quando os testes forem adicionados, executar a suíte Python. |

## 6. Responsabilidades e contratos iniciais dos módulos

Esta seção registra os contratos esperados. Para módulos planejados, trata-se de uma proposta de interface, não de uma declaração de que o arquivo ou a função já existe.

| Módulo | Responsabilidade | Entrada principal | Saída principal | Situação observada |
|---|---|---|---|---|
| `src/modulation.py` | Gerar bits e realizar o mapeamento BPSK. | Quantidade de bits, gerador aleatório ou vetor binário. | Vetor de bits ou símbolos BPSK. | Implementado |
| `src/channel.py` | Simular o canal BI-AWGN. | Sinal transmitido, desvio-padrão e gerador aleatório. | Vetor recebido. | Implementado |
| `src/detection.py` | Realizar decisão dura BPSK. | Vetor recebido. | Vetor de bits estimados. | Implementado |
| `src/metrics.py` | Calcular número de erros, BER e BER teórica. | Vetores de bits e parâmetros do canal. | Contagem de erros e valores de BER. | Arquivo existente, ainda vazio |
| `src/llr.py` | Calcular as LLRs de canal. | Vetor recebido e desvio-padrão positivo. | Vetor de LLRs. | A criar |
| `src/ldpc/parity_check.py` | Validar \(H\) e calcular a síndrome. | Matriz binária \(H\) e vetor binário estimado. | Síndrome e indicação de síndrome nula. | A criar |
| `src/ldpc/tanner_graph.py` | Construir as vizinhanças a partir de \(H\). | Matriz binária \(H\). | Vizinhanças dos nós variáveis e de verificação. | A criar |
| `src/ldpc/belief_propagation.py` | Executar a troca de mensagens BP. | LLRs de canal, estrutura de vizinhanças e limite de iterações. | LLRs posteriores e estimativa decodificada. | A criar |
| `src/ldpc/min_sum.py` | Executar a aproximação Min-Sum. | LLRs de canal, estrutura de vizinhanças e limite de iterações. | LLRs posteriores e estimativa decodificada. | A criar |
| `src/main.py` | Orquestrar a execução e apresentar os resultados. | Parâmetros da simulação. | Resultados da simulação e, futuramente, da decodificação. | Implementado de forma inicial; requer refatoração |

### 6.1 Contrato mínimo para a futura decodificação

Como proposta inicial, a interface de um decodificador deverá receber:

- vetor de LLRs de canal com \(n\) elementos;
- matriz de paridade \(H\) com \(n\) colunas;
- limite máximo de iterações positivo.

E deverá retornar, no mínimo:

- vetor binário estimado;
- vetor de LLRs posteriores;
- síndrome final;
- quantidade de iterações executadas;
- indicador de convergência baseado na síndrome.

A forma definitiva das funções e dos objetos de retorno deverá ser registrada quando os módulos forem implementados.

## 7. Critérios iniciais de aceitação

Os critérios abaixo permitem verificar os requisitos sem pressupor desempenho ainda não medido.

| ID | Critério de aceitação |
|---|---|
| CA-01 | Para uma entrada binária conhecida, a modulação deve retornar \(+1\) para bit 0 e \(-1\) para bit 1. |
| CA-02 | Com `sigma = 0`, o canal não deve alterar os símbolos transmitidos. |
| CA-03 | Para observações positivas, o detector deve retornar bit 0; para observações negativas, bit 1. |
| CA-04 | A BER deve ser zero quando os vetores transmitido e estimado forem iguais, e deve corresponder à fração de posições diferentes nos demais casos. |
| CA-05 | Com a mesma semente e os mesmos parâmetros, a simulação básica deve ser reprodutível. |
| CA-06 | Para \(\sigma>0\), o módulo de LLR deve calcular \(2y_i/\sigma^2\) e respeitar a convenção de sinal documentada. |
| CA-07 | Para \(H=\begin{bmatrix}1&1&0\\0&1&1\end{bmatrix}\) e \(\hat{\mathbf b}=[0,0,0]^T\), a síndrome deve ser \([0,0]^T\). |
| CA-08 | Para a mesma matriz e \(\hat{\mathbf b}=[0,1,0]^T\), a síndrome deve ser \([1,1]^T\). |
| CA-09 | A construção do grafo deve conectar um nó variável \(v_i\) a um nó de verificação \(c_j\) se, e somente se, \(H_{j,i}=1\). |
| CA-10 | Um decodificador futuro deve encerrar antecipadamente quando a síndrome se tornar nula. Se o limite de iterações for atingido com síndrome não nula, deve informar ausência de convergência dentro do limite. |

O exemplo de matriz usado nos critérios CA-07 a CA-09 é o exemplo didático já registrado em `docs/glossario.tex` e `docs/fluxo_reconciliacao.tex`.

## 8. Matriz inicial de rastreabilidade: requisito e teste

A matriz abaixo indica como cada grupo de requisitos deverá ser verificado. Os nomes de testes são propostas para a organização futura da pasta `tests/`; não indicam que esses testes já existam.

| Requisito(s) | Teste proposto | Estado do teste |
|---|---|---|
| RF-01 | `test_generate_bits` | A criar |
| RF-02 / CA-01 | `test_bpsk_modulate` | A criar |
| RF-03 / CA-02 | `test_awgn_channel_zero_noise` | A criar |
| RF-04 / CA-03 | `test_bpsk_demodulate` | A criar |
| RF-05 / CA-04 | `test_ber_metrics` | A criar; função ainda precisa ser extraída para `metrics.py` |
| RF-06 | `test_theoretical_ber` | A criar; função ainda precisa ser extraída para `metrics.py` |
| RF-07 / CA-06 | `test_channel_llr` | A criar |
| RF-08 | `test_validate_parity_matrix` | A criar |
| RF-09 / CA-07 / CA-08 | `test_syndrome` | A criar |
| RF-10 / CA-09 | `test_tanner_graph_neighbors` | A criar |
| RF-11 | `test_belief_propagation` | A criar após implementação |
| RF-12 | `test_min_sum` | A criar após implementação |
| RF-13 | `test_posterior_llr_and_hard_decision` | A criar após implementação |
| RF-14 / CA-10 | `test_decoder_stopping_criterion` | A criar após implementação |
| RF-15 | `test_decoder_result` | A criar após definição da interface |

## 9. Prioridade sugerida de desenvolvimento

A ordem abaixo reduz dependências entre atividades e permite validar cada etapa antes de avançar:

1. **Consolidar a cadeia básica:** extrair as métricas de `main.py` para `src/metrics.py` e criar testes unitários para os módulos existentes.
2. **Implementar LLR de canal:** criar `src/llr.py`, documentar a convenção e testar valores positivos, negativos e o tratamento de `sigma = 0`.
3. **Implementar matriz e síndrome:** criar `src/ldpc/parity_check.py` e validar os exemplos didáticos.
4. **Construir o grafo de Tanner:** criar `src/ldpc/tanner_graph.py` e testar as vizinhanças.
5. **Implementar BP:** começar com matrizes pequenas e exemplos controlados, incluindo o critério de parada por síndrome.
6. **Implementar Min-Sum:** reutilizar a estrutura de vizinhanças e comparar os resultados com BP.
7. **Integrar e documentar:** atualizar o fluxo funcional, o README e o workflow de integração contínua.

## 10. Estado do catálogo

Este catálogo é uma especificação inicial. Ele organiza requisitos e contratos propostos a partir do estado atual do repositório e da documentação técnica. Os requisitos classificados como planejados somente poderão ser marcados como implementados após desenvolvimento e testes correspondentes.

Na revisão seguinte, cada requisito deverá receber uma situação atualizada — implementado, parcial, pendente ou descartado — acompanhada, quando aplicável, do arquivo de implementação e do teste que comprova seu atendimento.
