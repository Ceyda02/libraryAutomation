import tkinter as tk
from tkinter import messagebox
import pyodbc
from UyeGirisi import *

class UyeOl(tk.Tk):
    def __init__(self):
        super().__init__()
        
        DRIVER_NAME = 'SQL SERVER'
        SERVER_NAME = 'LAPTOP-622AHOK7\SQLEXPRESS'
        DATABASE_NAME = 'Kütüphane'

        connection_string = f"""
            DRIVER={{{DRIVER_NAME}}};
            SERVER={SERVER_NAME};
            DATABASE={DATABASE_NAME};
            Trust_Connection=yes;
        """

        self.title("Kayıt Ol")
        self.minsize(width=400, height=400)
        self.geometry("800x500")

        self.Canvas1 = tk.Canvas(self)
        self.Canvas1.config(bg="#31304D", width=800, height=500)
        self.Canvas1.pack(expand=True, fill=tk.BOTH)

        self.headingFrame1 = tk.Frame(self, bg="#B6BBC4", bd=5)
        self.headingFrame1.place(relx=0.1, rely=0.1, relwidth=0.8, relheight=0.18)

        self.headingLabel = tk.Label(self.headingFrame1, text="Kayıt Olmak için Aşağıdaki Formu Doldurun", bg='#F0ECE5', fg='#161A30', font=('Libre Baskerville', 20, 'bold'))
        self.headingLabel.place(relx=0, rely=0, relwidth=1, relheight=1)

        # Kayıt Bilgileri Çerçevesi
        self.kayitFrame = tk.Frame(self, bg="#F0ECE5")
        self.kayitFrame.place(relx=0.1, rely=0.3, relwidth=0.8, relheight=0.4)

        # Widgets
        self.ad_label = tk.Label(self.kayitFrame, text="Ad:", bg='#F0ECE5', fg='#161A30', font=('Libre Baskerville', 15, 'bold'))
        self.ad_label.place(relx=0.05, rely=0.1)
        self.ad_entry = tk.Entry(self.kayitFrame, font=('Libre Baskerville', 15))
        self.ad_entry.place(relx=0.2, rely=0.1, relwidth=0.7, relheight=0.15)

        self.soyad_label = tk.Label(self.kayitFrame, text="Soyad:", bg='#F0ECE5', fg='#161A30', font=('Libre Baskerville', 15, 'bold'))
        self.soyad_label.place(relx=0.05, rely=0.25)
        self.soyad_entry = tk.Entry(self.kayitFrame, font=('Libre Baskerville', 15))
        self.soyad_entry.place(relx=0.2, rely=0.25, relwidth=0.7, relheight=0.15)

        self.telefon_label = tk.Label(self.kayitFrame, text="Telefon:", bg='#F0ECE5', fg='#161A30', font=('Libre Baskerville', 15, 'bold'))
        self.telefon_label.place(relx=0.05, rely=0.4)
        self.telefon_entry = tk.Entry(self.kayitFrame, font=('Libre Baskerville', 15))
        self.telefon_entry.place(relx=0.2, rely=0.4, relwidth=0.7, relheight=0.15)

        self.email_label = tk.Label(self.kayitFrame, text="E-Posta:", bg='#F0ECE5', fg='#161A30', font=('Libre Baskerville', 15, 'bold'))
        self.email_label.place(relx=0.05, rely=0.55)
        self.email_entry = tk.Entry(self.kayitFrame, font=('Libre Baskerville', 15))
        self.email_entry.place(relx=0.2, rely=0.55, relwidth=0.7, relheight=0.15)

        self.password_label = tk.Label(self.kayitFrame, text="Şifre:", bg='#F0ECE5', fg='#161A30', font=('Libre Baskerville', 15, 'bold'))
        self.password_label.place(relx=0.05, rely=0.7)
        self.password_entry = tk.Entry(self.kayitFrame, show="*", font=('Libre Baskerville', 15))
        self.password_entry.place(relx=0.2, rely=0.7, relwidth=0.7, relheight=0.15)

        self.kayit_button = tk.Button(self, text="Kayıt Ol", bg='#F0ECE5', fg='#161A30', font=('Libre Baskerville', 20, 'bold'), command=self.kayit_ol)
        self.kayit_button.place(relx=0.7, rely=0.71, relwidth=0.2)

    def kayit_ol(self):
        ad = self.ad_entry.get()
        soyad = self.soyad_entry.get()
        telefon = self.telefon_entry.get()
        email = self.email_entry.get()
        password = self.password_entry.get()

        # Veritabanı bağlantısını oluşturma
        conn = pyodbc.connect(self.connection_string)

        # Bağlantı üzerinden bir imleç oluşturma
        cursor = conn.cursor()

        # Uyeler tablosuna yeni bir kayıt eklemek için SQL sorgusu
        sql_query = "INSERT INTO Uye(uye_adi, üye_soyadı, üye_telefon_no, üye_e_posta, uye_sifre) VALUES (?, ?, ? ,?, ?)"

        # Kullanıcının girdiği bilgiler
        uye_bilgileri = (ad, soyad, telefon, email, password)

        # Sorguyu çalıştırma
        cursor.execute(sql_query, uye_bilgileri)

        # Değişiklikleri kaydet
        conn.commit()
        
        # Başarı mesajını göster
        messagebox.showinfo("Başarılı", f"Kayıt başarıyla yapıldı! ")
        
        # UyeGirisi penceresini aç
        uye_girisi = UyeGirisi()
        uye_girisi.mainloop()
        
        # Bağlantıyı kapat
        conn.close()  

if __name__ == "__main__":
    app = UyeOl()
    app.mainloop()
