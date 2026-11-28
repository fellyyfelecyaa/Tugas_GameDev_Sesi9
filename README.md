**Decision_tree.py (Decision Tree):**
Menggunakan struktur pohon biner berisi Decision Node (pengecekan kondisi hp, distance, dan ammo) dan Action Node untuk menentukan satu tindakan akhir (RETREAT, ATTACK, RELOAD, atau PATROL) secara deterministik berdasarkan aturan if-else berjenjang.   

**Behaviour_tree.py (Behaviour Tree):**
Mengevaluasi perilaku NPC berdasarkan urutan prioritas menggunakan node kontrol Selector (mencoba cabang alternatif sampai ada yang berhasil) dan Sequence (menjalankan syarat dan aksi secara berurutan), serta mengembalikan status eksekusi berupa SUCCESS, FAILURE, atau RUNNING.   

**Fuzzy_logic.py (Fuzzy Logic):**
Menghitung derajat keanggotaan (membership degree bernilai 0.0–1.0) untuk kategori Low/Medium/High Health dan Enemy Near agar NPC dapat mengambil keputusan pada kondisi abu-abu, dilengkapi aturan prioritas jika terjadi nilai seri (tie) antara RETREAT dan DEFEND.   

**Markov_systems.py (Markov Systems):** 
Memodelkan perpindahan state NPC (PATROL, ATTACK, RETREAT) secara probabilistik menggunakan matriks transisi $P$, baik untuk simulasi pemilihan state acak per langkah maupun perhitungan distribusi probabilitas jangka panjang tanpa menggunakan NumPy.   


**Eksekusi satu per satu melalui terminal:**
python 1_decision_tree.py
python 2_behaviour_tree.py
python 3_fuzzy_logic.py
python 4_markov_systems.py
