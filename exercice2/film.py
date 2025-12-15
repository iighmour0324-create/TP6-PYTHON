from dataclasses import dataclass, asdict
import json


@dataclass(frozen=True, slots=True, order=True)
class Film:
    titre: str
    realisateur: str
    annee: int
    note: float

    def __post_init__(self):
        # Validation de la note (0 à 10)
        if not (0 <= self.note <= 10):
            raise ValueError("La note doit être comprise entre 0 et 10.")

        # Validation des types
        if not isinstance(self.titre, str):
            raise TypeError("Le titre doit être une chaîne.")
        if not isinstance(self.realisateur, str):
            raise TypeError("Le réalisateur doit être une chaîne.")
        if not isinstance(self.annee, int):
            raise TypeError("L'année doit être un entier.")
        if not isinstance(self.note, (int, float)):
            raise TypeError("La note doit être un nombre.")

    def to_json(self) -> str:
        """Sérialisation JSON complète."""
        return json.dumps(asdict(self), ensure_ascii=False)

    def est_classique(self) -> bool:
        """Retourne True si le film est sorti avant 2000."""
        return self.annee < 2000

    @staticmethod
    def from_json(chaine_json: str):
        """Reconstruction d'un Film depuis une chaîne JSON."""
        data = json.loads(chaine_json)
        return Film(**data)


# Extension : sérialisation d'une liste de films
def films_to_json(films: list[Film]) -> str:
    """Sérialise une liste de films en JSON."""
    return json.dumps([asdict(f) for f in films], ensure_ascii=False)


def films_from_json(json_string: str) -> list[Film]:
    """Charge plusieurs films depuis un JSON."""
    liste_dicts = json.loads(json_string)
    return [Film(**d) for d in liste_dicts]
