from datetime import datetime,timedelta
import pandas as pd

books={
    "name":[],
    "persondata":[]
}
def add(books):
    yes=True
    bookname=str(input("Enter book name:"))
    books["name"].append([bookname,yes,100])
    print("Book is added in Library succefully....")
    
def show(books):
    print("All books have in librery...")
    s=pd.Series(books["name"])
    print(s)
def search(books):
    se=str(input("Enter book name"))
    l=0
    for index,i in enumerate(books["name"]):
            if i[0].lower()==se.lower():
                l=1
                break
    if l==1:
         print(f"{se} books is avalabule")
    else:
         print(f"{se} books is  not avalabule")

def borrow(books):
    se=str(input("Enter book name"))
    l=0
    for index,i in enumerate(books["name"]):
            if i[0].lower()==se.lower() and i[1]==True:
                l=1
                break
    if l==1:
         print(f"{se} books is avalabule you wil be take borrow and you want to pay fee {books["name"][index][2]}")
         name=str(input("Enter your name:"))
         books["name"][index][1]=False
         today=datetime.now()
         future=today+timedelta(days=4)
         books["persondata"].append([name,se,future])
         print(f"You want to return {se} book by {future}")
         print("Thank you sir")

    else:
         print(f"{se} books is  not avalabule")
    
    
def returned(books):
    se=str(input("Enter book name"))
    l=0
    for index,i in enumerate(books["name"]):
            if i[0].lower()==se.lower() and i[1]==False:
                books["name"][index][1]=True
                for index1, p in enumerate(books["persondata"]):
                    if books["persondata"][index1][1].lower() == se.lower():
                        today=datetime.now()
                        if books["persondata"][index1][2]<today:
                            print("You want to pay late fee:{50}")
                        del books["persondata"][index1]
                        print("Thank you for returning book ....")
                        l=1
                        break
                break
    if l==0:
        print("You are not taken this book")
    
def sharif():
    return           

while True:
    print("1.Add book\n2 Show books \n3.search book\n4.Borrow book\n5.Return book\n6.Exit\n")
    s=int(input())
    match s:
        case 1:
            add(books)
        case 2:
            show(books)
        case 3:
            search(books)
        case 4:
            borrow(books)
        case 5:
            returned(books)
        case 6:
            break
    