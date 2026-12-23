from tkinter import *

def open_sales_entry():
    root=Tk()
    root.title("Sales entry")

     #heading
    H51=Label(root,text="Purchase entry",font=("Georgia",20,"bold"))
    H51.grid(row=0, column=0, columnspan=3)

    #sales id
    L52=Label(root,text="Sales ID:",font=("Calisto MT", 15),justify="left",anchor="w")
    L52.grid(row=1,column=0)
    sales_id=Entry(root,font=("Calisto MT", 15),width=15)
    sales_id.grid(row=1,column=1,padx=10,pady=10)

    #Product id
    L53=Label(root,text="Product ID:",font=("Calisto MT", 15),justify="left",anchor="w")
    L53.grid(row=2,column=0)
    Product_id=Entry(root,font=("Calisto MT", 15),width=15)
    Product_id.grid(row=2,column=1,padx=10,pady=10)

    #Customer id
    L54=Label(root,text="customer id:",font=("Calisto MT", 15),justify="left",anchor="w")
    L54.grid(row=3,column=0)
    customer_id=Entry(root,font=("Calisto MT", 15),width=15)
    customer_id.grid(row=3,column=1,padx=10,pady=10)

    #Sales QYT
    L53=Label(root,text="Sales QYT:",font=("Calisto MT", 15),justify="left",anchor="w")
    L53.grid(row=4,column=0)
    sales_qyt=Entry(root,font=("Calisto MT", 15),width=15)
    sales_qyt.grid(row=4,column=1,padx=10,pady=10)


    #Sales date
    L54=Label(root,text="Sales date:",font=("Calisto MT", 15),justify="left",anchor="w")
    L54.grid(row=5,column=0)
    sales_date=Entry(root,font=("Calisto MT", 15),width=15)
    sales_date.grid(row=5,column=1,padx=10,pady=10)

    root.mainloop()
    