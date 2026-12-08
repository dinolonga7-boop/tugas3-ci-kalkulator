from src.calculator import tambah, kurang, kali, bagi


def jalankan_demo() -> None:
    print("10 + 5 =", tambah(10, 5))
    print("10 - 5 =", kurang(10, 5))
    print("10 * 5 =", kali(10, 5))
    print("10 / 5 =", bagi(10, 5))


if __name__ == "__main__":
    jalankan_demo()