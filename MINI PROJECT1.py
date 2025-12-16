import re
from datetime import date
from datetime import datetime
import time

import sqlite3


conn = sqlite3.connect("bank.db")
c = conn.cursor()
c.execute("PRAGMA foreign_keys = ON")
c.execute("""
CREATE TABLE IF NOT EXISTS Customer_account(
    id INTEGER PRIMARY KEY AUTOINCREMENT ,
    Name TEXT ,
    Date_of_birth TEXT ,
    Mobile_no TEXT ,
    User_name TEXT UNIQUE,
    Password TEXT ,
    Balance REAL DEFAULT 0.0,
    Block_code INTEGER DEFAULT 0,
    Account_opening_dt TEXT
);
""")
c.execute("""
CREATE TABLE IF NOT EXISTS Transactions(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    Customer_id INTEGER NOT NULL,
    Deposit_transactions REAL,
    Withdrawal_transactions REAL,
    Date_of_transaction TEXT,
    Date_id TEXT,
    FOREIGN KEY(Customer_id) REFERENCES Customer_account(id)
);
""")
conn.commit()

c.execute("""
CREATE TABLE IF NOT EXISTS Loan(
    Loan_id INTEGER PRIMARY KEY AUTOINCREMENT,
    Loan_amount REAL,
    EMI REAL,
    Tenure INTEGER,
    Interest_rate REAL,
    Notification TEXT NULL,
    Applied_customer_id INTEGER NULL
);
""")
conn.commit()

# c.execute("ALTER TABLE Customer_account ADD COLUMN Loan_status TEXT")
# conn.commit()


def customer_registration():
    #username
    while True:

        print("\n-------------{}---------------")
        print("hint:")
        print("1.Enter user_name(ex: ARUNS5")
        print("2.Total 6 characters")
        print("3.At least 1 digit")
        print("-------------{}---------------")
        xy = input("\nEnter User Name : ")
        p = r'\b[a-zA-Z]{5}[0-9]{1}\b'
        match = re.match(p, xy)
        if match:
            continue
        else:
            print("Format is incorrect please try again eg: Akhil5")
        try:
            c.execute("""
            INSERT INTO Customer_account(User_name)
            VALUES (?);
            """, (xy,))
            break
        except sqlite3.IntegrityError:
            print("User_name already exists!try again")
            return
    while True:#password
        print("\n----------------{}------------------")
        print("             Enter password")
        print("hint:")
        print("1.8 characters")
        print("2.At least 1 digit")
        print("3.At least 1 special character")
        print("----------------{}------------------")

        z = input("   Enter password = ")
        sc = input("   Confirm Password= ")
        zx = r'^[a-zA-Z]{6}[0-9][!@#$%^&*()]$'
        matched = re.match(zx, z)
        if matched:
            if matched[0] == sc:
                if matched[0] == sc:

                    break
            else:
                print("\n   Password not matching! please try again")
        else:
            print("\n   Password format is incorrect! please try again ex: arunps3@")
    while True:#mobile number
        while True:
            mbl=input("Enter your 10 digit mobile number: ")
            mh=r'\b[0-9]{10}\b'
            mk=re.match(mh,mbl)
            if mk:
                break
            else:
                print("invalid number!try again")
        xyy = input("Enter your full name: ")
        pk = date.today().strftime("%d-%m-%y")
        break
    while True:  # dateofbirth
        udt = input("Enter your date of birth(DD/MM/YYYY):  ")
        qh = r'\b[0-9]{2}/[0-9]{2}/[0-9]{4}\b'
        k = re.match(qh, udt)
        if k:
            break
        else:
            print("invalid format!try again")

    c.execute("""
        INSERT into Customer_account(Name,Date_of_birth,Mobile_no,User_name,Password,Balance,Block_code,Account_opening_dt)
        VALUES (?,?,?,?,?,?,?);
        """,(xyy,xy,udt,mbl,z,0.00,0,pk))
    conn.commit()
    print(f"\n{xyy} you have registered your account successfully ")
    print("\n------------------------------------<>-------------------------------------------")
    print(f'    Password saved!! Your password is: {matched[0]}  save for future reference!')
    print("------------------------------------<>-------------------------------------------")

