import unittest
from decimal import Decimal

from licitacoes import Licitacao, cabe_no_portfolio, preco_de_referencia

TERMOS = ["hematologia", "coagulação"]


class LicitacoesTest(unittest.TestCase):
    def test_filtro_ignora_acento_e_caixa(self):
        self.assertTrue(cabe_no_portfolio(["Reagentes de COAGULACAO"], TERMOS))
        self.assertFalse(cabe_no_portfolio(["Material de escritório"], TERMOS))
        self.assertFalse(cabe_no_portfolio(["qualquer item"], ["  "]))

    def test_nada_segue_sem_revisao(self):
        licitacao = Licitacao("EX-001", ["Kit de hematologia"])
        with self.assertRaises(ValueError):
            licitacao.revisar("pessoa_exemplo", seguir=True)
        licitacao.filtrar(TERMOS)
        self.assertEqual(licitacao.situacao, "em revisão")
        with self.assertRaises(ValueError):
            licitacao.revisar("", seguir=True)
        licitacao.revisar("pessoa_exemplo", seguir=True)
        self.assertEqual(licitacao.situacao, "acompanhada")

    def test_descarte_exige_motivo(self):
        licitacao = Licitacao("EX-002", ["Kit de hematologia"])
        licitacao.filtrar(TERMOS)
        with self.assertRaises(ValueError):
            licitacao.revisar("pessoa_exemplo", seguir=False)
        licitacao.revisar("pessoa_exemplo", seguir=False, motivo="prazo curto")
        self.assertEqual(licitacao.situacao, "arquivada")

    def test_preco_de_referencia(self):
        precos = [Decimal("10.00"), Decimal("30.00"), Decimal("12.00")]
        self.assertEqual(preco_de_referencia(precos), Decimal("12.00"))
        self.assertIsNone(preco_de_referencia([]))


if __name__ == "__main__":
    unittest.main()
