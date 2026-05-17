from tkinter import *
from tkinter import messagebox
import pypyodbc as odbc

class UyeGuncelleme(Tk):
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

        self.conn = odbc.connect(connection_string)

        self.title("Üye Bilgi Güncelleme")
        self.geometry("400x400")
        self.config(bg="#31304D")

        # Ana çerçeve
        self.main_frame = Frame(self, bg="#31304D")
        self.main_frame.pack(expand=True, fill=BOTH)

        # Çerçeve
        self.headingFrame1 = Frame(self.main_frame, bg="#B6BBC4", bd=5)
        self.headingFrame1.place(relx=0.1, rely=0.1, relwidth=0.8, relheight=0.18)

        self.headingLabel = Label(self.headingFrame1, text="Üye Bilgilerini Güncellemek için Aşağıdaki Formu Doldurun", bg='#F0ECE5', fg='#161A30', font=('Libre Baskerville', 14, 'bold'))
        self.headingLabel.place(relx=0, rely=0, relwidth=1, relheight=1)

        # Üye Bilgileri
        self.uye_bilgiler_frame = Frame(self.main_frame, bg="#F0ECE5")
        self.uye_bilgiler_frame.place(relx=0.1, rely=0.3, relwidth=0.8, relheight=0.5)

        self.uye_id_label = Label(self.uye_bilgiler_frame, text="Üye ID:", font=('Libre Baskerville', 15), bg='#F0ECE5', fg='#161A30')
        self.uye_id_label.place(relx=0.05, rely=0.05)

        self.uye_id_var = StringVar()
        self.uye_id_entry = Entry(self.uye_bilgiler_frame, textvariable=self.uye_id_var, width=20, font=('Libre Baskerville', 15), fg='#161A30')
        self.uye_id_entry.place(relx=0.3, rely=0.05,relwidth=0.65, relheight=0.14)

        self.uye_adi_label = Label(self.uye_bilgiler_frame, text="Üye Adı:", font=('Libre Baskerville', 15), bg='#F0ECE5', fg='#161A30')
        self.uye_adi_label.place(relx=0.05, rely=0.2)

        self.uye_adi_var = StringVar()
        self.uye_adi_entry = Entry(self.uye_bilgiler_frame, textvariable=self.uye_adi_var, width=20, font=('Libre Baskerville', 15), fg='#161A30')
        self.uye_adi_entry.place(relx=0.3, rely=0.2,relwidth=0.65, relheight=0.14)

        self.uye_soyadi_label = Label(self.uye_bilgiler_frame, text="Üye Soyadı:", font=('Libre Baskerville', 15), bg='#F0ECE5', fg='#161A30')
        self.uye_soyadi_label.place(relx=0.05, rely=0.35)

        self.uye_soyadi_var = StringVar()
        self.uye_soyadi_entry = Entry(self.uye_bilgiler_frame, textvariable=self.uye_soyadi_var, width=20, font=('Libre Baskerville', 15), fg='#161A30')
        self.uye_soyadi_entry.place(relx=0.3, rely=0.35,relwidth=0.65, relheight=0.14)

        self.uye_telefon_no_label = Label(self.uye_bilgiler_frame, text="Üye Telefon No:", font=('Libre Baskerville', 15), bg='#F0ECE5', fg='#161A30')
        self.uye_telefon_no_label.place(relx=0.05, rely=0.5)

        self.uye_telefon_no_var = StringVar()
        self.uye_telefon_no_entry = Entry(self.uye_bilgiler_frame, textvariable=self.uye_telefon_no_var, width=20, font=('Libre Baskerville', 15), fg='#161A30')
        self.uye_telefon_no_entry.place(relx=0.3, rely=0.5,relwidth=0.65, relheight=0.14)

        self.uye_e_posta_label = Label(self.uye_bilgiler_frame, text="Üye E-posta:", font=('Libre Baskerville', 15), bg='#F0ECE5', fg='#161A30')
        self.uye_e_posta_label.place(relx=0.05, rely=0.65)

        self.uye_e_posta_var = StringVar()
        self.uye_e_posta_entry = Entry(self.uye_bilgiler_frame, textvariable=self.uye_e_posta_var, width=20, font=('Libre Baskerville', 15), fg='#161A30')
        self.uye_e_posta_entry.place(relx=0.3, rely=0.65,relwidth=0.65, relheight=0.14)

        self.uye_sifre_label = Label(self.uye_bilgiler_frame, text="Üye Şifre:", font=('Libre Baskerville', 15), bg='#F0ECE5', fg='#161A30')
        self.uye_sifre_label.place(relx=0.05, rely=0.8)

        self.uye_sifre_var = StringVar()
        self.uye_sifre_entry = Entry(self.uye_bilgiler_frame, textvariable=self.uye_sifre_var, width=20, font=('Libre Baskerville', 15), fg='#161A30')
        self.uye_sifre_entry.place(relx=0.3, rely=0.8,relwidth=0.65, relheight=0.14)

        # Üye Güncelleme Butonu
        self.uye_guncelle_button = Button(self.main_frame, text="Bilgileri Güncelle", command=self.uye_guncelle, bg='#F0ECE5', fg='#161A30', font=('Libre Baskerville', 15))
        self.uye_guncelle_button.place(relx=0.75, rely=0.81, relwidth=0.15, relheight=0.05)

    def uye_guncelle(self):
        uye_id = self.uye_id_var.get()
        uye_adi = self.uye_adi_var.get()
        uye_soyadi = self.uye_soyadi_var.get()
        uye_telefon_no = self.uye_telefon_no_var.get()
        uye_e_posta = self.uye_e_posta_var.get()
        uye_sifre = self.uye_sifre_var.get()

        if not uye_id or not uye_adi or not uye_soyadi or not uye_telefon_no or not uye_e_posta or not uye_sifre:
            messagebox.showerror("Hata", "Lütfen tüm üye bilgilerini doldurun.")
            return

        cursor = self.conn.cursor()

        # Güncelleme işlemini gerçekleştir
        cursor.execute("UPDATE Uye SET uye_adi = ?, üye_soyadi = ?, üye_telefon_no = ?, üye_e_posta = ?, uye_sifre = ? WHERE uye_id = ?",
                       (uye_adi, uye_soyadi, uye_telefon_no, uye_e_posta, uye_sifre, uye_id))
        self.conn.commit()

        messagebox.showinfo("Başarılı", "Üye bilgileri başarıyla güncellendi.")

if __name__ == "__main__":
    app = UyeGuncelleme()
    app.mainloop()
