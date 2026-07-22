saldos = [5000, 4800, 4700, 2500, 2400, 1000, 950]


def diferenca_brusca(saldos):
    contador = 0

    for s in range(1, len(saldos)):
        atual = saldos[s]
        anterior = saldos[s - 1]
        diferenca = anterior - atual

        if diferenca >= 1500:
            contador += 1
            print(
                f"Queda suspeita: Atual: {atual}, Anterior: {anterior}, "
                f"Diferença: {diferenca}, Posição: {s}"
            )

    return contador


quantidade_quedas = diferenca_brusca(saldos)
print(quantidade_quedas)
