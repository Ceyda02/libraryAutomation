from tkinter import *
from tkinter import messagebox
import pypyodbc as odbc

class PersonelGuncelleme(Tk):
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

        self.title("Personel Bilgi Güncelleme")
        self.geometry("500x350")
        self.config(bg="#31304D")

        
        self.main_frame = Frame(self, bg="#31304D")
        self.main_frame.pack(expand=True, fill=BOTH)

       
        self.headingFrame1 = Frame(self.main_frame, bg="#B6BBC4", bd=5)
        self.headingFrame1.place(relx=0.1, rely=0.1, relwidth=0.8, relheight=0.18)

        self.headingLabel = Label(self.headingFrame1, text="Personel Bilgilerini Güncellemek için Aşağıdaki Formu Doldurun", bg='#F0ECE5', fg='#161A30', font=('Libre Baskerville', 16, 'bold'))
        self.headingLabel.place(relx=0, rely=0, relwidth=1, relheight=1)

   
        self.personel_frame = Frame(self.main_frame, bg="#F0ECE5")
        self.personel_frame.place(relx=0.1, rely=0.3, relwidth=0.8, relheight=0.30)

        
        self.personel_id_label = Label(self.personel_frame, text="Personel ID:", font=('Libre Baskerville', 15), bg='#F0ECE5', fg='#161A30')
        self.personel_id_label.place(relx=0.05, rely=0.2)

        self.personel_id_var = StringVar()
        self.personel_id_entry = Entry(self.personel_frame, textvariable=self.personel_id_var, width=30, font=('Libre Baskerville', 15))
        self.personel_id_entry.place(relx=0.3, rely=0.2,relwidth=0.65, relheight=0.14)

       
        self.personel_ad_label = Label(self.personel_frame, text="Personel Adı:", font=('Libre Baskerville', 15), bg='#F0ECE5', fg='#161A30')
        self.personel_ad_label.place(relx=0.05, rely=0.35)

        self.personel_ad_var = StringVar()
        self.personel_ad_entry = Entry(self.personel_frame, textvariable=self.personel_ad_var, width=30, font=('Libre Baskerville', 15))
        self.personel_ad_entry.place(relx=0.3, rely=0.35,relwidth=0.65, relheight=0.14)

        
        self.personel_soyadi_label = Label(self.personel_frame, text="Personel Soyadı:", font=('Libre Baskerville', 15), bg='#F0ECE5', fg='#161A30')
        self.personel_soyadi_label.place(relx=0.05, rely=0.5)

        self.personel_soyadi_var = StringVar()
        self.personel_soyadi_entry = Entry(self.personel_frame, textvariable=self.personel_soyadi_var, width=30, font=('Libre Baskerville', 15))
        self.personel_soyadi_entry.place(relx=0.3, rely=0.5,relwidth=0.65, relheight=0.14)

      
        self.sifre_label = Label(self.personel_frame, text="Şifre:", font=('Libre Baskerville', 15), bg='#F0ECE5', fg='#161A30')
        self.sifre_label.place(relx=0.05, rely=0.65)

        self.sifre_var = StringVar()
        self.sifre_entry = Entry(self.personel_frame, textvariable=self.sifre_var, width=30, font=('Libre Baskerville', 15))
        self.sifre_entry.place(relx=0.3, rely=0.65,relwidth=0.65, relheight=0.14)

        # Personel Güncelleme Butonu
        self.personel_guncelle_button = Button(self.main_frame, text="Bilgileri Güncelle", command=self.personel_guncelle, bg='#F0ECE5', fg='#161A30', font=('Libre Baskerville', 12))
        self.personel_guncelle_button.place(relx=0.75, rely=0.65, relwidth=0.15, relheight=0.05)

    def personel_guncelle(self):
        personel_id = self.personel_id_var.get()
        personel_ad = self.personel_ad_var.get()
        personel_soyadi = self.personel_soyadi_var.get()
        sifre = self.sifre_var.get()

        if not personel_id or not personel_ad or not personel_soyadi or not sifre:
            messagebox.showerror("Hata", "Lütfen tüm personel bilgilerini doldurun.")
            return

        cursor = self.conn.cursor()

        # Güncelleme işlemini gerçekleştir
        cursor.execute("UPDATE Personel SET personel_ad = ?, personel_soyadi = ?, sifre = ? WHERE personel_id = ?",
                       (personel_ad, personel_soyadi, sifre, personel_id))
        self.conn.commit()

        messagebox.showinfo("Başarılı", "Personel bilgileri başarıyla güncellendi.")

if __name__ == "__main__":
    app = PersonelGuncelleme()
    app.mainloop()
