# Projeto 2 — Python para Lógica de Programação e DSA

## Visão geral

Este projeto foi desenhado para fortalecer raciocínio algorítmico, escolha de estruturas de dados e análise de complexidade.

O foco não é escrever código rápido. O foco é pensar corretamente antes de implementar.

## Objetivo

Construir uma solução para processar estatísticas de partidas e gerar um ranking de jogadores com base em um score de impacto.

Fórmula do score:

- `score = 2 * points + rebounds + assists`

## Problema

Dada uma lista de partidas, onde cada registro contém:

- `player_id`
- `points`
- `rebounds`
- `assists`

A solução deve permitir:

1. Calcular o score acumulado de cada jogador.
2. Consultar rapidamente o score de um jogador específico.
3. Retornar o top `k` jogadores ordenados do maior score para o menor.

## O que este exercício treina

Este desafio existe para consolidar três fundamentos:

- **Lógica de programação** — decompor o problema em passos claros.
- **Estruturas de dados** — escolher entre lista, dicionário, heap e ordenar quando necessário.
- **Análise de complexidade** — entender custo de tempo e memória.

## Estrutura conceitual esperada

A solução deve ser pensada em duas etapas principais:

- `compute_scores(matches)`
- `top_k(scores, k)`

### Função 1 — `compute_scores(matches)`

Responsabilidade:

- percorrer a lista de partidas
- calcular o score de cada partida
- acumular o score por jogador

Pergunta central:

- Qual estrutura permite consultar o score de um jogador sem precisar varrer tudo novamente?

### Função 2 — `top_k(scores, k)`

Responsabilidade:

- receber a estrutura com scores acumulados
- retornar os `k` melhores jogadores

Pergunta central:

- Vale mais ordenar tudo ou usar uma estrutura como heap?

## Requisitos de raciocínio

Antes de implementar, a solução deve responder:

1. Qual estrutura representa melhor os scores por jogador?
2. Qual é a complexidade de construir essa estrutura?
3. Qual é a complexidade de obter o top `k` ordenando tudo?
4. Em que cenário uma heap seria melhor?
5. Qual é o custo de memória da abordagem escolhida?

## Entregáveis

O projeto deve conter:

- implementação em Python
- explicação curta da estrutura de dados escolhida
- análise de complexidade Big O
- exemplos de entrada e saída

## Critérios de qualidade

Uma boa solução deve mostrar:

- decomposição clara do problema
- escolha consciente de estrutura de dados
- análise de complexidade correta
- nomes claros
- ausência de lógica desnecessariamente complicada

## Extensões possíveis

Depois da versão básica, você pode subir o nível com:

- atualização incremental quando novas partidas chegarem
- desempate por critérios adicionais
- ranking por janela de tempo
- suporte a múltiplas métricas
- comparação entre solução com ordenação completa e solução com heap

## Erros conceituais comuns

Evite estes erros:

- usar lista quando o problema pede acesso rápido por chave
- misturar cálculo de score com ordenação sem separar responsabilidades
- ignorar Big O
- implementar antes de entender o modelo mental

## Mentalidade correta

Este projeto não serve apenas para treinar Python.

Ele serve para ensinar você a olhar para um problema e perguntar:

- qual estrutura representa melhor esse domínio?
- qual operação precisa ser rápida?
- quanto custa essa decisão?

Esse é o início do pensamento de engenheiro, não apenas de programador.
