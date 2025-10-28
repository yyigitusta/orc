import tkinter as tk
from tkinter import filedialog, messagebox
from tkinter import scrolledtext
from PIL import Image, ImageTk, ImageOps
import cv2
import pytesseract
import pyttsx3
import os

# --- Tesseract yolu (gerekirse güncelle)
TESS_PATH = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
if os.path.exists(TESS_PATH):
    pytesseract.pytesseract.tesseract_cmd = TESS_PATH

class OCRApp:
    def __init__(self, root):
        self.root = root
        self.root.title("OCR (Görselden Metin) + TTS")
        self.root.geometry("1000x700")

        # üst çubuk
        top = tk.Frame(root, padx=10, pady=8)
        top.pack(fill="x")

        self.lang_var = tk.StringVar(value="tur")  # "tur" veya "eng"
        tk.Label(top, text="Dil:").pack(side="left")
        tk.OptionMenu(top, self.lang_var, "tur", "eng").pack(side="left", padx=6)

        tk.Button(top, text="📂 Görsel Seç", command=self.load_image, bg="#4CAF50", fg="white").pack(side="left", padx=6)
        tk.Button(top, text="🔍 OCR", command=self.run_ocr, bg="#2196F3", fg="white").pack(side="left", padx=6)
        tk.Button(top, text="▶ Seslendir", command=self.speak_text).pack(side="left", padx=6)
        tk.Button(top, text="💾 Metni Kaydet", command=self.save_text).pack(side="left", padx=6)
        tk.Button(top, text="🧹 Temizle", command=self.clear_all).pack(side="left", padx=6)

        # görüntü paneli
        mid = tk.Frame(root, padx=10, pady=10)
        mid.pack(fill="both", expand=True)

        self.img_panel = tk.Label(mid, relief="groove", width=60, height=20)
        self.img_panel.pack(side="left", padx=8, pady=8, fill="both", expand=True)

        # metin paneli
        right = tk.Frame(mid)
        right.pack(side="left", fill="both", expand=True)
        tk.Label(right, text="Çıkarılan Metin:").pack(anchor="w")
        self.txt = scrolledtext.ScrolledText(right, wrap="word", height=30)
        self.txt.pack(fill="both", expand=True)

        # runtime
        self.cv_img = None
        self.pil_for_tk = None
        self.engine = pyttsx3.init()

    def load_image(self):
     path = filedialog.askopenfilename(filetypes=[("Images", "*.png;*.jpg;*.jpeg;*.bmp;*.tif;*.tiff")])
     if not path:
        return
     try:
        self.cv_img = cv2.imread(path)  # En güvenlisi
        if self.cv_img is None:
            raise ValueError("Görsel okunamadı. Desteklenmeyen format ya da bozuk dosya.")
        self.show_image(self.cv_img)
     except Exception as e:
        messagebox.showerror("Hata", f"Görsel yüklenemedi:\n{e}")


    def show_image(self, cv_img):
        if cv_img is None:
            return
        # BGR -> RGB
        rgb = cv2.cvtColor(cv_img, cv2.COLOR_BGR2RGB)
        pil = Image.fromarray(rgb)
        # Panel boyutuna sığdır
        pil = ImageOps.contain(pil, (480, 480))
        self.pil_for_tk = ImageTk.PhotoImage(pil)
        self.img_panel.config(image=self.pil_for_tk)

    def run_ocr(self):
        if self.cv_img is None:
            messagebox.showwarning("Uyarı", "Önce bir görsel seç.")
            return
        # Basit ön-işleme: gri + threshold (metni belirginleştirmek için)
        gray = cv2.cvtColor(self.cv_img, cv2.COLOR_BGR2GRAY)
        # adaptif eşik: saydam/ışıma problemlerinde iyi sonuç
        th = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                   cv2.THRESH_BINARY, 31, 11)

        # Tesseract dil kodu
        lang = self.lang_var.get()  # "tur" veya "eng"

        try:
            text = pytesseract.image_to_string(th, lang=lang)
        except pytesseract.TesseractNotFoundError:
            messagebox.showerror("Hata", "Tesseract bulunamadı! Lütfen kur ve TESS_PATH yolunu kontrol et.")
            return
        except Exception as e:
            messagebox.showerror("Hata", str(e))
            return

        self.txt.delete("1.0", "end")
        self.txt.insert("end", text)

    def speak_text(self):
        text = self.txt.get("1.0", "end").strip()
        if not text:
            messagebox.showwarning("Uyarı", "Önce OCR ile metin çıkar.")
            return
        self.engine.stop()
        self.engine.say(text)
        self.engine.runAndWait()

    def save_text(self):
        text = self.txt.get("1.0", "end").strip()
        if not text:
            messagebox.showwarning("Uyarı", "Kaydetmek için metin yok.")
            return
        path = filedialog.asksaveasfilename(defaultextension=".txt",
                                            filetypes=[("Text", "*.txt")],
                                            title="Metni Kaydet")
        if not path:
            return
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        messagebox.showinfo("Tamam", f"Kaydedildi:\n{path}")

    def clear_all(self):
        self.txt.delete("1.0", "end")
        self.img_panel.config(image="")
        self.cv_img = None
        self.pil_for_tk = None

def main():
    root = tk.Tk()
    app = OCRApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
