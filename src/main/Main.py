from src.data.Users import Users
from src.ui.menus.MainMenu import MainMenu
from src.ui.menus.RogerMenu import RogerMenu


class Main:

    #debugging
    Users.users.update({f"a": {"login": "a", "loginScreen": f"aaaaaaaaaaaaaaaaaa"}})
    #Users.users.update({f"b": {"login": "b", "loginScreen": f"bbbbbbbbbbbbbbbbbb"}})
    RogerMenu.rogerMenu("a")

    #Runs the welcome message
    #MainMenu.welcomeMessage()

    #Runs the main menu
    #MainMenu.mainMenu()


