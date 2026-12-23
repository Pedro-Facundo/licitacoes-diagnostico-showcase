"""Recorte ilustrativo, escrito para a vitrine: filtro, revisão e preço de referência."""

import unicodedata
from dataclasses import dataclass
from decimal import Decimal
from statistics import median


def normalizar(texto: str) -> str:
    sem_acento = unicodedata.normalize("NFKD", texto)
    return "".join(c for c in sem_acento if not unicodedata.combining(c)).casefold()


def cabe_no_portfolio(itens: list[str], termos: list[str]) -> bool:
    """Basta um item conter um termo do portfólio."""
    alvos = [normalizar(t) for t in termos if t.strip()]
    return any(alvo in normalizar(item) for item in itens for alvo in alvos)


@dataclass
class Licitacao:
    identificador: str
    itens: list[str]
    situacao: str = "coletada"
    revisor: str | None = None
    motivo: str | None = None

    def filtrar(self, termos: list[str]) -> None:
        if self.situacao != "coletada":
            raise ValueError("só uma licitação coletada passa pelo filtro")
        cabe = cabe_no_portfolio(self.itens, termos)
        self.situacao = "em revisão" if cabe else "arquivada"

    def revisar(self, revisor: str, seguir: bool, motivo: str = "") -> None:
        if self.situacao != "em revisão":
            raise ValueError("não está aguardando revisão")
        if not revisor.strip():
            raise ValueError("revisão precisa de uma pessoa responsável")
        if not seguir and not motivo.strip():
            raise ValueError("descarte precisa de motivo")
        self.revisor, self.motivo = revisor, motivo or None
        self.situacao = "acompanhada" if seguir else "arquivada"


def preco_de_referencia(precos: list[Decimal]) -> Decimal | None:
    """Mediana dos preços vencedores; sem histórico não há referência."""
    return median(precos) if precos else None
