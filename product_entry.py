from tkinter import *

def open_product_int():
    root=Tk()
    root.title("All products")
    
    #heading
    H30=Label(root,text="Products",font=("Georgia",20,"bold"))
    H30.grid(row=0, column=0, columnspan=3)

    #Product id
    L31=Label(root,text="Product ID:",font=("Calisto MT", 15),justify="left",anchor="w")
    L31.grid(row=1,column=0)
    Product_id=Entry(root,font=("Calisto MT", 15),width=15)
    Product_id.grid(row=1,column=1,padx=10,pady=10)
    
    #Product name
    L32=Label(root,text="Product Name:",font=("Calisto MT", 15),justify="left",anchor="w")
    L32.grid(row=2,column=0)
    Product_name=Entry(root,font=("Calisto MT", 15),width=15)
    Product_name.grid(row=2,column=1,padx=10,pady=10)

    #product price 
    L33=Label(root,text="Product Price:",font=("Calisto MT", 15),justify="left",anchor="w")
    L33.grid(row=3,column=0)
    Product_Price=Entry(root,font=("Calisto MT", 15),width=15)
    Product_Price.grid(row=3,column=1,padx=10,pady=10)

    #Product Category
    L34=Label(root,text="Product category:",font=("Calisto MT", 15),justify="left",anchor="w")
    L34.grid(row=4,column=0)
    Product_category=Entry(root,font=("Calisto MT", 15),width=15)
    Product_category.grid(row=4,column=1,padx=10,pady=10)

    B39=Button(root,text="Submit",font=("Calisto MT", 20))
    B39.grid(row=6,column=0,columnspan=2,padx=10,pady=10)
    
    root.mainloop()

