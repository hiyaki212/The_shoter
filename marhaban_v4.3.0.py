import os
import customtkinter as ctk
from tkinter import filedialog, messagebox, simpledialog
from PIL import Image, ImageTk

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

# Palet warna dinamis untuk folder kustom 1-8
FOLDER_COLORS = ["#2ecc71", "#3498db", "#9b59b6", "#f1c40f", "#e67e22", "#1abc9c", "#e84393", "#00cec9"]

class MarhabanApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.user_name = "Hiyaki Fuji"
        self.title(f"Marhaban v4.3.1 - by {self.user_name}")
        self.geometry("1200x850")
        self.minsize(1000, 750)
        self.configure(fg_color=BG_COLOR)
        
        # State / Data Aplikasi
        self.image_folder = ""
        self.supported_extensions = (".png", ".jpg", ".jpeg", ".gif", ".bmp", ".webp")
        self.image_list = []
        self.current_index = 0
        
        # Zoom & Panning State (Fitur Baru!)
        self.zoom_factor = 1.0
        self.drag_data = {"x": 0, "y": 0}
        self.current_img_obj = None  # Menyimpan referensi PIL Image asli
        self.image_on_canvas = None  # ID objek gambar di dalam Canvas
        
        # Struktur Data Folder Dinamis (Maksimal 8)
        self.custom_folders = []  # Menyimpan dict: {"name": str, "color": str, "stat_lbl": CTkLabel}
        self.stats = {"Trash": 0} # Statistik dinamis
        self.history = []

        # Setup UI Utama
        self.setup_ui()
        self.bind_shortcuts()

    def setup_ui(self):
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # ================= KIRI: SIDEBAR (SCROLLABLE) =================
        self.sidebar = ctk.CTkFrame(self, width=260, corner_radius=0, fg_color=SIDEBAR_COLOR)
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_columnconfigure(0, weight=1)
        self.sidebar.grid_rowconfigure(1, weight=1)
        
        # Header Sidebar Static
        sidebar_header = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        sidebar_header.grid(row=0, column=0, padx=20, pady=(20, 10), sticky="ew")
        ctk.CTkLabel(sidebar_header, text="Statistik", font=("Arial", 14, "bold"), text_color="white").pack(side="left")
        
        # Wadah Scrollable untuk Statistik
        self.scroll_stat_frame = ctk.CTkScrollableFrame(self.sidebar, fg_color="transparent", corner_radius=0, height=250)
        self.scroll_stat_frame.grid(row=1, column=0, padx=5, pady=5, sticky="nsew")
        self.scroll_stat_frame.grid_columnconfigure(0, weight=1)
        
        self.render_stats_sidebar()

        # Shortcut Section
        shortcut_frame = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        shortcut_frame.grid(row=2, column=0, padx=20, pady=(20, 10), sticky="w")
        ctk.CTkLabel(shortcut_frame, text="SHORTCUT", font=("Arial", 11, "bold"), text_color=TEXT_GRAY).pack()
        
        shortcuts = [
            ("1 - 8", "Pindah ke Folder 1-8"),
            ("Del", "Buang ke sampah"),
            ("← / →", "Foto sebelum / berikut"),
            ("Ctrl+Z", "Undo Aksi Terakhir"),
            ("Ctrl+Scroll", "Zoom In / Out gambar"),
            ("Drag Klik", "Geser posisi gambar")
        ]
        
        for i, (key, desc) in enumerate(shortcuts):
            frame = ctk.CTkFrame(self.sidebar, fg_color="transparent")
            frame.grid(row=3+i, column=0, padx=20, pady=4, sticky="ew")
            ctk.CTkLabel(frame, text=key, font=("Courier", 11, "bold"), fg_color="#2b2b36", corner_radius=5, width=85).pack(side="left")
            ctk.CTkLabel(frame, text=desc, font=("Arial", 11), text_color=TEXT_GRAY).pack(side="left", padx=10)

        # Footer Sidebar
        self.sidebar.grid_rowconfigure(9, weight=1) 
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
        ctk.CTkLabel(title_frame, text="v4.3.1", font=("Arial", 11), text_color=TEXT_GRAY).pack(side="left", padx=5)
        
        self.btn_open = ctk.CTkButton(self.header, text="Buka Folder Foto", font=("Arial", 12, "bold"), fg_color=ACCENT_PURPLE, hover_color="#644ad1", command=self.select_folder)
        self.btn_open.pack(side="left", padx=20)
        
        self.lbl_path = ctk.CTkLabel(self.header, text="Belum ada folder yang dipilih", text_color=TEXT_GRAY)
        self.lbl_path.pack(side="left")
        
        self.btn_finish = ctk.CTkButton(self.header, text="🏁 Selesai", fg_color=CARD_COLOR, border_width=1, border_color="#33333f", hover_color="#2a2a35", command=self.finish_sorting)
        self.btn_finish.pack(side="right")

        # --- IMAGE VIEWER (MENGGUNAKAN CANVAS UNTUK ZOOM & DRAG) ---
        self.viewer_frame = ctk.CTkFrame(self.main_area, fg_color=SIDEBAR_COLOR, corner_radius=10)
        self.viewer_frame.grid(row=1, column=0, sticky="nsew", padx=30, pady=5)
        self.viewer_frame.grid_rowconfigure(0, weight=1)
        self.viewer_frame.grid_columnconfigure(0, weight=1)
        
        # Widget diganti dengan Canvas agar mendukung pergeseran letak koordinat objek gambar
        self.image_canvas = ctk.CTkCanvas(self.viewer_frame, bg=SIDEBAR_COLOR, highlightthickness=0)
        self.image_canvas.grid(row=0, column=0, sticky="nsew")
        
        # Teks Panduan Awal ditaruh di dalam Canvas
        panduan_teks = "📁 Buka folder untuk mulai menyortir foto\n\nKlik tombol [+] di bawah untuk menambahkan folder kustom (Maks 8)"
        self.canvas_text = self.image_canvas.create_text(
            450, 250, # Perkiraan posisi tengah awal
            text=panduan_teks,
            font=("Arial", 14),
            fill=TEXT_GRAY,
            justify="center",
            anchor="center"
        )
        
        # Deteksi perubahan ukuran window untuk mereset posisi teks/gambar ke tengah canvas
        self.image_canvas.bind("<Configure>", self.on_canvas_resize)

        # Binding Mouse untuk Drag/Menggeser Gambar
        self.image_canvas.bind("<ButtonPress-1>", self.on_drag_start)
        self.image_canvas.bind("<ButtonRelease-1>", self.on_drag_stop)
        self.image_canvas.bind("<B1-Motion>", self.on_dragging)

        # Binding Control + Scroll Wheel untuk Zoom
        self.image_canvas.bind("<Control-MouseWheel>", self.on_scroll_zoom) # Windows & macOS
        self.image_canvas.bind("<Control-Button-4>", self.on_scroll_zoom)  # Linux Scroll Up
        self.image_canvas.bind("<Control-Button-5>", self.on_scroll_zoom)  # Linux Scroll Down

        # --- CONTROLLER / ZOOM BAR ---
        self.control_frame = ctk.CTkFrame(self.main_area, fg_color="transparent")
        self.control_frame.grid(row=2, column=0, sticky="ew", padx=30, pady=5)
        
        self.btn_prev = ctk.CTkButton(self.control_frame, text="◀ Sebelumnya", fg_color=CARD_COLOR, hover_color="#2a2a35", width=110, command=self.prev_image)
        self.btn_prev.pack(side="left")
        
        # Tombol Zoom In & Zoom Out manual tetap dipertahankan
        self.btn_zoom_out = ctk.CTkButton(self.control_frame, text="🔍 -", fg_color=CARD_COLOR, hover_color="#2a2a35", width=50, command=self.zoom_out)
        self.btn_zoom_out.pack(side="left", padx=10)
        
        self.btn_zoom_in = ctk.CTkButton(self.control_frame, text="🔍 +", fg_color=CARD_COLOR, hover_color="#2a2a35", width=50, command=self.zoom_in)
        self.btn_zoom_in.pack(side="left")
        
        self.btn_next = ctk.CTkButton(self.control_frame, text="Berikutnya ▶", fg_color=CARD_COLOR, hover_color="#2a2a35", width=110, command=self.next_image)
        self.btn_next.pack(side="right")
        
        # INDIKATOR ANGKA SISA FOTO
        self.lbl_counter = ctk.CTkLabel(self.control_frame, text="0 / 0", font=("Arial", 12, "bold"), text_color=ACCENT_PURPLE, width=70)
        self.lbl_counter.pack(side="right", padx=(0, 15))

        self.progress_bar = ctk.CTkProgressBar(self.control_frame, progress_color=ACCENT_PURPLE, fg_color=CARD_COLOR, height=8)
        self.progress_bar.pack(side="left", expand=True, fill="x", padx=20)
        self.progress_bar.set(0)

        # ================= BAWAH: CONTAINER FOLDER DINAMIS =================
        self.bottom_scroll_frame = ctk.CTkScrollableFrame(self.main_area, fg_color="transparent", orientation="horizontal", height=130)
        self.bottom_scroll_frame.grid(row=3, column=0, sticky="ew", padx=20, pady=(5, 20))
        
        self.folder_cards_container = ctk.CTkFrame(self.bottom_scroll_frame, fg_color="transparent")
        self.folder_cards_container.pack(fill="both", expand=True)
        
        self.render_folder_cards()

    # --- RESPONSIVE CANVAS ---
    def on_canvas_resize(self, event):
        """Memastikan posisi teks awal atau gambar selalu berada di tengah canvas saat window diubah ukurannya."""
        cx = event.width // 2
        cy = event.height // 2
        if hasattr(self, 'canvas_text') and self.canvas_text in self.image_canvas.find_all():
            self.image_canvas.coords(self.canvas_text, cx, cy)
        if self.image_on_canvas:
            self.center_image_on_canvas()

    def center_image_on_canvas(self):
        """Meletakkan gambar tepat di pusat koordinat Canvas."""
        self.image_canvas.update()
        cx = self.image_canvas.winfo_width() // 2
        cy = self.image_canvas.winfo_height() // 2
        if self.image_on_canvas:
            self.image_canvas.coords(self.image_on_canvas, cx, cy)

    # --- LOGIKA PENANGANAN MOUSE (DRAG & ZOOM) ---
    def on_drag_start(self, event):
        """Menyimpan posisi awal klik mouse untuk menggeser gambar."""
        self.drag_data["x"] = event.x
        self.drag_data["y"] = event.y

    def on_drag_stop(self, event):
        """Reset status drag ketika klik kiri dilepaskan."""
        self.drag_data = {"x": 0, "y": 0}

    def on_dragging(self, event):
        """Menggeser objek gambar berdasarkan pergerakan mouse."""
        if not self.image_on_canvas:
            return
        # Hitung seberapa jauh mouse digeser
        delta_x = event.x - self.drag_data["x"]
        delta_y = event.y - self.drag_data["y"]
        
        # Gerakkan gambar di dalam Canvas
        self.image_canvas.move(self.image_on_canvas, delta_x, delta_y)
        
        # Simpan posisi mouse terbaru
        self.drag_data["x"] = event.x
        self.drag_data["y"] = event.y

    def on_scroll_zoom(self, event):
        """Melakukan Zoom In/Out menggunakan Ctrl + MouseWheel."""
        if not self.image_folder or not self.image_list:
            return
            
        # Cek arah scroll pada berbagai OS (Linux memakai event.num, Windows memakai event.delta)
        if event.num == 4 or event.delta > 0:  # Scroll Up -> Zoom In
            self.zoom_factor += 0.15
        elif event.num == 5 or event.delta < 0:  # Scroll Down -> Zoom Out
            if self.zoom_factor > 0.25:
                self.zoom_factor -= 0.15

        self.apply_zoom()

    def render_stats_sidebar(self):
        for widget in self.scroll_stat_frame.winfo_children():
            widget.destroy()
            
        for i, f_data in enumerate(self.custom_folders):
            frame = ctk.CTkFrame(self.scroll_stat_frame, fg_color="transparent")
            frame.pack(fill="x", pady=6, padx=5)
            
            lbl_dot = ctk.CTkLabel(frame, text="● ", font=("Arial", 14), text_color=f_data["color"])
            lbl_dot.pack(side="left")
            
            lbl_name = ctk.CTkLabel(frame, text=f_data["name"], font=("Arial", 12), text_color="#e0e0e0")
            lbl_name.pack(side="left")
            
            lbl_count = ctk.CTkLabel(frame, text=str(self.stats.get(f_data["name"], 0)), font=("Arial", 12, "bold"))
            lbl_count.pack(side="right")
            f_data["stat_lbl"] = lbl_count
            
        frame_trash = ctk.CTkFrame(self.scroll_stat_frame, fg_color="transparent")
        frame_trash.pack(fill="x", pady=6, padx=5)
        
        lbl_dot_t = ctk.CTkLabel(frame_trash, text="● ", font=("Arial", 14), text_color=BTN_RED)
        lbl_dot_t.pack(side="left")
        
        lbl_name_t = ctk.CTkLabel(frame_trash, text="Tempat Sampah", font=("Arial", 12), text_color="#e0e0e0")
        lbl_name_t.pack(side="left")
        
        self.lbl_stat_trash = ctk.CTkLabel(frame_trash, text=str(self.stats["Trash"]), font=("Arial", 12, "bold"))
        self.lbl_stat_trash.pack(side="right")

    def render_folder_cards(self):
        for widget in self.folder_cards_container.winfo_children():
            widget.destroy()
            
        for i, f_data in enumerate(self.custom_folders):
            card = ctk.CTkFrame(self.folder_cards_container, fg_color=CARD_COLOR, corner_radius=8, width=180, height=110)
            card.pack(side="left", padx=8, fill="y")
            card.pack_propagate(False)
            
            top_bar = ctk.CTkFrame(card, fg_color="transparent")
            top_bar.pack(fill="x", padx=10, pady=(10, 5))
            ctk.CTkLabel(top_bar, text=f_data["name"], font=("Arial", 11, "bold"), text_color="#d0d0d0").pack(side="left")
            ctk.CTkLabel(top_bar, text=str(i+1), fg_color="#1a1a20", font=("Arial", 10, "bold"), text_color=f_data["color"], corner_radius=4, padx=6).pack(side="right")
            
            btn = ctk.CTkButton(card, text=f"Pindah ke {i+1}", fg_color=f_data["color"], hover_color=f_data["color"], text_color="black", font=("Arial", 11, "bold"), height=28,
                                command=lambda name=f_data["name"]: self.sort_image(name, name))
            btn.pack(fill="x", padx=10, pady=(15, 10))

        card_trash = ctk.CTkFrame(self.folder_cards_container, fg_color=CARD_COLOR, corner_radius=8, width=180, height=110)
        card_trash.pack(side="left", padx=8, fill="y")
        card_trash.pack_propagate(False)
        
        top_bar_t = ctk.CTkFrame(card_trash, fg_color="transparent")
        top_bar_t.pack(fill="x", padx=10, pady=(10, 5))
        ctk.CTkLabel(top_bar_t, text="Tempat Sampah", font=("Arial", 11, "bold"), text_color=TEXT_GRAY).pack(side="left")
        ctk.CTkLabel(top_bar_t, text="Del", fg_color="#1a1a20", font=("Arial", 10, "bold"), text_color=BTN_RED, corner_radius=4, padx=6).pack(side="right")
        
        btn_t = ctk.CTkButton(card_trash, text="Buang", fg_color=BTN_RED, hover_color=BTN_RED, text_color="white", font=("Arial", 11, "bold"), height=28,
                              command=lambda: self.sort_image("Tempat_Sampah", "Trash"))
        btn_t.pack(fill="x", padx=10, pady=(15, 10))

        if len(self.custom_folders) < 8:
            btn_add = ctk.CTkButton(self.folder_cards_container, text="➕\nTambah Folder", fg_color="#2b2b36", hover_color="#3a3a4a", text_color=TEXT_GRAY, font=("Arial", 11, "bold"), width=130, height=110, corner_radius=8,
                                    command=self.add_custom_folder)
            btn_add.pack(side="left", padx=8, fill="y")

    def add_custom_folder(self):
        if len(self.custom_folders) >= 8:
            return
            
        current_idx = len(self.custom_folders)
        default_name = f"Folder_{chr(65 + current_idx)}"
        
        input_name = simpledialog.askstring("Tambah Folder", f"Masukkan nama folder kustom ke-{current_idx+1}:", parent=self)
        
        if input_name is None: 
            return
            
        final_name = input_name.strip()
        if not final_name:
            final_name = default_name
            
        if final_name in self.stats or final_name == "Tempat_Sampah":
            messagebox.showwarning("Peringatan", "Nama folder sudah digunakan!")
            return

        color_assigned = FOLDER_COLORS[current_idx % len(FOLDER_COLORS)]
        self.custom_folders.append({
            "name": final_name,
            "color": color_assigned,
            "stat_lbl": None
        })
        self.stats[final_name] = 0
        
        self.render_stats_sidebar()
        self.render_folder_cards()

    def bind_shortcuts(self):
        self.bind("<Left>", lambda e: self.prev_image())
        self.bind("<Right>", lambda e: self.next_image())
        self.bind("<Delete>", lambda e: self.sort_image("Tempat_Sampah", "Trash"))
        
        for i in range(1, 9):
            self.bind(str(i), lambda e, idx=i: self.handle_num_key(idx))
            
        self.bind("<Control-z>", lambda e: self.undo_image())
        self.bind("<Control-Z>", lambda e: self.undo_image())

    def handle_num_key(self, num_pressed):
        focus = self.focus_get()
        if isinstance(focus, ctk.CTkEntry) or (hasattr(focus, 'winfo_class') and focus.winfo_class() == 'Entry'):
            return
            
        idx = num_pressed - 1
        if idx < len(self.custom_folders):
            folder_name = self.custom_folders[idx]["name"]
            self.sort_image(folder_name, folder_name)

    def select_folder(self):
        selected = filedialog.askdirectory()
        if selected:
            self.image_folder = selected
            self.lbl_path.configure(text=os.path.basename(selected))
            self.image_list = [f for f in os.listdir(self.image_folder) if f.lower().endswith(self.supported_extensions)]
            self.current_index = 0
            self.zoom_factor = 1.0
            self.history.clear() 
            self.load_image()

    def load_image(self):
        if not self.image_folder:
            return
            
        # Bersihkan Canvas terlebih dahulu
        self.image_canvas.delete("all")
        self.image_on_canvas = None
        
        if not self.image_list:
            cx = self.image_canvas.winfo_width() // 2
            cy = self.image_canvas.winfo_height() // 2
            self.image_canvas.create_text(cx, cy, text="🎉 Semua foto berhasil disortir!", font=("Arial", 16), fill=TEXT_GRAY, justify="center")
            self.progress_bar.set(1.0)
            self.lbl_counter.configure(text="0 / 0")
            return
        
        if self.current_index >= len(self.image_list):
            self.current_index = 0
        if self.current_index < 0:
            self.current_index = len(self.image_list) - 1
            
        img_name = self.image_list[self.current_index]
        img_path = os.path.join(self.image_folder, img_name)
        
        try:
            # Membaca dengan context manager agar tidak terkunci file-nya
            with Image.open(img_path) as img_file:
                # Simpan salinan gambar asli di memori kelas untuk proses zoom yang lancar
                self.current_img_obj = img_file.copy()
                
            self.apply_zoom()
            
            # Update Progress Bar & Counter
            progress = (self.current_index + 1) / len(self.image_list)
            self.progress_bar.set(progress)
            self.lbl_counter.configure(text=f"{self.current_index + 1} / {len(self.image_list)}")
            
        except Exception as e:
            cx = self.image_canvas.winfo_width() // 2
            cy = self.image_canvas.winfo_height() // 2
            self.image_canvas.create_text(cx, cy, text=f"⚠️ Gagal memuat gambar:\n{img_name}", font=("Arial", 14), fill="red", justify="center")

    def apply_zoom(self):
        """Memproses ukuran gambar berdasarkan faktor zoom, lalu menaruhnya ke tengah Canvas."""
        if not self.current_img_obj:
            return

        # Ambil salinan objek gambar asli
        img = self.current_img_obj.copy()
        
        # Batasan dimensi penampil dasar
        base_w, base_h = 900, 500
        img.thumbnail((base_w, base_h))
        
        # Hitung rasio zoom dinamis
        final_w = int(img.width * self.zoom_factor)
        final_h = int(img.height * self.zoom_factor)
        
        final_w = max(10, final_w)
        final_h = max(10, final_h)
        
        # Resize gambar menggunakan metode resample lancar
        img_resized = img.resize((final_w, final_h), Image.Resampling.LANCZOS)
        
        # Konversi PIL ke PhotoImage untuk Canvas (simpan referensi agar tidak ter-garbage collect)
        self.tk_image_ref = ImageTk.PhotoImage(img_resized)
        
        # Tempatkan ke Canvas
        if self.image_on_canvas:
            # Jika objek gambar sudah ada, cukup update konten gambar tanpa mereset koordinat geser
            self.image_canvas.itemconfig(self.image_on_canvas, image=self.tk_image_ref)
        else:
            # Jika gambar baru pertama dimuat, tempatkan di tengah canvas
            cx = self.image_canvas.winfo_width() // 2
            cy = self.image_canvas.winfo_height() // 2
            if cx == 0 or cy == 0:  # Antisipasi jika window belum dirender sepenuhnya
                cx, cy = 450, 250
            self.image_on_canvas = self.image_canvas.create_image(cx, cy, image=self.tk_image_ref, anchor="center")

    def zoom_in(self):
        if self.image_folder and self.image_list:
            self.zoom_factor += 0.15
            self.apply_zoom()

    def zoom_out(self):
        if self.image_folder and self.image_list:
            if self.zoom_factor > 0.25:
                self.zoom_factor -= 0.15
                self.apply_zoom()

    def next_image(self):
        if self.image_list:
            self.current_index += 1
            self.zoom_factor = 1.0
            self.load_image()

    def prev_image(self):
        if self.image_list:
            self.current_index -= 1
            self.zoom_factor = 1.0
            self.load_image()

    def sort_image(self, target_folder, stat_key):
        if not self.image_folder or not self.image_list: return
        target_folder = target_folder.strip()

        img_name = self.image_list[self.current_index]
        src_path = os.path.join(self.image_folder, img_name)
        dest_dir = os.path.join(self.image_folder, target_folder)
        
        if not os.path.exists(dest_dir):
            os.makedirs(dest_dir)
            
        dest_path = os.path.join(dest_dir, img_name)
        
        try:
            os.rename(src_path, dest_path)
            
            self.history.append({
                "img_name": img_name,
                "src_dir": self.image_folder,
                "dest_dir": dest_dir,
                "stat_key": stat_key,
                "inserted_index": self.current_index
            })

            self.image_list.pop(self.current_index)
            self.stats[stat_key] += 1
            self.update_stats_ui()
            
            self.zoom_factor = 1.0
            
            if not self.image_list:
                self.load_image()
                return

            if self.current_index >= len(self.image_list):
                self.current_index = 0
            self.load_image()
            
        except Exception as e:
            messagebox.showerror("Error", f"Gagal memindahkan file: {e}")

    def undo_image(self):
        if not self.history:
            return

        last_action = self.history.pop()
        img_name = last_action["img_name"]
        current_home = last_action["src_dir"]
        moved_dir = last_action["dest_dir"]
        stat_key = last_action["stat_key"]
        inserted_index = last_action["inserted_index"]

        src_file = os.path.join(moved_dir, img_name)
        dest_file = os.path.join(current_home, img_name)

        try:
            if os.path.exists(src_file):
                os.rename(src_file, dest_file)
                self.image_list.insert(inserted_index, img_name)
                self.current_index = inserted_index
                
                self.stats[stat_key] -= 1
                self.update_stats_ui()
                self.zoom_factor = 1.0
                self.load_image()
        except Exception as e:
            messagebox.showerror("Error", f"Gagal membatalkan aksi: {e}")
            
    def update_stats_ui(self):
        for f_data in self.custom_folders:
            if f_data["stat_lbl"]:
                f_data["stat_lbl"].configure(text=str(self.stats.get(f_data["name"], 0)))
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