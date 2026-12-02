GRAFOS ORKUT - AV3

Problema: como as amizades estão estruturadas na rede Orkut e quais
usuários possuem mais conexões?

Requisitos: Python 3.9 ou superior, sem dependências externas.
Base oficial: https://snap.stanford.edu/data/com-Orkut.html
Baixe com-orkut.ungraph.txt.gz e coloque na pasta do projeto.
A base representa o maior componente conectado da rede original.

Executar base completa:
  python main.py com-orkut.ungraph.txt.gz
Ou, se descompactada:
  python main.py com-orkut.ungraph.txt
Teste rápido:
  python main.py amostra.txt
Testes automatizados:
  python -m unittest -v

O grafo é simples, não direcionado, com usuários como vértices e
amizades como arestas. Cada linha contém dois IDs. O carregador
considera os vértices presentes nas arestas; não infere isolados.
A implementação pressupõe ausência de arestas repetidas na base.
A BFS calcula componentes e detecta ciclos; os graus são obtidos
pelo tamanho das listas de adjacência. Top 5 mantém apenas cinco
pares em memória, com desempate pela ordem de entrada.

Complexidades: carregamento O(V+E) esperado; graus O(V) para top 5;
BFS O(V+E), mais ordenação dos C tamanhos O(C log C).
Memória O(V+E). A base completa exige vários GB de RAM; não é
necessário versionar a base. A amostra não atende ao tamanho mínimo.
Resultados de referência SNAP: 3.072.441 vértices e 117.185.083 arestas.
Execute a base completa e registre a saída real antes da entrega.
