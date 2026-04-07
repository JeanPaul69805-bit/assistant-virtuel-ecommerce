from dataclasses import dataclass

@dataclass
class Utilisateur:
    id: int
    nom: str
    email: str
    actif: bool = True

    def desactiver(self):
        self.actif = False