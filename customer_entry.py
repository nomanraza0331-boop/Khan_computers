from tkinter import *
from tkinter import messagebox
from db_script import conn

def open_customer_int():
    root=Tk()
    root.title("Customers entry")

    def sumbit_customers():
        c_id = customer_id.get().strip()
        c_name = Customer_name.get().strip()
        ph_no = Customer_no.get().strip()
        city = City.get().strip()

        if len(c_id)==0 or len(c_name)==0 or len(ph_no)==0 or (city)==0:
            messagebox.showwarning("ERROR","FILL THE ALL FILED ARE COMPURSARY")
            return
    
        else:
            cursor = conn.cursor()
            q = """
                INSERT INTO Customer(c_id,c_name,ph_no,city)
                VALUES (%s, %s, %s, %s)
                """
                    
            cr = (c_id,c_name,ph_no,city)
            cursor.execute(q,cr)
            conn.commit()
                    
            c= '''SELECT * from Customer '''
            cursor.execute(c)
            for x in cursor.fetchall():
                print(x)
                    
            customer_id.delete(0,END)  
            Customer_name.delete(0,END)
            Customer_no.delete(0,END)
            City.delete(0,END)

    #heading
    H20=Label(root,text="Supplier entry",font=("Georgia",20,"bold"))
    H20.grid(row=0, column=0, columnspan=3)


    #Customer id
    L21=Label(root,text="Customer ID:",font=("Calisto MT", 15),justify="left",anchor="w")
    L21.grid(row=1,column=0)
    customer_id=Entry(root,font=("Calisto MT", 15),width=15)
    customer_id.grid(row=1,column=1,padx=10,pady=10)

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

    # #Suppliers product
    # L24=Label(root,text="Product_Name:",font=("Calisto MT", 15),justify="left",anchor="w")
    # L24.grid(row=4,column=0)
    # order_Product=Entry(root,font=("Calisto MT", 15),width=15)
    # order_Product.grid(row=4,column=1,padx=10,pady=10)
    
    #City
    L25=Label(root,text="City:",font=("Calisto MT", 15),justify="left",anchor="w")
    L25.grid(row=5,column=0)
    City=Entry(root,font=("Calisto MT", 15),width=15)
    City.grid(row=5,column=1,padx=10,pady=10)

    B29=Button(root,text="Submit",font=("Calisto MT", 20),command=sumbit_customers)
    B29.grid(row=6,column=0,columnspan=2,padx=10,pady=10)

    root.mainloop()