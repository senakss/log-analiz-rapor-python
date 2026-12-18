from collections import Counter
import re

ORNEK_LOG = """2026-12-10 09:12:01 INFO Kullanici giris yapti: admin
2026-12-10 09:15:44 ERROR Veritabani baglantisi zaman asimina ugradi
2026-12-10 09:16:10 WARNING Yuksek bellek kullanimi: %87
2026-12-10 09:18:02 ERROR Yetkisiz erisim denemesi: /api/admin
2026-12-10 09:20:33 INFO Rapor olusturuldu
2026-12-10 09:22:15 ERROR Veritabani baglantisi zaman asimina ugradi
"""

def analiz_et(dosya_yolu):
    seviye_sayaci = Counter()
    hata_mesajlari = Counter()
    desen = re.compile(r"^\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2} (INFO|WARNING|ERROR) (.+)$")

    with open(dosya_yolu, "r", encoding="utf-8") as f:
        for satir in f:
            eslesme = desen.match(satir.strip())
            if eslesme:
                seviye, mesaj = eslesme.groups()
                seviye_sayaci[seviye] += 1
                if seviye == "ERROR":
                    hata_mesajlari[mesaj] += 1

    print("--- LOG SEVIYE DAGILIMI ---")
    for seviye, adet in seviye_sayaci.items():
        print(f"{seviye}: {adet}")

    print("\n--- EN SIK GORULEN HATALAR ---")
    for mesaj, adet in hata_mesajlari.most_common():
        print(f"[{adet} kez] {mesaj}")

if __name__ == "__main__":
    with open("ornek_sistem.log", "w", encoding="utf-8") as f:
        f.write(ORNEK_LOG)
    analiz_et("ornek_sistem.log")
