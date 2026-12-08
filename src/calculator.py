"""Modul Kalkulator Sederhana untuk Aplikasi CI."""


def tambah(a: float, b: float) -> float:
    return a + b


def kurang(a: float, b: float) -> float:
    return a - b


def kali(a: float, b: float) -> float:
    return a * b


def bagi(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Pembagian dengan nol tidak diperbolehkan")
    return a / b