# Portfolio Muhammad Rafi Akbar

Website portfolio statis, dua bahasa (ID/EN), responsif untuk laptop, tablet, dan HP.

## Cara edit (yang paling sering)

| Mau ubah | Edit file | Lalu |
|---|---|---|
| Nama, pitch, teks "Tentang", keahlian, kontak | `content/site.json` | `python build.py` |
| Pengalaman kerja | `content/experience.json` | `python build.py` |
| Proyek | `content/projects.json` | `python build.py` |
| Sertifikat | `content/certificates.json` + taruh PDF di `assets/certificates/pdf/` | `python build.py` |
| Foto galeri | taruh `.jpg/.png/.webp` di `assets/gallery/` (urutan = urutan nama file: 01, 02, ...) | `python build.py` (thumbnail dibuat otomatis) |
| Foto profil | ganti `assets/img/photo.webp` (PNG/WebP transparan) | tidak perlu |
| CV | ganti `assets/cv/CV_Rafi_Akbar.pdf` | tidak perlu |
| Warna dan font | `css/tokens.css` | tidak perlu |

Semua teks ditulis dua bahasa: `{"id": "teks Indonesia", "en": "English text"}`.
Link di dalam teks: `[teks link](https://alamat.com)`.

**Tambah sertifikat:** copy PDF ke `assets/certificates/pdf/`, tambahkan satu blok di `content/certificates.json` (`group` = nomor grup mulai dari 0, `pdf` = nama file). Thumbnail dibuat otomatis.

## Menjalankan build

Sekali saja: install Python 3.10+, lalu `pip install -r requirements.txt`.
Setiap habis edit konten: `python build.py` (hasilnya `index.html`). Buka `index.html` di browser untuk cek.

## Struktur

```
content/      isi teks (JSON): site, experience, projects, certificates
src/          template.html (susunan halaman; jarang perlu diedit)
css/          tokens.css (warna, font) dan style.css (tampilan)
js/           main.js (tombol bahasa, menu aktif, filter sertifikat, lightbox)
assets/       img (foto), cv, certificates (pdf, thumbs, large), gallery (+ thumbs/)
build.py      pembuat index.html dan thumbnail
index.html    HASIL BUILD, jangan diedit manual (akan tertimpa)
.github/      deploy otomatis ke GitHub Pages
```

## Deploy ke GitHub Pages

**Cara 1 (otomatis, disarankan):** di GitHub buka Settings > Pages > Source: **GitHub Actions**. Setelah itu setiap push ke `main` akan menjalankan build dan deploy sendiri, jadi lo bahkan bisa edit file JSON langsung dari github.com.

**Cara 2 (manual):** jalankan `python build.py` di komputer, lalu push semua file termasuk `index.html`. Pages: Source = Deploy from a branch, main, root.
