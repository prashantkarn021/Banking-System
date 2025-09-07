import json
def save_data(accounts):
    with open('accounts.json', 'w') as f:
        json.dump(accounts, f)
        
def load_data():
    try:
        with open('accounts.json', 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return {}
    

accounts = load_data()  #username: {password: str, balance: float}

def create_account():
    username = input("Enter new username: ")
    if username in accounts:
        print("Username already exists!")
        return 
    password = input("Enter new password: ")
    accounts[username] = {'password': password, 'balance': 0.0}
    print("Account created successfully!")
    
#2   User_Login
from auth import accounts
def login():
    username = input("Enter username: ")
    password = input("Enter password: ")
    user = accounts.get(username)
    if user and user['password'] == password:
        print("Login successful!")
        return(username)
    else:
        print("Invalid username or password!")
        return None
    
#3     Account Menu
from auth import accounts
from auth import login
def account_menu(username):
    while True:
        print("\nAccount Menu---")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")    
        print("4. Logout")
        
        choice = input("Enter your choice: ")
        if choice == '1':
            print(f"Your balance is: ${accounts[username]['balance']}")
        elif choice == '2':
            amount = float(input("Enter amount to deposit: $"))
            accounts[username]['balance'] += amount
            print("Amount deposited successfully!")
        elif choice == '3':
            amount = float(input("Enter amount to withdraw: $"))
            if amount > accounts[username]['balance']:
                print("Insufficient balance!")
            else:
                accounts[username]['balance'] -= amount
                print("Amount withdrawn successfully!")
        elif choice == '4':
            print("Logging out...")
            break
        else:
            print("Invalid choice! Please try again.")
        
#4    Main Menu
from auth import create_account
from auth import login
from account import account_menu
def main_menu():
    while True:
        print("=========Welcome to the Banking System=========")
        print("1. Create Account")
        print("2. Login")       
        print("3. Exit")
        
        choice = input("Enter your choice: ")
        if choice == '1':
            create_account()
            input("Username: ")
            input("Password: ")
            print("Account created successfully!")
        elif choice == '2':
            username = login()
            if username:
                account_menu(username)
        elif choice == '3':
            save_data(accounts)
            print("Thank you for using the system. Goodbye!")
            break
        else:
            print("Invalid choice! Please try again.")
if __name__ == "__main__":
    main_menu()

        