/* Kendali KILAT-ISLAND: prakiraan TinyML dan keputusan genset. C murni, tanpa alokasi memori dinamis. */
#pragma once
typedef struct { int nyala, tunggu, sisa; } KilatKeadaan;          /* genset, hitung mundur siap, sisa waktu nyala minimum (langkah 5 menit) */
typedef struct { float tengah, batas, energi; int nyala; } KilatHasil; /* kW, kW, kWh, perintah genset */
void kilat_langkah(const float x[24], const float z[11], float muatan, float kapasitas, float inverter, KilatKeadaan *k, KilatHasil *h);
int  kilat_tunda(float beban_bersih, float beban_lentur, float daya_tersedia, float muatan, int nyala);
float kilat_jatah(float daya, const float *kap, const float *muatan, float *jatah, int n); /* arus tiap modul menurut SoH dan muatan */
