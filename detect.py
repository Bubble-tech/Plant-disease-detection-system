
from tkinter import *
from PIL import Image, ImageTk
from tkinter import filedialog
import tkinter as tk
import subprocess
from detecto.utils import read_image
from detecto.core import DataLoader, Model, Dataset
from detecto.visualize import show_labeled_image
import pyttsx3
import numpy as np
import torch
import torchvision.transforms as transforms
from trial import  WebcamAppClass

class detectClass:
    def __init__(self, root):
        self.root = root      
     
        canvas = Canvas(root, width=400, height=400)
        canvas.pack()
        root.geometry("1000x500+0+0")
        root.title("SEED CO SEED SUPPORT SYSTEM| developed by Esther")
        root.config(bg="white")
        root.focus_force()

 
        def open_image():
            filepath = filedialog.askopenfilename()
            if filepath:
              img = Image.open(filepath)
              img.thumbnail((600, 600))
              img_tk = ImageTk.PhotoImage(img)
              canvas.image = img_tk
              canvas.create_image(0,0, anchor="nw", image=img_tk)
              canvas.Image = img
              print("Am esther")
        
              engine = pyttsx3.init()
              labels = ['common rust', 'healthy maize']
              pred_images_dir="test/"
              image = "image.jpg"
              image = read_image(filepath)
              model = Model.load("detector.pt", labels)
              label, box, score = model.predict(image)
              show_labeled_image(image, box[0],label[0])

            if score[0] > 0.4:
               score = score*100
               engine.say("i have just detedcted"+str(label[0])+"  with an accuracy of "+str(score[0])+" percent, be on guard")
               print(label, score)
            else:
               engine.say("i suppose all is ok")
               engine.runAndWait()
               show_labeled_image(image, box[0],label[0])



           

    



        title=Label(root, text="DETECT INFECTED SEED",compound=LEFT, font=("times new roman", 15, "bold",),bg="green", fg="white", anchor="w", padx=20).place(x=0,y=0, relwidth=1, height=70)
        
        btn_add=Button(root,text="browse Image",command=open_image, font=("goudy old style",15),bg="green",fg="white", cursor="hand2").place(x=180, y=370,width=110,height=35)
        btn_update=Button(root,text="Browse Video", font=("goudy old style",15),bg="brown",fg="white", cursor="hand2").place(x=300, y=370,width=110,height=35)
        
        btn_clear=Button(root,text=" Train Dataset",command=self.trial, font=("goudy old style",15),bg="blue",fg="white", cursor="hand2").place(x=540, y=370,width=110,height=35)
        btn_delete=Button(root,text="Exit",font=("goudy old style",15),bg="red",fg="white", cursor="hand2").place(x=420, y=370,width=110,height=35)

    def trial(self):
        self.new_win=Toplevel(self.root)
        self.new_obj= WebcamAppClass(self.new_win)          

if __name__=="__main__":
     root = Tk()
     obj = detectClass(root)
     root.mainloop()
