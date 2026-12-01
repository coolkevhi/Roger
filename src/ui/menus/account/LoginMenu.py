import os

import bcrypt

from src.chatbot.Roger import Roger
from src.data.Users import Users
from src.ui.LoggedInScreen import LoggedInScreen
from src.ui.menus.RogerMenu import RogerMenu


class LoginMenu:

    #gets user data
    users = Users.getUsers()

    #If user is on the entering password part of the login menu
    onPassword = False

    #stores username
    username = ""

    #If user has put an invalid option on a incorrect username or password section of the login menu
    invalid = False

    choice = ""

    #login menu allowing user to input username and password to login
    @staticmethod
    def loginMenu(error=False):
        from src.ui.menus.MainMenu import MainMenu
        print()
        print("=======Login Menu=======")
        print()
        if not LoginMenu.onPassword:
            if error:
                print("\033[3m" + "Invalid Username" + "\033[3m")
                if LoginMenu.invalid: print("\033[3m" + "Please put an available option" + "\033[3m")
                print("[1] Try Again")
                print("[2] Return to Main Menu")
                LoginMenu.choice = input("")
                if (LoginMenu.choice == "1"):
                    LoginMenu.invalid = False
                    os.system("cls")
                    LoginMenu.loginMenu()
                elif (LoginMenu.choice == "2"):
                    LoginMenu.invalid = False
                    LoginMenu.onPassword = False
                    MainMenu.mainMenu()
                else:
                    LoginMenu.invalid = True
                    LoginMenu.reRunLoginMenu()
            else:
                LoginMenu.choice = input("Please enter your USERNAME: ")
        else:
            pass
        if LoginMenu.onPassword and not error:
            print("Please enter your USERNAME: " + LoginMenu.username)
        elif LoginMenu.checkUsername(LoginMenu.choice) and not error:
            LoginMenu.username = LoginMenu.choice
            LoginMenu.onPassword = True
        elif not LoginMenu.onPassword:
            LoginMenu.reRunLoginMenu()
        if not error: LoginMenu.choice = input("Please enter your PASSWORD: ")
        if error:
            print("\033[3m" + "Invalid Password" + "\033[3m")
            if LoginMenu.invalid: print("\033[3m" + "Please put an available option" + "\033[3m")
            print("[1] Try Again")
            print("[2] Return to Main Menu")
            LoginMenu.choice = input("")
            if (LoginMenu.choice == "1"):
                os.system("cls")
                LoginMenu.invalid = False
                LoginMenu.loginMenu()
            elif (LoginMenu.choice == "2"):
                LoginMenu.invalid = False
                LoginMenu.onPassword = False
                os.system("cls")
                MainMenu.mainMenu()
            else:
                LoginMenu.invalid = True
                LoginMenu.reRunLoginMenu()
        elif LoginMenu.checkPassword(LoginMenu.choice):
            #logged in
            LoginMenu.onPassword = False
            os.system("cls")
            LoggedInScreen.printAsciiArt(LoginMenu.username)
            print()
            print(f"Welcome back {LoginMenu.username}!")
            print()
            print("press enter to talk to Roger")
            LoginMenu.choice = input()
            RogerMenu.rogerMenu(LoginMenu.users[LoginMenu.username]) #this account's Roger
        else:
            LoginMenu.reRunLoginMenu()

    #checks if username user inputted is valid
    def checkUsername(username):
        if username in LoginMenu.users:
            return True
        else:
            return False

    #checks if password user inputted is valid
    def checkPassword(password):
        #debugging
        if (LoginMenu.username == "a" or "b") & (password == LoginMenu.username):
            return True

        # Retrieve stored hash and check user input against it
        pwd_bytes = password.encode("utf-8")
        storedPassword = LoginMenu.users[LoginMenu.username]["login"]
        if bcrypt.checkpw(pwd_bytes, storedPassword):
            return True
        else:
            return False

    #reruns the login menu with error set to true running the incorrect section for either the password or username
    def reRunLoginMenu():
        os.system("cls")
        LoginMenu.loginMenu(True)

