import random
import time

EN_KUCUK = 1
EN_BUYUK = 100
TAHMIN_HAKKI = 7  # hep ortadaki sayıyı söyleyen biri en fazla 7 tahminde bulur


def tahmin_al():
    """Aralıkta bir tam sayı girilene kadar sorar; hatalı giriş hak götürmez."""
    while True:
        try:
            tahmin = int(input("Tahmininiz: "))
        except ValueError:
            print("Lütfen bir tam sayı giriniz.")
            continue
        if EN_KUCUK <= tahmin <= EN_BUYUK:
            return tahmin
        print(f"Sayı {EN_KUCUK} ile {EN_BUYUK} arasında olmalı.")


def oyna():
    rastgele_sayi = random.randint(EN_KUCUK, EN_BUYUK)
    print(f"Bir sayı tuttum. {TAHMIN_HAKKI} tahmin hakkınız var.")
    for deneme in range(1, TAHMIN_HAKKI + 1):
        tahmin = tahmin_al()
        print("Bilgiler sorgulanıyor...")
        time.sleep(1)
        if tahmin == rastgele_sayi:
            print(f"Tebrikler! {rastgele_sayi} sayısını {deneme}. tahminde buldunuz.")
            return
        kalan = TAHMIN_HAKKI - deneme
        if kalan == 0:
            print(f"Tahmin hakkınız kalmadı, sayı {rastgele_sayi} idi.")
        elif tahmin < rastgele_sayi:
            print(f"Daha yüksek bir sayı söyleyin. Kalan hak: {kalan}")
        else:
            print(f"Daha düşük bir sayı söyleyin. Kalan hak: {kalan}")


def main():
    print("*******************")
    print(" Sayı Tahmin Oyunu")
    print(f" {EN_KUCUK} ile {EN_BUYUK} arasında")
    print("*******************")
    while True:
        oyna()
        cevap = input("Tekrar oynamak ister misiniz? (e/h): ").strip().lower()
        if cevap not in ["e", "evet"]:
            print("Görüşmek üzere!")
            break


if __name__ == "__main__":
    main()
