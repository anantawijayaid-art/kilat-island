# KILAT-ISLAND

Purwarupa pusat kendali listrik pulau 3T. Sistem ini memperkirakan beban 15 menit ke depan dan energi sampai pagi, menunda beban lentur saat lonjakan, membagi kerja baterai bekas kendaraan listrik menurut kesehatannya, dan memandu warga saat terjadi gangguan.

**Buka purwarupa:** https://anantawijayaid-art.github.io/kilat-island/

Dapat dibuka di ponsel dan laptop. Seluruh data di dalamnya adalah simulasi, bukan pengukuran lapangan.

## Ringkasan hasil uji

Simulasi 30 tahun baru dengan langkah lima menit. Tahun uji terpisah dari 3 tahun pelatihan model dan 4 tahun penyetelan, dan setelan dikunci sebelum pengujian. Pulau contoh memiliki 205 rumah, PLTS 100 kWp, 36 modul baterai bekas (SoH 65 sampai 85 persen), inverter 60 kW, dan genset 40 kW.

| Skenario | Hari gagal pasok per tahun | Solar, liter per tahun |
|---|---:|---:|
| Genset penuh | acuan | 56.089 |
| PLTS konvensional, 24 modul dan inverter 40 kW | 129,2 | 19.162 |
| Perangkat KILAT dengan kendali reaktif | 0,43 | 7.176 |
| Perangkat KILAT dengan ambang disetel ahli | 0,10 | 2.184 |
| **KILAT-ISLAND** | **0,10** | **2.032** |

- 99,97 persen hari berjalan tanpa gagal pasok, dan 27 dari 30 tahun berjalan tanpa gangguan.
- Solar turun 96 persen dibanding genset penuh dan 72 persen dibanding kendali reaktif pada perangkat yang sama.
- Energi surya melayani 95 persen kebutuhan.
- Kesalahan prakiraan daya petang hari 2,1 kW, sedangkan menganggap beban tetap meleset 4,7 kW. Energi sampai pagi meleset rata-rata 4,3 persen.
- Biaya listrik diperkirakan Rp3.841 per kWh, dibanding Rp5.318 untuk genset penuh pada harga solar Rp11.000 per liter.
- Model TinyML memuat 1.668 parameter dan berukuran 1,9 kB.

### Uji tekanan, kali gagal pasok per tahun

| Keadaan | PLTS konvensional | Kendali reaktif, perangkat sama | KILAT |
|---|---:|---:|---:|
| Normal | 130,6 | 0,4 | 0,5 |
| Beban naik 20 persen | 308,5 | 14,5 | 3,7 |
| Mendung lebih sering | 130,7 | 0,4 | 0,9 |
| Genset siap setelah 20 menit | 152,2 | 0,5 | 0,5 |
| Beban naik, mendung, genset lambat | 349,8 | 16,8 | 7,6 |

Hasil tiap tahun ada pada `hasil-uji.csv`. Kode dapat dijalankan dengan `python simulasi.py` bersama `inti.c`.

## Catatan metode

- Beban dan awan dibangkitkan secara acak, bukan data Pulau Miang.
- Perangkat yang lebih besar berperan utama dalam menekan gagal pasok, sedangkan kendali KILAT berperan utama dalam menghemat solar.
- Tegangan, frekuensi, dan penuaan harian baterai diukur pada tahap percontohan.

## Kredit foto

Semua foto dari Wikimedia Commons dan dipotong agar sesuai ukuran.

| Foto | Fotografer | Lisensi |
|---|---|---|
| PLTS dan baterai Pulau Ende | Selisik | CC BY-SA 4.0 |
| Senja di Sangkulirang | Ekozz | CC BY-SA 4.0 |
| Kampung nelayan Talisayan | Yasuspade | CC BY-SA 4.0 |
| Permukiman pesisir Siberut | Naila Fathinah | CC BY-SA 4.0 |
| Pelabuhan Sanana | Marcky Bolung | CC BY 3.0 |
| Pelabuhan Dobo | Kementerian Perhubungan RI | Domain publik |
| Baterai Nissan Leaf | Mariordo | CC BY-SA 3.0 |
| Genset di Banda Aceh | E. A. Edwards, U.S. Navy | Domain publik |
