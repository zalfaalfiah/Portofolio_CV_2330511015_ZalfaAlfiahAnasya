# Praktikum SIMUTEH: Simulasi Penyakit Teh

Proyek ini merupakan bagian dari praktikum Simulasi Penyakit Teh (SIMUTEH) yang berfokus pada tahap praproses citra daun teh. Tujuannya adalah untuk meningkatkan kontras bercak penyakit menggunakan teknik pengolahan citra digital sebelum masuk ke tahap deteksi tepi dan klasifikasi.

## SEED yang Dipakai
- **SEED Generator**: 1015

## Cara Menjalankan
1. **Persiapan Ruang Kerja (Google Colab):** 
   Pastikan kamu menjalankan proyek ini di Google Colab dan sudah menyambungkan (*mount*) Google Drive kamu agar direktori data dapat diakses.
2. **Instalasi Pustaka Dependensi:** 
   Pastikan semua *library* pendukung memiliki versi yang sesuai dengan menjalankan perintah berikut melalui sel Colab:
   ```bash
   !pip install -r requirements.txt
   ```
3. **Eksekusi Program:**
   Buka berkas *notebook* utama di folder proyekmu dan jalankan sel kode secara berurutan dari atas ke bawah.
4. **Melihat Hasil:**
   Seluruh gambar luaran, seperti diagram alir praproses, visualisasi *sebelum-sesudah*, dan tabel evaluasi akan otomatis diekspor dan tersimpan di dalam folder `hasil/`.

## Ringkasan Hasil
- **Konfigurasi Optimal:** Ekstraksi fitur paling optimal dilakukan pada **Kanal Merah (R)**. Parameter final praproses yang digunakan adalah: Lebar = 640, CLAHE Kanal V (Clip = 2.0, Tile = 8), dan Penapis Derau = Median Blur (Kernel = 3). Fitur gamma dan penajaman dinonaktifkan.
- **Peningkatan Kontras:** Rangkaian praproses ini sangat sukses mengangkat detail penyakit pada area minim cahaya. Evaluasi Kontras Bercak (KB) mencatat peningkatan tertinggi pada kondisi "gelap" (naik 78.35%) dan "bayangan" (naik 54.63%).
- **Uji Daun Sehat:** Uji simpangan baku membuktikan bahwa parameter ini aman; tidak memicu munculnya bintik derau (*salt-and-pepper noise*) atau bercak palsu pada kelas daun sehat.
- **Keterbatasan:** Karena menggunakan parameter statis, citra yang dari awal sudah berada pada kondisi pencahayaan "terang" mengalami sedikit *overexposure*, yang menyebabkan nilai KB turun tipis sekitar 4.90%.