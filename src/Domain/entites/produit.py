from dataclasses import dataclass
from typing import Optional

@dataclass
class Produit:
    id: int
    nom: str
    description: str
    prix: float
    stock: int
    categorie: Optional[str] = None

    def est_disponible(self) -> bool:
        return self.stock > 0

    def reduire_stock(self, quantite: int):
        if quantite > self.stock:
            raise ValueError("Stock insuffisant")
        self.stock -= quantite