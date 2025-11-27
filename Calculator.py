def startt (a,b,c):
    if a == "+":
        return int(b) + int(c)
    elif a == "-":
        return int(b) - int(c)
    elif a == "*":
        return int(b) * int(c)
    elif a == "/":
        return int(b) / int(c)
from tkinter import *
# اضافه کردن ماژول 
window=Tk()
window.configure(background="white")
window.geometry('300x300')

#فانکشن مسئول نوشتن متن در تکست باکس با کلیک روی دکمه های عددی
def set_text(a):
    opera.insert(END,a)

# فانکشن مسئول پاک کردن تاریخچه
def clearing():
    opera.delete(0,END)
    labl.configure(text="")
    lab0.configure(text="")
    lab2.configure(text="")


# فانکشن مسئول تشخیص اپراتور
def oprr(a):
    if a == "multi":
        #   اضافه کردن عدد اول بعد از مشخص شدن اپراتور
        lab0.configure(text=opera.get())
        # اضافه کردن اپراتور به لیبل
        labl.configure(text="*")
        # پاک کردن متن تکست باکس بعد از برداشتن اعداد اول
        opera.delete(0,END)
    elif a == "sum":
        lab0.configure(text=opera.get())
        labl.configure(text="+")
        opera.delete(0,END)
    elif a == "minus":
        lab0.configure(text=opera.get())
        labl.configure(text="-")
        opera.delete(0,END)
    elif a == "divide":
        lab0.configure(text=opera.get())
        labl.configure(text="/")
        opera.delete(0,END)
# فانکشن مسئول عملکرد
def eq():
   # تخصیص عدد اول به متغییر از لیبل 0
   op = labl['text']
   # تخصیص  اپراتور به متغییر از لیبل 1
   v1 = lab0['text']
   # دریافت عدد دوم از تکست باکس جهت جاگذاری در لیبل 
   v2 = opera.get()
   # ارسال داده به ماژول جهت انجام و دریافت جواب
   result = calcmdl.startt(op,v1,v2)
   # پاک کردن محتویات تکست باکس
   opera.delete(0,END)
   # اختصاص جواب دریافت شده از ماژول به تکست باکس
   opera.insert(0,result)
    #   اضافه کردن عدد دوم  جهت خوانایی بهتر 
   lab2.configure(text = v2)
   
# با زدن دکمه های اپراتور - مقدار به فانکشن تشخیص اپراتور ارسال می گردد
multi=Button(window,text="x",fg="red",command=lambda:oprr("multi"),bg="Silver",width=5,height=2)
multi.place(x=200,y=80)
sum1=Button(window,text="+",command=lambda:oprr("sum"),fg="red",bg="Silver",width=5,height=2)
sum1.place(x=200,y=130)
mines=Button(window,text="-",fg="red",command=lambda:oprr("minus"),bg="Silver",width=5,height=2)
mines.place(x=200,y=180)
divide=Button(window,text="/",fg="red",command=lambda:oprr("divide"),bg="Silver",width=5,height=2)
divide.place(x=200,y=230)
equal=Button(window,text="=",command=lambda:eq(),fg="red",bg="Silver",width=5,height=2)
equal.place(x=150,y=230)
clear=Button(window,text="C",fg="red",command=lambda:clearing(),bg="Silver",width=5,height=2)
clear.place(x=50,y=230)   
# لیبل های زیر برای خوانایی و نگهداشت داده استفاده می شود    
lab0=Label(window,text="",fg="blue",font=("Aria",13))
lab0.place(x=50,y=10)
labl=Label(window,text="",fg="red",font=("Aria",13),background="white")
labl.place(x=100,y=10)
lab2=Label(window,text="",fg="blue",font=("Aria",13),background="white")
lab2.place(x=150,y=10)

# تکست باکس اصلی 
opera=Entry(window,text="go",bg="white",width=20,font=(45))
opera.place(x=50,y=45)
# دکمه های اعداد که توسط فانکشن مسئول نوشتن اعداد کار می کنند
one=Button(window,text="1",fg="red",command=lambda:set_text("1"),bg="Silver",width=5,height=2)
one.place(x=50,y=80)
two=Button(window,text="2",fg="red",command=lambda:set_text("2"),bg="Silver",width=5,height=2)
two.place(x=100,y=80)
three=Button(window,text="3",command=lambda:set_text("3"),fg="red",bg="Silver",width=5,height=2)
three.place(x=150,y=80)
four=Button(window,text="4",fg="red",command=lambda:set_text("4"),bg="Silver",width=5,height=2)
four.place(x=50,y=130)
five=Button(window,text="5",fg="red",command=lambda:set_text("5"),bg="Silver",width=5,height=2)
five.place(x=100,y=130)
six=Button(window,text="6",fg="red",command=lambda:set_text("6"),bg="Silver",width=5,height=2)
six.place(x=150,y=130)
seven=Button(window,text="7",fg="red",command=lambda:set_text("7"),bg="Silver",width=5,height=2)
seven.place(x=50,y=180)
eight=Button(window,text="8",fg="red",command=lambda:set_text("8"),bg="Silver",width=5,height=2)
eight.place(x=100,y=180)
nine=Button(window,text="9",fg="red",command=lambda:set_text("9"),bg="Silver",width=5,height=2)
nine.place(x=150,y=180)
zero=Button(window,text="0",fg="red",command=lambda:set_text("0"),bg="Silver",width=5,height=2)
zero.place(x=100,y=230)


window.mainloop()