def view_account_details(x):
    c.execute("SELECT * FROM Customer_account WHERE id=?",(x,))
    dtls = c.fetchall()
    if dtls:
        for i in dtls:
            print("-------------------<>------------------------")
            print("         DETAILS OF CUSTOMER             ")
            print("-------------------<>------------------------")

            print(f'<>ID          :{i[0]}')
            print(f'<>NAME        :{i[1]}')
            print(f'<>DOB         :{i[2]}')
            print(f'<>MOB         :{i[3]}')
            print(f'<>USERNAME    :{i[4]}')
            print(f'<>PASSWORD    :{i[5]}')
            print(f'<>BALANCE     :{i[6]}')
            print(f'<>BlOCK CODE  :{i[7]}')
            print(f'<>Ac O/P DATE :{i[8]}')

    else:
        print("+-----------------+")
        print("|  NO DATA FOUND! |")
        print("+-----------------+")
        return
    # while True:
    #     try:
    #         print("\n+------------<>------------+")
    #         print("|       Options            |")
    #         print("+------------<>------------+")
    #         print("|1.Back to previous        |")
    #         print("|2.Log Out                 |")
    #         print("+--------------------------+")
    #         dn = int(input("\n Enter option: "))
    #         if dn == 1:
    #             manager_menu()
    #
    #         elif dn == 2:
    #             exit()
    #         else:
    #             print("\n-------------<>-------------")
    #         print("  Enter a valid input !")
    #         print("-------------<>-------------")
    #
    #     except ValueError:
    #         print("\n-------------<>-------------")
    #         print("Invalid enter valid option")
    #         print("\n-------------<>-------------")

def view_loans_available(x):
    c.execute("SELECT * FROM Loan ")
    dtls=c.fetchall()
    if dtls:
        print("+----------------------<>----------------------------------<>----------------------------+")
        print("|                           Loans Available For You                                      |")
        print("+----------------------<>----------------------------------<>----------------------------+")
        for i in dtls:
            print(f'LOAN ID:{i[0]} LOAN AMOUNT:{i[1]} EMI{i[2]} TENURE:{i[3]} INTEREST:{i[4]} ')
    else:
        print("\n+------------------<>------------------+")
        print("| sorry! no loans available for you!     |")
        print("+-------------------<>------------------+")

    while True:
        try:
            print("\n+------------<>------------+")
            print("|       Options            |")
            print("+------------<>------------+")
            print("|1.Apply For Loan          |")
            print("|2.Back to previous        |")
            print("|3.Log Out                 |")
            print("+--------------------------+")
            dn = int(input("\n Enter option: "))
            if dn == 1:
                apply_loan(x)
                break
            elif dn == 2:
                user_menu(x)
                break

            elif dn == 3:
                exit()


            else:
                print("\n-------------<>-------------")
            print("  Enter a valid input !")
            print("-------------<>-------------")

        except ValueError:
            print("\n-------------<>-------------")
            print("Invalid enter valid option")
            print("\n-------------<>-------------")


    # while True:
    #     try:
    #         print("\n+------------<>------------+")
    #         print("|       Options            |")
    #         print("+------------<>------------+")
    #         print("|    1.View loans          |")
    #         print("|    2.                    |")
    #         print("|    3.back to previous    |")
    #         print("|    4.logout              |")
    #         print("-------------<>-------------")
    #         dn=int(input("\n Enter option: ")
    #
    #         if dn == 1:
    #             view_loans_available()
    #         elif dn == 3:
    #             user_menu(x)
    #         elif dn == 4:
    #             exit()
    #         else:
    #             print("\n-------------<>-------------")
    #             print("  Enter a valid input !")
    #             print("-------------<>-------------")
    #             print()
    #
    #
    #     except ValueError:
    #         print("Invalid enter valid option")




