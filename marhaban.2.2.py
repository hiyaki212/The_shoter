import os
import customtkinter as ctk
from tkinter import filedialog, messagebox
from PIL import Image

# Konfigurasi Tema & Warna CustomTkinter
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("dark-blue")

# Skema Warna sesuai UI
BG_COLOR = "#121216"
SIDEBAR_COLOR = "#1c1c21"
CARD_COLOR = "#22222a"
ACCENT_PURPLE = "#7b61ff"
BTN_GREEN = "#2ecc71"
BTN_BLUE = "#3498db"
BTN_PURPLE = "#9b59b6"
BTN_RED = "#e74c3c"
TEXT_GRAY = "#a0a0b0"

class MarhabanApp(ctk.CTk):
    def __init__(self):
        super().__init__()
       
        # ✍️ Nama dari script lama Anda
        self.user_name = "Hiyaki"
       
        self.title(f"Marhaban v4.0.0 - by {self.user_name}")
        self.geometry("1200x800")
        self.minsize(1000, 700)
        self.configure(fg_color=BG_COLOR)
       
        # State / Data Aplikasi
        self.image_folder = ""
        self.supported_extensions = (".png", ".jpg", ".jpeg", ".gif", ".bmp", ".webp")
        self.image_list = []
        self.current_index = 0
       
        # Statistik jumlah foto yang dipindahkan
        self.stats = {"A": 0, "B": 0, "C": 0, "Trash": 0}

        # Setup UI Utama
        self.setup_ui()
        self.bind_shortcuts()
        def setup_ui(self):
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # ================= KIRI: SIDEBAR =================
        self.sidebar = ctk.CTkFrame(self, width=240, corner_radius=0, fg_color=SIDEBAR_COLOR)
        self.sidebar.grid(row=0, column=0, sticky="nsew")
       
        # Header Sidebar
        sidebar_title_frame = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        sidebar_title_frame.grid(row=0, column=0, padx=20, pady=(20, 10), sticky="ew")
        ctk.CTkLabel(sidebar_title_frame, text="Statistik", font=("Arial", 14, "bold"), text_color="white").pack(side="left")
       
        # PANGGIL DENGAN WARNA HEX / KODE WARNA UTAMA
        self.lbl_stat_a = self.create_stat_label(1, "Folder A", "0", BTN_GREEN)
        self.lbl_stat_b = self.create_stat_label(2, "Folder B", "0", BTN_BLUE)
        self.lbl_stat_c = self.create_stat_label(3, "Folder C", "0", BTN_PURPLE)
        self.lbl_stat_trash = self.create_stat_label(4, "Tempat Sampah", "0", BTN_RED)

        # ... (sisa kode setup_ui ke bawah biarkan sama) ...
        # Label Statistik
        self.lbl_stat_a = self.create_stat_label(1, "🟢 Folder A", "0")
        self.lbl_stat_b = self.create_stat_label(2, "🔵 Folder B", "0")
        self.lbl_stat_c = self.create_stat_label(3, "🟣 Folder C", "0")
        self.lbl_stat_trash = self.create_stat_label(4, "🔴 Tempat Sampah", "0")

        # Shortcut Section
        ctk.CTkLabel(self.sidebar, text="SHORTCUT", font=("Arial", 11, "bold"), text_color=TEXT_GRAY).grid(row=5, column=0, padx=20, pady=(40, 10), sticky="w")
       
        shortcuts = [
            ("1 / 2 / 3", "Pindah ke A / B / C"),
            ("Del", "Buang ke sampah"),
            ("← / →", "Foto sebelum / berikut")
        ]
       
        for i, (key, desc) in enumerate(shortcuts):
            frame = ctk.CTkFrame(self.sidebar, fg_color="transparent")
            frame.grid(row=6+i, column=0, padx=20, pady=4, sticky="ew")
            ctk.CTkLabel(frame, text=key, font=("Courier", 11, "bold"), fg_color="#2b2b36", corner_radius=5, width=60).pack(side="left")
            ctk.CTkLabel(frame, text=desc, font=("Arial", 11), text_color=TEXT_GRAY).pack(side="left", padx=10)

        # Footer Sidebar
        self.sidebar.grid_rowconfigure(9, weight=1) # Memberikan space kosong agar footer terdorong ke bawah
        ctk.CTkLabel(self.sidebar, text=f"App by: {self.user_name}", font=("Arial", 11, "italic"), text_color=TEXT_GRAY).grid(row=10, column=0, padx=20, pady=20, sticky="sw")

        # ================= KANAN: MAIN AREA =================
        self.main_area = ctk.CTkFrame(self, fg_color=BG_COLOR, corner_radius=0)
        self.main_area.grid(row=0, column=1, sticky="nsew")
        self.main_area.grid_columnconfigure(0, weight=1)
        self.main_area.grid_rowconfigure(1, weight=1)

        # --- HEADER ---
        self.header = ctk.CTkFrame(self.main_area, fg_color="transparent")
        self.header.grid(row=0, column=0, sticky="ew", padx=30, pady=20)
       
        title_frame = ctk.CTkFrame(self.header, fg_color="transparent")
        title_frame.pack(side="left")
        ctk.CTkLabel(title_frame, text="◈ Marhaban", font=("Arial", 20, "bold"), text_color="white").pack(side="left")
        ctk.CTkLabel(title_frame, text="v4.0.0", font=("Arial", 11), text_color=TEXT_GRAY).pack(side="left", padx=5)
       
        self.btn_open = ctk.CTkButton(self.header, text="Buka Folder Foto", font=("Arial", 12, "bold"), fg_color=ACCENT_PURPLE, hover_color="#644ad1", command=self.select_folder)
        self.btn_open.pack(side="left", padx=30)
       
        self.lbl_path = ctk.CTkLabel(self.header, text="Belum ada folder yang dipilih", text_color=TEXT_GRAY)
        self.lbl_path.pack(side="left")
       
        self.btn_finish = ctk.CTkButton(self.header, text="🏁 Selesai", fg_color=CARD_COLOR, border_width=1, border_color="#33333f", hover_color="#2a2a35", command=self.finish_sorting)
        self.btn_finish.pack(side="right")

        # --- IMAGE VIEWER ---
        self.viewer_frame = ctk.CTkFrame(self.main_area, fg_color=SIDEBAR_COLOR, corner_radius=10)
        self.viewer_frame.grid(row=1, column=0, sticky="nsew", padx=30, pady=5)
        self.viewer_frame.grid_rowconfigure(0, weight=1)
        self.viewer_frame.grid_columnconfigure(0, weight=1)
       
        panduan_teks = "📁 Buka folder untuk mulai menyortir foto\n\nShortcut Keyboard:\n[1] Folder A  |  [2] Folder B  |  [3] Folder C\n[Panah Kiri] Kembali  |  [Panah Kanan] Lanjut  |  [Del] Buang"
        self.image_label = ctk.CTkLabel(self.viewer_frame, text=panduan_teks, font=("Arial", 14), text_color=TEXT_GRAY, justify="center")
        self.image_label.grid(row=0, column=0, sticky="nsew")

        # --- NAVIGASI BAR ---
        self.nav_frame = ctk.CTkFrame(self.main_area, fg_color="transparent")
        self.nav_frame.grid(row=2, column=0, sticky="ew", padx=30, pady=10)
       
        self.btn_prev = ctk.CTkButton(self.nav_frame, text="◀ Sebelumnya", fg_color=CARD_COLOR, hover_color="#2a2a35", command=self.prev_image)
        self.btn_prev.pack(side="left")
       
        self.progress_bar = ctk.CTkProgressBar(self.nav_frame, progress_color=ACCENT_PURPLE, fg_color=CARD_COLOR, height=8)
        self.progress_bar.pack(side="left", expand=True, fill="x", padx=20)
        self.progress_bar.set(0)
       
        self.btn_next = ctk.CTkButton(self.nav_frame, text="Berikutnya ▶", fg_color=CARD_COLOR, hover_color="#2a2a35", command=self.next_image)
        self.btn_next.pack(side="right")

        # --- FOLDER CARDS (BOTTOM) ---
        self.bottom_frame = ctk.CTkFrame(self.main_area, fg_color="transparent")
        self.bottom_frame.grid(row=3, column=0, sticky="ew", padx=20, pady=(5, 30))
        self.bottom_frame.grid_columnconfigure((0,1,2,3), weight=1)

        self.entry_a = self.create_folder_card(self.bottom_frame, 0, "Folder A", "1", "Folder_A", BTN_GREEN, "Pindah ke A", lambda: self.sort_image(self.entry_a.get(), "A"))
        self.entry_b = self.create_folder_card(self.bottom_frame, 1, "Folder B", "2", "Folder_B", BTN_BLUE, "Pindah ke B", lambda: self.sort_image(self.entry_b.get(), "B"))
        self.entry_c = self.create_folder_card(self.bottom_frame, 2, "Folder C", "3", "Folder_C", BTN_PURPLE, "Pindah ke C", lambda: self.sort_image(self.entry_c.get(), "C"))
        self.create_folder_card(self.bottom_frame, 3, "Tempat Sampah", "Del", "Tempat_Sampah", BTN_RED, "Buang", lambda: self.sort_image("Tempat_Sampah", "Trash"), is_trash=True)

    def create_stat_label(self, row, text, count, dot_color):
        frame = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        frame.grid(row=row, column=0, padx=20, pady=8, sticky="ew")
        
        # Membuat simbol lingkaran tiruan pakai teks "●" yang diberi warna solid
        lbl_dot = ctk.CTkLabel(frame, text="● ", font=("Arial", 14), text_color=dot_color)
        lbl_dot.pack(side="left")
        
        # Nama Foldernya
        lbl_name = ctk.CTkLabel(frame, text=text, font=("Arial", 12))
        lbl_name.pack(side="left")
        
        # Angka Statisik di sebelah kanan
        lbl_count = ctk.CTkLabel(frame, text=count, font=("Arial", 12, "bold"))
        lbl_count.pack(side="right")
        return lbl_count

    def create_folder_card(self, parent, col, title, shortcut, default_name, color, btn_text, command, is_trash=False):
        card = ctk.CTkFrame(parent, fg_color=CARD_COLOR, corner_radius=8)
        card.grid(row=0, column=col, padx=10, sticky="nsew")
       
        top_bar = ctk.CTkFrame(card, fg_color="transparent")
        top_bar.pack(fill="x", padx=15, pady=(15, 10))
        ctk.CTkLabel(top_bar, text=title, font=("Arial", 12, "bold"), text_color="#d0d0d0").pack(side="left")
        ctk.CTkLabel(top_bar, text=shortcut, fg_color="#1a1a20", font=("Arial", 11, "bold"), text_color=color if is_trash else "#a0a0a0", corner_radius=5, padx=8).pack(side="right")
       
        if not is_trash:
            entry = ctk.CTkEntry(card, fg_color=BG_COLOR, border_width=1, border_color="#33333f", text_color="#ffffff")
            entry.insert(0, default_name)
            entry.pack(fill="x", padx=15, pady=5)
           
            btn = ctk.CTkButton(card, text=btn_text, fg_color=color, hover_color=color, text_color="black", font=("Arial", 12, "bold"), command=command)
            btn.pack(fill="x", padx=15, pady=(10, 15))
            return entry
        else:
            lbl = ctk.CTkFrame(card, fg_color=BG_COLOR, border_width=1, border_color="#33333f", corner_radius=5)
            lbl.pack(fill="x", padx=15, pady=5)
            ctk.CTkLabel(lbl, text="🗑️ Tempat Sampah", text_color=TEXT_GRAY).pack(pady=4)
           
            btn = ctk.CTkButton(card, text=btn_text, fg_color=color, hover_color=color, text_color="white", font=("Arial", 12, "bold"), command=command)
            btn.pack(fill="x", padx=15, pady=(10, 15))
            return None

    def bind_shortcuts(self):
        self.bind("<Left>", lambda e: self.prev_image())
        self.bind("<Right>", lambda e: self.next_image())
        self.bind("<Delete>", lambda e: self.sort_image("Tempat_Sampah", "Trash"))
        self.bind("1", lambda e: self.handle_num_key("1"))
        self.bind("2", lambda e: self.handle_num_key("2"))
        self.bind("3", lambda e: self.handle_num_key("3"))

    def handle_num_key(self, key):
        focus = self.focus_get()
        if isinstance(focus, ctk.CTkEntry) or (hasattr(focus, 'winfo_class') and focus.winfo_class() == 'Entry'):
            return
           
        if key == "1": self.sort_image(self.entry_a.get(), "A")
        elif key == "2": self.sort_image(self.entry_b.get(), "B")
        elif key == "3": self.sort_image(self.entry_c.get(), "C")

    def select_folder(self):
        selected = filedialog.askdirectory()
        if selected:
            self.image_folder = selected
            self.lbl_path.configure(text=os.path.basename(selected))
            self.image_list = [f for f in os.listdir(self.image_folder) if f.lower().endswith(self.supported_extensions)]
            self.current_index = 0
            self.load_image()

    def load_image(self):
        if not self.image_folder:
            return
           
        if not self.image_list:
            self.image_label.configure(image=None, text="🎉 Semua foto berhasil disortir!")
            self.progress_bar.set(1.0)
            return
       
        if self.current_index >= len(self.image_list):
            self.current_index = 0
        if self.current_index < 0:
            self.current_index = len(self.image_list) - 1
           
        img_name = self.image_list[self.current_index]
        img_path = os.path.join(self.image_folder, img_name)
       
        try:
            img = Image.open(img_path)
            img.thumbnail((900, 500))
            ctk_img = ctk.CTkImage(light_image=img, dark_image=img, size=(img.width, img.height))
           
            self.image_label.configure(image=ctk_img, text="")
           
            progress = (self.current_index + 1) / len(self.image_list)
            self.progress_bar.set(progress)
           
        except Exception as e:
            self.image_label.configure(image=None, text=f"⚠️ Gagal memuat gambar:\n{img_name}")

    def next_image(self):
        if self.image_list:
            self.current_index += 1
            self.load_image()

    def prev_image(self):
        if self.image_list:
            self.current_index -= 1
            self.load_image()

    def sort_image(self, target_folder, stat_key):
        if not self.image_folder or not self.image_list: return
        target_folder = target_folder.strip()
       
        if not target_folder:
            messagebox.showwarning("Peringatan", "Nama folder tujuan tidak boleh kosong!")
            return

        img_name = self.image_list[self.current_index]
        src_path = os.path.join(self.image_folder, img_name)
        dest_dir = os.path.join(self.image_folder, target_folder)
       
        if not os.path.exists(dest_dir):
            os.makedirs(dest_dir)
           
        dest_path = os.path.join(dest_dir, img_name)
       
        try:
            os.rename(src_path, dest_path)
            self.image_list.pop(self.current_index)
           
            self.stats[stat_key] += 1
            self.update_stats_ui()
           
            # Jika gambar habis setelah di-pop, tampilkan pesan selesai
            if not self.image_list:
                self.load_image()
                return

            if self.current_index >= len(self.image_list):
                self.current_index = 0
            self.load_image()
           
        except Exception as e:
            messagebox.showerror("Error", f"Gagal memindahkan file: {e}")
           
    def update_stats_ui(self):
        self.lbl_stat_a.configure(text=str(self.stats['A']))
        self.lbl_stat_b.configure(text=str(self.stats['B']))
        self.lbl_stat_c.configure(text=str(self.stats['C']))
        self.lbl_stat_trash.configure(text=str(self.stats['Trash']))

    def finish_sorting(self):
        if self.image_folder and self.image_list:
            rem = len(self.image_list)
            ans = messagebox.askyesno("Selesai?", f"Masih ada {rem} foto yang belum disortir.\nApakah Anda yakin ingin keluar?")
            if not ans: return
        self.destroy()

if __name__ == "__main__":
    app = MarhabanApp()
    app.mainloop() 
