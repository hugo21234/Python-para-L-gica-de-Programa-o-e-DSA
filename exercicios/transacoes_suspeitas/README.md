# Exercício — Detecção de Transações Suspeitas

## Objetivo

Percorrer uma lista de transações e identificar situações em que uma transação alta acontece imediatamente depois de uma transação baixa.

O código deste exercício está em:

```text
exercicios/transacoes_suspeitas.py
```

## Regra de detecção

Uma transação é considerada suspeita quando:

- o valor atual é maior que `1000`;
- o valor anterior é menor que `100`.

Exemplo:

```text
Anterior: 80
Atual: 1500
```

Como `1500 > 1000` e `80 < 100`, essa ocorrência é marcada como suspeita.

## Entrada utilizada

```python
transacoes = [
    120,
    80,
    1500,
    90,
    2000,
    50,
    2100,
    70,
]
```

## Lógica do algoritmo

1. Criar um contador iniciado em zero.
2. Percorrer a lista começando pela posição `1`.
3. Obter o valor atual usando o índice da iteração.
4. Obter o valor anterior usando `índice - 1`.
5. Verificar as duas condições da regra.
6. Incrementar o contador quando uma transação suspeita for encontrada.
7. Retornar a quantidade total de ocorrências.

## Por que o `range` começa em 1?

O algoritmo precisa acessar o elemento anterior:

```python
anterior = transacoes[t - 1]
```

Começando em `1`, a primeira comparação é feita entre:

```text
posição atual: 1
posição anterior: 0
```

Assim, cada transação pode ser comparada com a que veio imediatamente antes dela.

## Saída esperada

```text
Suspeito: 1500, Anterior: 80, Posição: 2
Suspeito: 2000, Anterior: 90, Posição: 4
Suspeito: 2100, Anterior: 50, Posição: 6
Contagem total de transações suspeitas: 3
3
```

## Conceitos praticados

- listas;
- índices;
- laço `for`;
- `range` e `len`;
- comparação entre elementos vizinhos;
- operadores lógicos com `and`;
- contador acumulador;
- retorno de função;
- estado entre iterações.

## Complexidade

### Tempo

O algoritmo percorre a lista uma única vez:

```text
O(n)
```

### Memória adicional

São usadas apenas algumas variáveis, independentemente do tamanho da lista:

```text
O(1)
```

## Aprendizado principal

O exercício mostra que alguns problemas não podem ser resolvidos olhando apenas para o elemento atual. É necessário considerar o contexto fornecido pelo elemento anterior.

Esse padrão aparece em sistemas reais como:

- detecção de fraude;
- monitoramento financeiro;
- análise de séries temporais;
- identificação de mudanças bruscas;
- processamento de eventos.
