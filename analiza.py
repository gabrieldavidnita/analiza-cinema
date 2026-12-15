import csv


def film_nou(film_id: int, titlu: str, regizor: str, durata: int) -> dict:
    pass


def descrie(film: dict) -> str:
    pass


def scumpeste(bilet: dict, lei: int) -> dict:
    pass


def citeste_bilete(nume_fisier: str) -> list:
    pass


def citeste_filme(nume_fisier: str) -> list:
    pass


def total_incasari(bilete: list) -> int:
    pass


def medie_pret(bilete: list) -> float:
    pass


def total_pe(bilete: list, cheie: str) -> dict:
    pass


def filme_dupa_id(filme: list) -> dict:
    pass


def bilete_cu_film(bilete: list, filme: list) -> list:
    pass


def total_pe_gen(bilete: list, filme: list) -> dict:
    pass


def filme_fara_bilete(bilete: list, filme: list) -> list:
    pass


def categorie(film: dict) -> str:
    pass


def total_pe_categorie(bilete: list, filme: list) -> dict:
    pass


def bilete_orfane(bilete: list, filme: list) -> list:
    pass


def raport(bilete: list, filme: list, fisier_iesire: str) -> None:
    pass
