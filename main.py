import csv
from datetime import datetime
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import warnings 

warnings.filterwarnings("ignore")

time = str(datetime.today())
month = time[5:7]

def main_func(curr_user,month):

    while True:
        print(f"====== Smart Expense Tracker ====== {curr_user}")
        df = pd.read_csv("expences.csv")
        df = df[df["username"] == curr_user]
        choice = int(input("1. Add Expense\n2. View Expenses\n3. Monthly Summary\n4. Category Breakdown\n5. Exit\n"))
        if choice == 1:
            date = input("Enter Date (YYYY-MM-DD):")
            category = input("Enter Category (Food/Travel/Bills):")
            amount = int(input("Enter amount:"))
            Description = input("Enter Description:")

            with open("expences.csv",'a',newline="") as f:
                writer = csv.writer(f)
                writer.writerow([curr_user,date,category,amount,Description])
            print("Expences added")

        elif choice == 2:
            category_data = df.groupby("category")["amount"].sum().reset_index()
            sns.barplot(x = "category",y = "amount", data = category_data)
            plt.title("Expences")
            plt.show()

        elif choice == 3:
            def extract_month(text):
                return text[5:7]
            
            df['month'] = df['date'].apply(extract_month)
            new_df = df[df['month'] == month]
            if new_df.empty:
                print("Nothing's added this month")
            else:
                new_df.sort_values(by = 'amount',ascending = False,inplace = True)
                print(new_df)
                print()
                print(f"Breakdown :\n{new_df.groupby('category')['amount'].sum()}")
                print()
                print(f"Highest spending category\n{new_df.head(1)[['category','amount']]}")
                print()

        elif choice == 4:
            category_data = df.groupby("category")["amount"].sum()

            category_data.plot(kind="pie", autopct="%1.1f%%")
            plt.title("Category Breakdown")
            plt.ylabel("")
            plt.show()

        else:
            return 

def login():
    file = "users.csv"
    print("=====Login=====")
    user_name = input("Enter username:")
    password = input("Enter password:")
    flag = False

    with open(file,"r") as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            if user_name == row[0] and password == row[1]:
                main_func(row[0],month)
                flag = True
        
        if not flag:
            print("user not found")


def register():
    file = "users.csv"
    print("=====Register=====")
    user_name = input("Enter username:")
    password = input("Enter password:")
    
    with open(file,'r') as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            if row[0] == user_name:
                print("user already exists")
                login()
                return 
            
    with open(file,"a",newline="") as f:
        writer = csv.writer(f)
        writer.writerow([user_name,password])
        print("account created successfully")
    main_func(user_name,month)

def start():
    while True:
        print("====== Welcome to Expense Tracker ======")
        print("1.Login \n2.Register \n3.Exit")

        try:
            user_choice = int(input("Enter choice:"))
        except:
            print("enter a number")
            print("====== Welcome to Expense Tracker ======")
            print("1.Login \n2.Register \n3.Exit")
            user_choice = int(input("Enter choice:"))

        if user_choice == 1:      
            login()

        if user_choice == 2:
            register()

        if user_choice == 3:
            exit()

start()