import mysql.connector as mycomm
import random
import os
from dotenv import load_dotenv

load_dotenv()
    
comm = mycomm.connect(host= os.getenv("DB_HOST"), user=os.getenv("DB_USER"), passwd=os.getenv("DB_PASS"))
curr = comm.cursor()

db_name = os.getenv("DB_NAME")
curr.execute(f"CREATE DATABASE IF NOT EXISTS {db_name}")
curr.execute(f"USE {db_name}")

curr.execute("""
CREATE TABLE IF NOT EXISTS EVENT (
    SHOW_ID INT PRIMARY KEY,
    SHOW_NAME VARCHAR(50),
    DATE_ DATE,
    VENUE VARCHAR(100),
    PRICE INT,
    CATEGORY VARCHAR(50),
    NO_T INT
)
""")

curr.execute("""
CREATE TABLE IF NOT EXISTS BUYER (
    T_ID INT PRIMARY KEY,
    B_NAME VARCHAR(32),
    CONTACT VARCHAR(32),
    SHOW_ID INT
)
""")

curr.execute("""
CREATE TABLE IF NOT EXISTS SELLER (
    T_ID INT,
    S_NAME VARCHAR(32),
    S_PRICE INT,
    CONTACT VARCHAR(32),
    SHOW_ID INT,
    B_NAME VARCHAR(32),
    CATEGORY VARCHAR(32),
    PRIMARY KEY (T_ID, B_NAME)
)
""")

def AddShow():
    S_ID = int(input("Enter Show Id:-"))
    S_N = input("Enter Show Name:-")
    S_D = input("Enter date (YYYY/MM/DD):-")
    S_V = input("Enter venue:-")
    S_P = int(input("Enter Price:-"))
    S_C = input("Enter Category:-")
    S_T = int(input("Enter Number Of Tickets:-"))
    q1 = "INSERT INTO EVENT VALUES (%s, %s, %s, %s, %s, %s, %s)"
    curr.execute(q1, (S_ID, S_N, S_D, S_V, S_P, S_C, S_T))
    comm.commit()
    print("Data Added Successfully!!")

def DeleteShow():
    S_ID = int(input("Enter ID Of The Event To Be Deleted:-"))
    q1 = "DELETE FROM EVENT WHERE SHOW_ID = %s"
    curr.execute(q1, (S_ID,))
    comm.commit()
    print("Data Deleted Successfully!!")

def ShowEvent():
    curr.execute("DESC EVENT")
    d = curr.fetchall()
    for i in d:
        print(i[0], end="   ")
    print(":")
    curr.execute("SELECT * FROM EVENT")
    data = curr.fetchall()
    for i in data:
        print(i)

def BookEvent():
    ShowEvent()
    n = input("Enter Name Of The Buyer:-")
    contact = input("Enter Contact:-")
    booking = int(input("Enter Show_Id Of The Event To Be Booked:-"))
    t_id = random.randint(0, 10000)
    category = input("Enter Required Category:-")
    q1 = "SELECT SHOW_ID, NO_T FROM EVENT WHERE SHOW_ID = %s AND Category = %s"
    curr.execute(q1, (booking, category))
    data = curr.fetchall()
    for i in data:
        if i[0] == booking and i[1] > 0:
            q1 = "INSERT INTO BUYER VALUES (%s, %s, %s, %s)"
            curr.execute(q1, (t_id, n, contact, booking))
            comm.commit()
            q1 = "UPDATE EVENT SET NO_T = NO_T - 1 WHERE SHOW_ID = %s"
            curr.execute(q1, (booking,))
            comm.commit()
            print("Ticket Booked Successfully!!")
            print("Details:-")
            curr.execute("DESC BUYER")
            d = curr.fetchall()
            for j in d:
                print(j[0], end="   ")
            print(":")
            curr.execute("SELECT * FROM BUYER WHERE T_ID = %s", (t_id,))
            data = curr.fetchall()
            for j in data:
                print(j)

def SellEvent():
    n = input("Enter Name:-")
    contact = input("Enter Contact:-")
    booking = int(input("Enter Show_Id:-"))
    t_id = input("Enter Ticket Id:-")
    price = int(input("Enter Selling Price:-"))
    category = input("Enter Category:-")
    s_n = input("Enter Show Name:-")
    q1 = "INSERT INTO SELLER VALUES (%s, %s, %s, %s, %s, %s, %s)"
    curr.execute(q1, (t_id, s_n, price, contact, booking, n, category))
    comm.commit()
    print("Ticket Listed Successfully")

