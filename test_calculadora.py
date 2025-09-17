import unittest
from calculadora import soma, subtracao, divisao, multiplicacao

class TestCalculadora(unittest.TestCase):

    def test_soma(self):
        self.assertEqual(soma(2, 3), 5)
        self.assertEqual(soma(-1, 1), 0)
        self.assertEqual(soma(0, 0), 0)
        self.assertAlmostEqual(soma(2.5, 3.2), 5.7)

    def test_subtracao(self):
        self.assertEqual(subtracao(5, 3), 2)
        self.assertEqual(subtracao(0, 0), 0)
        self.assertEqual(subtracao(-1, -1), 0)
        self.assertAlmostEqual(subtracao(5.5, 2.2), 3.3)

    def test_divisao(self):
        self.assertEqual(divisao(10, 2), 5)
        self.assertEqual(divisao(-10, 2), -5)
        self.assertIsNone(divisao(5, 0))  
        self.assertAlmostEqual(divisao(5, 2), 2.5)

    def test_multiplicacao(self):
        self.assertEqual(multiplicacao(3, 4), 12)
        self.assertEqual(multiplicacao(-2, 3), -6)
        self.assertEqual(multiplicacao(0, 100), 0)
        self.assertAlmostEqual(multiplicacao(2.5, 4.0), 10.0)

if __name__ == '__main__':
    unittest.main()
