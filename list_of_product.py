from tkinter import *
from tkinter import ttk
from db_script import conn

def open_prod_list():
    prod_list=Tk()
    prod_list.title("products record list")

    # cursor1=conn.cursor()
    # q='''
    #     SELECT * FROM products
    # '''
    # cursor1.execute(q)

    # l=[]
    # for x in cursor1.fetchall():
    #     l.append(x)

    # print(l[0])

   # heading
    H61=Label(prod_list,text="products records",font=("Calisto MT", 15))
    H61.grid(row=0,column=0,columnspan=2,padx=10,pady=10)

    #treeview declaration
    mycols=["product_id","product_name","price","category"]
    tree1=ttk.Treeview(prod_list,columns=mycols,show="headings",height=5)

    #create colunms
    tree1.column("product_id",anchor=CENTER,width=100)
    tree1.column("product_name",anchor=CENTER,width=150)
    tree1.column("price",anchor=CENTER,width=100)
    tree1.column("category",anchor=CENTER,width=120)

    #create colunms heading
    tree1.heading("product_id",text="product_id")
    tree1.heading("product_name",text="name")
    tree1.heading("price",text="price")
    tree1.heading("category",text="category")

    
    tree1.grid(row=1,column=0,padx=15,pady=15)

    cursor2=conn.cursor()
    q='''
            SELECT * FROM products
            '''
    cursor2.execute(q)
    data=cursor2.fetchall()
    for x in data:
        tree1.insert("",END,values=x)
    


    B75=Button(prod_list,text="EXIT",font=("Calisto MT", 15),padx=30,command=prod_list.destroy)
    B75.grid(row=2,column=0,padx=25,pady=5)

    prod_list.mainloop()

