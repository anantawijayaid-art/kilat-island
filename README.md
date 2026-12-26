# KILAT-ISLAND

Purwarupa pusat kendali listrik pulau 3T. Sistem ini memperkirakan beban 15 menit ke depan, membagi kerja baterai bekas kendaraan listrik menurut kesehatannya, dan memandu warga saat terjadi gangguan.

**Buka purwarupa:** https://anantawijayaid-art.github.io/kilat-island/

Dapat dibuka di ponsel dan laptop. Seluruh data di dalamnya adalah simulasi, bukan pengukuran lapangan.

## Ringkasan hasil uji

Simulasi satu tahun dengan langkah lima menit, diulang sepuluh kali. Pulau contoh memiliki 205 rumah, PLTS 100 kWp, 24 modul baterai bekas (SoH 65 sampai 85 persen), inverter 40 kW, dan genset 40 kW.

| Ukuran | Kendali reaktif | Ambang tetap disetel ahli | KILAT-ISLAND |
|---|---:|---:|---:|
| Gagal pasok per tahun | 127,7 | 11,8 | 11,3 |
| Solar, liter per tahun | 19.107 | 10.832 | 10.892 |

- Solar turun 43 persen dibanding kendali reaktif dan 81 persen dibanding genset penuh (56.067 liter).
- Kesalahan prakiraan petang hari 2,8 kW, sedangkan menganggap beban tetap meleset 4,8 kW.
- Listrik dari surya mencapai 77 persen.
- Biaya listrik diperkirakan Rp3.958 per kWh, dibanding Rp5.319 untuk genset penuh pada harga solar Rp11.000 per liter.
- Model TinyML memuat 1.034 parameter dan berukuran 1,1 kB.

### Hasil tiap ulangan

| Ulangan | Gagal reaktif | Gagal ambang | Gagal KILAT | Solar reaktif | Solar KILAT |
|---:|---:|---:|---:|---:|---:|
| 1 | 133 | 14 | 20 | 18.509 | 10.966 |
| 2 | 136 | 14 | 8 | 19.295 | 10.680 |
| 3 | 149 | 12 | 8 | 18.385 | 11.205 |
| 4 | 126 | 13 | 15 | 19.261 | 10.747 |
| 5 | 123 | 13 | 10 | 19.376 | 10.969 |
| 6 | 126 | 11 | 15 | 19.433 | 10.657 |
| 7 | 124 | 8 | 10 | 18.910 | 10.442 |
| 8 | 113 | 11 | 6 | 19.339 | 10.659 |
| 9 | 125 | 14 | 11 | 19.143 | 11.186 |
| 10 | 122 | 8 | 10 | 19.416 | 11.412 |

Data yang sama tersedia pada `hasil-uji.csv`.

## Batas hasil

- Beban dan awan dibangkitkan secara acak, bukan data Pulau Miang.
- Ambang tetap yang disetel ahli hampir menyamai KILAT. Keunggulan TinyML masih harus dibuktikan pada percontohan.
- Lebih dari separuh penghematan solar berasal dari pembagian arus menurut SoH.
- Pada asumsi dasar, biaya listrik dengan baterai bekas setara dengan baterai baru.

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
