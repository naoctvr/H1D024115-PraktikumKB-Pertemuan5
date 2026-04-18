import tkinter as tk
from tkinter import ttk, messagebox

GEJALA = {
    'G1': 'Nafas abnormal',
    'G2': 'Suara serak',
    'G3': 'Perubahan kulit',
    'G4': 'Telinga penuh',
    'G5': 'Nyeri bicara/menelan',
    'G6': 'Nyeri tenggorokan',
    'G7': 'Nyeri leher',
    'G8': 'Pendarahan hidung',
    'G9': 'Telinga berdenging',
    'G10': 'Air liur menetes',
    'G11': 'Perubahan suara',
    'G12': 'Sakit kepala',
    'G13': 'Nyeri pinggir hidung',
    'G14': 'Serangan vertigo',
    'G15': 'Getah bening',
    'G16': 'Leher bengkak',
    'G17': 'Hidung tersumbat',
    'G18': 'Infeksi sinus',
    'G19': 'Berat badan turun',
    'G20': 'Nyeri telinga',
    'G21': 'Selaput lendir merah',
    'G22': 'Benjolan leher',
    'G23': 'Tubuh tak seimbang',
    'G24': 'Bola mata bergerak',
    'G25': 'Nyeri wajah',
    'G26': 'Dahi sakit',
    'G27': 'Batuk',
    'G28': 'Tumbuh di mulut',
    'G29': 'Benjolan di leher',
    'G30': 'Nyeri antara mata',
    'G31': 'Radang gendang telinga',
    'G32': 'Tenggorokan gatal',
    'G33': 'Hidung meler',
    'G34': 'Tuli',
    'G35': 'Mual muntah',
    'G36': 'Letih lesu',
    'G37': 'Demam',
}

PENYAKIT = {
    'Tonsilitis': ['G37', 'G12', 'G5', 'G27', 'G6', 'G21'],
    'Sinusitis Maksilaris': ['G37', 'G12', 'G27', 'G17', 'G33', 'G36', 'G29'],
    'Sinusitis Frontalis': ['G37', 'G12', 'G27', 'G17', 'G33', 'G36', 'G21', 'G26'],
    'Sinusitis Edmoidalis': ['G37', 'G12', 'G27', 'G17', 'G33', 'G36', 'G21', 'G30', 'G13', 'G26'],
    'Sinusitis Sfenoidalis': ['G37', 'G12', 'G27', 'G17', 'G33', 'G36', 'G29', 'G7'],
    'Abses Peritonsiler': ['G37', 'G12', 'G6', 'G15', 'G2', 'G29', 'G10'],
    'Faringitis': ['G37', 'G5', 'G6', 'G7', 'G15'],
    'Kanker Laring': ['G5', 'G27', 'G6', 'G15', 'G2', 'G19', 'G1'],
    'Deviasi Septum': ['G37', 'G17', 'G20', 'G8', 'G18', 'G25'],
    'Laringitis': ['G37', 'G5', 'G15', 'G16', 'G32'],
    'Kanker Leher & Kepala': ['G5', 'G22', 'G8', 'G28', 'G3', 'G11'],
    'Otitis Media Akut': ['G37', 'G20', 'G35', 'G31'],
    'Contact Ulcers': ['G5', 'G2'],
    'Abses Parafaringeal': ['G5', 'G16'],
    'Barotitis Media': ['G12', 'G20'],
    'Kanker Nafasoring': ['G17', 'G8'],
    'Kanker Tonsil': ['G6', 'G29'],
    'Neuronitis Vestibularis': ['G35', 'G24'],
    'Meniere': ['G20', 'G35', 'G14', 'G4'],
    'Tumor Syaraf Pendengaran': ['G12', 'G34', 'G23'],
    'Kanker Leher Metastatik': ['G29'],
    'Osteosklerosis': ['G34', 'G9'],
    'Vertigo Postular': ['G24'],
}


def diagnosa(selected_gejala):
    if not selected_gejala:
        return []

    hasil = []
    selected_set = set(selected_gejala)
    for nama_penyakit, rule_gejala in PENYAKIT.items():
        rule_set = set(rule_gejala)
        cocok = sorted(selected_set & rule_set)
        if cocok:
            persen = (len(cocok) / len(rule_set)) * 100
            hasil.append({
                'penyakit': nama_penyakit,
                'cocok': cocok,
                'kurang': sorted(rule_set - selected_set),
                'persen': persen,
                'jumlah_cocok': len(cocok),
                'total_rule': len(rule_set),
            })

    hasil.sort(key=lambda x: (x['persen'], x['jumlah_cocok']), reverse=True)
    return hasil


