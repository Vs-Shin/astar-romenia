from mapa import mapa_romenia, heuristica_bucareste

inicio = 'Arad'
g = 0
h = heuristica_bucareste[inicio]
no_inicial = (g + h, g, inicio, [inicio])

fronteira = [no_inicial]

no = fronteira.pop(0)
f_atual, g_atual, cidade_atual, caminho = no

for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
    novo_g = g_atual + custo_estrada
    novo_h = heuristica_bucareste[vizinho]
    novo_f = novo_g + novo_h
    novo_caminho = caminho + [vizinho]
    fronteira.append((novo_f, novo_g, vizinho, novo_caminho))

fronteira.sort(key=lambda no: no[0])
proximo = fronteira.pop(0)

print(f"--- PRÓXIMO NÓ ESCOLHIDO: {proximo[2]} (f = {proximo[0]}) ---")


# Desafio 3, número 1: Copiar o Passo 4 e expandir Sibiu

print("\n DESAFIO 1: Expansão de Sibiu\n")

f_atual, g_atual, cidade_atual, caminho = proximo

for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
    novo_g = g_atual + custo_estrada
    novo_h = heuristica_bucareste[vizinho]
    novo_f = novo_g + novo_h
    novo_caminho = caminho + [vizinho]
    fronteira.append((novo_f, novo_g, vizinho, novo_caminho))

fronteira.sort(key=lambda no: no[0])

print("Fronteira ordenada após expandir Sibiu:")
for item in fronteira:
    print(' ', item)



# Desafio 3, número 2: Ordenar por g(n) [posição 1]

print("\nDESAFIO 2: Busca de Custo Uniforme\n")

fronteira.sort(key=lambda no: no[1])

print("Fronteira ordenada pelo g (Custo Uniforme):")
for item in fronteira:
    print(' ', item)

no_custo_uniforme = fronteira[0]
print(f"\nQual nó sai primeiro? {no_custo_uniforme[2]} (com g = {no_custo_uniforme[1]})")
