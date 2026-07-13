users = { }

def register():
    username = input('Enter username:')
    password = input('Enter password:')

    if username == ''or password =='':
        print('Empty input is not allowed')
        return
    
    if username in users :
        print('Username already exists')
        return 
    
    if len(password) < 6 :
        print('Password must be at least 6 characters')
        return 
    
    users[username]={
        'password': password,
        'balance': 0
    }

    print('Account created successfully ')
 
 
def login():
    attempts = 3

    while attempts > 0:
        username = input("Enter username: ")
        password = input("Enter password: ")

        if username in users and users[username]["password"] == password:
            print("Login successful")
            return username

        attempts -= 1
        print("Incorrect username or password")
        print("Attempts left:", attempts)

    return None
 

def check_balance(username):
    print('Your balance is :' , users[username]['balance'])


def deposit(username):
    amount= float(input('Enter amount:'))

    if amount <= 0:
        print('Amount must be greater than zero')
        return
    users[username]['balance']+=amount
    print('Deposit successful')

def withdraw(username):
    amount= float(input('Enter amount:'))

    if amount <=0:
        print('Amount must be greater than zero')
        return
    
    if amount > users[username]['balance']:
    
        print('Insufficient balance')
        return
    users[username]['balance'] -= amount

    print('Withdrawal successful')


def transfer(username):
    recipient = input("Enter recipient username: ")

    if recipient not in users:
        print("Username does not exist")
        return

    if recipient == username:
        print("You cannot transfer to yourself")
        return

    amount = float(input("Enter amount: "))

    if amount <= 0:
        print("Amount must be greater than zero")
        return

    if amount > users[username]["balance"]:
        print("Insufficient balance")
        return

    users[username]["balance"] -= amount
    users[recipient]["balance"] += amount

    print("Transfer successful")

def change_password(username):
    current_password = input("Enter current password: ")

    if users[username]["password"] != current_password:
        print("Incorrect password")
        return

    new_password = input("Enter new password: ")

    if len(new_password) < 6:
        print("Password must be at least 6 characters")
        return

    users[username]["password"] = new_password

    print("Password changed successfully")


def bank_menu(username):
    while True:
        print('\n========Bank Menu========')
        print('1. Check Balance')
        print('2. Deposit')
        print('3. Withdraw')
        print('4. Transfer')
        print('5. Change Password')
        print('6. Logout')

        choice = input('choose: ')

        if choice == '1':
            check_balance(username)

        elif choice == '2':
            deposit(username)

        elif choice == '3':
            withdraw(username)

        elif choice =='4':
            transfer(username)

        elif choice =='5':
            change_password(username)

        elif choice == '6':
            print('Logged out')
            break

        else:
            print('Invalid choice')

while True:
    print('\n============= Welcome To Python Bank================')
    print('1. Register')
    print('2. Login')
    print('3. Exit')

    choice = input('Choice: ')

    if choice == '1':
        register()

    elif choice == '2' :
        current_user =  login()

        if current_user :
            bank_menu(current_user)

    elif choice == '3' :
        print('Goodbye!')
        break

    else :
        print('Invalid choice')


