import time

class BankAccount:
    def __init__(self, nome, cpf, idade, saldo=0.0):
        self.nome = nome
        self.cpf = cpf
        self.idade = idade
        self.saldo = saldo

accounts = []
current_account = None  # conta atualmente logada

# ---------------------------- FUNÇÕES ---------------------------- #

def login():
    global current_account
    cpf = input("Enter CPF to access account: ")

    for acc in accounts:
        if acc.cpf == cpf:
            current_account = acc
            print(f"Logged into account of {acc.nome}.")
            return
    
    print("!@#Account not found.#@!")

def deposit(amount):
    if current_account is None:
        print("!@#No account selected. Use LOGIN first.#@!")
        return

    if amount > 0:
        current_account.saldo += amount
        print(f"Deposit successful in account of {current_account.nome} (CPF: {current_account.cpf})!")
        print(f"New balance: {current_account.saldo:.2f}")
    else:
        print("!#@Invalid amount.!@#")


def withdraw(amount):
    if current_account is None:
        print("No account selected. Use LOGIN first.")
        return

    if amount <= 0:
        print("!@#Invalid amount.!@#")
    elif amount > current_account.saldo:
        print("!@#Insufficient funds.!@#")
    else:
        current_account.saldo -= amount
        print(f"Withdrawal successful from account of {current_account.nome} (CPF: {current_account.cpf})!")
        print(f"New balance: {current_account.saldo:.2f}")


def check_balance():
    if current_account is None:
        print("!@#No account selected. Use LOGIN first.!@#")
        return
    print(f"Your current balance is: {current_account.saldo:.2f}")
    if current_account.saldo < 0:
        print("!!!Warning: Your account is overdrawn!!!")    

def register():
    nome = input("Enter your name: ")
    cpf = input("Enter your CPF: ")
    idade = int(input("Enter your age: "))

    new_account = BankAccount(nome, cpf, idade)
    accounts.append(new_account)

    print(f"Account created for {new_account.nome}.")

def list_accounts():
    if len(accounts) == 0:
        print("!@#No accounts registered.!@#")
        return
    
    print("Registered Accounts:")
    for acc in accounts:
        print(f"Name: {acc.nome}, CPF: {acc.cpf}, Age: {acc.idade}, Balance: {acc.saldo:.2f}")

# ---------------------------- MENU ---------------------------- #

def menu():
    global current_account

    while True:
        # ---------------- MENU PRINCIPAL (ANTES DO LOGIN) ---------------- #
        if current_account is None:
            print("\n=== Welcome to Banco do Zaza ===")
            print("Please select an option:")
            print("[R] - Register")
            print("[G] - Login")
            print ("[L] - List Accounts")
            print("[E] Exit")
            print("-----------------------------------")

            choice = input("Select an option: ").upper()

            if choice == 'R':
                register()
            elif choice == 'G':
                login()
            elif choice == 'L':
                list_accounts()
            elif choice == 'E':
                print("Goodbye!")
                time.sleep(1)
                break
            else:
                print("Invalid option.")
        
        # ---------------- MENU DEPOIS DO LOGIN ---------------- #
        else:
            print(f"\n=== Logged as {current_account.nome} ===")
            print("D - Deposit")
            print("W - Withdraw")
            print("C - Check Balance")
            print("L - List Accounts")
            print("O - Logout")
            print("E - Exit")

            choice = input("Select an option: ").upper()

            if choice == 'D':
                amount = float(input("Enter amount to deposit: "))
                deposit(amount)

            elif choice == 'W':
                amount = float(input("Enter amount to withdraw: "))
                withdraw(amount)

            elif choice == 'C':
                check_balance()

            elif choice == 'L':
                list_accounts()

            elif choice == 'O':
                print("Logging out...")
                current_account = None
                time.sleep(1)

            elif choice == 'E':
                print("Goodbye!")
                time.sleep(1)
                break

            else:
                print("#@!Invalid option.!@#")


time.sleep(1)
menu()
