import unittest

from paiements import CarteBancaire, Crypto, PayPal


class TestPaiements(unittest.TestCase):
    def test_carte(self):
        message = CarteBancaire(150, "4242424242424242", "123").payer()
        self.assertIn("150.00", message)
        self.assertIn("Carte bancaire", message)

    def test_paypal(self):
        message = PayPal(40, "ali@example.com", "token_abc").payer()
        self.assertIn("40.00", message)
        self.assertIn("PayPal", message)

    def test_crypto(self):
        message = Crypto(500, "wallet_001", "BTC").payer()
        self.assertIn("500.00", message)
        self.assertIn("Crypto", message)

    def test_montant_negatif(self):
        with self.assertRaises(ValueError):
            PayPal(-5, "ali@example.com", "token_abc")

    def test_carte_invalide(self):
        with self.assertRaises(ValueError):
            CarteBancaire(10, "1234567890123456", "123")


if __name__ == "__main__":
    unittest.main()