def format_hasil(hasil, selected_gejala):
    if not hasil:
        return 'Tidak ada gejala yang dipilih.'

    lines = []
    lines.append('=== HASIL DIAGNOSA ===')
    lines.append('Gejala dipilih:')
    for kode in selected_gejala:
        lines.append(f'- {kode} : {GEJALA[kode]}')

    lines.append('\n3 kemungkinan penyakit teratas:')
    for i, item in enumerate(hasil[:3], start=1):
        lines.append(f"\n{i}. {item['penyakit']}")
        lines.append(f"   Tingkat kecocokan : {item['persen']:.2f}%")
        lines.append(f"   Gejala cocok      : {item['jumlah_cocok']} dari {item['total_rule']}")
        lines.append('   Detail cocok      :')
        for kode in item['cocok']:
            lines.append(f'   - {kode} : {GEJALA[kode]}')
        if item['kurang']:
            lines.append('   Gejala rule yang belum terpenuhi :')
            for kode in item['kurang']:
                lines.append(f'   - {kode} : {GEJALA[kode]}')

    lines.append('\nCatatan: hasil ini hanya simulasi sistem pakar berdasarkan rule pada modul.')
    return '\n'.join(lines)


class SistemPakarGUI:
    def __init__(self, root):
        self.root = root
        self.root.title('Sistem Pakar Diagnosa Penyakit THT')
        self.root.geometry('480x350')
        
        self.gejala_terpilih = []
        self.index_pertanyaan = 0

        # Label Pertanyaan
        self.label_tanya = tk.Label(root, text="Klik tombol di bawah untuk mulai diagnosa", 
                                    font=("Segoe UI", 11), wraplength=420, justify="center")
        self.label_tanya.pack(pady=40, padx=20)

        # Tombol Mulai
        self.btn_mulai = tk.Button(root, text="Mulai Diagnosa", font=("Segoe UI", 10, "bold"),
                                   bg="#FFD5D9", fg="black", padx=20, pady=10, command=self.mulai_tanya)
        self.btn_mulai.pack()

        # Frame Jawaban
        self.frame_jawaban = tk.Frame(root)
        self.btn_ya = tk.Button(self.frame_jawaban, text="YA", width=12, bg="#B5D8F4", 
                                command=lambda: self.jawab('y'))
        self.btn_tidak = tk.Button(self.frame_jawaban, text="TIDAK", width=12, bg="#FF9E97", 
                                   command=lambda: self.jawab('t'))
        self.btn_ya.pack(side=tk.LEFT, padx=15)
        self.btn_tidak.pack(side=tk.LEFT, padx=15)

        self.gejala_list = list(GEJALA.keys())

    def mulai_tanya(self):
        self.gejala_terpilih = []
        self.index_pertanyaan = 0
        self.btn_mulai.pack_forget()
        self.frame_jawaban.pack(pady=30)
        self.tampilkan_pertanyaan()

    def tampilkan_pertanyaan(self):
        if self.index_pertanyaan < len(self.gejala_list):
            kode = self.gejala_list[self.index_pertanyaan]
            nama = GEJALA[kode]
            self.label_tanya.config(text=f"Pertanyaan {self.index_pertanyaan + 1} dari {len(self.gejala_list)}:\n\nApakah Anda mengalami: {nama}?")
        else:
            self.proses_hasil()

    def jawab(self, respon):
        if respon == 'y':
            kode = self.gejala_list[self.index_pertanyaan]
            self.gejala_terpilih.append(kode)

        self.index_pertanyaan += 1
        self.tampilkan_pertanyaan()

    def proses_hasil(self):
        hasil = diagnosa(self.gejala_terpilih)
        if hasil:
            pesan = "HASIL DIAGNOSA:\n" + "="*30 + "\n"
            for item in hasil[:3]:  # Top 3
                pesan += f"🔴 {item['penyakit']}\n💡 Tingkat kecocokan: {item['persen']:.2f}%\n\n"
        else:
            pesan = "Maaf, gejala tidak spesifik ke penyakit tertentu.\n\nSaran: Periksakan ke dokter atau berikan info gejala lebih lanjut."

        messagebox.showinfo("Kesimpulan Diagnosa", pesan)

        # Reset ke awal
        self.frame_jawaban.pack_forget()
        self.btn_mulai.pack(pady=20)
        self.label_tanya.config(text="Diagnosa Selesai. Ingin mengulang?")


if __name__ == "__main__":
    root = tk.Tk()
    app = SistemPakarGUI(root)
    root.mainloop()