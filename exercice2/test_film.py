import unittest
from film import Film, films_to_json, films_from_json


class TestFilm(unittest.TestCase):

    def test_creation_film_valide(self):
        f = Film("Matrix", "Wachowski", 1999, 9.0)
        self.assertEqual(f.titre, "Matrix")
        self.assertEqual(f.realisateur, "Wachowski")
        self.assertTrue(f.est_classique())

    def test_note_invalide(self):
        with self.assertRaises(ValueError):
            Film("Film", "Auteur", 2000, 12)

    def test_types_invalides(self):
        with self.assertRaises(TypeError):
            Film(123, "Auteur", 2000, 8)
        with self.assertRaises(TypeError):
            Film("Film", 444, 2000, 8)
        with self.assertRaises(TypeError):
            Film("Film", "Auteur", "2000", 8)
        with self.assertRaises(TypeError):
            Film("Film", "Auteur", 2000, "Huit")

    def test_to_json(self):
        f = Film("Matrix", "Wachowski", 1999, 9)
        js = f.to_json()
        self.assertIn('"titre": "Matrix"', js)

    def test_from_json(self):
        js = '{"titre": "Dune", "realisateur": "Herbert", "annee": 1984, "note": 8.5}'
        f = Film.from_json(js)
        self.assertEqual(f.titre, "Dune")
        self.assertEqual(f.annee, 1984)

    def test_comparaison(self):
        f1 = Film("A", "X", 2000, 5)
        f2 = Film("B", "Y", 2001, 7)
        self.assertTrue(f1 < f2)  # car note 5 < 7

    def test_serie_films_json(self):
        films = [
            Film("A", "X", 1995, 8),
            Film("B", "Y", 2005, 9)
        ]
        js = films_to_json(films)
        recup = films_from_json(js)
        self.assertEqual(len(recup), 2)
        self.assertEqual(recup[0].titre, "A")
        self.assertEqual(recup[1].note, 9)


if __name__ == '__main__':
    unittest.main()
