import unittest
from array import array
from pathlib import Path
from main import carregar_grafo_rapido, analisar_graus, componentes_e_ciclos_bfs

class TestGrafos(unittest.TestCase):
    def test_amostra(self):
        adj, _, ids, e = carregar_grafo_rapido(Path(__file__).with_name('amostra.txt'))
        self.assertEqual((len(adj), e), (5, 4))
        self.assertEqual(analisar_graus(adj, ids)[0], 1.6)
        self.assertEqual([g for _, g in analisar_graus(adj, ids)[1]], [2,2,2,1,1])
        self.assertEqual(componentes_e_ciclos_bfs(adj), (2, [3,2], True))
    def test_arvore(self):
        self.assertEqual(componentes_e_ciclos_bfs([array('i',[1]),array('i',[0,2]),array('i',[1])]), (1,[3],False))
    def test_vazio(self):
        self.assertEqual(componentes_e_ciclos_bfs([]), (0,[],False))
        self.assertEqual(analisar_graus([],[]), (0.0,[]))
    def test_isolado(self):
        self.assertEqual(componentes_e_ciclos_bfs([array('i')]), (1,[1],False))

if __name__ == '__main__':
    unittest.main()
