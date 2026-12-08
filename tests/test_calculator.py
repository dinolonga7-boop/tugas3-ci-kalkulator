import pytest
from src.calculator import tambah, kurang, kali, bagi


def test_tambah_angka_valid():
    assert tambah(10, 5) == 15
    assert tambah(-3, 7) == 4


def test_kurang_angka_valid():
    assert kurang(10, 4) == 6


def test_kali_angka_valid():
    assert kali(6, 7) == 42


def test_bagi_angka_valid():
    assert bagi(20, 4) == 5


def test_bagi_dengan_nol_gagal():
    with pytest.raises(ValueError):
        bagi(10, 0)