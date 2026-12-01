from fase2_caminhos import custo_do_caminho, mostrar_g_h_f

caminho_desafio = [ 'Arad', 'Timisoara', 'Lugoj', 'Mehadia', 'Drobeta', 'Craiova', 'Pitesti', 'Bucharest']

custo_total = custo_do_caminho(caminho_desafio)
print(f"Custo total do caminho: {custo_total} km.")

print("\nValores ao longo do caminho do desafio:")
mostrar_g_h_f(caminho_desafio)

print("\nA cidade em que o f(n) passa de 418 pela primeira vez em Timisoara (f = 447).")