def BuyEvent():
    curr.execute("DESC SELLER")
    d = curr.fetchall()
    for i in d:
        print(i[0], end="      ")
    print(":")
    curr.execute("SELECT * FROM SELLER")
    data = curr.fetchall()
    for i in data:
        print(i)
    S_Name = input("Enter Name Of The Seller:-")
    S_id = int(input("Enter Required Show Id:-"))
    c = input("Enter Category To Be Purchased:-")
    N = input("Enter Name:-")
    p = input("Enter Contact Number:-")
    for j in data:
        if j[4] == S_id and j[5].lower() == S_Name.lower() and j[6] == c:
            q1 = "INSERT INTO BUYER VALUES (%s, %s, %s, %s)"
            curr.execute(q1, (j[0], N, p, S_id))
            comm.commit()
            print("Successfully Purchased Ticket")
            q1 = "DELETE FROM SELLER WHERE T_ID = %s AND CATEGORY = %s AND B_NAME = %s"
            curr.execute(q1, (j[0], c, S_Name))
            comm.commit()

def SearchEvent():
    show = input("Input Show Name:-")
    curr.execute("SELECT * FROM EVENT")
    data = curr.fetchall()
    found = False
    for i in data:
        if i[1].lower() == show.lower():
            curr.execute("DESC EVENT")
            d = curr.fetchall()
            for j in d:
                print(j[0], end="   ")
            print(":")
            print(i)
            found = True
    if not found:
        print("No Tickets From Official Handle Found Please Check Reselling Platform")

def UpdatePrice():
    print("SELLER NAME  SHOW ID  Selling Price")
    curr.execute("SELECT B_NAME, SHOW_ID, S_PRICE FROM SELLER")
    data = curr.fetchall()
    for record in data:
        print(record)
    s_id = int(input('Enter Show Id:-'))
    price = int(input("Enter New Price:-"))
    name = input("Enter Seller Name:-")
    updated = False
    for i in data:
        if i[1] == s_id:
            q1 = "UPDATE SELLER SET S_PRICE = %s WHERE B_NAME = %s"
            curr.execute(q1, (price, name))
            comm.commit()
            print("Price Updated Successfully")
            updated = True
    if not updated:
        print("Error Occured!! Please try again")
    print("Updated Prices:-")
    curr.execute("SELECT B_NAME, SHOW_ID, S_PRICE FROM SELLER")
    data = curr.fetchall()
    for record in data:
        print(record)


message1 = "SWIFTIX"
message2 = "A Platform For Purchasing And Reselling Tickets."
message3 = "Created By Hardik Bhagtani"
print("\t \t \t", message1)
print("\t ", message2)
print("\t \t ", message3)

while True:
    print("select 'M' for Management and 'C' for customer Or 'E' To Exit")
    x = input('Enter Selection:-')
    if x.lower() == 'c':
        print('''Press 1 to Book An Event
Press 2 to Search An Event
Press 3 to Sell An Event Ticket
Press 4 To Buy A Sold Out Event Ticket
Press 5 To Update Selling Price''')
        s1 = int(input("Enter Selection:-"))
        if s1 == 1:
            BookEvent()
        elif s1 == 2:
            SearchEvent()
        elif s1 == 3:
            SellEvent()
        elif s1 == 4:
            BuyEvent()
        elif s1 == 5:
            UpdatePrice()
        elif s1 == 6:
            break
        else:
            print("Invalid Input")

    elif x.lower() == 'm':
        print('''Press 1 to Add An Event
Press 2 to Delete An Event
Press 3 To Show Existing Events
Press 4 to Exit''')
        s1 = int(input("Enter Selection:-"))
        if s1 == 1:
            AddShow()
        elif s1 == 2:
            DeleteShow()
        elif s1 == 3:
            ShowEvent()
        elif s1 == 4:
            break
        else:
            print("Invalid Input!!")
    elif x.lower() == 'e':
        print("\t \t \t Closing Database")
        print("\t \t      SWIFTIX Shutting Down")
        break
    else:
        print("Invalid Input!!")