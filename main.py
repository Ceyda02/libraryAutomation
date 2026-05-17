from tkinter import *
from PIL import ImageTk, Image
import pypyodbc as odbc
import pyodbc
import pymysql
from tkinter import messagebox
from PersonlGiris import *
from UyeGirisi import *
from UyeOl import *

#SQL' e bağlanma işlemi
DRIVER_NAME = 'SQL SERVER'
SERVER_NAME = 'LAPTOP-622AHOK7\SQLEXPRESS'
DATABASE_NAME = 'Kütüphane'

connection_string = f"""
    DRIVER={{{DRIVER_NAME}}};
    SERVER={SERVER_NAME};
    DATABASE={DATABASE_NAME};
    Trust_Connection=yes;
"""
conn = odbc.connect(connection_string)

# Ana pencere oluşturma
root = Tk()
root.title("Kütüphane")
root.minsize(width=400, height=400)
root.geometry("600x500")

# Arka plan tasarımı
Canvas1 = Canvas(root)
Canvas1.config(bg="#31304D", width=600, height=500)
Canvas1.pack(expand=True, fill=BOTH)

# Başlık çerçevesi
headingFrame1 = Frame(root, bg="#B6BBC4", bd=5)
headingFrame1.place(relx=0.1, rely=0.1, relwidth=0.8, relheight=0.18)

# Başlık etiketi
headingLabel = Label(headingFrame1, text="KÜTÜPHANE SİSTEMİNE HOŞ GELDİNİZ!",
                    bg='#F0ECE5', fg='#161A30', font=('Libre Baskerville', 20, 'bold'))
headingLabel.place(relx=0, rely=0, relwidth=1, relheight=1)

# Butonlar
btn1 = Button(root, text="Üye Girişi", bg='#F0ECE5', fg='#161A30', font=('Libre Baskerville', 20), command=UyeGirisi)
btn1.place(relx=0.28, rely=0.4, relwidth=0.45, relheight=0.1)

btn2 = Button(root, text="Personel Girişi", bg='#F0ECE5', fg='#161A30', font=('Libre Baskerville', 20), command=PersonelGiris)
btn2.place(relx=0.28, rely=0.55, relwidth=0.45, relheight=0.1)

btn3 = Button(root, text="Üye ol", bg='#F0ECE5', fg='#161A30', font=('Libre Baskerville', 20), command=UyeOl)
btn3.place(relx=0.28, rely=0.69, relwidth=0.45, relheight=0.1)

root.mainloop()