def apply_loan(x):
    mn = int(input("Which LOAN ID Are You Applying For: "))
    c.execute("UPDATE Loan SET Notification='APPLIED' WHERE loan_id=?", (mn,))
    c.execute(f"UPDATE Loan SET Applied_customer_id={x} WHERE loan_id=?", (mn,))
    conn.commit()
    print("\n-----------------<>----------------------")
    print("You have applied for loan successfully!")
    print("-----------------<>----------------------")
    print()
    while True:
        try:
            print("\n+------------<>------------+")
            print("|       Options            |")
            print("+------------<>------------+")
            print("|    1.Back to previous    |")
            print("|    2.Main Menu           |")
            print("|    3.Log Out             |")
            print("-------------<>-------------")
            dn=int(input("\n Enter option: "))

            if dn == 1:
                view_and_apply_for_loan(x)
            elif dn == 2:
                user_menu(x)
            elif dn == 3:
                exit()
            else:
                print("\n-------------<>-------------")
                print("  Enter a valid input !")
                print("-------------<>-------------")
                print()
        except ValueError:
            print("Invalid ! Enter Valid Input")




def view_and_apply_for_loan(x):

    while True:
        try:
            print("\n+------------<>------------+")
            print("|       Options            |")
            print("+------------<>------------+")
            print("|    1.View loans          |")
            print("|    2.back to previous    |")
            print("|    3.Main Menu           |")
            print("|    4.logout              |")
            print("-------------<>-------------")
            dn=int(input("\n Enter option: "))

            if dn == 1:
                view_loans_available(x)
            elif dn ==2:
                (x)
            elif dn == 4:
                exit()
            else:
                print("\n-------------<>-------------")
                print("  Enter a valid input !")
                print("-------------<>-------------")
                print()


        except ValueError:
            print("Invalid enter valid option")
def block_account(x):



    print("1. BLOCK CUSTOMER")
    print("2. UNBLOCK CUSTOMER")
    bb = int(input("Enter CODE ID: "))

    if bb == 1:
        c.execute(
            "UPDATE Customer_account SET Block_code=1 WHERE id=?",
            (x,)
        )
        conn.commit()
        c.execute("""
        
        UPDATE Customer_account SET Notification='Account is blocked suspicious transactions
        have occurred in your account please contact manager' WHERE id=?
        """, (x,))
        conn.commit()
        time.sleep(2)

        print(f'Acccount ID {x} is blocked successfully!')
        time.sleep(3)
        exit()



    elif bb == 2:
        c.execute(
            "UPDATE Customer_account SET Block_code=0 WHERE id=?",
            (x,)
        )
        conn.commit()
        c.execute("""
        UPDATE Customer_account SET Notification='Account is unblocked transactions' WHERE id=?
        """, (x,))
        conn.commit()
        print(f'Acccount ID {x} is Unblocked successfully!')
        time.sleep(3)
        exit()


    else:
        print("Invalid option")
        time.sleep(2)
        exit()

def loan_update():
    print("---LOAN SECTION-----")
    amnt = int(input("Enter loan amount: "))
    emi = int(input("Enter EMI: "))
    tnr = int(input("Enter TNR: "))
    T = tnr / 12
    t_amnt = emi * tnr
    d_amnt = t_amnt - amnt
    intr_amnt = (d_amnt * 100) / (amnt * T)

    c.execute("""
        INSERT INTO Loan(Loan_amount,EMI,Tenure,Interest_rate)
        VALUES (?,?,?,?);
        """,(amnt,emi,tnr,intr_amnt))
    conn.commit()
# def apply_loan():
def customer_not_blocked_options(x):
    print("+-------------------------------------+")
    print("|      1. Back to previous            |")
    print("|      2. Main Function               |")
    print("|      3. Log Out                     |")
    print("+-------------------------------------+")
    while True:
        try:
            ch = int(input("\nEnter your choice(1/2/3/4)="))
            if ch == 1:
                user_function(x)
            elif ch == 2:
                main_menu()
            elif ch == 3:
                time.sleep(4)
                print("Successfully Logged Out")
                exit()
            else:
                print("/n+----------------------------------------------+")
                print("| Invalid Input ! Please Enter Option 1/2/3/4  |")
                print("+----------------------------------------------+")
        except ValueError:
            print("/n+----------------------------------------------+")
            print("| Invalid input ! Please Enter Option 1/2/3/4  |")
            print("+----------------------------------------------+")


