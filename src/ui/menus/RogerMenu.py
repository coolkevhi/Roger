#Last Changed: Javier
import os

class RogerMenu:

    def rogerMenu(account):
        os.system("cls")
        from src.chatbot.Roger2 import Roger2
        roger = Roger2(account)
        #Roger Menu
        while True:
            print()
            print("=======ROGER INTERFACE=======")
            print()
            print("Welcome to Roger the Basic Chatbot!")
            print("Please use proper grammar when talking to Roger")
            print("[1] Chat with Roger")
            #print("[2] Teach Roger")
            print("[2] Return to MainMenu")
            select1 = input(">>")
            if select1 == "1":
                os.system("cls")
                roger.talkToRoger()
            #elif select1 == "2":
                #os.system("cls")
                #print("In Progress")
            elif select1 == "2":
                from src.ui.menus.MainMenu import MainMenu
                MainMenu.mainMenu()
                #print("Roger says Bye!")
                break
            else:
                os.system("cls")
                print("Invalid Input")
