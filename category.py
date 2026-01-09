from tkinter import *
from PIL import Image, ImageTk
from tkinter import ttk,messagebox
import sqlite3

class categoryClass:
    def __init__(self, root):
        self.root = root        
        self.root.geometry("1100x500+220+130")
        self.root.title("SEED CO SEED SUPPORT SYSTEM| developed by Esther")
        self.root.config(bg="white")
        self.root.focus_force()
        ###Variables#####
        self.var_cat_id=StringVar()
        self.var_name=StringVar()


        lbl_title=Label(self.root,text="Manage Seed Category", font=("goudy old style",30),bg="green", fg="white", bd=3,relief=RIDGE).pack(side=TOP, fill=X,padx=10,pady=20)
        lbl_name=Label(self.root,text="Enter  Category Name", font=("goudy old style",30),bg="white").place(x=50,y=100)
        lbl_name=Entry(self.root,textvariable=self.var_name, font=("goudy old style",18),bg="lightyellow").place(x=50,y=170, width=300)

        lbl_add=Button(self.root,text="ADD",command=self.add, font=("goudy old style",15),bg="green",fg="white", cursor="hand2").place(x=360,y=170, width=150, height=30)
        lbl_delete=Button(self.root,text="DELETE",command=self.delete, font=("goudy old style",15),bg="RED",fg="white", cursor="hand2").place(x=520 ,y=170, width=150, height=30)
        


        Category_frame=Frame(self.root,bd=3, relief=RIDGE)
        Category_frame.place(x=700,y=100, width=380,height=100)

        scrolly=Scrollbar(Category_frame,orient=VERTICAL)
        scrollx=Scrollbar(Category_frame,orient=HORIZONTAL)
        self.CategoryTable=ttk.Treeview(Category_frame,columns=("cid","name"),yscrollcommand=scrolly.set,xscrollcommand=scrollx.set)
        scrollx.pack(side=BOTTOM, fill=X)
        scrolly.pack(side=RIGHT, fill=Y)
        scrollx.config(command=self.CategoryTable.xview)
        scrolly.config(command=self.CategoryTable.yview)
          
        self.CategoryTable.heading("cid",text="Category_id")
        self.CategoryTable.heading("name",text="Name")              
        self.CategoryTable["show"]="headings"

        self.CategoryTable.column("cid",width=90)
        self.CategoryTable.column("name",width=100)
                
        self.CategoryTable.pack(fill=BOTH,expand=1)
        self.CategoryTable.bind("<ButtonRelease-1>", self.get_data)

        self.img1=Image.open("images/operation.png")
        self.img1=self.img1.resize((500,250), Image.ANTIALIAS)
        self.img1=ImageTk.PhotoImage(self.img1)
        self.IbI_img1=Label(self.root,image=self.img1,bd=2,relief=RAISED)
        self.IbI_img1.place(x=50, y=220)

        self.img2=Image.open("images/operation2.png")
        self.img2=self.img2.resize((500,250), Image.ANTIALIAS)
        self.img2=ImageTk.PhotoImage(self.img2)
        self.IbI_img2=Label(self.root,image=self.img2,bd=2,relief=RAISED)
        self.IbI_img2.place(x=580, y=220)

        self.show(  )

    def add(self):    
        con=sqlite3.connect(database=r'seed.db')
        cur=con.cursor()
        try:
            if self.var_name.get()=="":
                messagebox.showerror("Error", "Category Name Must be required",parent=self.root)
            else:
                cur.execute("Select * from category where name=?", (self.var_name.get(),))
                row=cur.fetchone()
                if row!=None:
                    messagebox.showerror("Error", "Category already exists, try a different one", parent=self.root)
                else:
                    cur.execute("Insert into category (name)values(?)",(self.var_name.get(),))               
                         
                       
                                   
                       
                    

                    con.commit()
                    messagebox.showinfo("success", "Category Added successfully", parent=self.root)
                    self.show()
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)
    def show(self):
        con=sqlite3.connect(database=r'seed.db')
        cur=con.cursor()
        try:
            cur.execute("select * from category")
            rows=cur.fetchall()
            self.CategoryTable.delete(*self.CategoryTable.get_children())
            for row in rows:
                self.CategoryTable.insert('', END, values=row)


        except Exception as ex:
            messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)  
    def get_data(self,ev):
        f=self.CategoryTable.focus()
        content=(self.CategoryTable.item(f))
        row=content['values']
         #print(row)
        self.var_cat_id.set(row[0])
        self.var_name.set(row[1])      

    def delete(self):
            con=sqlite3.connect(database=r'seed.db')
            cur=con.cursor()
            try:
               if self.var_cat_id.get()=="":
                  messagebox.showerror("Error", "please select or enter category name ",parent=self.root)
               else:
                  cur.execute("Select * from category where cid=?", (self.var_cat_id.get(),))
                  row=cur.fetchone()
                  if row==None:
                    messagebox.showerror("Error", "Error  please try again", parent=self.root)
                  else:
                    op=messagebox.askyesno("Confirm", "Do you really want to delete?", parent=self.root)
                    if op==True:
                       cur.execute("delete from category where cid=?", (self.var_cat_id.get(),))
                       con.commit()
                       messagebox.showinfo("Delete", "Category deleted successfully", parent=self.root)
                       self.show()
                       self.var_cat_id.set("")
                       self.var_name.set("")
            except Exception as ex:
               messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)   
        
       


if __name__=="__main__":
    root = Tk()
    obj = categoryClass(root)
    root.mainloop()
   
