class Password:
    def check(self, password):
        return (len(password) >= 8 
                and any(c.islower() for c in password) 
                and any(c.isupper() for c in password) 
                and any(c.isdigit() for c in password) 
                and any(c in "!@#$%^&*()_-+=" for c in password))

class StrongPassword(Password):
    def validate(self, password):
        if self.check(password):   
            print("Your Password is Strong")
        else:
            print("Please! Enter Strong Password")

pwd = input("Please Enter Your Password: ")   
obj = StrongPassword()
obj.validate(pwd)

