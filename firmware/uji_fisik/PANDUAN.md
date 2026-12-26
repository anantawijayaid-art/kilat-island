# Uji KILAT-ISLAND pada papan ESP32 fisik

Program di folder ini sama dengan yang lulus di simulator Wokwi (288 dari 288 keputusan sama, 1.577 mikrodetik).

## Bahan
| Bahan | Jumlah | Kaki ESP32 |
|---|---|---|
| ESP32 DevKit (ESP32-WROOM-32) dan kabel USB data | 1 | |
| LED hijau dan resistor 220 ohm | 1 | GPIO 18, lalu GND |
| LED merah dan resistor 220 ohm | 1 | GPIO 19, lalu GND |
| Potensiometer 10 kilo-ohm | 1 | tengah ke GPIO 34, sisi ke 3V3 dan GND |
| Papan rangkai dan kabel jumper | 1 set | |

Jangan sambungkan rangkaian ini ke listrik PLN. Papan cukup diberi daya dari USB laptop.

## Langkah
1. Pasang Arduino IDE, lalu tambahkan paket papan "esp32 by Espressif Systems" lewat Boards Manager.
2. Buka `uji_fisik.ino`, pilih papan "ESP32 Dev Module" dan port USB, lalu tekan Upload.
3. Buka Serial Monitor pada 115200 baud dan tekan tombol EN di papan. Uji selesai dalam sekitar 15 detik.
4. Salin seluruh teks Serial Monitor ke berkas `hasil-papan-fisik.txt`. Jangan mengubah angkanya.
5. Ambil foto rangkaian dan layar RINGKASAN dalam satu bingkai.
6. Rekam video pendek mode demo. Putar knob perlahan sampai LED merah menyala, lalu putar kembali.

## Syarat lulus
- Keputusan sama 288 dari 288.
- Beda prakiraan terbesar kurang dari 0,01 kW.
- Waktu hitung terlama kurang dari 100.000 mikrodetik.
- Untuk uji ketahanan, papan dibiarkan 24 jam pada mode demo tanpa mulai ulang.

Bila hasilnya BELUM LULUS, simpan catatan apa adanya dan periksa versi paket papan serta kabel.
