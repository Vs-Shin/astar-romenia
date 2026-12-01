from mapa import mapa_romenia, heuristica_bucareste
from fase2_caminhos import custo_do_caminho, mostrar_g_h_f

caminho_desafio = [ 'Arad', 'Timisoara', 'Lugoj', 'Mehadia', 'Drobeta', 'Craiova', 'Pitesti', 'Bucharest']

custo_total = custo_do_caminho(caminho_desafio)
print(f"Custo total do caminho: {custo_total} km.")

print("\nValores ao longo do caminho do desafio:")
mostrar_g_h_f(caminho_desafio)

print("\n Cidades onde o f(n) passa de 418:")
for i in range(len(caminho_desafio)):
    cidade = caminho_desafio[i]
    g = custo_do_caminho(caminho_desafio[:i + 1])
    h = heuristica_bucareste[cidade]
    f = g + h
    
    if f > 418:
        print(f" - {cidade:<15} -> g({g}) + h({h}) = f({f})")
