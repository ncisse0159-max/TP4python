from abc import ABC, abstractmethod
import math
import unittest


class Forme(ABC):
    @abstractmethod
    def aire(self):
        pass

    def __str__(self):
        return f"{self.__class__.__name__} - aire : {self.aire():.2f}"


class ColorMixin:
    def __init__(self, *args, couleur="noir", **kwargs):
        super().__init__(*args, **kwargs)
        self.couleur = couleur

    def __str__(self):
        return f"[{self.couleur}] {super().__str__()}"


class Cercle(Forme):
    def __init__(self, rayon):
        self.rayon = rayon

    def aire(self):
        return math.pi * self.rayon ** 2


class Rectangle(Forme):
    def __init__(self, largeur, hauteur):
        self.largeur = largeur
        self.hauteur = hauteur

    def aire(self):
        return self.largeur * self.hauteur


class Carre(Rectangle):
    def __init__(self, cote):
        super().__init__(cote, cote)


class Triangle(Forme):
    def __init__(self, base, hauteur):
        self.base = base
        self.hauteur = hauteur

    def aire(self):
        return 0.5 * self.base * self.hauteur


class CercleColore(ColorMixin, Cercle):
    pass


class TestAires(unittest.TestCase):
    def test_cercle(self):
        self.assertAlmostEqual(Cercle(3).aire(), 28.2743, places=4)

    def test_rectangle(self):
        self.assertEqual(Rectangle(4, 5).aire(), 20)

    def test_triangle(self):
        self.assertEqual(Triangle(6, 2).aire(), 6)

    def test_carre(self):
        self.assertEqual(Carre(4).aire(), 16)

    def test_forme_abstraite(self):
        with self.assertRaises(TypeError):
            Forme()


if __name__ == "__main__":
    print(Carre(4))
    print(CercleColore(2, couleur="rouge"))
    unittest.main()