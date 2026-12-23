from tkinter import *
from tkinter import ttk

def open_sales_data():
    sales_data=Tk()
    sales_data.title("products record list")

   # heading
    H61=Label(sales_data,text="products records",font=("Calisto MT", 15))
    H61.grid(row=0,column=0,columnspan=2,padx=10,pady=10)

    #treeview declaration
    mycols=["sales_id","product_id","customer_id","sales_QYT","sales_date"]
    tree1=ttk.Treeview(sales_data,columns=mycols,show="headings",height=5)

    #create colunms
    tree1.column("sales_id",anchor=CENTER,width=100)
    tree1.column("product_id",anchor=CENTER,width=150)
    tree1.column("customer_id",anchor=CENTER,width=100)
    tree1.column("sales_QYT",anchor=CENTER,width=120)
    tree1.column("sales_date",anchor=CENTER,width=100)

    #create colunms heading
    tree1.heading("sales_id",text="sales_id")
    tree1.heading("product_id",text="product_id")
    tree1.heading("customer_id",text="customer_id")
    tree1.heading("sales_QYT",text="sales_QYT")
    tree1.heading("sales_date",text="sales_date")
    
    tree1.grid(row=1,column=0,padx=15,pady=15)

    B75=Button(sales_data,text="EXIT",font=("Calisto MT", 15),padx=30,command=sales_data.destroy)
    B75.grid(row=2,column=0,padx=25,pady=5)

    sales_data.mainloop()

