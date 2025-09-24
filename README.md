# PyBudgetTracker: Komut Satırı Bütçe Takip Uygulaması

Bu proje, Python kullanılarak geliştirilmiş basit bir komut satırı arayüzüne (CLI) sahip kişisel bütçe takip uygulamasıdır. Kullanıcıların gelir ve giderlerini kaydetmelerine olanak tanır ve bu verileri `transactions.csv` adlı bir dosyada saklar. Ayrıca, kaydedilen veriler üzerinden temel finansal özetler ve raporlar sunar.

## Özellikler

-   **Gelir ve Gider Ekleme:** Tarih, açıklama, miktar ve işlem tipini CSV dosyasına kaydeder.
-   **Bakiye Görüntüleme:** Toplam gelir, toplam gider ve net bakiyeyi gösterir.
-   **Detaylı Raporlama:** `pandas` kütüphanesi kullanılarak son işlemler, tipe göre harcama toplamları ve en yüksek gider gibi detaylı analizler sunulur.
-   **Veri Kalıcılığı:** Tüm veriler, uygulama kapatılıp açıldığında kaybolmayacak şekilde bir CSV dosyasında saklanır.

## Kullanılan Teknolojiler

-   **Python 3**
-   **Standart Kütüphaneler:** `csv`, `datetime`, `os`
-   **Harici Kütüphane:** `pandas`

## Kurulum ve Kullanım

1.  **Projeyi Klonlayın:**
    ```bash
    git clone [https://github.com/KULLANICI-ADINIZ/PROJE-ADINIZ.git](https://github.com/KULLANICI-ADINIZ/PROJE-ADINIZ.git)
    cd PROJE-ADINIZ
    ```

2.  **Sanal Ortam Oluşturun ve Aktive Edin:**
    ```bash
    python -m venv venv
    # Windows için
    venv\Scripts\activate
    # MacOS/Linux için
    source venv/bin/activate
    ```

3.  **Gerekli Kütüphaneleri Yükleyin:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Uygulamayı Çalıştırın:**
    ```bash
    python budget_app.py
    ```