def customer_blocked_options(x):
    print("\n+-------------------------------------+")
    print("|      1. Check Notification          |")
    print("|      2. Back to Previous Menu       |")
    print("|      3. Log Out                     |")
    print("+-------------------------------------+")
    while True:
        try:
            ch = int(input("\nEnter your choice(1/2)="))
            if ch == 1:
                check_notification_for_block_customer(x)
            elif ch == 2:
                user_menu(x)
            elif ch == 3:
                time.sleep(4)
                print("Successfully Logged Out")
                exit()
            else:
                print("/n+----------------------------------------------+")
                print("| Invalid Input ! Please Enter Option 1/2/3    |")
                print("+----------------------------------------------+")
        except ValueError:
            print("/n+----------------------------------------------+")
            print("| Invalid input ! Please Enter Option 1/2/3/4  |")
            print("+----------------------------------------------+")


def check_notification_for_block_customer(x):
    c.execute("SELECT Notification FROM Customer_account WHERE id=?", (x,))
    code = c.fetchone()
    z = code[0]
    print(" +----------------------------------------------------------+")
    print(f"| Your Account is {z} now! Please Contact Branch Manager   |")
    print(" +----------------------------------------------------------+")
    time.sleep(3)
    user_menu(x)


def transfer_funds(x):
    c.execute("SELECT Block_code FROM Customer_account WHERE id=?", (x,))
    code = c.fetchone()
    z = code[0]
    if z == 1:
        print("\n-----------------------<>----------------------------")
        print(" Account is blocked! Please contact branch manager ")
        print("-----------------------<>----------------------------")
        customer_blocked_options(x)
    else:
        pass

    print("-----TRANSFER FUNDS---")
    amt=float(input("Enter amount to transfer: "))
    ent=int(input("Enter beneficiary Customer ID: "))
    c.execute("SELECT Balance FROM Customer_account WHERE id=?", (x,))
    z = c.fetchone()
    k=z[0]
    if amt<k:
        mn=k-amt
        c.execute("UPDATE Customer_account SET Balance=? WHERE id=? ", (mn, x))
        conn.commit()
        c.execute("UPDATE Customer_account SET Balance=? WHERE id=? ", (amt, ent))
        conn.commit()

    else:
        print("You don't have enough funds!")



def check_balance(x):
    c.execute("SELECT Block_code FROM Customer_account WHERE id=?", (x,))
    code = c.fetchone()
    z = code[0]
    if z == 1:
        print("\n-----------------------<>----------------------------")
        print(" Account is blocked! Please contact branch manager ")
        print("-----------------------<>----------------------------")
        customer_blocked_options(x)
    else:
        pass


    c.execute("SELECT Balance FROM Customer_account WHERE id=?",(x,) )
    z = c.fetchone()

    bl=z[0]

    print()
    print("-----------------------------------")
    print(f'\nYour Current Balance is {bl} Rs')
    print("-----------------------------------")

def deposit(x):
    c.execute("SELECT Block_code FROM Customer_account WHERE id=?", (x,))
    code = c.fetchone()
    z = code[0]
    if z == 1:
        print("\n-----------------------<>----------------------------")
        print(" Account is blocked! Please contact branch manager ")
        print("-----------------------<>----------------------------")
        customer_blocked_options(x)

    else:
        pass

    while True:
        try:
            amt = float(input("\nEnter amount to deposit: "))
            if amt>0:
                c.execute("SELECT Balance FROM Customer_account WHERE id=?", (x,))
                n=c.fetchone()
                balance=n[0]
                z = balance + amt
                c.execute("UPDATE Customer_account SET Balance=? WHERE id=? ", (z, x))
                conn.commit()
                print()
                print("----------------------------------")
                print(f'your account is credited by Rs {amt} /-')
                print("----------------------------------")
                pyy = datetime.now().strftime("%d-%m-%y %H:%M:%S")
                dts = date.today().strftime("%d-%m-%Y")

                c.execute("""
                    INSERT INTO Transactions(Customer_id,Deposit_transactions,Date_of_transaction, Date_id)
                    VALUES (?,?,?,?);
                    """, (x, amt, pyy, dts))
                conn.commit()
                break
            else:
                print("\nEnter amount above zero !")

        except ValueError:
            print("\n please enter valid amount!")
    user_menu(x)


