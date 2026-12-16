"""Çalıştırmak için: python test_sayi_tahmin_oyunu.py"""
import contextlib
import io
from unittest import mock

import sayi_tahmin_oyunu as oyun


def calistir(sayilar, girilenler):
    """Tutulan sayıları ve girilenleri belirleyip oyunu oynatır, ekranda yazanı döndürür."""
    ekran = io.StringIO()
    with (
        mock.patch("random.randint", side_effect=sayilar),
        mock.patch("time.sleep"),
        mock.patch("builtins.input", side_effect=girilenler),
        contextlib.redirect_stdout(ekran),
    ):
        oyun.main()
    return ekran.getvalue()


# Yönlendirme ve doğru tahmin
ekran = calistir([42], ["50", "25", "42", "h"])
assert "Daha düşük bir sayı söyleyin. Kalan hak: 6" in ekran
assert "Daha yüksek bir sayı söyleyin. Kalan hak: 5" in ekran
assert "42 sayısını 3. tahminde buldunuz" in ekran

# Hatalı girişler hak götürmez
ekran = calistir([42], ["abc", "", "2.5", "0", "101", "42", "h"])
assert ekran.count("Lütfen bir tam sayı giriniz") == 3
assert ekran.count("arasında olmalı") == 2
assert "1. tahminde" in ekran

# Haklar bitince sayı söylenir, son hakta bulmak kazandırır
assert "hakkınız kalmadı, sayı 42 idi" in calistir([42], ["1"] * 7 + ["h"])
assert "7. tahminde" in calistir([42], ["1"] * 6 + ["42", "h"])

# Tekrar oynama yeni sayı tutar
ekran = calistir([1, 100], ["1", "E", "100", "hayır"])
assert "1 sayısını" in ekran and "100 sayısını" in ekran and "Görüşmek üzere" in ekran

# Ortadaki sayıyı söyleyen oyuncu her sayıyı 7 hakta bulur
for sayi in range(1, 101):
    alt, ust, tahminler = 1, 100, []
    while not tahminler or tahminler[-1] != sayi:
        orta = (alt + ust) // 2
        tahminler.append(orta)
        if orta < sayi:
            alt = orta + 1
        else:
            ust = orta - 1
    assert "Tebrikler" in calistir([sayi], [*map(str, tahminler), "h"]), sayi

print("Bütün testler geçti")
