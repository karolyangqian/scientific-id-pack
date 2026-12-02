# Style Constitution: Penulisan Ilmiah Indonesia (CS, AI/ML, & Robotika)

Dokumen ini menjadi acuan baku untuk tata bahasa, diksi teknis, tipografi, dan
konsistensi struktur pada proposal, Tugas Akhir, laporan teknis, maupun paper
berbahasa Indonesia di bidang Ilmu Komputer, AI/ML, Sistem Kendali, dan Robotika.

---

## 1. Prinsip Dasar *Anti-Calque* vs Serapan Natural

Kalimat pengantar, argumen, dan relasi sebab-akibat ditulis dalam **bahasa
Indonesia baku yang ringkas dan mengalir**, sedangkan istilah teknis spesifik
bidang komputasi/rekayasa **dipertahankan dalam bentuk Inggris (*italic*)** bila
terjemahan Indonesianya terasa mentah, arkais, rancu, atau memutus kaitan ke
literatur rujukan.

### A. Wajib Dipertahankan dalam Bahasa Inggris (*Italic* kecuali Akronim Kapital)
1. **Metrik & Statistik:** `cosine similarity`, `Spearman rank correlation`,
   `interaction ratio`, `relative risk`, `IDM action accuracy`, `Success Rate` (`SR`),
   `AUROC`, `NMSE`, `MSE`, `PSNR`, `erank` (`effective rank`), `Fréchet fidelity`.
2. **Paradigma, Metode, & Algoritma ML/Optimasi:** `deep learning`,
   `machine learning`, `imitation learning`, `supervised imitation learning`,
   `reinforcement learning` (`RL`), `behavior cloning`, `least-squares regression`,
   `differentiable rollout`, `weighted sampling`, `blind random sampling` /
   `random-shooting`, `warm-start`, `cold-start`, `early stopping`,
   `stop-gradient`, `action chunking`, `flow matching`, `domain randomization`,
   `trajectory stitching`, `percentile clipping`, `commit width`, `residual reuse`,
   `probing`, `hindsight planning`, `interventional`, `counterfactual`,
   `zero-shot`, `end-to-end`, `open-loop`.
3. **Komponen Arsitektur & Konsep Inti ML:** `world model`, `flat world model`,
   `policy`, `model critic`, `recurrent` / `RNN`, `EMA target network`,
   `pretrained` (weights/encoder/features), `frozen features` / `yang dibekukan bobotnya`,
   `goal-conditioned`, `action-conditioned`, `action conditioning`,
   `cost-geometry bottleneck`, `cost-to-go`, `slow-feature collapse`,
   `selective temporal abstraction`, `entity frequency gap`, `loss` / `fungsi loss`,
   `encoder`, `readout`, `proposer`, `rollout`, `stride`, `frame`, `patch`,
   `menerapkan encoding`, `melakukan decoding`.
4. **Tech Stack, Sensor, & Sistem Robotika:** `wheel odometry`, `wheel encoder`,
   `depth stream`, `occupancy grid map`, `graph search`, `graph compilation` /
   `torch.compile`, `ROS 2 node`, `ROS 2 topic`, `driver sensor`,
   `programmatic controller`, `embedded`, `perangkat edge` / `komputasi edge`,
   `digital twin`, `hardware`, `software` (atau `perangkat lunak pendukung`,
   **hindari kata arkais `kakas`**), `steady-state`.
5. **Istilah Evaluasi & Waktu Eksekusi:**
   - Gunakan `offline` dan `online` untuk evaluasi dataset statis vs kalang
     tertutup interaktif (**JANGAN** pakai `luring`/`daring` karena rancu
     dengan jaringan telekomunikasi).
   - Gunakan `real-time` (**JANGAN** pakai `waktu nyata`).

### B. Diterjemahkan dengan Padanan Baku & Konsisten
Gunakan padanan Indonesia berikut bila sesuai konteks (jangan campur aduk):
- `kalang kendali PID` dan `kalang tertutup` (**hindari** `lingkar`, **hindari** `kalang dalam PID`).
- `lapisan pengaman` & `mekanisme penghenti darurat` (**hindari** `perisai keselamatan` / `perisai penghenti`).
- `fungsi biaya yang datar` (**hindari** `lanskap biaya datar`).
- `objek bergerak` / `objek pengganggu dinamis` (**hindari** `pengganggu bergerak` saja).
- `Euclidean` (kapitalisasi Inggris; **hindari** `Euklidean`).
- `yang dibekukan bobotnya` (atau `\textit{frozen}`; **hindari** `beku untuk ...` atau `berbobot tetap`).
- *Catatan kendali klasik:* `\textit{disturbance observer}` dan `\textit{disturbance-observer-based control}` lebih seragam jika bersebelahan dengan `offset-free MPC` dan `Extended Kalman Filter`; bila proyek memang memilih istilah Indonesia konsisten di seluruh dokumen, putuskan di glosarium proyek, tetapi jangan campur.

