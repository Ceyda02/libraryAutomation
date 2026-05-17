from tkinter import *
from tkinter import messagebox
from datetime import datetime, timedelta
import pyodbc

class OduncAlma(Toplevel):
    def __init__(self, parent, uye_id):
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
        self.uye_id = uye_id
        self.conn = pyodbc.connect(connection_string)

        self.title("Ödünç Alma")
        self.geometry("600x500")
        self.config(bg="#31304D")

        # Çerçeve oluşturma
        self.headingFrame1 = Frame(self, bg="#B6BBC4", bd=5)
        self.headingFrame1.place(relx=0.1, rely=0.1, relwidth=0.8, relheight=0.15)

        self.headingLabel = Label(self.headingFrame1, text="Ödünç Almak İçin Aşağıdaki İşlemleri Gerçekleştirin", bg='#F0ECE5', fg='#161A30', font=('Libre Baskerville', 20, 'bold'))
        self.headingLabel.place(relx=0, rely=0, relwidth=1, relheight=1)

        # Kitap Seçimi
        self.kitap_label = Label(self, text="Kitap Seçimi:", font=('Libre Baskerville', 20), bg='#F0ECE5', fg='#161A30')
        self.kitap_label.place(relx=0.2, rely=0.35, relwidth=0.2, relheight=0.07)

        self.kitap_var = StringVar()
        self.kitap_entry = Entry(self, textvariable=self.kitap_var, width=40, font=('Libre Baskerville', 12), bg='#F0ECE5', fg='#161A30')
        self.kitap_entry.place(relx=0.5, rely=0.35, relwidth=0.2, relheight=0.07)

        # Ödünç Alma Butonu
        self.odunc_al_button = Button(self, text="Ödünç Al", command=self.odunc_al, bg='#F0ECE5', fg='#161A30', font=('Libre Baskerville', 16))
        self.odunc_al_button.place(relx=0.5, rely=0.50, relwidth=0.2, relheight=0.07)

    def veritabani_islemleri(self, kitap_adi):
        cursor = self.conn.cursor()

        # Veritabanında kitap kontrolü
        sql_query = "SELECT * FROM Kitap WHERE kitap_adi = ?"
        cursor.execute(sql_query, (kitap_adi,))
        row = cursor.fetchone()

        if row:
            kitap_id = row.kitap_id

            # Üye ID'sini al
            uye_id = self.get_uye_id()

            # Alım tarihi
            alim_tarihi = datetime.now().strftime("%Y-%m-%d")

            # Teslim tarihi (örnek olarak alım tarihine 15 gün eklenmiş)
            teslim_tarihi = (datetime.now() + timedelta(days=15)).strftime("%Y-%m-%d")

            # Kitap varsa daha önce ödünç alınıp alınmadığını kontrol et
            sql_query = "SELECT * FROM OduncAlma WHERE kitap_id = ?"
            cursor.execute(sql_query, (kitap_id,))
            existing_row = cursor.fetchone()

            if existing_row:
                messagebox.showerror("Hata", f"Seçtiğiniz kitap zaten ödünç alınmış.")
            else:
                # Kitap varsa ödünç alma tablosuna ekle
                sql_query = "INSERT INTO OduncAlma (uye_id, kitap_id, AlimTarihi, TeslimTarihi) VALUES (?, ?, ?, ?)"
                cursor.execute(sql_query, (uye_id, kitap_id, alim_tarihi, teslim_tarihi))
                self.conn.commit()
                messagebox.showinfo("Başarılı", "Kitap ödünç alındı.")

        else:
            messagebox.showerror("Hata", "Seçtiğiniz kitap bulunamadı.")

        cursor.close()

    def get_uye_id(self):
        uye_id = self.uye_id

        try:
            uye_id = int(uye_id)
        except ValueError:
            messagebox.showerror("Hata", "Üye ID'si geçerli bir sayı değil.")
            return None

        if uye_id:
            return uye_id
        else:
            return None

    def odunc_al(self):
        kitap_adi = self.kitap_var.get()
        print("Girilen Kitap Adı:", kitap_adi)  
    
        if not kitap_adi:
            messagebox.showerror("Hata", "Lütfen bir kitap adı girin.")
            return
    
        self.veritabani_islemleri(kitap_adi)


if __name__ == "__main__":
    uye_id = 'ornek_uye_id'
    app = OduncAlma(None, uye_id)
    app.mainloop()
