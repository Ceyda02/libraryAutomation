from tkinter import *
from tkinter import messagebox
from OduncAlma import *
from IadeEtme import *
from UyeBilgileriGuncelle import *

class UyeIslemleri(Toplevel):
    def __init__(self, parent, uye_id):
        super().__init__(parent)
        
        
        self.parent = parent
        self.uye_id = uye_id

        self.title("Üye İşlemleri")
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

        self.headingLabel = Label(self.headingFrame1, text="Yapmak İstediğiniz İşlemi Seçiniz", bg='#F0ECE5', fg='#161A30', font=('Libre Baskerville', 20, 'bold'))
        self.headingLabel.place(relx=0, rely=0, relwidth=1, relheight=1)

        self.btn4 = Button(self, text="Ödünç Alma", bg='#F0ECE5', fg='#161A30', font=('Libre Baskerville', 20), command=self.open_odunc_alma)
        self.btn4.place(relx=0.28, rely=0.35, relwidth=0.45, relheight=0.1)

        self.btn5 = Button(self, text="İade Etme", bg='#F0ECE5', fg='#161A30', font=('Libre Baskerville', 20), command=self.open_iade_etme)
        self.btn5.place(relx=0.28, rely=0.48, relwidth=0.45, relheight=0.1)

        self.btn6 = Button(self, text="Üye Bilgilerimi Güncelle", bg='#F0ECE5', fg='#161A30', font=('Libre Baskerville', 20), command=UyeGuncelleme)
        self.btn6.place(relx=0.28, rely=0.61, relwidth=0.45, relheight=0.1)

    def open_odunc_alma(self):
        odunc_alma = OduncAlma(self, self.uye_id)
        odunc_alma.mainloop()

    def open_iade_etme(self):
        iade_etme = IadeEtme(self, self.uye_id)
        iade_etme.mainloop()
        


            
if __name__ == "__main__":
    uye_id = self.uye_id
    app = UyeIslemleri(None, uye_id)
    app.mainloop()
        



