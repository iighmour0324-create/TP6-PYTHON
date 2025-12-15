from dataclasses import dataclass, asdict
import json

@dataclass(frozen=True, slots=True, order=True)
class Livre:
    titre: str
    auteur: str
    annee: int
    prix: float

    def to_json(self):
        """Convertit l’objet Livre en chaîne JSON."""
        return json.dumps(asdict(self), ensure_ascii=False)

    def promo(self, prix_reduit: float):
        """
        Retourne un nouveau Livre avec un prix réduit.
        L'objet original n'est pas modifié.
        """
        return Livre(self.titre, self.auteur, self.annee, prix_reduit)

    @staticmethod
    def from_json(chaine_json: str):
        """Construit un objet Livre à partir d'une chaîne JSON."""
        data = json.loads(chaine_json)
        return Livre(**data)


# ----------------------------------------------------
# EXEMPLES D’UTILISATION
# (Tu peux laisser ou supprimer ces lignes.)
# ----------------------------------------------------

if __name__ == "__main__":
    livre = Livre("1984", "George Orwell", 1949, 9.90)
    print("JSON :", livre.to_json())

    # Promo
    livre_promo = livre.promo(5.99)
    print("Avec promo :", livre_promo)

    # Charger depuis JSON
    json_str = '{"titre": "Dune", "auteur": "Frank Herbert", "annee": 1965, "prix": 12.5}'
    livre2 = Livre.from_json(json_str)
    print("Depuis JSON :", livre2)

    # Comparaison
    l1 = Livre("Livre A", "Auteur", 2000, 10.0)
    l2 = Livre("Livre B", "Auteur", 2001, 12.0)
    print("Comparaison l1 < l2 :", l1 < l2)
