from abc import ABC, abstractmethod


class Paiement(ABC):
    def __init__(self, montant):
        # TODO : refuser un montant <= 0 (ValueError)
        self._montant = montant

    @abstractmethod
    def payer(self):
        """Retourne une chaîne de confirmation."""


class CarteBancaire(Paiement):
    def __init__(self, montant, numero, cvv):
        super().__init__(montant)
        # TODO : valider le numéro (Luhn simplifié) et le cvv (3 chiffres)
        self._numero = numero
        self._cvv = cvv

    def payer(self):
        # TODO : message avec montant + type, numéro masqué (****1234)
        ...


class PayPal(Paiement):
    ...  # TODO : _email, _token (vérifier la présence d'un "@")


class Crypto(Paiement):
    ...  # TODO : _wallet_id, _reseau (limiter à BTC, ETH...)


def traiter_paiements(liste):
    ...  # TODO : boucle + print, sans isinstance