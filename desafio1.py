from mapa import mapa_romenia, heuristica_bucareste

print("Cidades com exatamente 1 estrada:")
for cidade in mapa_romenia:
    vizinhos = mapa_romenia[cidade]
    if len(vizinhos) == 1:
        print(f"-> {cidade}")

print("\nCidades com h(n) menor que 200km:")
for cidade in heuristica_bucareste:
    h = heuristica_bucareste[cidade]
    if h < 200:
        print(cidade, h)

print("\nA estrada mais longa do mapa é:")
maior_distância = 0
origem_mais_longa = ""
destino_mais_longa = ""

for cidade in mapa_romenia:
    vizinhos = mapa_romenia[cidade]
    for vizinho in vizinhos:
        destino = vizinho[0]
        custo = vizinho [1]
        if custo > maior_distância:
            maior_distância = custo
            origem_mais_longa = cidade
            destino_mais_longa = destino
print(f"-> De {origem_mais_longa} até {destino_mais_longa}: {maior_distância} km.")
