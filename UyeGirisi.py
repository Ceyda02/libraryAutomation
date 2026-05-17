from tkinter import *
from tkinter import messagebox
import pypyodbc as odbc
from UyeIslemleri import *

class UyeGirisi(Tk):
    def __init__(self):
        super().__init__()

        self.title("Üye Girişi")
        self.minsize(width=400, height=400)
        self.geometry("600x500")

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

        self.Canvas1 = Canvas(self)
        self.Canvas1.config(bg="#31304D", width=600, height=500)
        self.Canvas1.pack(expand=True, fill=BOTH)

        # Çerçeve Oluşturma
        self.headingFrame1 = Frame(self, bg="#B6BBC4", bd=5)
        self.headingFrame1.place(relx=0.1, rely=0.1, relwidth=0.8, relheight=0.18)

        self.headingLabel = Label(self.headingFrame1, text="Üye Girişi", bg='#F0ECE5', fg='#161A30', font=('Libre Baskerville', 20, 'bold'))
        self.headingLabel.place(relx=0, rely=0, relwidth=1, relheight=1)

        # Giriş Bilgileri Çerçevesi
        self.girisFrame = Frame(self, bg="#F0ECE5")
        self.girisFrame.place(relx=0.2, rely=0.35, relwidth=0.6, relheight=0.3)

        # Widgets
        self.ad_label = Label(self.girisFrame, text="Ad:", bg='#F0ECE5', fg='#161A30', font=('Libre Baskerville', 15, 'bold'))
        self.ad_label.place(relx=0.05, rely=0.1)
        self.ad_entry = Entry(self.girisFrame, font=('Libre Baskerville', 15))
        self.ad_entry.place(relx=0.2, rely=0.1, relwidth=0.7, relheight=0.15)

        self.soyad_label = Label(self.girisFrame, text="Soyad:", bg='#F0ECE5', fg='#161A30', font=('Libre Baskerville', 15, 'bold'))
        self.soyad_label.place(relx=0.05, rely=0.35)
        self.soyad_entry = Entry(self.girisFrame, font=('Libre Baskerville', 15))
        self.soyad_entry.place(relx=0.2, rely=0.35, relwidth=0.7, relheight=0.15)

        self.password_label = Label(self.girisFrame, text="Şifre:", bg='#F0ECE5', fg='#161A30', font=('Libre Baskerville', 15, 'bold'))
        self.password_label.place(relx=0.05, rely=0.6)
        self.password_entry = Entry(self.girisFrame, show="*", font=('Libre Baskerville', 15))
        self.password_entry.place(relx=0.2, rely=0.6, relwidth=0.7, relheight=0.15)

        self.login_button = Button(self, text="Giriş Yap", bg='#F0ECE5', fg='#161A30', font=('Libre Baskerville', 20, 'bold'), command=self.uye_giris_kontrol)
        self.login_button.place(relx=0.4, rely=0.75, relwidth=0.2)

    def uye_giris_kontrol(self):
        ad = self.ad_entry.get()
        soyad = self.soyad_entry.get()
        password = self.password_entry.get()

        cursor = self.conn.cursor()

        # Üye tablosundan kullanıcının girdiği bilgilerle eşleşen bir kayıt var mı kontrol et
        sql_query = "SELECT uye_id FROM Uye WHERE uye_adi = ? AND üye_soyadı = ? AND uye_sifre = ?"
        cursor.execute(sql_query, (ad, soyad, password))
        row = cursor.fetchone()

        if row:
            uye_id = row[0]
            messagebox.showinfo("Başarılı", "Giriş başarıyla gerçekleşti!")
            # Giriş başarılıysa UyeIslemleri penceresini açabilirsiniz
            self.open_uye_islemleri(uye_id)
        else:
            messagebox.showerror("Hata", "Giriş bilgileri hatalı!")

        cursor.close()

    def open_uye_islemleri(self, uye_id):
        # Üye İşlemleri penceresini aç
        uye_islemleri = UyeIslemleri(self, uye_id)
        uye_islemleri.mainloop()