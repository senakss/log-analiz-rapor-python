# Sistem Log Analiz ve Hata Özetleme Aracı (Python)

Sunucu veya uygulama log dosyalarını düzenli ifadeler (Regex) ile tarayarak `INFO`, `WARNING` ve `ERROR` sayılarını çıkaran, en sık tekrar eden hataları raporlayan otomasyon scriptidir.

## Özellikler
- Harici kütüphane gerektirmez (tamamen Python standart kütüphanesi: `re`, `collections`)
- Regex tabanlı güvenli satır ayrıştırma
- En sık karşılaşılan hata mesajlarını azalan sırayla özetleme

## Kullanılan Teknolojiler
- Python 3
- `re` ve `collections.Counter`

## Çalıştırma
```bash
python src/log_analiz.py
