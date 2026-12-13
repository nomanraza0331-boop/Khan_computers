from tkinter import *

def open_customer_int():
    root=Tk()
    root.title("customers entry")

    #heading
    H20=Label(root,text="Supplier entry",font=("Georgia",20,"bold"))
    H20.grid(row=0, column=0, columnspan=3)


    #Customer id
    L21=Label(root,text="Customer ID:",font=("Calisto MT", 15),justify="left",anchor="w")
    L21.grid(row=1,column=0)
    supplier_id=Entry(root,font=("Calisto MT", 15),width=15)
    supplier_id.grid(row=1,column=1,padx=10,pady=10)

    #Customer name
    L22=Label(root,text="Customer Name:",font=("Calisto MT", 15),justify="left",anchor="w")
    L22.grid(row=2,column=0)
    Customer_name=Entry(root,font=("Calisto MT", 15),width=15)
    Customer_name.grid(row=2,column=1,padx=10,pady=10)

    #Customer mobile number
    L23=Label(root,text="Customer NO:",font=("Calisto MT", 15),justify="left",anchor="w")
    L23.grid(row=3,column=0)
    Customer_no=Entry(root,font=("Calisto MT", 15),width=15)
    Customer_no.grid(row=3,column=1,padx=10,pady=10)

    #Suppliers product
    L24=Label(root,text="Product_Name:",font=("Calisto MT", 15),justify="left",anchor="w")
    L24.grid(row=4,column=0)
    order_Product=Entry(root,font=("Calisto MT", 15),width=15)
    order_Product.grid(row=4,column=1,padx=10,pady=10)
    
    #Product QYt
    L25=Label(root,text="Product QYT:",font=("Calisto MT", 15),justify="left",anchor="w")
    L25.grid(row=5,column=0)
    Product_qyt=Entry(root,font=("Calisto MT", 15),width=15)
    Product_qyt.grid(row=5,column=1,padx=10,pady=10)

    B29=Button(root,text="Submit",font=("Calisto MT", 20))
    B29.grid(row=6,column=0,columnspan=2,padx=10,pady=10)

    root.mainloop()