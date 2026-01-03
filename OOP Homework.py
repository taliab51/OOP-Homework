class User():
    def __init__(self, userName, Password):
        self.userName = userName
        self.Password = Password
        self.IsAdmin = False

    def IsAdmin(self):
        return self.IsAdmin

    def changePassword(self,oldPassword):
        #checks that old password is correct before letting user change password
        if self.Password == oldPassword:

            IsValid = False
            while IsValid == False:
                newPassword = input("Enter new Password")
                if self.CheckNewPasswordValidity(newPassword)==True:
                    self.Password = newPassword
                    print("Password successfully changed")
                    IsValid = True
                else:
                    print("Password not valid")
        else:
            print("Old password is incorrect")

    def CheckNewPasswordValidity(self,newPassword):
        if len(newPassword)<8:
            print("Password must be at least 8 characters long")
            return False
        HasUpper = False
        for char in newPassword:
            if char.isupper()==True:
                HasUpper = True
                break

            else:
                print("Password must contain at least one uppercase letter")
                return False
        HasLower = False
        for char in newPassword:
            if char.islower() == True:
                HasLower = True
                break

            else:
                print("Password must contain at least one lowercase letter")
                return False
        HasDigit = False
        for char in newPassword:
            if char.isdigit() == True:
                HasDigit = True
                break

            else:
                print("Password must contain at least one digit")
                return False

        if " " in newPassword:
            print("Password cannot contain space")
            return False


        return True

    def AuthenticateUser(self,InputtedUsername,InputtedPassword):
        if InputtedPassword == self.Password and InputtedUsername == self.userName:
            return True
        else:
            print("Password and Username do not match our records")
            return False

class Admin(User):
    def __init__(self,userName,Password):
        super().__init__(userName,Password)
        self.IsAdmin = True

    def promoteUser(self,user):
        user.isAdmin = True
        print("You are now admin")

    def resetPassword(self,user,newPassword):
        if self.CheckPasswordValidity(newPassword)==True:
            user.Password = newPassword
            print("Password has been reset")
        else:
            print("Password not valid")

    def deleteUser(self,user,UsersList):
        if user in UsersList:
            UsersList.remove(user)
            print("User has been deleted")
        else:
            print("User not found")

