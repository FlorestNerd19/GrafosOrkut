from array import array
from collections import deque
from time import perf_counter
import argparse
import gzip


def carregar_grafo_rapido(caminho):
    id_para_idx = {}
    idx_para_id = []
    adj = []
    total_arestas = 0
    abrir = gzip.open if str(caminho).endswith('.gz') else open
    with abrir(caminho, 'rt', encoding='utf-8') as f:
        for linha in f:
            linha = linha.strip()
            if not linha or linha.startswith('#'):
                continue
            u_raw, v_raw = map(int, linha.split())
            for identificador in (u_raw, v_raw):
                if identificador not in id_para_idx:
                    id_para_idx[identificador] = len(adj)
                    idx_para_id.append(identificador)
                    adj.append(array('i'))
            u, v = id_para_idx[u_raw], id_para_idx[v_raw]
            adj[u].append(v)
            adj[v].append(u)
            total_arestas += 1
    return adj, id_para_idx, idx_para_id, total_arestas


def analisar_graus(adj, idx_para_id, top_k=5):
    if not adj:
        return 0.0, []
    soma = 0
    melhores = []
    for i, vizinhos in enumerate(adj):
        grau = len(vizinhos)
        soma += grau
        if top_k > 0 and (len(melhores) < top_k or grau > melhores[-1][1]):
            melhores.append((idx_para_id[i], grau))
            melhores.sort(key=lambda x: x[1], reverse=True)
            if len(melhores) > top_k:
                melhores.pop()
    return soma / len(adj), melhores


def componentes_e_ciclos_bfs(adj):
    visitado = bytearray(len(adj))
    componentes = []
    tem_ciclo = False
    for inicio in range(len(adj)):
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
    parser = argparse.ArgumentParser(description='Análise da rede Orkut')
    parser.add_argument('arquivo', nargs='?', default='com-orkut.ungraph.txt')
    args = parser.parse_args()
    inicio = perf_counter()
    try:
        adj, mapa, ids, arestas = carregar_grafo_rapido(args.arquivo)
    except (OSError, ValueError) as erro:
        parser.exit(1, f'Erro ao carregar a base: {erro}\nConsulte README.txt.\n')
    del mapa
    carga = perf_counter() - inicio
    t = perf_counter()
    media, top = analisar_graus(adj, ids)
    graus = perf_counter() - t
    t = perf_counter()
    qtd, tamanhos, ciclo = componentes_e_ciclos_bfs(adj)
    bfs = perf_counter() - t
    print('=== ANALISE DA REDE SOCIAL ORKUT ===')
    print('Vertices:', len(adj))
    print('Arestas:', arestas)
    print('Atende ao tamanho minimo:', 'Sim' if len(adj) >= 1000000 and arestas >= 500000 else 'Nao')
    print(f'Grau medio: {media:.2f}')
    print('Top 5 usuarios por grau (ID, grau):')
    for identificador, grau in top:
        print(f'  {identificador}: {grau}')
    print('Componentes conectados:', qtd)
    print('Maior componente:', tamanhos[0] if tamanhos else 0)
    print('Possui ciclo:', 'Sim' if ciclo else 'Nao')
    print(f'Tempos (s): carga={carga:.3f}; graus={graus:.3f}; BFS={bfs:.3f}; total={perf_counter()-inicio:.3f}')


if __name__ == '__main__':
    main()
