from mapa import mapa_romenia, heuristica_bucareste

def busca_a_estrela_com_contagem(inicio, objetivo, grafo, heuristica):
    fronteira = [(heuristica[inicio], 0, inicio, [inicio])]
    explorados = set()
    iteracoes = 0

    while fronteira:
        iteracoes += 1
        fronteira.sort(key=lambda no: no[0])
        f_atual, g_atual, cidade_atual, caminho = fronteira.pop(0)

        if cidade_atual == objetivo:
            return caminho, g_atual, iteracoes

        if cidade_atual in explorados:
            continue

        explorados.add(cidade_atual)

        for vizinho, custo_estrada in grafo.get(cidade_atual, []):
            if vizinho not in explorados:
                novo_g = g_atual + custo_estrada
                novo_f = novo_g + heuristica[vizinho]
                fronteira.append((novo_f, novo_g, vizinho, caminho + [vizinho]))

    return None, float('inf'), iteracoes


def main():
    # --- DESAFIO 1 e 3: Comparando A* normal vs. Heurística Zero (Custo Uniforme) ---
    print("=== DESAFIO 1 & 3: A* vs. Busca de Custo Uniforme (h = 0) ===")
    
    # Execução 1: A* com heurística normal
    caminho_a, custo_a, iter_a = busca_a_estrela_com_contagem(
        'Arad', 'Bucharest', mapa_romenia, heuristica_bucareste
    )
    print(f"[A* Normal]       Custo: {custo_a} km | Iterações do laço: {iter_a}")
    print(f"                  Caminho: {' -> '.join(caminho_a)}\n")

    # Execução 2: Heurística zerada (Busca de Custo Uniforme / Dijkstra)
    h_zero = {c: 0 for c in mapa_romenia}
    caminho_u, custo_u, iter_u = busca_a_estrela_com_contagem(
        'Arad', 'Bucharest', mapa_romenia, h_zero
    )
    print(f"[Custo Uniforme]  Custo: {custo_u} km | Iterações do laço: {iter_u}")
    print(f"                  Caminho: {' -> '.join(caminho_u)}")
    print(f"Conclusão: Ambos encontram o caminho ótimo ({custo_a} km), mas a heurística ")
    print(f"economizou {iter_u - iter_a} iterações (reduziu de {iter_u} para {iter_a}).\n")

    # --- DESAFIO 2 & 3: Novas origens (Lugoj, Mehadia e Eforie) ---
    print("=== DESAFIO 2 & 3: Novas Origens até Bucharest ===")
    novas_origens = ['Lugoj', 'Mehadia', 'Eforie']
    
    for origem in novas_origens:
        caminho, custo, iteracoes = busca_a_estrela_com_contagem(
            origem, 'Bucharest', mapa_romenia, heuristica_bucareste
        )
        print(f"{origem:<10} | Custo: {custo:>4} km | Iterações: {iteracoes:>2} | Caminho: {' -> '.join(caminho)}")


if __name__ == '__main__':
    main()
