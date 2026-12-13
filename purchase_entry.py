from tkinter import *

def open_purchase_entry():
    root=Tk()
    root.title("Purchase entry")

    #heading
    H40=Label(root,text="Purchase entry",font=("Georgia",20,"bold"))
    H40.grid(row=0, column=0, columnspan=3)

    #Purchase id
    L41=Label(root,text="Purchase ID:",font=("Calisto MT", 15),justify="left",anchor="w")
    L41.grid(row=1,column=0)
    Purchase_id=Entry(root,font=("Calisto MT", 15),width=15)
    Purchase_id.grid(row=1,column=1,padx=10,pady=10)

    #Purchse QYt
    L42=Label(root,text="Purchase QYT:",font=("Calisto MT", 15),justify="left",anchor="w")
    L42.grid(row=2,column=0)
    Purchase_qyt=Entry(root,font=("Calisto MT", 15),width=15)
    Purchase_qyt.grid(row=2,column=1,padx=10,pady=10)

    #Address
    L43=Label(root,text="Address:",font=("Calisto MT", 15),justify="left",anchor="w")
    L43.grid(row=3,column=0)
    Address=Entry(root,font=("Calisto MT", 15),width=15)
    Address.grid(row=3,column=1,padx=10,pady=10)


    B45=Button(root,text="Submit",font=("Calisto MT", 20))
    B45.grid(row=4,column=0,columnspan=2,padx=10,pady=10)
    
    root.mainloop()

