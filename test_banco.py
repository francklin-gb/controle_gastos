import os
import tempfile
import unittest

import banco

class TestBanco(unittest.TestCase):
    def setUp(self):
        self.pasta = tempfile.TemporaryDirectory()
        banco.CAMINHO = os.path.join(self.pasta.name, "teste.db")

    def tearDown(self):
        self.pasta.cleanup()

    def test_adicionar_e_listar(self):
        banco.adicionar(1250, "lanche", "2026-12-30")
        gastos = banco.listar()
        self.assertEqual(len(gastos), 1)
        self.assertEqual(gastos[0][1], 1250)
        
    def test_apagar_id_inexistente(self):
        self.assertEqual(banco.apagar(999), 0)  # Nenhum gasto apagado

    def test_total_gastos_mes(self):
        banco.adicionar(1000, "transporte", "2026-12-01")
        banco.adicionar(2000, "lanche", "2026-12-15")
        resultados = banco.total_por_categoria-("2026-12")

        self.assertEqual(resultados, [('lanche', 2000), ('transporte', 1000)])
        
if __name__ == '__main__':
    unittest.main()