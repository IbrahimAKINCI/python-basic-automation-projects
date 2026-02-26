import tkinter as tk
from tkinter import filedialog
from tkinter import messagebox

# Pencere oluştur
root = tk.Tk()
root.title("Mini Otomasyon")
root.geometry("400x200")

selected_file = None

# Dosya seçme fonksiyonu
def select_file():
    global selected_file
    file_path = filedialog.askopenfilename()
    selected_file = file_path
    label.config(text=f"Seçilen Dosya:\n{file_path}")

# Çalıştır butonunun fonksiyonu
def run_script():
    if selected_file:
        messagebox.showinfo("Bilgi", "Script çalıştırıldı!")
    else:
        messagebox.showwarning("Uyarı", "Önce dosya seçmelisin!")

# Butonlar
btn_select = tk.Button(root, text="Dosya Seç", command=select_file)
btn_select.pack(pady=10)

btn_run = tk.Button(root, text="Çalıştır", command=run_script)
btn_run.pack(pady=10)

label = tk.Label(root, text="Henüz dosya seçilmedi.")
label.pack(pady=10)

# Pencereyi başlat
root.mainloop()