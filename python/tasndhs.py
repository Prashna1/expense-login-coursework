from tkinter import *
root=Tk()
root.title("Login")
root.iconbitmap('prashna.ico')
root .geometry("300x400")
root.resizable(0,0)
ent=Entry()
ent.place(x=30,y=30)
def login():
    roots=Toplevel()
    lbl=Label(roots,text=ent.get())
    lbl.place(x=50,y=90)
btn=Button(text='submit',command=login)
btn.place(x=30,y=60)
lbl=Label(text='Waiting for user input...')
lbl.place(x=50,y=90)
step2=step1.resize((300,400))
step3=imagejk
mainloop()
