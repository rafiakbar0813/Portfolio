"""Bangun index.html dari content/*.json + src/template.html.

Jalankan:  python build.py
Otomatis juga:
  - bikin thumbnail + preview sertifikat dari PDF di assets/certificates/pdf/
  - kecilkan foto baru di assets/gallery/ (jpg/png jadi webp, file asli dipindah ke assets/_originals/)
  - bikin thumbnail kecil untuk grid galeri (assets/gallery/thumbs/)
"""
import json, re, shutil
from pathlib import Path
from jinja2 import Environment, FileSystemLoader, select_autoescape
from markupsafe import Markup, escape
from PIL import Image, ImageOps

ROOT = Path(__file__).parent
ASSETS = ROOT / "assets"
CERT = ASSETS / "certificates"

def load(name):
    return json.loads((ROOT / "content" / f"{name}.json").read_text(encoding="utf-8"))

def rich(text):
    """Teks biasa + link ditulis [teks](url). Sisanya di-escape otomatis."""
    html = escape(text)
    html = re.sub(r"\[(.+?)\]\((https?://[^\s)]+)\)",
                  r'<a href="\2" target="_blank" rel="noopener">\1</a>', str(html))
    return Markup(html)

def render_pdf(pdf, width):
    import pymupdf as fitz  # PyMuPDF, tidak butuh poppler
    page = fitz.open(pdf)[0]
    z = width / page.rect.width
    pix = page.get_pixmap(matrix=fitz.Matrix(z, z))
    return Image.frombytes("RGB", (pix.width, pix.height), pix.samples)

def prepare_certificates(certs):
    for c in certs["items"]:
        stem = Path(c["pdf"]).stem
        pdf = CERT / "pdf" / c["pdf"]
        thumb, large = CERT / "thumbs" / f"{stem}.webp", CERT / "large" / f"{stem}.webp"
        if not pdf.exists():
            raise SystemExit(f"PDF tidak ditemukan: {pdf}")
        for out, width in ((thumb, 420), (large, 1500)):
            if not out.exists() or out.stat().st_mtime < pdf.stat().st_mtime:
                render_pdf(pdf, width).save(out, "WEBP", quality=80)
        with Image.open(thumb) as im:
            c["w"], c["h"] = im.size
        c["thumb"] = thumb.relative_to(ROOT).as_posix()
        c["large"] = large.relative_to(ROOT).as_posix()
        c["pdf_path"] = pdf.relative_to(ROOT).as_posix()

def prepare_gallery():
    """Foto besar dipakai di pop-up; versi kecil (thumbs/) dipakai di grid supaya halaman ringan."""
    gdir, orig = ASSETS / "gallery", ASSETS / "_originals"
    (gdir / "thumbs").mkdir(exist_ok=True)
    for f in sorted(gdir.iterdir()):
        if f.is_file() and f.suffix.lower() in {".jpg", ".jpeg", ".png"}:
            im = ImageOps.exif_transpose(Image.open(f)).convert("RGB")
            im.thumbnail((1600, 1600))
            im.save(gdir / f"{f.stem}.webp", "WEBP", quality=80)
            orig.mkdir(exist_ok=True); shutil.move(str(f), orig / f.name)
            print("  foto dikecilkan:", f.name)
    items = []
    for p in sorted(gdir.glob("*.webp")):
        t = gdir / "thumbs" / p.name
        if not t.exists() or t.stat().st_mtime < p.stat().st_mtime:
            with Image.open(p) as im:
                im.thumbnail((520, 520))
                im.save(t, "WEBP", quality=72)
        with Image.open(t) as im:
            w, h = im.size
        items.append({"src": p.relative_to(ROOT).as_posix(), "thumb": t.relative_to(ROOT).as_posix(), "w": w, "h": h})
    return items

def main():
    env = Environment(loader=FileSystemLoader(ROOT / "src"), autoescape=select_autoescape(["html"]))
    env.filters["rich"] = rich
    certs = load("certificates")
    prepare_certificates(certs)
    html = env.get_template("template.html").render(
        site=load("site"), experience=load("experience"), projects=load("projects"),
        certs=certs, gallery=prepare_gallery())
    (ROOT / "index.html").write_text(html, encoding="utf-8")
    print(f"OK: index.html dibuat ({len(html)//1024} KB)")

if __name__ == "__main__":
    main()
