from tkinter import *
from tkinter import ttk
from db_script import conn

def open_supp_list():
    supp_list=Tk()
    supp_list.title("Supplier record list")

   # heading
    H61=Label(supp_list,text="Supplier records",font=("Calisto MT", 15))
    H61.grid(row=0,column=0,columnspan=2,padx=10,pady=10)

    #treeview declaration
    mycols=["supplier_id","supplier_name","supplier_no","products"]
    tree1=ttk.Treeview(supp_list,columns=mycols,show="headings",height=5)

    #create colunms
    tree1.column("supplier_id",anchor=CENTER,width=100)
    tree1.column("supplier_name",anchor=CENTER,width=150)
    tree1.column("supplier_no",anchor=CENTER,width=100)
    tree1.column("products",anchor=CENTER,width=120)

    #create colunms heading
    tree1.heading("supplier_id",text="supplier_id")
    tree1.heading("supplier_name",text="name")
    tree1.heading("supplier_no",text="supplier_no")
    tree1.heading("products",text="products")

    
    tree1.grid(row=1,column=0,padx=15,pady=15)

    cursor2=conn.cursor()
    q='''
            SELECT * FROM suppliers
            '''
    cursor2.execute(q)
    data=cursor2.fetchall()
    for x in data:
            tree1.insert("",END,values=x)

    B65=Button(supp_list,text="EXIT",font=("Calisto MT", 15),padx=30,command=supp_list.destroy)
    B65.grid(row=2,column=0,padx=25,pady=5)

    supp_list.mainloop()

