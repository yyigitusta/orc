# 🧾 OCR + TTS (Görselden Metin Okuyucu ve Seslendirici)

Bu proje, görsellerdeki yazıları **OCR (Optical Character Recognition)** teknolojisiyle tanır  
ve ister ekranda gösterir ister seslendirir.  
Tamamen **offline** çalışır, internet gerekmez.

---

## 🎯 Özellikler
- 📂 Görsel (PNG, JPG, BMP, TIF) yükleme  
- 🔍 Metin çıkarma (Türkçe veya İngilizce OCR)  
- 🗣️ Çıkarılan metni sesli okuma (TTS – pyttsx3) - Türkçe okumada lokal harfler neden ile kötü bir okuma var 
- 💾 Metni `.txt` dosyası olarak kaydetme  
- 🧹 Arayüzden kolayca temizleme  

---

## ⚙️ Kurulum

### 1️⃣ Tesseract OCR kurulumu
Windows için resmi link:  
👉 [Tesseract OCR (UB Mannheim)](https://github.com/UB-Mannheim/tesseract/wiki)

Kurulum sırasında:  
- ✅ *Add to PATH* seçeneğini işaretle  
- ✅ *Turkish language data (tur)* kutusunu işaretle  

Varsayılan kurulum yolu:
C:\Program Files\Tesseract-OCR\

python

Kodda zaten bu yol varsayılan olarak tanımlı:
```python
TESS_PATH = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
2️⃣ Python bağımlılıklarını yükle
bash
pip install pytesseract pillow opencv-python pyttsx3 numpy
▶️ Çalıştırma
bash
python src/ocr_gui.py
İlk açılışta GUI gelir →
“📂 Görsel Seç” butonuyla resim seç →
“🔍 OCR” ile metni çıkar →
“▶ Seslendir” ile oku →
“💾 Metni Kaydet” ile dosyaya yaz

🖥️ Arayüz Özellikleri
Buton	Görev
📂 Görsel Seç	Görsel dosyasını yükler
🔍 OCR	Görseldeki metni çıkarır
▶ Seslendir	Çıkarılan metni sesli okur
💾 Metni Kaydet	Metni .txt olarak kaydeder
🧹 Temizle	Görsel ve metin alanlarını sıfırlar
Dil Seçimi	tur (Türkçe) veya eng (İngilizce) OCR


⚙️ Teknik Detaylar
OCR Motoru: Tesseract 5.5.0

Python Arayüzü: pytesseract

Ön İşleme: OpenCV (gri tonlama + adaptif threshold)

GUI: Tkinter

Ses Motoru: pyttsx3 (Windows SAPI5)

💡 Geliştirme Fikirleri
🎯 Seçili alan OCR (mouse ile crop özelliği)

🇹🇷 Otomatik dil algılama (TR/EN karışık metinlerde)

📄 PDF sayfalarında OCR

🔊 MP3 olarak ses çıktısı kaydetme

🧠 OCR sonrası özetleme veya duygu analizi entegrasyonu

👨‍💻 Geliştirici
Yiğit Usta
🎓 Kocaeli Üniversitesi – Bilgisayar Mühendisliği
