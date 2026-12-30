"""Siapkan dictionary SIGA dari CSV PHDT (Rekap Keluarga, Pelayanan KB) -> mapping/phdt-data-dictionary-siga-<form>.csv.
Pemakaian: python3 -I scripts/siga_prepare.py <rekap_keluarga.csv> <pelayanan_kb.csv> <repo_dir>
- `Nama Column BQ` diisi dari `Nama Column Raw` (nama di sumber sudah berformat kolom BQ; belum dicocokkan ke schema BQ).
- Kolom `Logic` dipindah ke `Keterangan` (awalan "Logic: ") supaya tidak hilang.
- Sumber terakhir: CSV versi `_2` (2026-12-28).
- Perbaikan sel (fixes) memeriksa nilai lama dulu; gagal kalau sumbernya sudah berubah."""
import csv, importlib.util, os, re, sys
from collections import Counter
import openpyxl
here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("ep", os.path.join(here, "epus_prepare.py"))
ep = importlib.util.module_from_spec(spec); spec.loader.exec_module(ep)
# slug: (nama, {baris CSV asal: (kolom, nilai lama, nilai baru)}, baris CSV asal yang memulai payload tambahan)
FORMS = {
 "siga-rekap-keluarga": ("SIGA Rekap Keluarga",
    [(43, "Variables", "Mutasl", "Mutasi"), (164, "Definisi Operasional", "[CUSTOM CODE]", ""),
     (165, "Definisi Operasional", "[CUSTOM CODE]", "")]
    + [(n, "Resource", "", "Encounter") for n in range(43, 49)], []),
 # 93, 94: Observation tindakan (Pemasangan, Pencabutan) punya Observation.code sendiri; 135, 140: Coverage per jenis penjamin
 "siga-pelayanan-kb": ("SIGA Pelayanan KB",
    [(52, "Code", "status-peserta-kb", "243816001"), (52, "Display", "Status peserta KB", "Contraception status"),
     (52, "CodeSystem", "https://fhir.kemkes.go.id/id/siga", "http://snomed.info/sct")], [93, 94, 135, 140]),
}
repo = sys.argv[3]
for (slug, (nama, fixes, splits)), src in zip(FORMS.items(), sys.argv[1:3]):
    data = list(csv.reader(open(src, encoding="utf-8-sig", newline="")))
    hdr = data[0]; li = hdr.index("Logic")
    for ln, col, old, new in fixes:
        i = hdr.index(col); assert data[ln - 1][i] == old, (slug, ln, col, data[ln - 1][i]); data[ln - 1][i] = new
    wb = openpyxl.Workbook(); ws = wb.active; ws.title = "s"; ws.append(hdr)
    for r in data[1:]: ws.append([c if c != "" else None for c in r])
    rows, _ = ep.prepare(dict(slug=slug, sheet="s", hdr=0, var="Variables", raw="Nama Column Raw", bq=None), wb, None)
    for r, s in zip(rows, data[1:]):
        if s[li].strip(): r["Keterangan"] = "Logic: " + s[li].strip()
        if re.fullmatch(r"\w+", r["Nama Column Raw"]): r["Nama Column BQ"] = r["Nama Column Raw"]
    ep.flag(rows)
    for ln in splits: rows[ln - 2]["jumlah instance"] = "1"
    keep = [r for r in rows if any(r[c] for c in ep.OUT_COLS[:15])]
    ep.write_csv(f"{repo}/mapping/phdt-data-dictionary-{slug}.csv", keep)
    raw = {x.strip() for r in keep for x in r["Nama Column Raw"].split(",") if x.strip()}
    bq = {r["Nama Column BQ"] for r in keep if r["Nama Column BQ"]}
    print(slug, "baris", len(keep), "raw", len(raw), "raw tanpa baris sendiri:", raw - bq,
          Counter(r["Resource"] for r in keep if r["jumlah instance"] == "1"), "code", sum(r["jumlah code"] == "1" for r in keep))
