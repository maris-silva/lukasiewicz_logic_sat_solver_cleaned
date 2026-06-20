## Sobre o projeto
Este projeto implementa um SAT Solver especializado para a Lógica de Łukasiewicz ($Ł_\infty$). Diferente da lógica booleana clássica, as variáveis aqui podem assumir valores no intervalo contínuo $[0, 1]$. O solver utiliza uma abordagem de Programação Linear Inteira Mista (MILP), traduzindo fórmulas lógicas em sistemas de inequações lineares otimizadas pelo solver SCIP (via Google OR-Tools). O objetivo é validar a satisfatibilidade de fórmulas complexas (Ł-clausal forms), conforme descrito na literatura de lógica multivalorada, e construir um solver otimizado que permita maior escalabilidade na avaliação de funções de redes neurais.

## Conceitos 
### Operadores Lógicos na lógica de Łukasiewicz

- Negação ($\neg x$): $1 - x$
- Disjunção Forte ($\oplus$): $\min(1, x + y)$
- Conjunção Forte ($\otimes$): $\max(0, x + y - 1)$
- Disjunção Fraca ($\vee$): $\max(x, y)$
- Conjunção Fraca ($\wedge$): $\min(x, y)$

### Tradução pra semântica MILP
Para converter os operadores em restrições lineares compatíveis com solvers matemáticos, utilizamos variáveis binárias de controle ($b_{i} \in {0, 1}$).

1. Disjunção Forte ($\oplus$). Dada uma soma de literais que deve representar uma cláusula, a tradução garante que o valor da junção respeite o comportamento do operador:
$$l_1 + l_2 \geq \text{junção}$$
$$l_1 + l_2 \leq \text{junção} + \beta$$
$$\text{junção} \geq \beta$$


## Benchmarks
### Fórmulas Clausais "Simples" (Complexidade Polinomial)
Definição: Uma conjunção fraca ($\wedge$) de cláusulas, onde cada cláusula é apenas uma disjunção forte ($\oplus$) de literais (variáveis ou variáveis negadas)

### Formas Clausais "Complexas" (NP-Completas) - Ł-clausal forms
Definição: Conjunções de cláusulas onde os componentes (termos) podem ser:Um literal simples ($x$ ou $\neg x$).Uma disjunção forte negada de literais, no formato $\neg(l_1 \oplus \dots \oplus l_n)$.

## Como testar

### 1. Instale as dependências
Na raiz do projeto, execute:

```bash
pip install -r requirements.txt
```

### 2. Estrutura do arquivo de configuração
O arquivo de configuração é um YAML com uma chave `clauses`. Cada entrada em `clauses` representa uma cláusula, e cada cláusula é composta por termos.

#### Exemplo 1
Cada termo segue o padrão:

```yaml
clauses:
  - - [[1], false]
    - [[2, -3, 1], false]
    - [[3], true]
```

Em outras palavras:
- `[[1], false]` representa um termo com a lista de literais `[1]` e o valor booleano `false` para indicar que não há negação aplicada ao termo. Resultado: 
$$x_1$$
- `[[2, -3, 1], false]` representa um termo com múltiplos literais, onde `-3` significa a negação da variável `3`. Resultado:
$$( x_2 \oplus \neg x_3 \oplus x_1 )$$
- `[[3], true]` representa um termo em que o valor booleano `true` indica que o termo é negado.
$$\neg(x_3)$$
- Resultado final:
$$x_1 \land ( x_2 \oplus \neg x_3 \oplus x_1 ) \land \neg(x_3)$$

#### Exemplo 2

```yaml
clauses:
  - - [[1, -2], false]
    - [[2, 3], true]
```
- `[[1, -2], false]`. Resultado: 
$$( x_1 \oplus \neg x_2 )$$
- `[[2, 3], true]`. Resultado:
$$\neg(x_2 \lor x_3)$$

- Resultado final:
$$( x_1 \oplus \neg x_2 ) \land \neg(x_2 \lor x_3)$$



### 3. Execute os testes a partir da raiz
O comando correto para rodar os testes usando um arquivo de configuração é:

```bash
python test_from_config.py config.yml
```
Basta alterar `config.yml` para receber as cláusulas que você desejar!
