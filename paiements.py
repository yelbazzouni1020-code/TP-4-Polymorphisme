from abc import ABC, abstractmethod


class Paiement(ABC):
    def __init__(self, montant):
        if montant <= 0:
            raise ValueError("Le montant doit être positif.")
        self._montant = float(montant)

    @property
    def montant(self):
        return self._montant

    @abstractmethod
    def payer(self):
        pass


class CarteBancaire(Paiement):
    def __init__(self, montant, numero, cvv):
        super().__init__(montant)
        if not self._luhn_valide(numero):
            raise ValueError("Numéro de carte invalide.")
        if not (cvv.isdigit() and len(cvv) == 3):
            raise ValueError("CVV invalide.")
        self._numero = numero
        self._cvv = cvv

    @staticmethod
    def _luhn_valide(numero):
        if not (numero.isdigit() and 13 <= len(numero) <= 19):
            return False
        total = 0
        for i, chiffre in enumerate(reversed(numero)):
            n = int(chiffre)
            if i % 2 == 1:
                n *= 2
                if n > 9:
                    n -= 9
            total += n
        return total % 10 == 0

    def payer(self):
        return f"Carte bancaire : paiement de {self._montant:.2f} € avec la carte **** {self._numero[-4:]}"


class PayPal(Paiement):
    def __init__(self, montant, email, token):
        super().__init__(montant)
        if "@" not in email:
            raise ValueError("E-mail invalide.")
        if not token:
            raise ValueError("Token manquant.")
        self._email = email
        self._token = token

    def payer(self):
        return f"PayPal : paiement de {self._montant:.2f} € depuis le compte {self._email}"


class Crypto(Paiement):
    def __init__(self, montant, wallet_id, reseau):
        super().__init__(montant)
        if not wallet_id:
            raise ValueError("Portefeuille manquant.")
        if reseau not in ("BTC", "ETH"):
            raise ValueError("Réseau non pris en charge.")
        self._wallet_id = wallet_id
        self._reseau = reseau

    def payer(self):
        return f"Crypto : paiement de {self._montant:.2f} € via {self._reseau} depuis {self._wallet_id}"


def traiter_paiements(liste):
    for paiement in liste:
        print(paiement.payer())


if __name__ == "__main__":
    paiements = [
        CarteBancaire(150, "4242424242424242", "123"),
        CarteBancaire(75.5, "4111111111111111", "456"),
        PayPal(40, "ali@example.com", "token_abc"),
        PayPal(220, "sara@example.com", "token_xyz"),
        Crypto(500, "wallet_001", "BTC"),
        Crypto(90, "wallet_002", "ETH"),
    ]
    traiter_paiements(paiements)