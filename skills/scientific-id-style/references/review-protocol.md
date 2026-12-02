# Two-Pass Review Protocol & Prompt Templates

Dokumen ini mengatur alur audit dua sapuan agar temuan menyeluruh, minim kata
terlewat, dan selalu siap ditinjau secara interaktif oleh pengguna.

---

## 1. Skema Kode Temuan

| Kode | Kategori | Warna PDF Highlight (RGB 0..1) | Cakupan Temuan |
| :--- | :--- | :--- | :--- |
| **`T`** | Terminologi & *Anti-Calque* | Coral / Merah-Oranye `(1.0, 0.55, 0.40)` | Terjemahan literal/mentah dari istilah Inggris CS/ML/Robotika, kata arkais (`kakas`), atau istilah keliru makna (`terdiferensiasi`, `jarak sudut`). |
| **`I`** | Inkonsistensi & *Front Matter* | Kuning `(1.0, 0.92, 0.35)` | Istilah berpasangan bercampur (`wheel encoder` vs `odometri roda`), variasi glos yang melanggar aturan pertama kali, entri yatim/tak urut di Daftar Singkatan/Istilah, atau angka berbeda antar-bab/gambar/tabel. |
| **`K`** | Kebahasaan & EYD Ilmiah | Hijau Muda `(0.65, 0.95, 0.65)` | Huruf miring istilah asing, tanda koma desimal Indonesia, spasi satuan, konstruksi kalimat pasif/bertele-tele, atau salah ketik. |
| **`F`** | Fakta, Rujukan, & Kedalaman | Biru Muda `(0.60, 0.85, 1.0)` | Klaim angka/persamaan berbeda dari paper sumber, rujukan halaman/tautan `hyperref` rusak, atau detail matematis terlalu dalam untuk bab gambaran umum. |

---

## 2. Prompt Template untuk Pass B (*Fresh-Context Semantic Audit* via `research` Subagent)

Jalankan satu *subagent* `research` ber-konteks segar per bab atau bagian agar
tidak terkena *confirmation bias*. Gunakan prompt berikut (isi path berkas target):

```text
You are conducting an independent Pass-B semantic terminology and style audit
on Indonesian academic prose in CS/AI/Robotics: <TARGET_FILE_PATHS>.

First read:
1. <SKILL_DIR>/references/style-constitution.md
2. <PASS_A_REPORT_JSON> (already flagged items — focus on finding what Pass A MISSED!)

Then read the target document sentence by sentence and identify EVERY remaining
issue NOT already caught in Pass A across four categories:
- [T] Unseen calques / awkward literal Indonesian translations of English CS,
  AI/ML, Control, Math, or Statistics concepts (noun/adjective/verb phrases that
  feel translated word-for-word, or misleading false friends).
- [I] Inconsistent terminology, inconsistent glossing, or mismatches with
  tables/figures/front matter/other chapters.
- [K] EYD typography errors (missing italic on foreign technical terms, wrong
  decimal separator, missing unit space, awkward/ambiguous grammar).
- [F] Unverified factual claims, suspicious numbers, or structural/depth mismatches.

Return ONLY a structured list grouped by code (`T`, `I`, `K`, `F`) with:
- Exact file + line/section + verbatim quote (`phrase` as printed)
- Why it is awkward/wrong
- Concrete suggested replacement
```

---

## 3. Format `findings.json` untuk `doc_audit.py highlight`

Kedua sumber temuan (Pass A + Pass B) dapat digabung menjadi array objek JSON
berikut (atau memakai keluaran langsung `doc_audit.py scan`):

```json
[
  {
    "code": "T1",
    "category": "T",
    "phrase": "kemiripan kosinus",
    "variants": ["kemiripan kosinus"],
    "suggestion": "cosine similarity (italic)",
    "reason": "Metrik vektor standar ML tidak lazim diterjemahkan literal."
  }
]
```

*Tips:* Isi `variants` jika frasa tersebut bisa muncul dalam variasi kapitalisasi
atau bentuk berimbuhan pada PDF (mis. `["Peta okupansi", "peta okupansi"]`).
Skrip `doc_audit.py highlight` secara otomatis menangani pemenggalan kata
lintas baris (*hyphenation wrap*) serta menempelkan catatan popup berisi `code`,
`phrase -> suggestion`, dan `reason`.
