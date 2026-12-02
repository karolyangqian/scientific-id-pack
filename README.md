# `scientific-id-pack`

Plugin Antigravity lintas platform (Windows & Linux) untuk menjaga konsistensi gaya penulisan akademik dan terminologi ilmiah berbahasa Indonesia di bidang **Ilmu Komputer (CS), AI/ML, Sistem Kendali, dan Robotika** pada laporan, proposal, Tugas Akhir, dan makalah ilmiah.

## Isi Paket

- `rules/AGENTS.md`: Aturan ringan otomatis selama plugin aktif.
- `skills/scientific-id-style/`:
  - `SKILL.md`: Panduan 3 mode kerja (*Drafting Guard*, *Two-Pass Audit + Highlighted PDF*, dan *Self-Updating Lexicon*).
  - `references/style-constitution.md`: Pedoman tata bahasa ilmiah Indonesia, EYD, satuan/angka, glos pertama kali, dan kaidah *anti-calque*.
  - `references/universal-lexicon.json`: Kamus hidup terstruktur berisi pola terjemahan kaku/keliru makna, pengganti baku, serta deteksi istilah campuran (*split terminology*).
  - `references/review-protocol.md`: Protokol audit semantik konteks segar (*subagent*) dan skema kode revisi (`T`, `I`, `K`, `F`).
  - `scripts/doc_audit.py`: CLI Python lintas-OS (`uv run`) untuk `scan`, `highlight`, dan `learn`.

## Instalasi & Sinkronisasi Lintas Device (Windows ↔ Linux)

Prasyarat: Git dan [`uv`](https://docs.astral.sh/uv/) terpasang pada masing-masing laptop.

Cukup *clone* repositori ini langsung ke direktori *plugins* Antigravity (`~/.gemini/config/plugins/scientific-id-pack`), tanpa perlu `plugins.json` atau *symlink*:

**Windows (PowerShell):**
```powershell
New-Item -ItemType Directory -Force "$HOME\.gemini\config\plugins" | Out-Null
git clone https://github.com/karolyangqian/scientific-id-pack.git "$HOME\.gemini\config\plugins\scientific-id-pack"
```

**Linux (Bash/Zsh):**
```bash
mkdir -p ~/.gemini/config/plugins
git clone https://github.com/karolyangqian/scientific-id-pack.git ~/.gemini/config/plugins/scientific-id-pack
```

Plugin langsung terdeteksi aktif oleh Antigravity.

### Sinkronisasi Pembaruan Leksikon Antar-Laptop

Setiap kali leksikon (`universal-lexicon.json`) diperbarui lewat mode `learn`:

**Di laptop yang baru mengedit (Windows / Linux):**
```bash
cd ~/.gemini/config/plugins/scientific-id-pack
git add -A && git commit -m "Update universal lexicon" && git push
```

**Di laptop lainnya:**
```bash
cd ~/.gemini/config/plugins/scientific-id-pack && git pull
```
