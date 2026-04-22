from tkinter import *

win=Tk()

win.geometry('500x300')
bt1=Button(win,text='파이선 종료',bg='white',fg='red',relief='raised',command=quit)
bt2=Button(win,text='* 나가기 *',bg='yellow',relief='sunken',borderwidth=3,command=quit)

bt1.pack(padx=10,pady=10)
bt2.pack()

win.mainloop()
