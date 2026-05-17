import tkinter as tk
from tkinter import messagebox
import pyodbc
from datetime import datetime

class IadeEtme(tk.Toplevel):
    def __init__(self, parent, uye_id):
        super().__init__()

        self.uye_id = uye_id

        DRIVER_NAME = 'SQL SERVER'
        SERVER_NAME = 'LAPTOP-622AHOK7\SQLEXPRESS'
        DATABASE_NAME = 'Kütüphane'

        connection_string = f"""
            DRIVER={{{DRIVER_NAME}}};
            SERVER={SERVER_NAME};
            DATABASE={DATABASE_NAME};
            Trust_Connection=yes;
        """
        try:
            self.conn = pyodbc.connect(connection_string)
        except Exception as e:
            messagebox.showerror("Hata", f"Veritabanı bağlantısı kurulurken bir hata oluştu: {str(e)}")
            self.destroy() 

        self.title("İade Etme")
        self.geometry("600x500")
        self.config(bg="#31304D")

        # Çerçeve Oluşturma
        self.headingFrame1 = tk.Frame(self, bg="#B6BBC4", bd=5)
        self.headingFrame1.place(relx=0.1, rely=0.1, relwidth=0.8, relheight=0.15)

        self.headingLabel = tk.Label(self.headingFrame1, text="İade Etmek İçin Aşağıdaki İşlemleri Gerçekleştirin", bg='#F0ECE5', fg='#161A30', font=('Libre Baskerville', 20, 'bold'))
        self.headingLabel.place(relx=0, rely=0, relwidth=1, relheight=1)

        # Kitap Seçimi
        self.kitap_label = tk.Label(self, text="Kitap Adı:", font=('Libre Baskerville', 20), bg='#F0ECE5', fg='#161A30')
        self.kitap_label.place(relx=0.2, rely=0.35,relwidth=0.2, relheight=0.07)

        self.kitap_var = tk.StringVar()
        self.kitap_entry = tk.Entry(self, textvariable=self.kitap_var, width=40, font=('Libre Baskerville', 12), bg='#F0ECE5', fg='#161A30')
        self.kitap_entry.place(relx=0.5, rely=0.35, relwidth=0.2, relheight=0.07)

        # İade Etme Butonu
        self.iade_etme_button = tk.Button(self, text="İade Et", command=self.iade_etme, bg='#F0ECE5', fg='#161A30', font=('Libre Baskerville', 16))
        self.iade_etme_button.place(relx=0.5, rely=0.50, relwidth=0.2, relheight=0.07)

    def veritabani_islemleri(self, kitap_adi):
        cursor = self.conn.cursor()

        try:
            # Veritabanında kitap kontrolü
            sql_query = "SELECT * FROM Kitap WHERE kitap_adi = ?"
            cursor.execute(sql_query, (kitap_adi,))
            row = cursor.fetchone()

            if row:
                kitap_id = row.kitap_id

                # Üye ID'sini al
                odunc_id = self.get_odunc_id(kitap_id)

                if odunc_id is not None:
                    # İade tarihi
                    iade_tarihi = datetime.now().strftime("%Y-%m-%d")

                    # Kitap varsa daha önce ödünç alınıp alınmadığını kontrol et
                    sql_query = "SELECT * FROM OduncAlma WHERE kitap_id = ? AND TeslimTarihi IS NULL"
                    cursor.execute(sql_query, (kitap_id,))
                    existing_row = cursor.fetchone()

                    if existing_row:
                        messagebox.showerror("Hata", f"Seçtiğiniz kitap İade edilmiş.")
                    else:
                        # Kitap varsa iade etme tablosuna ekle
                        sql_query = "INSERT INTO IadeEtme (kitap_id, odunc_id, IadeTarihi) VALUES (? ,? ,GETDATE())"
                        cursor.execute(sql_query, (kitap_id, odunc_id))
                        self.conn.commit()
                        messagebox.showinfo("Başarılı", "Kitap iade edildi.")

                        # Ödünç alma tablosunda TeslimTarihi sütununu güncelle
                        sql_update_query = "UPDATE OduncAlma SET TeslimTarihi = GETDATE() WHERE odunc_id = ?"
                        cursor.execute(sql_update_query, (odunc_id,))
                        self.conn.commit()

                else:
                    messagebox.showerror("Hata", "Seçtiğiniz kitap ödünç alınmamış.")
            else:
                messagebox.showerror("Hata", "Seçtiğiniz kitap bulunamadı.")
        except Exception as e:
            messagebox.showerror("Hata", f"Veritabanı işlemleri sırasında bir hata oluştu: {str(e)}")

        cursor.close()

    def get_odunc_id(self, kitap_id):
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM OduncAlma WHERE kitap_id = ?", (kitap_id,))
        row = cursor.fetchone()
        cursor.close()

        if row:  # Kitap adı boş değilse devam et
            return row.odunc_id
        else:
            return None

    def iade_etme(self):
        kitap_adi = self.kitap_var.get()
        print("kitap adı : ", kitap_adi)
        if not kitap_adi:
            messagebox.showerror("Hata", "Lütfen bir kitap adı girin.")
            return

        self.veritabani_islemleri(kitap_adi)

if __name__ == "__main__":
    uye_id = 'ornek_uye_id'
    app = IadeEtme(None, uye_id)
    app.mainloop()