---

## 2. Aturan Penjelasan Pertama (*First-Occurrence Glossing*)

- Untuk istilah Inggris yang perlu diperkenalkan maknanya sekali di awal bab,
  tulis padanan + istilah Inggris di dalam tanda kurung pada **kemunculan pertama saja**,
  lalu pakai satu bentuk ringkas seterusnya:
  - Contoh: `tanpa peta (\textit{map-free})` pertama $\to$ `tanpa peta` berikutnya.
  - Contoh: `dinamika maju (\textit{forward dynamics})` pertama $\to$ `dinamika maju` berikutnya.
  - Contoh: `akumulasi galat (\textit{drift})` pertama $\to$ `akumulasi galat` berikutnya.
  - Contoh: `kebijakan (\textit{policy})` pertama $\to$ `kebijakan` atau `\textit{policy}` konsisten berikutnya.
- Jangan mengulang terjemahan di dalam kurung pada `DAFTAR SINGKATAN` jika kata
  tersebut tidak dipakai di naskah (mis. tulis `RL & \textit{Reinforcement Learning}`,
  bukan `(pembelajaran penguatan)`).

---

## 3. Tata Bahasa, EYD Ilmiah, Angka, dan Tipografi

1. **Desimal & Angka:** Gunakan koma desimal Indonesia pada teks (`0,30--0,35 m/s`,
   `97,2\%`, `< 0,5 GB`). Pada LaTeX math mode tulis `0{,}30` agar tidak muncul
   spasi liar setelah koma.
2. **Spasi Satuan:** Beri spasi antara angka dan satuan SI/komputasi (`5 Hz`,
   `180 ms`, `8 GB`, `1 kg`, `6,0 m × 4,0 m`), **kecuali** tanda persen (`80\%`)
   dan derajat (`90^\circ`).
3. **Huruf Miring (*Italic*):** Kata/frasa asing ditulis miring (`\textit{...}`),
   tetapi **akronim kapital** ditulis tegak (`AMR`, `H-JEPA`, `MPC`, `SLAM`,
   `PID`, `GPU`, `RAM`, `IMU`, `LiDAR`, `ROS 2`) dan *proper noun* / nama sistem
   ditulis tegak (`MuJoCo`, `PyTorch`, `Jetson Orin Nano`, `SmolVLA`, `LeWM`).
4. **Diksi Rawan Keliru Makna (*False Friends*):**
   - `differentiable` $\neq$ `"terdiferensiasi"` (gunakan `optimasi berbasis gradien` atau `\textit{differentiable rollout}`).
   - `corner distance` $\neq$ `"jarak sudut"` (gunakan `jarak geodesik koridor melintasi tikungan`).
   - `pretrained` $\neq$ `"pralatih"` (gunakan `\textit{pretrained}`).
   - `loss` $\neq$ `"kerugian"` (gunakan `fungsi \textit{loss}`).
   - `offline` / `online` (ML) $\neq$ `"luring"` / `"daring"`.
   - `critic` $\neq$ berubah-ubah antara `"model penilai"` dan `"model critic"`.

---

## 4. Konsistensi Struktur, *Front Matter*, & Diagram

1. **Sinkronisasi Multi-Artefak:** Parameter kunci (mis. kedalaman hierarki `L = 3`,
   resolusi `128 × 128`, horizon, sensor, pembanding benchmark) harus identik antara
   Bab I, Bab II, Bab III, diagram arsitektur, dan tabel komponen.
2. **Kebersihan *Front Matter*:**
   - `DAFTAR SINGKATAN` dan `DAFTAR ISTILAH` harus terurut alfabetis tanpa entri
     yatim (*orphan*) yang sudah tidak muncul di badan naskah.
   - Pada LaTeX dengan `xltabular` + `\setcounter{table}{0}` per bab, pastikan
     `\theHtable` unik agar tautan PDF `DAFTAR TABEL` tidak melompat ke halaman
     `DAFTAR SINGKATAN`.
3. **Batasan Kedalaman Bab:** Untuk bagian gambaran umum (seperti Bab III Proposal
   TA yang dibatasi 3 halaman), fokus pada alur blok sistem dan peran fungsional—hindari
   penjabaran rumus biaya (*cost function*) atau detail implementasi yang terlalu dalam.
