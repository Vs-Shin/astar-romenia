from mapa import mapa_romenia, heuristica_bucareste

# DESAFIO 1: Busca Gulosa (ordenando apenas por h)

def busca_gulosa(inicio, objetivo):
    fronteira = [(heuristica_bucareste[inicio], 0, inicio, [inicio])]
    explorados = set()

    while fronteira:
        fronteira.sort(key=lambda no: heuristica_bucareste[no[2]])
        f_atual, g_atual, cidade_atual, caminho = fronteira.pop(0)

        if cidade_atual == objetivo:
            return caminho, g_atual

        if cidade_atual in explorados:
            continue

        explorados.add(cidade_atual)

        for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
            if vizinho not in explorados:
                novo_g = g_atual + custo_estrada
                novo_f = novo_g + heuristica_bucareste[vizinho]
                fronteira.append((novo_f, novo_g, vizinho, caminho + [vizinho]))

    return None, float("inf")


# DESAFIO 2: A* com teste de objetivo prematuro (na geração do filho)

def busca_a_estrela_prematura(inicio, objetivo):
    fronteira = [(heuristica_bucareste[inicio], 0, inicio, [inicio])]
    explorados = set()

    while fronteira:
        fronteira.sort(key=lambda no: no[0])
        f_atual, g_atual, cidade_atual, caminho = fronteira.pop(0)

        if cidade_atual in explorados:
            continue

        explorados.add(cidade_atual)

        for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
            if vizinho not in explorados:
                novo_g = g_atual + custo_estrada
                novo_f = novo_g + heuristica_bucareste[vizinho]

                if vizinho == objetivo:
                    return caminho + [vizinho], novo_g

                fronteira.append((novo_f, novo_g, vizinho, caminho + [vizinho]))

    return None, float("inf")

# Execução e comparação dos resultados

print("DESAFIO 1: Busca Gulosa (só h).")
caminho_gulosa, custo_gulosa = busca_gulosa('Arad', 'Bucharest')
print("Caminho:", " -> ".join(caminho_gulosa))
print("Custo  :", custo_gulosa, "km (subótimo, caiu na armadilha de Fagaras)\n")

print("DESAFIO 2: Teste de Objetivo Prematuro (na geração).")
caminho_prematuro, custo_prematuro = busca_a_estrela_prematura('Arad', 'Bucharest')
print("Caminho:", " -> ".join(caminho_prematuro))
print("Custo  :", custo_prematuro, "km")
print()
print(
    "Explicação: Ao expandir Fagaras (iteração 4), Bucharest é gerado com 450 km. "
    "Como o teste ocorre na geração, o algoritmo para imediatamente antes de expandir "
    "Pitesti (iteração 5), que descobriria a rota ótima de 418 km."
    )
