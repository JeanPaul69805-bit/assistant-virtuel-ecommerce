
from dataclasses import dataclass, field
from typing import List
from .Domain.entites.produit import Produit

@dataclass
class Commande:
    id: int
    utilisateur_id: int
    produits: List[Produit] = field(default_factory=list)
    prix_total: float = 0.0

    def calculer_total(self):
        self.prix_total = sum(produit.prix for produit in self.produits)

    def ajouter_produit(self, produit: Produit):
        if not produit.est_disponible():
            raise ValueError(f"Produit {produit.nom} indisponible")

        self.produits.append(produit)
        self.calculer_total()