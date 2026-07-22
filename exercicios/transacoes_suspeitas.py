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


def transacao_suspeita(transacoes):
    contagem = 0

    for t in range(1, len(transacoes)):
        atual = transacoes[t]
        anterior = transacoes[t - 1]

        if atual > 1000 and anterior < 100:
            contagem += 1
            print(
                f"Suspeito: {atual}, Anterior: {anterior}, Posição: {t}"
            )

    print(f"Contagem total de transações suspeitas: {contagem}")
    return contagem


total_suspeitas = transacao_suspeita(transacoes)
print(total_suspeitas)
