# Exercício — Detecção de quedas bruscas

## Objetivo

Percorrer uma lista de saldos e identificar quedas de pelo menos `1500` entre um valor e o valor imediatamente anterior.

## Dados de entrada

```python
saldos = [5000, 4800, 4700, 2500, 2400, 1000, 950]
```

## Regra

Para cada posição, o programa compara:

```text
saldo anterior - saldo atual
```

Quando a diferença for maior ou igual a `1500`, a queda é considerada suspeita.

## O que o programa exibe

Para cada queda suspeita:

- saldo atual;
- saldo anterior;
- valor da diferença;
- posição em que a queda ocorreu.

Ao final, a função retorna a quantidade total de quedas suspeitas.

## Conceitos praticados

- laço `for`;
- uso de índices;
- comparação entre elemento atual e anterior;
- variável acumuladora;
- condição com `if`;
- diferença entre `print` e `return`;
- estado entre iterações.

## Resultado esperado

```text
Queda suspeita: Atual: 2500, Anterior: 4700, Diferença: 2200, Posição: 3
1
```

## Complexidade

- Tempo: `O(n)`, porque a lista é percorrida uma vez.
- Memória adicional: `O(1)`, porque são usadas apenas algumas variáveis.

## Próximo desafio

Adaptar a lógica para detectar duas quedas suspeitas consecutivas e informar onde a sequência começou.
