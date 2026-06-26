import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import os
from cryptography.fernet import Fernet

class EncryptionApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Secure File Encrypter & Decrypter")
        self.root.geometry("550x380")
        self.root.resizable(False, False)
        
        # Style configuration
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        # Main Title
        title_label = ttk.Label(root, text="🛡️ أداة التشفير الآمن للملفات", font=("Helvetica", 16, "bold"))
        title_label.pack(pady=15)
        
        # File Selection Frame
        file_frame = ttk.LabelFrame(root, text=" اختيار الملف المستهدف / File Selection ", padding=10)
        file_frame.pack(pady=10, fill="x", padx=20)
        
        self.file_path_var = tk.StringVar()
        self.file_entry = ttk.Entry(file_frame, textvariable=self.file_path_var, width=40, state="readonly")
        self.file_entry.grid(row=0, column=0, padx=5)
        
        browse_btn = ttk.Button(file_frame, text="Browse / تصفح", command=self.browse_file)
        browse_btn.grid(row=0, column=1, padx=5)
        
        # Operations Frame
        ops_frame = ttk.LabelFrame(root, text=" العمليات الأمنية / Security Operations ", padding=10)
        ops_frame.pack(pady=15, fill="x", padx=20)
        
        # Buttons layout
        self.encrypt_btn = ttk.Button(ops_frame, text="🔒 تشفير الملف (Encrypt)", command=self.encrypt_file, state="disabled")
        self.encrypt_btn.grid(row=0, column=0, padx=15, pady=10, ipadx=10, ipady=5)
        
        self.decrypt_btn = ttk.Button(ops_frame, text="🔓 فك التشفير (Decrypt)", command=self.decrypt_file, state="disabled")
        self.decrypt_btn.grid(row=0, column=1, padx=15, pady=10, ipadx=10, ipady=5)
        
        # Status Bar
        self.status_var = tk.StringVar()
        self.status_var.set("الحالة: جاهز | Status: Ready")
        status_bar = ttk.Label(root, textvariable=self.status_var, relief="sunken", anchor="w", padding=5)
        status_bar.pack(side="bottom", fill="x")

    def browse_file(self):
        file_selected = filedialog.askopenfilename()
        if file_selected:
            self.file_path_var.set(file_selected)
            self.encrypt_btn.config(state="normal")
            self.decrypt_btn.config(state="normal")
            self.status_var.set(f"تم اختيار: {os.path.basename(file_selected)}")

    def generate_or_load_key(self, dir_path):
        key_file_path = os.path.join(dir_path, "secret.key")
        if not os.path.exists(key_file_path):
            key = Fernet.generate_key()
            with open(key_file_path, "wb") as key_file:
                key_file.write(key)
            return key
        else:
            with open(key_file_path, "rb") as key_file:
                return key_file.read()

    def encrypt_file(self):
        file_path = self.file_path_var.get()
        if not file_path:
            return
        
        try:
            file_dir = os.path.dirname(file_path)
            key = self.generate_or_load_key(file_dir)
            fernet = Fernet(key)
            
            with open(file_path, "rb") as file:
                file_data = file.read()
                
            encrypted_data = fernet.encrypt(file_data)
            
            with open(file_path, "wb") as file:
                file.write(encrypted_data)
                
            self.status_var.set("🔒 تم تشفير الملف بنجاح وحفظ المفتاح!")
            messagebox.showinfo("Success / نجاح", "تم تشفير الملف بنجاح!\nتم حفظ مفتاح التشفير باسم secret.key في نفس المجلد.")
        except Exception as e:
            messagebox.showerror("Error / خطأ", f"فشلت العملية: {str(e)}")

    def decrypt_file(self):
        file_path = self.file_path_var.get()
        if not file_path:
            return
            
        file_dir = os.path.dirname(file_path)
        key_file_path = os.path.join(file_dir, "secret.key")
        
        if not os.path.exists(key_file_path):
            messagebox.showerror("Key Missing / مفتاح مفقود", "لا يوجد ملف secret.key في مجلد الملف لفك التشفير!")
            return
            
        try:
            with open(key_file_path, "rb") as key_file:
                key = key_file.read()
            
            fernet = Fernet(key)
            
            with open(file_path, "rb") as file:
                encrypted_data = file.read()
                
            decrypted_data = fernet.decrypt(encrypted_data)
            
            with open(file_path, "wb") as file:
                file.write(decrypted_data)
                
            self.status_var.set("🔓 تم فك تشفير الملف بنجاح!")
            messagebox.showinfo("Success / نجاح", "تم فك تشفير الملف وإعادته لحالته الأصلية بنجاح!")
        except Exception as e:
            messagebox.showerror("Error / خطأ", "فشلت العملية! قد يكون المفتاح خاطئاً أو الملف تالفاً.")

if __name__ == "__main__":
    root = tk.Tk()
    app = EncryptionApp(root)
    root.mainloop()
