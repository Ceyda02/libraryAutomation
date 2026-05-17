from tkinter import *
from tkinter import messagebox
import pyodbc
from datetime import datetime, timedelta

class KitapSil(Tk):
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
        self.conn = pyodbc.connect(connection_string)

        self.title("Kitap Silme")
        self.geometry("600x500")
        self.config(bg="#31304D")

        
        self.headingFrame1 = Frame(self, bg="#B6BBC4", bd=5)
        self.headingFrame1.place(relx=0.1, rely=0.1, relwidth=0.8, relheight=0.15)

        self.headingLabel = Label(self.headingFrame1, text="Kitap Silme İşlemleri", bg='#F0ECE5', fg='#161A30', font=('Libre Baskerville',20, 'bold'))
        self.headingLabel.place(relx=0, rely=0, relwidth=1, relheight=1)

        self.kitap_label = Label(self, text="Kitap Adı:", font=('Libre Baskerville', 20), bg='#F0ECE5', fg='#161A30')
        self.kitap_label.place(relx=0.2, rely=0.35,relwidth=0.2, relheight=0.07)

        self.kitap_var = StringVar()
        self.kitap_entry = Entry(self, textvariable=self.kitap_var, width=40, font=('Libre Baskerville', 20), bg='#F0ECE5', fg='#161A30')
        self.kitap_entry.place(relx=0.5, rely=0.35, relwidth=0.2, relheight=0.07)

        self.sil_button = Button(self, text="Kitabı Sil", command=self.kitabi_sil_ve_goster, bg='#F0ECE5', fg='#161A30', font=('Libre Baskerville', 20))
        self.sil_button.place(relx=0.5, rely=0.55,relwidth=0.2, relheight=0.07)

    def kitabi_sil_ve_goster(self):
        kitap_adı = self.kitap_var.get()

        if not kitap_adı:
            messagebox.showerror("Hata", "Lütfen bir kitap adı girin.")
            return

        cursor = self.conn.cursor()

        # Veritabanında kitap var mı kontrol et
        sql_query = "SELECT * FROM Kitap WHERE kitap_adi = ?"
        cursor.execute(sql_query, (kitap_adı,))
        row = cursor.fetchone()

        if row:
            kitap_id = row.kitap_id

            # Ödünç alma tablosunda kitabın ödünç alınıp alınmadığını kontrol et
            sql_query = "SELECT * FROM OduncAlma WHERE kitap_id = ?"
            cursor.execute(sql_query, (kitap_id,))
            existing_row = cursor.fetchone()

            if existing_row:
                messagebox.showerror("Hata", f"Seçtiğiniz kitap ödünç alındığından silinemez.")
            else:
                # Kitap varsa kitap tablosundan sil
                sql_delete_query = "DELETE FROM Kitap WHERE kitap_id = ?"
                cursor.execute(sql_delete_query, (kitap_id,))
                self.conn.commit()
                messagebox.showinfo("Başarılı", "Kitap kaydı silindi.")
        else:
            messagebox.showerror("Hata", "Seçtiğiniz kitap bulunamadı.")

        cursor.close()

if __name__ == "__main__":
    app = KitapSil()
    app.mainloop()