from tkinter import *
from db_script import conn
from tkinter import messagebox

def open_supp_entry():
    root=Tk()
    root.title("Supplier Entry")

    def sumbit_supplier():
        s_id = supplier_id.get().strip()
        sname = supplier_name.get().strip()
        products = supplier_Product.get().strip()
        ph_no = supplier_no.get().strip()

        if len(s_id)==0 or len(sname)==0 or len(products)==0 or len(ph_no)==0:
            messagebox.showwarning("ERROR","FILL THE ALL FILED ARE COMPURSARY")
            return
        else :
                cursor = conn.cursor()
                q = """
                INSERT INTO suppliers(s_id,sname,products,ph_no)
                VALUES (%s, %s, %s, %s)
                """
                pr = (s_id,sname,products,ph_no)
                cursor.execute(q,pr)
                conn.commit()
    
                a = '''SELECT * from suppliers '''
                cursor.execute(a)
                for i in cursor.fetchall():
                    print(i)
    
                supplier_id.delete(0,END)  
                supplier_name.delete(0,END)
                supplier_no.delete(0,END)
                supplier_Product.delete(0,END)
    
    
    # heading
    H11=Label(root,text="Supplier entry",font=("Georgia",20,"bold"))
    H11.grid(row=0, column=0, columnspan=3)

    #Supplier id
    L11=Label(root,text="Supplier ID:",font=("Calisto MT", 15),justify="left",anchor="w")
    L11.grid(row=1,column=0)
    supplier_id=Entry(root,font=("Calisto MT", 15),width=15)
    supplier_id.grid(row=1,column=1,padx=10,pady=10)

    #Supplier name
    L12=Label(root,text="Supplier Name:",font=("Calisto MT", 15),justify="left",anchor="w")
    L12.grid(row=2,column=0)
    supplier_name=Entry(root,font=("Calisto MT", 15),width=15)
    supplier_name.grid(row=2,column=1,padx=10,pady=10)

    #Supplier phone number
    L13=Label(root,text="Supplier NO:",font=("Calisto MT", 15),justify="left",anchor="w")
    L13.grid(row=3,column=0)
    supplier_no=Entry(root,font=("Calisto MT", 15),width=15)
    supplier_no.grid(row=3,column=1,padx=10,pady=10)

    #Suppliers product
    L14=Label(root,text="Product_Name:",font=("Calisto MT", 15),justify="left",anchor="w")
    L14.grid(row=4,column=0)
    supplier_Product=Entry(root,font=("Calisto MT", 15),width=15)
    supplier_Product.grid(row=4,column=1,padx=10,pady=10)

    # #Product QYt
    # L15=Label(root,text="Product QYT:",font=("Calisto MT", 15),justify="left",anchor="w")
    # L15.grid(row=5,column=0)
    # Product_qyt=Entry(root,font=("Calisto MT", 15),width=15)
    # Product_qyt.grid(row=5,column=1,padx=10,pady=10)


    B50=Button(root,text="Submit",font=("Calisto MT", 20),command=sumbit_supplier)
    B50.grid(row=6,column=0,columnspan=2,padx=10,pady=10)
    

    root.mainloop()