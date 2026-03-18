from random import*
import sqlite3
import datetime
import py
conn=sqlite3.connect("balnce.db")
cursor= conn.cursor()
images=("apple","orange","star","cash")
balance = 0
#-------------------------------------------------------------------------------------------------
cursor.execute("""create table if not exists login(
user_id integer primary key autoincrement,
name text ,
password text,
date_login)
""")
cursor.execute("""create table if not exists wallets (
    id_wallet integer autorincrement ,
    user_id integer,
    balance float not null,
    updated_at datetime ,
    FOREIGN KEY (user_id) REFERENCES login(id) ON DELETE CASCADE
)

""")
#-------------------------------------------------------------------------------------------------

def login(cursor):
    name =input("give user name  ")
    password=input("give password ")
    date =datetime.datetime.now().strftime("%Y-%m-%d")
    cursor.execute("insert into login (name,password,date_login) values(?,?,?)",(name,password,date))
    cursor.commit 

images=("apple","orange","star","cash")
action=input("wanna play ")
balance = 0







def action():
    while action :
        slot1=images[randint(0,3)]
        slot2=images[randint(0,3)]
        slot3=images[randint(0,3)]
        slots=(slot1,slot2,slot3)
        if slot1==slot2==slot3 :
            print("jackpoooooooot !!!!!!")
    
        else :
            s=0
            for slot in slots :
                if slot=="cash":
                    s+=1
        print("slot 1:"+slot1+"  slot 2:"+slot2+"  slot 2:"+slot3)
        print("amount winned :",s)
        action=input("play again/ stop ?")
        if action=="stop":
            break


    
    