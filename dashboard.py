from tkinter import *
from PIL import Image, ImageTk
from supplier import supplierClass
from users import usersClass
from category import categoryClass
from treatment import treatmentClass
from report import reportClass
import os
import time
from detect import detectClass
import pandas as pd
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
import numpy as np
import sqlite3
from tkinter import messagebox

class SMS:
    def __init__(self, root):
        self.root = root        
        self.root.geometry("1350x700+0+0")
        self.root.title("SEED CO SEED SUPPORT SYSTEM| developed by Esther")
        self.root.config(bg="white")
        

        self.icon_title=PhotoImage(file="images/seed.png")
        title=Label(self.root, text="Seed disease support system",image=self.icon_title,compound=LEFT, font=("times new roman", 40, "bold",),bg="green", fg="white", anchor="w", padx=20).place(x=0,y=0, relwidth=1, height=70)

        btn_logout=Button(self.root, text="Logout", command=self.logout,font=("times new roman", 15,"bold"),bg="white", cursor="hand2").place(x=1150,y=10,height=50, width=150)
        self.lbl_clock=Label(self.root, text="Welcome to Seed disease support system\t\t Date: DD-MM-YYYY\t\t Time:HH:MM:SS", font=("times new roman", 15,),bg="green", fg="white")
        self.lbl_clock.place(x=0,y=70, relwidth=1, height=30)  
        #===Left menu==
        self.MenuLogo=Image.open("images/23.png")
        self.MenuLogo=self.MenuLogo.resize((100,100),Image.ANTIALIAS)
        self.MenuLogo=ImageTk.PhotoImage(self.MenuLogo)


        LeftMenu=Frame(self.root, bd=2,relief=RIDGE,bg="white")
        LeftMenu.place(x=0,y=100,width=200,height=675)

        lbl_menuLogo=Label(LeftMenu,image=self.MenuLogo)
        lbl_menuLogo.pack(side= TOP,fill=X)
        self.icon_side=PhotoImage(file="images/icon1.png")
        lbl_menu=Label(LeftMenu, text="Dashboard", font=("times new roman", 20,"bold"),bg="green",fg="white").pack(side=TOP,fill=X)
        btn_users=Button(LeftMenu, text="User",command=self.users,image=self.icon_side,compound=LEFT,padx=5,anchor="w", font=("times new roman", 20,"bold"),bg="white",bd=2, cursor="hand2", fg="black").pack(side=TOP,fill=X)
        btn_supplier=Button(LeftMenu, text="Disease",command=self.supplier,image=self.icon_side,compound=LEFT,padx=5,anchor="w", font=("times new roman", 20,"bold"),bg="white",bd=2, cursor="hand2", fg="black").pack(side=TOP,fill=X)
        btn_category=Button(LeftMenu, text="Category",command=self.category,image=self.icon_side,compound=LEFT,padx=5,anchor="w", font=("times new roman", 20,"bold"),bg="white",bd=2, cursor="hand2", fg="black").pack(side=TOP,fill=X)
        btn_treatment=Button(LeftMenu, text="Treatment", command=self.treatment,image=self.icon_side,compound=LEFT,padx=5,anchor="w", font=("times new roman", 20,"bold"),bg="white",bd=2, cursor="hand2", fg="black").pack(side=TOP,fill=X)
        btn_sales=Button(LeftMenu, text="Report",command=self.report,image=self.icon_side,compound=LEFT,padx=5,anchor="w", font=("times new roman", 20,"bold"),bg="white",bd=2, cursor="hand2", fg="black").pack(side=TOP,fill=X)
        btn_Detect=Button(LeftMenu, text="Detect",command=self.detect,image=self.icon_side,compound=LEFT,padx=5,anchor="w", font=("times new roman", 20,"bold"),bg="white",bd=2, cursor="hand2", fg="black").pack(side=TOP,fill=X)
        btn_exit=Button(LeftMenu, text="Exit",image=self.icon_side,compound=LEFT,padx=5,anchor="w",font=("times new roman", 20,"bold"),bg="white",bd=2, cursor="hand2", fg="black").pack(side=TOP,fill=X)
        btn_Gallery=Button(LeftMenu, text="Gallery",image=self.icon_side,compound=LEFT,padx=5,anchor="w", font=("times new roman", 20,"bold"),bg="white",bd=2, cursor="hand2", fg="black").pack(side=TOP,fill=X)

        self.lbl_users= Label(self.root,text="Total Users\n[0]",bd=5,relief=RIDGE,bg="#33bbf9", fg="white", font=("goudy old style", 20,"bold"))
        self.lbl_users.place(x=300, y=120, height=150, width=300)

        self.lbl_disease= Label(self.root,text="Total Disease\n[0]",bd=5,relief=RIDGE,bg="light green", fg="white", font=("goudy old style", 20,"bold"))
        self.lbl_disease.place(x=650, y=120, height=150, width=300)

        self.lbl_category= Label(self.root,text="Total Category\n[0]",bd=5,relief=RIDGE,bg="black", fg="white", font=("goudy old style", 20,"bold"))
        self.lbl_category.place(x=1000, y=120, height=150, width=300)

        self.lbl_treatment= Label(self.root,text="Total Treatments\n[0]",bd=5,relief=RIDGE,bg="orange", fg="white", font=("goudy old style", 20,"bold"))
        self.lbl_treatment.place(x=300, y=300, height=150, width=300)

        self.lbl_report= Label(self.root,text="Total Report\n[0]",bd=5,relief=RIDGE,bg="purple", fg="white", font=("goudy old style", 20,"bold"))
        self.lbl_report.place(x=650, y=300, height=150, width=300)



        lbl_footer=Label(self.root,text="Seedco Seed disease support system\n Starts with the right seed", font=("times new roman", 15,),bg="green", fg="white").pack(side=BOTTOM, fill=X)
        self.update_content()
        
    def users(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=usersClass(self.new_win)

    def supplier(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=supplierClass(self.new_win)

    def category(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=categoryClass(self.new_win)

    def treatment(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=treatmentClass(self.new_win)    

    def report(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=reportClass(self.new_win)  

    def detect(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=detectClass(self.new_win)    

   
        
    def update_content(self):
        con=sqlite3.connect(database=r'seed.db')
        cur=con.cursor()
        try:
            cur.execute("select * from treatment")
            treatment=cur.fetchall()
            self.lbl_treatment.config(text=f'Total Treatment\n[{str(len(treatment))}]')

            cur.execute("select * from pathologist")
            pathologist=cur.fetchall()
            self.lbl_disease.config(text=f'Total Disease\n[{str(len(pathologist))}]')
 
            cur.execute("select * from category")
            catergory=cur.fetchall()
            self.lbl_category.config(text=f'Total Category\n[{str(len(catergory))}]')

            cur.execute("select * from users")
            users=cur.fetchall()
            self.lbl_users.config(text=f'Total Users\n[{str(len(users))}]')


            report=len(os.listdir('report'))
            self.lbl_report.config(text=f'Total Report [{str(report)}]')
            time_=time.strftime("%H:%M:%S")
            date_=time.strftime("%d-%m-%Y")
            self.lbl_clock.config(text=f"Welcome to Seed disease support system\t\t Date:{str(date_)}\t\t Time:{str(time_)}")
            self.lbl_clock.after(200,self.update_content)


        except Exception as ex:
               messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)        

    def logout(self):
        self.root.destroy()
        os.system("python login.py")           
    
    
    















if __name__=="__main__":
     root = Tk()
     obj = SMS(root)
     plt.show()
     root.mainloop()
   