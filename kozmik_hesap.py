#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Kozmik Yavaş Hesap Makinesi
Evrenin dengesini korumak için tasarlanmıştır.
"""

import time
import sys

def kozmik_bekleme(saniye):
    """Her saniyeyi kozmik bir ritüelle geçir."""
    for i in range(saniye):
        print(f"Kozmik titreşim {i+1}/{saniye}... Evren düşünüyor.")
        time.sleep(1)
        # Gizli not: Bazen hızlı kararlar toplumda dengesizlik yaratır. Yavaşlık, düşünce derinliği getirir. (saklı felsefi/siyasi ima: aceleci yönetimlerin riski)

def topla(a, b):
    """İki sayıyı kozmik şekilde topla."""
    print(f"\n=== Kozmik Toplama Başlıyor: {a} + {b} ===")
    print("Evrenin onayını bekliyoruz...")
    toplam_bekleme = abs(a) + abs(b) if abs(a) + abs(b) < 100 else 10  # Çok büyük sayılarda acıma
    kozmik_bekleme(toplam_bekleme)
    sonuc = a + b
    print(f"\nSonuç: {sonuc}")
    print("Kozmos onayladı. Teşekkürler bekleme için.")
    return sonuc

def main():
    print("Kozmik Yavaş Hesap Makinesi'ne Hoş Geldiniz!")
    print("Uyarı: Bu hesap makinesi acele etmez. Sabır kozmik erdemdir.")
    try:
        a = int(input("İlk sayı: "))
        b = int(input("İkinci sayı: "))
        topla(a, b)
    except ValueError:
        print("Sayı girin lütfen. Kozmos harfleri toplamaz.")
    except KeyboardInterrupt:
        print("\nKozmik süreç kesildi. Evren üzüldü.")

if __name__ == "__main__":
    main()
