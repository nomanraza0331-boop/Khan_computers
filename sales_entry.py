from tkinter import *

def open_sales_entry():
    root=Tk()
    root.title("Sales entry")

     #heading
    H51=Label(root,text="Purchase entry",font=("Georgia",20,"bold"))
    H51.grid(row=0, column=0, columnspan=3)


    #Product id
    L52=Label(root,text="Product ID:",font=("Calisto MT", 15),justify="left",anchor="w")
    L52.grid(row=1,column=0)
    Product_id=Entry(root,font=("Calisto MT", 15),width=15)
    Product_id.grid(row=1,column=1,padx=10,pady=10)

    #Product name
    L53=Label(root,text="Product Name:",font=("Calisto MT", 15),justify="left",anchor="w")
    L53.grid(row=2,column=0)
    Product_name=Entry(root,font=("Calisto MT", 15),width=15)
    Product_name.grid(row=2,column=1,padx=10,pady=10)
    