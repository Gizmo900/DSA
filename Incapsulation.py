
#This Python program creates a simple login account and protects the user’s password with an “admin password”.


class Login:
    def __init__(self, username, password):
        self.username = username
        self.__password = password
    def get_password(self):
        admin_password = input("Enter the admin password to access the user's password:")
        if admin_password == "admin123":
            print("Access granted. The user's password is:", self.__password)
        else:
            print("Incorrect password. Access denied.")
    
user1 = Login("Parsa", "12345")
print(user1.username)
user1.get_password()