def withdrawal(x):
    c.execute("SELECT Block_code FROM Customer_account WHERE id=?",(x,))
    code= c.fetchone()
    z=code[0]
    if z==1:
        print("\n-----------------------<>----------------------------")
        print(" Account is blocked! Please contact branch manager ")
        print("-----------------------<>----------------------------")
        customer_blocked_options(x)

    else:
        pass
    m=float(input("\nEnter amount to withdraw: "))
    c.execute("SELECT Balance FROM Customer_account WHERE id=?", (x,))
    d=c.fetchone()
    mn=d[0]
    if m>mn:
        print("you don't have enough money")
    else:
        z = mn - m
        c.execute("UPDATE Customer_account SET Balance=? WHERE id=?", (z, x))
        conn.commit()

        dts = date.today().strftime("%d-%m-%y")

        c.execute("""
        INSERT INTO Transactions(Customer_id,Withdrawal_transactions, Date_id)
        VALUES (?,?,?);
        """,(x,m,dts))
        conn.commit()
        print()
        print(" +----------------------------------+")
        print(f'| Rs {m}/- withdrawn successfully! |')
        print(" +----------------------------------+")


def transactions_details_all(x):
    c.execute("SELECT Block_code FROM Customer_account WHERE id=?", (x,))
    code = c.fetchone()
    z = code[0]
    if z == 1:
        print("\n-----------------------<>----------------------------")
        print(" Account is blocked! Please contact branch manager ")
        print("-----------------------<>----------------------------")
        customer_blocked_options(x)
    else:
        pass
    c.execute("""
    SELECT id, Customer_id, Deposit_transactions, Withdrawal_transactions,
           Date_of_transaction, Date_id
    FROM Transactions
    WHERE Customer_id=?
    """, (x,))

    for i in c.fetchall():
        print(i)

def transactions_details_by_date(x):
    c.execute("SELECT Block_code FROM Customer_account WHERE id=?", (x,))
    code = c.fetchone()
    z = code[0]
    if z == 1:
        print("\n-----------------------<>----------------------------")
        print(" Account is blocked! Please contact branch manager ")
        print("-----------------------<>----------------------------")
        customer_blocked_options(x)
    else:
        pass
    a=input("\nEnter transaction details start from (DD-MM-YYYY): ")
    b=input("Enter transaction details till (DD-MM-YYYY): ")
    c.execute("""
        SELECT Deposit_transactions, Withdrawal_transactions, Date_id 
        FROM Transactions
        WHERE Customer_id=? AND Date_id BETWEEN ? AND ?
        """, (x, a, b))

    q=c.fetchall()
    if q:
        for m,n,o in q:
            if m and o:
                print(f'Deposit : {q[0]} on {q[2]}')
            else:
                print(f'withdrawal : {q[1]} on {q[2]}')
    else:
        print("transaction details not found")

    print(dtls[5])
    print(dtls[6])


def view_loan_applied_customers():
    lon=(int(input("Loan status of loan_id :")))
    c.execute("SELECT * FROM Loan WHERE Loan_id=?", (lon,))
    dtls = c.fetchone()
    if dtls:
        print(f'customer {dtls[6]} Applied')
        view_account_details(lon)
    else:
        print("not yet")



