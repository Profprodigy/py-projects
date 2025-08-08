from cryptography.fernet import Fernet
print('------------------------Password Manager------------------------')
master_pwd = input('What is the master password: ')
if master_pwd != 'admin':
    print('------------------------------------------------------------------------')
    print('Wrong Password.')
    exit()

'''
def write_key():
    key = Fernet.generate_key()
    with open("key.key", "wb") as key_file:
        key_file.write(key)
write_key()
'''
def load_key():
    with open('key.key', 'rb') as file:
        key = file.read()
        return key
key = load_key() + master_pwd.encode()
fer = Fernet(key)

def add():
    name = input('Account name: ')
    password = input('Password: ')
    with open('C:\\Users\\DELL\\Downloads\\passwords.txt', 'a') as f:
        f.write(name + '|' + fer.encrypt(password.encode()).decode() + '\n')

def view():
    with open('C:\\Users\\DELL\\Downloads\\passwords.txt', 'r') as f:
        for line in f:
            name, password = line.rstrip().split('|')
            print(f'''
            {name} | {fer.decrypt(password.encode()).decode()}
            ''')

def retrieve():
    name = input('What is the name of the account whose password you\'re looking for: ')
    with open('C:\\Users\\DELL\\Downloads\\passwords.txt', 'r') as f:
        for line in f:
            lines = line.rstrip().split('|')
            if lines[0].lower() == name.lower():
                print(f'''Username: {lines[0]}
Password: {fer.decrypt(lines[1].encode()).decode()}''')


while True:
    option = input('''
Enter the number that applies
    1. Retrieve a password
    2. Add a password
    3. View all saved passwords
    4. Quit Program
''')
    if option == '1':
        retrieve()
    elif option == '2':
        add()
    elif option == '3':
        view()
    else:
        break

