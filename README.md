# KILAT-ISLAND

Purwarupa pusat kendali listrik pulau 3T. Sistem ini memperkirakan beban 15 menit ke depan dan energi sampai pagi, menunda beban lentur saat lonjakan, membagi kerja baterai bekas kendaraan listrik menurut kesehatannya, dan memandu warga saat terjadi gangguan.

**Buka purwarupa:** https://anantawijayaid-art.github.io/kilat-island/

**Putar model 3D:** https://anantawijayaid-art.github.io/kilat-island/3d.html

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

### Uji ketahanan, 10 tahun tiap kondisi

Setelan dan model tidak diubah. Cuaca disetel ke rata-rata iradiasi terukur di Maluku (5,6 kWh/m² per hari) dan Kuala Lumpur (4,2 kWh/m² per hari). Beban pengganti memakai model RAMP.

| Kondisi | Hari terjaga KILAT | Solar kendali reaktif, liter | Solar KILAT, liter | Hemat dibanding genset |
|---|---:|---:|---:|---:|
| Acuan sintetis | 100,00% | 7.097 | 2.015 | 96% |
| Cuaca Maluku | 100,00% | 5.964 | 1.296 | 98% |
| Cuaca Kuala Lumpur | 100,00% | 12.026 | 6.624 | 88% |
| Beban RAMP | 99,95% | 4.111 | 1.498 | 97% |
| Beban RAMP, cuaca Kuala Lumpur | 99,89% | 9.945 | 6.315 | 88% |

Puncak beban RAMP hanya 35 kW, sehingga rancangan konvensional pun tidak kekurangan daya pada kondisi itu. Dibanding ambang yang disetel ahli, KILAT lebih hemat pada 30 dari 30 tahun uji dengan rata-rata 152 liter per tahun.

### Uji firmware pada emulator cip

Kode C yang sama dikompilasi untuk RV32IMC, set instruksi ESP32-C3, lalu mengendalikan pulau simulasi selama setahun di emulator Unicorn.

| Ukuran | Hasil |
|---|---:|
| Langkah diuji | 105.120 |
| Keputusan genset sama dengan simulasi | 100% |
| Ukuran program dan bobot | 5.968 byte |
| Memori tumpukan | 304 byte |
| Instruksi tiap keputusan | paling banyak 265.289 |

Sketsa Arduino juga dikompilasi dan dijalankan pada simulator papan ESP32 di Wokwi. Sebanyak 8 dari 8 keadaan cocok dengan Python, hitungan terlama 1.596 mikrodetik, dan memori bebas 337.116 byte.

![Hasil uji di Wokwi](firmware/kilat_esp32/hasil-wokwi.png)

Untuk mengulang, buka https://wokwi.com/projects/new/esp32, tempel isi `kilat_esp32.ino`, lalu tekan tombol jalankan. Sketsa `firmware/uji_fisik/` memutar satu hari penuh. Di Wokwi hasilnya 288 dari 288 keputusan sama dengan waktu hitung terlama 1.577 mikrodetik. Papan ESP32 fisik belum diuji, dan langkahnya ada di `firmware/uji_fisik/PANDUAN.md`.

## Isi repositori

| Berkas | Isi |
|---|---|
| `index.html` | Purwarupa |
| `3d.html`, `pulau.glb`, `kotak.glb` | Model 3D interaktif, rancangan dan bukan foto alat jadi |
| `simulasi.py`, `inti.c`, `hasil-uji.csv` | Simulasi utama dan hasil 30 tahun |
| `uji-ketahanan.csv`, `ringkasan-ketahanan.json`, `beban_ramp.py` | Hasil uji ketahanan dan daftar peralatan RAMP |
| `firmware/kilat.c`, `kilat.h`, `kilat_model.h` | Kendali dan bobot model |
| `firmware/uji_emulator.py` | Uji emulator. Pasang `pip install unicorn numpy`, masuk ke folder `firmware`, lalu jalankan `python uji_emulator.py 60`. Data contoh memuat 60 hari pertama |
| `firmware/kilat_esp32/` | Sketsa Arduino dengan 8 kasus uji dan diagram Wokwi |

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
