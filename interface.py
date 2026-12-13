from tkinter import *
from tkinter import  ttk,messagebox
from Supplier_entry import *
from customer_entry import *
from product_entry import *
from purchase_entry import *
root=Tk()
root.title("Khan_computers")
#=========================FUNCTIONS====================
def display_supp_entry():
    open_supp_entry()

def display_cust_entry():
    open_customer_int()

def display_products():
    open_product_int()

def display_purch_entry():
    open_purchase_entry()

#=======================================================
#Heading
H1=Label(root,text="Khan_computers",font=("Georgia",20,"bold"))
H1.grid(row=0, column=0, columnspan=3)

# BOTTONS

#Supplier Entry
B1=Button(root,text="Supplier Entry",font=("Calisto MT", 15),command=display_supp_entry)
B1.grid(row=1,column=0,padx=10,pady=10)

#Customer Entry
B2=Button(root,text="Customer Entry",font=("Calisto MT", 15),command=display_cust_entry)
B2.grid(row=1,column=1,padx=10,pady=10)

#Product Entry
B3=Button(root,text="Product Entry",font=("Calisto MT", 15),command=display_products)
B3.grid(row=2,column=0,padx=10,pady=10)

#Purchase Entry
B4=Button(root,text="Purchase Entry",font=("Calisto MT", 15),command=display_purch_entry)
B4.grid(row=2,column=1,padx=10,pady=10)

#sales Entry
B5=Button(root,text="Sales Entry",font=("Calisto MT", 15))
B5.grid(row=3,column=0,padx=10,pady=10)

#Purchase Order
B6=Button(root,text="Purchase Order",font=("Calisto MT", 15))
B6.grid(row=3,column=1,padx=10,pady=10)

#Sales Order
B7=Button(root,text="Sales Order",font=("Calisto MT", 15))
B7.grid(row=4,column=0,padx=10,pady=10)

#Stock Summary
B8=Button(root,text="Stock summary",font=("Calisto MT", 15))
B8.grid(row=4,column=1,padx=10,pady=10)

#List of suppliers
B9=Button(root,text="List of supplier",font=("Calisto MT", 15))
B9.grid(row=5,column=0,padx=10,pady=10)

#list of customers
B10=Button(root,text="List of customers ",font=("Calisto MT", 15))
B10.grid(row=5,column=1,padx=10,pady=10)

#List of product
B11=Button(root,text="List of products",font=("Calisto MT", 15))
B11.grid(row=6,column=0,padx=10,pady=10)

#Exit button
B12=Button(root,text="EXIT",font=("Calisto MT", 15))
B12.grid(row=7,column=0,columnspan=2,padx=10,pady=10)

root.mainloop()

