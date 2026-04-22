from tkinter import *
#선택한 캐릭터 뭔지 상기해주는 라벨 하나 생성 (함수1)
def myFunc1():
    if var.get()==1:
        label.config(text='라이언 선택',bg='white',fg='indigo')
    elif var.get()==2:
        label.config(text='무지 선택',bg='white',fg='indigo')
    else:
        label.config(text='어피치 선택',bg='white',fg='indigo')

#선택한 캐릭터의 사진을 띄워주는 label.Image 하나 생성
def myFunc2():
    if var.get()==1:
        labelImage.config(image=photo1)
    elif var.get()==2:
        labelImage.config(image=photo2)
    else:
        labelImage.config(image=photo3)

#윈도우 하나 생성 (이름은 프렌즈 투표하기)
window=Tk()
window.geometry('400x400')
window.title('프렌즈 투표하기')

#상단에 좋아하는 프렌즈 투표하는 프로그램임을 보여주기
labelText=Label(window,text='좋아하는 프렌즈 투표하기',fg='blue',font=('Arial',15))

#사용자가 뭘 선택할지 모르므로 value 값을 정수 변수로 저장할 IntVar() 함수를 설정해야한다.
var=IntVar()

#라디오버튼 3개 (투표 받는 방식 /캐릭터 3개 모두 나타내주기)
rb1=Radiobutton(window,text='라이언',variable=var,value=1,command=myFunc1)
rb2=Radiobutton(window,text='무지',variable=var,value=2,command=myFunc1)
rb3=Radiobutton(window,text='어피치',variable=var,value=3,command=myFunc1)
#사진보기 (프로그램 코드와 같은 곳에 저장되어야함> 사진을 보여줄것임)
buttonOk=Button(window,text='사진보기',command=myFunc2)
#사진의 파일명을 적어놔서 불러올 수 있도록 한다
photo1=PhotoImage(file='ryan.png')
photo2=PhotoImage(file='muji.png')
photo3=PhotoImage(file='apeach.png')
#myFunc1의 label 설정
label=Label(window,text='')
#myFunc2의 labelImage 설정
labelImage=Label(window,width=200,height=200,bg='white',image=None)
#pack()으로 윈도우에 나타내기
labelText.pack(padx=5,pady=5)
rb1.pack(padx=5,pady=5)
rb2.pack(padx=5,pady=5)
rb3.pack(padx=5,pady=5)
label.pack(padx=5,pady=5)
buttonOk.pack(padx=5,pady=5)
labelImage.pack(padx=5,pady=5)
window.mainloop()
