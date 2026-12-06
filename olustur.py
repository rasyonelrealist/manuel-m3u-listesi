import json
from pathlib import Path

KANAL_DOSYASI = Path("sabit_kanallar.json")
CIKTI_DOSYASI = Path("canli_tv.m3u")


def main():
    if not KANAL_DOSYASI.exists():
        print("[HATA] sabit_kanallar.json bulunamadı.")
        return

    with open(KANAL_DOSYASI, "r", encoding="utf-8") as f:
        kanallar = json.load(f)

    if not isinstance(kanallar, list):
        print("[HATA] sabit_kanallar.json bir liste ([...]) formatında olmalı.")
        return

    satirlar = ["#EXTM3U\n"]
    eklenen = 0

    for kanal in kanallar:
        isim = str(kanal.get("isim", "")).strip()
        url = str(kanal.get("url", "")).strip()
        grup = str(kanal.get("grup", "Genel")).strip() or "Genel"
        logo = str(kanal.get("logo", "")).strip()

        if not isim or not url:
            print(f"[ATLANDI] Eksik isim veya url: {kanal}")
            continue

        logo_eki = f' tvg-logo="{logo}"' if logo else ""
        satirlar.append(f'#EXTINF:-1{logo_eki} group-title="{grup}",{isim}\n')
        satirlar.append(f"{url}\n")
        eklenen += 1
        print(f"[EKLENDİ] {isim} ({grup})")

    with open(CIKTI_DOSYASI, "w", encoding="utf-8") as f:
        f.writelines(satirlar)

    print(f"\nTamamlandı: {eklenen} kanal ile {CIKTI_DOSYASI} oluşturuldu.")


if __name__ == "__main__":
    main()