def manager_login():
    manager_user = "admin"
    manager_pass = "12345"

    while True:
        try:
            prr=input("Enter Admin user_name : " )

            prs=input("Enter Admin password: ")
            if manager_user==prr and manager_pass==prs:
                print("\n Authentication Successful !!!")
                break
            else:
                print("\nInvalid")
        except SyntaxError:
            print("error")

    while True:

        print("   1.view account_details")
        print("   2.block account")
        print("   3.options loan")
        print("   4.view_loan_applied_customers")
        print("   5.log out")
        opt=int(input("\n option : "))
        global zxxz
        yxxy = int(input("\nEnter customer ID to modify : "))
        if opt==1:
            view_account_details(yxxy)
        elif opt==2:
            block_account(yxxy)
        elif opt==3:
            loan(yxxy)
        elif opt==4:
            transactions_details_all(yxx)
        elif opt==5:
            exit(0)

def user_login():

    while True:
        namee=input("\nEnter your User Name: ")
        passw=input("Enter your Password: ")
        c.execute("SELECT id FROM Customer_account WHERE User_name=? AND Password=?", (namee,passw))
        code = c.fetchone()


        c.execute("SELECT * FROM Customer_account WHERE User_name=? AND Password=?",(namee,passw))
        dtls=c.fetchone()
        if dtls:
            user_id=dtls[0]
            print("\n--------      -<>-     -------------")
            print("       Login Successful!")
            print("--------      -<>-     -------------")
            user_menu(user_id)
            break
        else:
            print("\ninvalid credentials!")
            while True:
                try:

                    print("\n1.Try again")
                    print("2.Back to main menu")
                    print("3.Exit")
                    mn=int(input("\nEnter your choice(1/2/3)= "))
                    if mn==1:
                        user_login()
                    elif mn==2:
                        main_menu()
                    elif mn==3:
                        exit()
                except ValueError:
                    print("invalid choice enter option 1/2/3")


def user_menu(x):
    while True:
        try:
            print("\n1. check balance")
            print("2. Deposit Account")
            print("3. Withdraw Account")
            print("4. Transactions Details_all")
            print("5. Transfer Fund")
            print("6. View Apply Loan ")
            print("7  Back to Main Menu")
            print("8. Exit")
            ch=int(input("\nEnter your choice(1/2/3/4/5/6)= "))
            if ch==1:
                check_balance(x)
            elif ch==2:
                deposit(x)
            elif ch==3:
                withdrawal(x)
            elif ch==4:
                transactions_details_all(x)
            elif ch==5:
                transfer_funds(x)
            elif ch==6:
                view_and_apply_for_loan(x)
            elif ch==7:
                main_menu()
            elif ch==8:
                exit(0)
            else:
                print("/n+--------------------------------------------------------------------+")
                print("| Invalid Input ! Please Enter Option 1/2/3/4/5/6/7/8                  |")
                print("+----------------------------------------------------------------------+")

        except ValueError:
            print("/n+--------------------------------------------------------------------+")
            print("| Invalid Input ! Please Enter Option 1/2/3/4/5/6/7/8                  |")
            print("+----------------------------------------------------------------------+")


def main_menu():
    print("+-------------------------------------+")
    print("|     BANK MANAGEMENT SYSTEM          |")
    print("|-------------------------------------+")
    print("|      1. Manager  Login              |")
    print("|      2. Customer Login              |")
    print("|      3. New Customer Registration   |")
    print("|      4. Exit                        |")
    print("+-------------------------------------+")
    while True:
        try:
            ch=int(input("\nEnter your choice(1/2/3/4)="))
            if ch==1:
                manager_login()
            elif ch==2:

                user_login()
            elif ch==3:
                customer_registration()
            elif ch==4:
                return
            elif ch==5:
                exit()
            else:
                print("/n+----------------------------------------------+")
                print("| Invalid Input ! Please Enter Option 1/2/3/4  |")
                print("+----------------------------------------------+")

        except ValueError:
            print("/n+----------------------------------------------+")
            print("| Invalid Input ! Please Enter Option 1/2/3/4  |")
            print("+----------------------------------------------+")


main_menu()
# y=int(input("enter your custid"))
# view_and_apply_for_loan(y)
# view_loan_applied_customers()
# loan()
# main_menu()
# view_account_details(yx)
# withdrawal(yx)
# view_loans_available()

