from tkinter import *
from tkinter import messagebox
import pyodbc

class UyeSil(Tk):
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

        self.title("Üye Silme")
        self.geometry("600x500")
        self.config(bg="#31304D")

    
        self.main_frame = Frame(self, bg="#31304D")
        self.main_frame.pack(expand=True, fill=BOTH)


        self.headingFrame1 = Frame(self.main_frame, bg="#B6BBC4", bd=5)
        self.headingFrame1.place(relx=0.1, rely=0.1, relwidth=0.8, relheight=0.15)

        self.headingLabel = Label(self.headingFrame1, text="Üye Silme İşlemleri", bg='#F0ECE5', fg='#161A30', font=('Libre Baskerville', 20, 'bold'))
        self.headingLabel.place(relx=0, rely=0, relwidth=1, relheight=1)
        
    
        self.uye_frame = Frame(self.main_frame, bg="#F0ECE5")
        self.uye_frame.place(relx=0.1, rely=0.3, relwidth=0.8, relheight=0.35)

        self.uye_adi_label = Label(self.uye_frame, text="Üye Adı:", font=('Libre Baskerville', 15), bg='#F0ECE5', fg='#161A30')
        self.uye_adi_label.place(relx=0.05, rely=0.2)

        self.uye_adi_var = StringVar()
        self.uye_adi_entry = Entry(self.uye_frame, textvariable=self.uye_adi_var, width=30, font=('Libre Baskerville', 15), fg='#161A30')
        self.uye_adi_entry.place(relx=0.3, rely=0.2,relwidth=0.6, relheight=0.18)

        self.uye_soyadi_label = Label(self.uye_frame, text="Üye Soyadı:", font=('Libre Baskerville', 15), bg='#F0ECE5', fg='#161A30')
        self.uye_soyadi_label.place(relx=0.05, rely=0.4)

        self.uye_soyadi_var = StringVar()
        self.uye_soyadi_entry = Entry(self.uye_frame, textvariable=self.uye_soyadi_var, width=30, font=('Libre Baskerville', 15), fg='#161A30')
        self.uye_soyadi_entry.place(relx=0.3, rely=0.4,relwidth=0.6, relheight=0.18)

        # Silme Butonu
        self.sil_button = Button(self.main_frame, text="Üye Sil", command=self.uye_sil_ve_goster, bg='#F0ECE5', fg='#161A30', font=('Libre Baskerville', 15))
        self.sil_button.place(relx=0.75, rely=0.70,relwidth=0.15, relheight=0.08)

    def uye_sil_ve_goster(self):
        uye_adi = self.uye_adi_var.get()
        uye_soyadi = self.uye_soyadi_var.get()

        if not uye_adi or not uye_soyadi:
            messagebox.showerror("Hata", "Lütfen üye adını ve soyadını girin.")
            return

        cursor = self.conn.cursor()

        # Veritabanında üye var mı kontrol et
        sql_query = "SELECT * FROM Uye WHERE uye_adi = ? AND üye_soyadı = ?"
        cursor.execute(sql_query, (uye_adi, uye_soyadi))
        row = cursor.fetchone()

        if row:
            uye_id = row.uye_id

            # Ödünç alma tablosunda üyenin ödünç aldığı kitap var mı kontrol et
            sql_query = "SELECT * FROM OduncAlma WHERE uye_id = ?"
            cursor.execute(sql_query, (uye_id,))
            existing_row = cursor.fetchone()

            if existing_row:
                messagebox.showerror("Hata", f"Seçtiğiniz üye ödünç aldığı kitap olduğundan silinemez.")
            else:
                # Üye varsa üye tablosundan sil
                sql_delete_query = "DELETE FROM Uye WHERE uye_id = ?"
                cursor.execute(sql_delete_query, (uye_id,))
                self.conn.commit()
                messagebox.showinfo("Başarılı", "Üye kaydı silindi.")
        else:
            messagebox.showerror("Hata", "Seçtiğiniz üye bulunamadı.")

        cursor.close()

if __name__ == "__main__":
    app = UyeSil()
    app.mainloop()