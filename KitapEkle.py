from tkinter import *
import pypyodbc as odbc
from tkinter import messagebox

class KitapEkleme(Tk):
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

        self.title("Kitap Ekleme")
        self.geometry("800x400")
        self.config(bg="#31304D")
        
        self.main_frame = Frame(self, bg="#31304D")
        self.main_frame.pack(expand=True, fill=BOTH)

        # Ana Çerçeve
        self.headingFrame1 = Frame(self.main_frame, bg="#B6BBC4", bd=5)
        self.headingFrame1.place(relx=0.1, rely=0.1, relwidth=0.8, relheight=0.1)

        self.headingLabel = Label(self.headingFrame1, text="Kitap Ekleme İşlemleri", bg='#F0ECE5', fg='#161A30', font=('Libre Baskerville', 20, 'bold'))
        self.headingLabel.place(relx=0, rely=0, relwidth=1, relheight=1)
        
        # Kitap Bilgileri için çerçeve oluşturma
        self.kitap_frame = Frame(self.main_frame, bg="#F0ECE5")
        self.kitap_frame.place(relx=0.1, rely=0.25, relwidth=0.35, relheight=0.4)

        self.isbn_label = Label(self.kitap_frame, text="ISBN:", font=('Libre Baskerville', 15), bg='#F0ECE5', fg='#161A30')
        self.isbn_label.place(relx=0.05, rely=0.05)

        self.isbn_var = StringVar()
        self.isbn_entry = Entry(self.kitap_frame, textvariable=self.isbn_var, width=15, font=('Libre Baskerville', 15), fg='#161A30')
        self.isbn_entry.place(relx=0.35, rely=0.05,relwidth=0.6, relheight=0.1)

        self.kitap_adi_label = Label(self.kitap_frame, text="Kitap Adı:", font=('Libre Baskerville', 15), bg='#F0ECE5', fg='#161A30')
        self.kitap_adi_label.place(relx=0.05, rely=0.2)

        self.kitap_adi_var = StringVar()
        self.kitap_adi_entry = Entry(self.kitap_frame, textvariable=self.kitap_adi_var, width=15, font=('Libre Baskerville', 15), fg='#161A30')
        self.kitap_adi_entry.place(relx=0.35, rely=0.2,relwidth=0.6, relheight=0.1)

        self.yayin_yili_label = Label(self.kitap_frame, text="Yayın Yılı:", font=('Libre Baskerville', 15), bg='#F0ECE5', fg='#161A30')
        self.yayin_yili_label.place(relx=0.05, rely=0.35)

        self.yayin_yili_var = StringVar()
        self.yayin_yili_entry = Entry(self.kitap_frame, textvariable=self.yayin_yili_var, width=15, font=('Libre Baskerville', 15), fg='#161A30')
        self.yayin_yili_entry.place(relx=0.35, rely=0.35,relwidth=0.6, relheight=0.1)

        self.kategori_label = Label(self.kitap_frame, text="Kategori:", font=('Libre Baskerville', 15), bg='#F0ECE5', fg='#161A30')
        self.kategori_label.place(relx=0.05, rely=0.5)

        self.kategori_var = StringVar()
        self.kategori_entry = Entry(self.kitap_frame, textvariable=self.kategori_var, width=15, font=('Libre Baskerville', 15), fg='#161A30')
        self.kategori_entry.place(relx=0.35, rely=0.5,relwidth=0.6, relheight=0.1)

        self.yayinevi_label = Label(self.kitap_frame, text="Yayınevi:", font=('Libre Baskerville', 15), bg='#F0ECE5', fg='#161A30')
        self.yayinevi_label.place(relx=0.05, rely=0.65)

        self.yayinevi_var = StringVar()
        self.yayinevi_entry = Entry(self.kitap_frame, textvariable=self.yayinevi_var, width=15, font=('Libre Baskerville', 15), fg='#161A30')
        self.yayinevi_entry.place(relx=0.35, rely=0.65,relwidth=0.6, relheight=0.1)

        # Yazar Bilgileri için çerçeve oluşturma.
        self.yazar_frame = Frame(self.main_frame, bg="#F0ECE5")
        self.yazar_frame.place(relx=0.5, rely=0.25, relwidth=0.4, relheight=0.4)

        self.yazar_adi_label = Label(self.yazar_frame, text="Yazar Adı:", font=('Libre Baskerville', 15), bg='#F0ECE5', fg='#161A30')
        self.yazar_adi_label.place(relx=0.05, rely=0.05)

        self.yazar_adi_var = StringVar()
        self.yazar_adi_entry = Entry(self.yazar_frame, textvariable=self.yazar_adi_var, width=15, font=('Libre Baskerville', 15), fg='#161A30')
        self.yazar_adi_entry.place(relx=0.35, rely=0.05,relwidth=0.6, relheight=0.1)

        self.yazar_soyadi_label = Label(self.yazar_frame, text="Yazar Soyadı:", font=('Libre Baskerville', 15), bg='#F0ECE5', fg='#161A30')
        self.yazar_soyadi_label.place(relx=0.05, rely=0.2)

        self.yazar_soyadi_var = StringVar()
        self.yazar_soyadi_entry = Entry(self.yazar_frame, textvariable=self.yazar_soyadi_var, width=15, font=('Libre Baskerville', 15), fg='#161A30')
        self.yazar_soyadi_entry.place(relx=0.35, rely=0.2,relwidth=0.6, relheight=0.1)

        self.yazar_ulke_label = Label(self.yazar_frame, text="Yazarın Ülkesi:", font=('Libre Baskerville', 15), bg='#F0ECE5', fg='#161A30')
        self.yazar_ulke_label.place(relx=0.05, rely=0.35)

        self.yazar_ulke_var = StringVar()
        self.yazar_ulke_entry = Entry(self.yazar_frame, textvariable=self.yazar_ulke_var, width=15, font=('Libre Baskerville', 15), fg='#161A30')
        self.yazar_ulke_entry.place(relx=0.35, rely=0.35,relwidth=0.6, relheight=0.1)

        self.yazar_cinsiyet_label = Label(self.yazar_frame, text="Yazarın Cinsiyeti:", font=('Libre Baskerville', 15), bg='#F0ECE5', fg='#161A30')
        self.yazar_cinsiyet_label.place(relx=0.05, rely=0.5)

        self.yazar_cinsiyet_var = StringVar()
        self.yazar_cinsiyet_entry = Entry(self.yazar_frame, textvariable=self.yazar_cinsiyet_var, width=15, font=('Libre Baskerville', 15), fg='#161A30')
        self.yazar_cinsiyet_entry.place(relx=0.35, rely=0.5,relwidth=0.6, relheight=0.1)

        # Kitap Ekleme Butonu
        self.kitap_ekle_button = Button(self.main_frame, text="Kitap Ekle", command=self.kitap_ekle, bg='#F0ECE5', fg='#161A30', font=('Libre Baskerville', 15))
        self.kitap_ekle_button.place(relx=0.70, rely=0.70,relwidth=0.2, relheight=0.07)

    def kitap_ekle(self):
        isbn = self.isbn_var.get()
        kitap_adi = self.kitap_adi_var.get()
        yayin_yili = self.yayin_yili_var.get()
    
        if not isbn or not kitap_adi or not yayin_yili:
            messagebox.showerror("Hata", "Lütfen tüm kitap bilgilerini doldurun.")
            return
    
        cursor = self.conn.cursor()
    
        # Yazar Bilgilerini Al
        yazar_adi = self.yazar_adi_var.get()
        yazar_soyadi = self.yazar_soyadi_var.get()
        yazar_ulke = self.yazar_ulke_var.get()
        yazar_cinsiyet = self.yazar_cinsiyet_var.get()
    
        if not yazar_adi or not yazar_soyadi or not yazar_ulke or not yazar_cinsiyet:
            messagebox.showerror("Hata", "Lütfen tüm yazar bilgilerini doldurun.")
            return
    
        # Yazarın var olup olmadığını kontrol et
        cursor.execute("SELECT yazar_id FROM Yazar WHERE ad = ? AND soyad = ? AND ulke = ? AND cinsiyet = ?", (yazar_adi, yazar_soyadi, yazar_ulke, yazar_cinsiyet))
        yazar_result = cursor.fetchone()
    
        if not yazar_result:
            # Yazar yoksa tabloya ekle
            cursor.execute("INSERT INTO Yazar (ad, soyad, ulke, cinsiyet) VALUES (?, ?, ?, ?)", (yazar_adi, yazar_soyadi, yazar_ulke, yazar_cinsiyet))
            self.conn.commit()
    
            # Eklenen yazarın ID'sini al
            cursor.execute("SELECT yazar_id FROM Yazar WHERE ad = ? AND soyad = ? AND ulke = ? AND cinsiyet = ?", (yazar_adi, yazar_soyadi, yazar_ulke, yazar_cinsiyet))
            yazar_result = cursor.fetchone()
    
            if not yazar_result:
                messagebox.showerror("Hata", "Yazar ID bulunamadı.")
                return
    
        yazar_id = yazar_result[0]
    
        # Yayinevi Bilgilerini Al
        yayinevi_adi = self.yayinevi_var.get()
    
        if not yayinevi_adi:
            messagebox.showerror("Hata", "Lütfen yayınevi bilgilerini doldurun.")
            return
    
        # Yayınevi ekle
        cursor.execute("INSERT INTO Yayinevi (yayin_evi_adi) VALUES (?)", (yayinevi_adi,))
        self.conn.commit()
    
        # Eklenen yayınevi ID'sini al
        cursor.execute("SELECT yayin_evi_id FROM Yayinevi WHERE yayin_evi_adi = ?", (yayinevi_adi,))
        yayinevi_result = cursor.fetchone()
    
        if not yayinevi_result:
            messagebox.showerror("Hata", "Yayınevi ID bulunamadı.")
            return
    
        yayinevi_id = yayinevi_result[0]
    
        # Kategori Bilgilerini Al
        kategori_adi = self.kategori_var.get()
    
        if not kategori_adi:
            messagebox.showerror("Hata", "Lütfen kategori bilgilerini doldurun.")
            return
    
        # Kategori ekle
        cursor.execute("INSERT INTO Kategori (kategori_adi) VALUES (?)", (kategori_adi,))
        self.conn.commit()
    
        # Eklenen kategori ID'sini al
        cursor.execute("SELECT kategori_id FROM Kategori WHERE kategori_adi = ?", (kategori_adi,))
        kategori_result = cursor.fetchone()
    
        if not kategori_result:
            messagebox.showerror("Hata", "Kategori ID bulunamadı.")
            return
    
        kategori_id = kategori_result[0]
        # Kitabın var olup olmadığını kontrol et
        cursor.execute("SELECT COUNT(*) FROM Kitap WHERE ISBN = ?", (isbn,))
        kitap_count = cursor.fetchone()[0]
    
        if kitap_count > 0:
            messagebox.showwarning("Uyarı", "Bu ISBN numarasına sahip bir kitap zaten var.")
            return
    
        # Kitabı ekle
        cursor.execute("INSERT INTO Kitap (ISBN, kitap_adi, yayin_tarihi, yazar_id, yayin_evi_id, kategori_id) VALUES (?, ?, ?, ?, ?, ?)",
                       (isbn, kitap_adi, yayin_yili, yazar_id, yayinevi_id, kategori_id))
        self.conn.commit()
    
        messagebox.showinfo("Başarılı", "Yeni kitap başarıyla eklendi.")


    def yazar_ekle(self):
        yazar_adi = self.yazar_adi_var.get()
        yazar_soyadi = self.yazar_soyadi_var.get()
        yazar_ulke = self.yazar_ulke_var.get()
        yazar_cinsiyet = self.yazar_cinsiyet_var.get()

        if not yazar_adi or not yazar_soyadi or not yazar_ulke or not yazar_cinsiyet:
            messagebox.showerror("Hata", "Lütfen tüm yazar bilgilerini doldurun.")
            return

        cursor = self.conn.cursor()
        # Yazarı ekle
        cursor.execute("INSERT INTO Yazar (yazar_id, ad, soyad, ulke, cinsiyet) VALUES (?, ?, ?, ?, ?)", (yazar_id, yazar_adi, yazar_soyadi, yazar_ulke, yazar_cinsiyet))
        self.conn.commit()
        messagebox.showinfo("Başarılı", "Yeni yazar başarıyla eklendi.")
    def yayinevi_ekle(self):
        yayinevi = self.yayinevi_var.get()
    def kategori_ekle(self):
        kategori = self.kategori_var.get()
if __name__ == "__main__":
    app = KitapEkleme()
    app.mainloop()