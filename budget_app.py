# -*- coding: utf-8 -*-
"""
Bu modül, kullanıcıların gelir ve giderlerini bir CSV dosyasına kaydetmelerini,
finansal özetlerini ve detaylı raporlarını görüntülemelerini sağlayan basit bir
komut satırı bütçe takip uygulamasıdır.
"""

import csv
import os
from datetime import datetime
import pandas as pd

# Sabit olarak CSV dosyasının adını belirliyoruz.
CSV_FILE = 'transactions.csv'

def initialize_csv():
    """
    Uygulama başlangıcında CSV dosyasının varlığını kontrol eder.
    Eğer dosya mevcut değilse, başlık satırıyla birlikte oluşturur.
    """
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, 'w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(['tarih', 'aciklama', 'miktar', 'tip'])

def veri_ekle(aciklama, miktar, tip):
    """
    Yeni bir finansal işlemi (gelir veya gider) CSV dosyasına ekler.

    Args:
        aciklama (str): İşlemin metinsel açıklaması.
        miktar (float): İşlemin sayısal tutarı.
        tip (str): İşlemin tipi ('gelir' ya da 'gider').
    """
    tarih = datetime.now().strftime('%Y-%m-%d')
    yeni_satir = [tarih, aciklama, miktar, tip]
    try:
        with open(CSV_FILE, 'a', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(yeni_satir)
        print(f"\nBaşarıyla eklendi: {tarih} - {aciklama} - {miktar:.2f} TL ({tip})")
    except Exception as e:
        print(f"\nBir hata oluştu! Dosyaya yazılamadı: {e}")

def bakiye_goster():
    """
    CSV dosyasını okuyarak toplam gelir, toplam gider ve net bakiyeyi hesaplar
    ve ekrana yazdırır.
    """
    print("\n--- Finansal Özet (Standart) ---")
    try:
        df = pd.read_csv(CSV_FILE)
        if df.empty:
            print("Henüz hiçbir işlem kaydedilmemiş.")
            return
        
        toplam_gelir = df[df['tip'] == 'gelir']['miktar'].sum()
        toplam_gider = df[df['tip'] == 'gider']['miktar'].sum()
        net_bakiye = toplam_gelir - toplam_gider

        print(f"Toplam Gelir: {toplam_gelir:.2f} TL")
        print(f"Toplam Gider: {toplam_gider:.2f} TL")
        print("--------------------")
        print(f"Net Bakiye:   {net_bakiye:.2f} TL")

    except FileNotFoundError:
        print("Henüz hiçbir işlem kaydedilmemiş.")

def rapor_goster_pandas():
    """
    Pandas kütüphanesini kullanarak işlem geçmişini ve özet istatistikleri gösterir.
    """
    print("\n--- Detaylı Rapor (Pandas) ---")
    try:
        df = pd.read_csv(CSV_FILE)
        if df.empty:
            print("Rapor oluşturmak için yeterli veri yok.")
            return

        print("\n** Son 5 İşlem **")
        print(df.tail(5).to_string(index=False))

        print("\n** Tipe Göre Toplamlar **")
        toplamlar = df.groupby('tip')['miktar'].sum()
        print(toplamlar)
        
        if 'gider' in df['tip'].values:
            en_buyuk_gider = df[df['tip'] == 'gider'].nlargest(1, 'miktar')
            print("\n** En Yüksek Tek Seferlik Gider **")
            print(en_buyuk_gider.to_string(index=False))

    except FileNotFoundError:
        print("Henüz hiçbir işlem kaydedilmemiş.")

def main():
    """
    Ana menü döngüsünü çalıştırır ve kullanıcıdan gelen girdileri yönetir.
    """
    initialize_csv()
    while True:
        print("\n--- Bütçe Takip Uygulaması ---")
        print("1. Gelir Ekle")
        print("2. Gider Ekle")
        print("3. Bakiye Göster")
        print("4. Detaylı Rapor Göster (Pandas)")
        print("5. Çıkış")
        
        secim = input("Lütfen bir seçim yapın (1-5): ")

        if secim in ['1', '2']:
            tip = 'gelir' if secim == '1' else 'gider'
            print(f"\n--- {tip.capitalize()} Ekle ---")
            aciklama = input("Açıklama: ")
            try:
                miktar = float(input("Miktar (TL): "))
                if miktar <= 0:
                    print("\nHata: Miktar pozitif bir değer olmalıdır.")
                    continue
                veri_ekle(aciklama, miktar, tip)
            except ValueError:
                print("\nHata: Lütfen miktar için sayısal bir değer girin.")
        elif secim == '3':
            bakiye_goster()
        elif secim == '4':
            rapor_goster_pandas()
        elif secim == '5':
            print("\nUygulamadan çıkılıyor. Hoşça kalın!")
            break
        else:
            print("\nGeçersiz seçim! Lütfen 1 ile 5 arasında bir değer girin.")

if __name__ == "__main__":
    main()