from tkinter import *
from PIL import ImageTk,Image
from tkinter import messagebox
import pyodbc
import pymysql
import pypyodbc as odbc
from KitapEkle import *
from KitapSil import *
from UyeSil import *
from PersonelBilgileriGuncelle import *


class PersonelIslemleri(Tk):
    def __init__(self):
        super().__init__()

        self.title("Personel İşlemleri")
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

        self.headingFrame1 = Frame(self, bg="#B6BBC4", bd=5)
        self.headingFrame1.place(relx=0.1, rely=0.1, relwidth=0.8, relheight=0.18)

        self.headingLabel = Label(self.headingFrame1, text="Yapmak İstediğiniz İşlemi Seçiniz", bg='#F0ECE5', fg='#161A30', font=('Libre Baskerville',20, 'bold'))
        self.headingLabel.place(relx=0, rely=0, relwidth=1, relheight=1)

        self.btn4 = Button(self, text="Kitap Ekle", bg='#F0ECE5', fg='#161A30', font=('Libre Baskerville',20), command=KitapEkleme)
        self.btn4.place(relx=0.28, rely=0.30, relwidth=0.45, relheight=0.1)
            
        self.btn5 = Button(self, text="Kitap Sil", bg='#F0ECE5', fg='#161A30', font=('Libre Baskerville',20), command=KitapSil)
        self.btn5.place(relx=0.28, rely=0.43, relwidth=0.45, relheight=0.1)
    
        self.btn6 = Button(self, text="Üye Sil", bg='#F0ECE5', fg='#161A30', font=('Libre Baskerville',20), command=UyeSil)
        self.btn6.place(relx=0.28, rely=0.56, relwidth=0.45, relheight=0.1)
        
        self.btn7 = Button(self, text="Personel Bilgilerimi Güncelle", bg='#F0ECE5', fg='#161A30', font=('Libre Baskerville',20), command=PersonelGuncelleme)
        self.btn7.place(relx=0.28, rely=0.69, relwidth=0.45, relheight=0.1)

if __name__ == "__main__":
    app = PersonelIslemleri()
    app.mainloop()