from tkinter import *
from tkinter import ttk
from db_script import conn

def open_cust_list():
    cust_list=Tk()
    cust_list.title("customers record list")

   
    
    # l=[]
    # for x in cursor2.fetchall():
    #     l.append(x)

   # heading
    H61=Label(cust_list,text="customers records",font=("Calisto MT", 15))
    H61.grid(row=0,column=0,columnspan=2,padx=10,pady=10)

    #treeview declaration
    mycols=["customer_id","customer_name","customer_no","city"]
    tree1=ttk.Treeview(cust_list,columns=mycols,show="headings",height=5)

    #create colunms
    tree1.column("customer_id",anchor=CENTER,width=100)
    tree1.column("customer_name",anchor=CENTER,width=150)
    tree1.column("customer_no",anchor=CENTER,width=100)
    tree1.column("city",anchor=CENTER,width=120)

    #create colunms heading
    tree1.heading("customer_id",text="customer_id")
    tree1.heading("customer_name",text="name")
    tree1.heading("customer_no",text="customer_no")
    tree1.heading("city",text="city")
    
    cursor2=conn.cursor()
    q='''
        SELECT * FROM customer
        '''
    cursor2.execute(q)
    data=cursor2.fetchall()
    for x in data:
        tree1.insert("",END,values=x)

    
    tree1.grid(row=1,column=0,padx=15,pady=15)

    B75=Button(cust_list,text="EXIT",font=("Calisto MT", 15),padx=30,command=cust_list.destroy)
    B75.grid(row=2,column=0,padx=25,pady=5)

    cust_list.mainloop()

