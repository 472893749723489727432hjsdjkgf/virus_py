from tkinter import *
from tkinter import ttk
from PIL import ImageTk,Image
import requests





tk = Tk()
img = ImageTk.PhotoImage(Image.open("img/51jkRcRdUfL._AC_UF894,1000_QL80_.jpg"))
tk.geometry("500x500")
tk.title("Bomber")
tk.iconphoto(False,img)

label = Label(text="Введите номер")
label.pack()
entry = ttk.Entry()

def get_num() ->str:
    num = entry.get()
    return num

def get_n() ->int:
    N : int = int(n.get())
    return N

entry.pack()
second_label = Label(text="Введите кол-во кругов")
second_label.pack()
n = ttk.Entry()
n.pack()

btn = ttk.Button(text="Начать атаку")
btn.pack()
l = Label()
l.pack()


tk.mainloop()