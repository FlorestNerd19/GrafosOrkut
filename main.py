from array import array
from collections import deque


def carregar_grafo_rapido(caminho: str):
  id_para_idx: dict[int, int] = {}
  idx_para_id: list[int] = []
  adj: list[array] = []
  total_arestas = 0

  with open(caminho, "r", encoding="utf-8", errors="ignore") as f:
    for linha in f:
      if not linha or linha[0] == "#":
        continue
      partes = linha.split()
      if len(partes) < 2:
        continue

      u_raw = int(partes[0])
      v_raw = int(partes[1])

      u = id_para_idx.get(u_raw)
      if u is None:
        u = len(adj)
        id_para_idx[u_raw] = u
        idx_para_id.append(u_raw)
        adj.append(array("i"))

      v = id_para_idx.get(v_raw)
      if v is None:
        v = len(adj)
        id_para_idx[v_raw] = v
        idx_para_id.append(v_raw)
        adj.append(array("i"))

      adj[u].append(v)
      adj[v].append(u)
      total_arestas += 1

  return adj, id_para_idx, idx_para_id, total_arestas


def analisar_graus(adj: list[array], idx_para_id: list[int], top_k: int = 5):
  n = len(adj)
  if n == 0:
    return 0.0, []

  soma_graus = 0
  # Guarda pares (grau, indice) usando lista simples
  pares = []
  for i in range(n):
    g = len(adj[i])
    soma_graus += g
    pares.append((g, i))

  grau_medio = soma_graus / n
  pares.sort(key=lambda x: x[0], reverse=True)
  top_vertices = [(idx_para_id[idx], grau) for grau, idx in pares[:top_k]]
  return grau_medio, top_vertices


def componentes_e_ciclos_bfs(adj: list[array]):
  n = len(adj)
  visitado = bytearray(n)  # 1 byte por vertice
  componentes = []
  tem_ciclo = False

  for inicio in range(n):
    if visitado[inicio]:
      continue

    visitado[inicio] = 1
    fila = deque([(inicio, -1)])
    tamanho = 0

    while fila:
      atual, pai = fila.popleft()
      tamanho += 1

      for vizinho in adj[atual]:
        if vizinho == pai:
          continue
        if not visitado[vizinho]:
          visitado[vizinho] = 1
          fila.append((vizinho, atual))
        else:
          tem_ciclo = True

    componentes.append(tamanho)

  componentes.sort(reverse=True)
  return len(componentes), componentes, tem_ciclo


def main():
  caminho = "com-orkut.ungraph.txt"  # ou "amostra.txt" para testar rápido
  adj, _, idx_para_id, total_arestas = carregar_grafo_rapido(caminho)

  print(f"Vertices carregados: {len(adj)}")
  print(f"Arestas carregadas:  {total_arestas}")

  grau_medio, top_5 = analisar_graus(adj, idx_para_id, top_k=5)
  print(f"Grau medio: {grau_medio:.2f}")
  print("Top 5 vertices por grau (ID_original, grau):", top_5)

  qtd_comp, tamanhos_comp, tem_ciclo = componentes_e_ciclos_bfs(adj)
  print(f"Grupos isolados (componentes conectados): {qtd_comp}")
  print(f"Maior componente: {tamanhos_comp[0] if tamanhos_comp else 0}")
  print(f"Possui ciclo: {'Sim' if tem_ciclo else 'Nao'}")


if __name__ == "__main__":
  main()