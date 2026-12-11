# Yaprak veri deposu

Yaprak takvim uygulamasının uzaktan güncellenen yıl paketleri.
Uygulama günde bir kez (ve Ayarlar → Veri → **Şimdi denetle** ile) bu depodaki
`manifest.json` dosyasını okur; sürümü telefondakinden büyük olan paketleri indirir.
Uygulama güncellemesi gerekmez.

> Bu depo uygulama deposundaki `assets/data/` klasörünün yayın kopyasıdır.
> Değişikliği orada yapıp `python tools/veri_deposu/yayinla.py` ile gönderin;
> buradaki dosyaları elle düzenlemeyin.

## Hangi veri burada, hangisi değil

| Burada (ilan edilen, her yıl değişen) | Burada değil (uygulama kendisi hesaplar) |
|---|---|
| Diyanet dini günler takvimi (`din_diyanet`) | Sabit tarihli bayramlar (29 Ekim, 23 Nisan…) |
| MEB çalışma takvimi (`egt_meb_YYYY_YYYY`) | Anneler/Babalar Günü gibi "Mayıs'ın 2. pazarı" günleri |
| ÖSYM sınav takvimi (`egt_sinav_YYYY`) | Ay evreleri, mevsimler, burç geçişleri, Paskalya |
| İdari izin / köprü tatili kararları (`res_idari`) | Hicri tarih (Diyanet paketi bitince yaklaşık hesap) |
| Tutulmalar, Merkür retrosu, diğer inanç takvimleri | |

## Güncelleme kuralları

1. **Sürümü artırın.** Bir paketi değiştirdiğinizde hem paket dosyasındaki
   `"version"` hem de `manifest.json`'daki aynı paketin `"version"` değeri bir artmalı.
   Sürüm artmazsa telefonlar değişikliği indirmez.
2. **Yeni yıl = yeni paket.** Örneğin 2027-2028 MEB takvimi için
   `years/egt_meb_2027_2028.json` ekleyip `manifest.json`'a yazın (sürüm 1).
   Eski yılların paketlerini silmeyin; geçmiş günler de takvimde görünür.
3. **Kesinleşmemiş tarih** `"status": "provisional"` ile girilir; uygulamada
   "kesinleşmedi" etiketi çıkar. Resmi duyuru gelince `"official"` yapıp sürümü artırın.
4. Her madde mevcut bir etkinlik tanımına (`def`) bağlanır. Yeni bir etkinlik türü
   gerekiyorsa uygulamaya tanım eklenmeli (uygulama güncellemesi).

## Paket biçimi

```json
{
  "pack": "egt_sinav_2027",
  "version": 1,
  "status": "provisional",
  "source": "ÖSYM 2027 Sınav Takvimi",
  "items": [
    {"def": "egt.yks", "date": "2027-06-19", "end": "2027-06-20"},
    {"def": "egt.ales", "date": "2027-04-18", "t": "ALES/1"}
  ]
}
```

Alanlar: `def` etkinlik tanımı, `date` başlangıç, `end` bitiş (isteğe bağlı),
`t` başlığı değiştirir, `d` açıklama, `status` tek madde için durum.
`din_diyanet` paketi farklıdır: `monthStarts` (hicri ay başları) ve `days`
(kandil ve bayram günleri) listeleri taşır.

## Denetim

Her gönderimde GitHub Actions `kontrol.py`'yi çalıştırır: dosyalar okunabiliyor mu,
sürümler tutuyor mu, tarihler geçerli mi. Elle:

```
python kontrol.py
```

GitHub'ın ham dosya sunucusu birkaç dakika önbellek tutar; değişiklik telefonlara
en geç ertesi günkü otomatik denetimde ulaşır.
