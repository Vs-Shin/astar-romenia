# astar-romenia

Implementação passo a passo do algoritmo de busca **$A^*$** em Python, de Arad a Bucareste.

**Disciplina:** Engenharia de Software 
**Aluno(a):** Bruno Henrique Viana de Souza

---

## 🚀 Como Rodar

Clone o repositório, acesse a pasta e execute o programa principal:

```bash
git clone [https://github.com/Vs-Shin/astar-romenia.git](https://github.com/Vs-Shin/astar-romenia.git)
cd astar-romenia
python a_estrela.py
```

---

## 📊 Resultado Principal

Para o trajeto **Arad $\rightarrow$ Bucharest**, o algoritmo encontra a rota ótima:

- **Caminho:** `Arad -> Sibiu -> Rimnicu Vilcea -> Pitesti -> Bucharest`
- **Custo real total:** `418 km` (em 4 passos)

---

## 📂 Estrutura do Projeto

### Fases de Desenvolvimento
| Arquivo | Descrição |
| :--- | :--- |
| `mapa.py` | Grafo rodoviário da Romênia e heurística $h(n)$ em linha reta até Bucareste. |
| `fase1_explorar.py` | Leitura e navegação nas estruturas de dados (`dict`, `list`, `tuple`). |
| `fase2_caminhos.py` | Cálculo de custo acumulado $g(n)$ e avaliação $f(n) = g(n) + h(n)$. |
| `fase3_fronteira.py` | Modelagem dos nós `(f, g, cidade, caminho)` e ordenação da fronteira. |
| `fase4_expandir.py` | Função `expandir()` e controle de nós visitados (`explorados`). |
| `fase5_busca.py` | Automação do laço `while` e teste de objetivo na retirada da fronteira. |
| `a_estrela.py` | Programa final (Fase 6) com rastro de iterações, validação e testes de múltiplas origens. |

### Desafios e Experimentos (Fases 1 a 6)
| Arquivo | Experimentos Realizados |
| :--- | :--- |
| `desafio1.py` | Identificação de nós terminais (1 estrada), cidades com $h(n) < 200$ km e maior aresta do mapa. |
| `desafio2.py` | Avaliação de rota alternativa pelo sul (`733 km`), identificando onde $f(n)$ supera o ótimo global. |
| `desafio3.py` | Expansão manual de Sibiu e ordenação por $g(n)$ (Busca de Custo Uniforme). |
| `desafio4.py` | Rastreamento estendido de 6 rodadas completas da fronteira e explorados. |
| `desafio5.py` | Implementação da Busca Gulosa (só $h$) e análise de subotimalidade no teste de objetivo prematuro (`450 km`). |
| `desafio6.py` | Comparação entre $A^*$ (6 iterações) e Custo Uniforme com $h=0$ (15 iterações), além de rotas de novas origens. |
