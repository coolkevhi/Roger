#Discontinued

#Discontinued

#Discontinued


import os

from src.ui.menus.RogerMenu import RogerMenu
from src.ui.menus import MainMenu


class Roger:

    global account

    def __init__(self, account):
        posWords = {"good", "nice", "pretty", "smart"} #If they are nice words
        negWords = {"bad", "mean", "hate", "trash", "dogwater", "sucks", "suck", "ugly"} #If they are not nice words
        toRoger = {"you", "your"} #Words that are targeted to Roger
        toElse = {"they"} #Words that aren't targeted to Roger
        toUser = {"me", "myself", "i"} #Words that the user uses for themself




        #Roger's Vocab use to determine appropriate responses to the user
        self.rogerVocab = {"name": "Roger", "posWords": posWords, "negWords": negWords, "toRoger": toRoger, "toElse": toElse, "toUser": toUser}

        #Saved on the account so each account keeps its own WIP
        self.rogerVocab = account.setdefault("rogerVocab", self.rogerVocab)
        self.account = account





    def talkToRoger(self):
        print(f"Hi my name is {self.rogerVocab.get("name")}!")
        print("Type Quit to go back")
        while True:
            userInput = input(">")
            userInput = userInput.casefold() #Makes it all lowercase
            userInput = self.removeSymbols(userInput) #Removes specified symbols
            userInput = userInput.strip() #Gets rid of extra whitespace
            if userInput == "quit":
                os.system("cls")
                RogerMenu.rogerMenu(self.account)




            self.determineResponse(userInput)








    def removeSymbols(self, txt):
        txt = txt.replace(",", " ") # Removes ,
        txt = txt.replace(":", " ") # Removes :
        txt = txt.replace(".", " ") # Removes .
        txt = txt.replace("/", " ") # Removes /
        txt = txt.replace(";", " ") # Removes ;
        txt = txt.replace("-", " ") # Removes -
        txt = txt.replace("'", " ") # Removes '




        return txt
 




    def determineIntent(self, txt):
        #Using known words determine if the message is pos or neg and to who
        totalPos = self.howManyPosWords(txt)
        totalNeg = self.howManyNegWords(txt)
        intent = totalPos - totalNeg
        print(intent)




        return intent




    def howManyPosWords(self,txt):
        totalPos = 0
        txt = txt.split() #Turns it into a list
        for x in txt:
            for y in self.rogerVocab["posWords"]:
                if x == y:
                    totalPos += 1




        return totalPos




    def howManyNegWords(self, txt):
        totalNeg = 0
        txt = txt.split() #Turns it into a list
        for x in txt:
              for y in self.rogerVocab["negWords"]:
                    if x == y:
                        totalNeg += 1




        return totalNeg




    def whoIsTargeted(self, txt):
     # Determines who is targeted by the last person mentioned
        global targeted
        targeted = -1
        global target
        target = "none"
        for x in self.rogerVocab["toRoger"]:
            if txt.rfind(x) > targeted:
                targeted = txt.rfind(x)
                target = "roger"
                break
            else:
                for x in self.rogerVocab["toElse"]:
                    if txt.rfind(x) > targeted:
                        targeted = txt.rfind(x)
                        target = "else"
                        break
                    else:
                        for x in self.rogerVocab["toUser"]:
                            if txt.rfind(x) > targeted:
                                targeted = txt.rfind(x)
                                target = "user"
                                break








                print(target)
                return target




    def determineResponse(self, txt):
        if self.specificResponse(txt):
            pass
        else:
            intent = self.determineIntent(txt) #Determines if user intent is positive or negative
            target = self.whoIsTargeted(txt) #Determines who is being targeted with the phrase




            if intent < 0 and target == "roger":
                print("I'm sorry you feel that way about me")
           
            elif intent > 0 and target == "roger":
                 print("Oh, thank you!")




       




    def specificResponse(self, txt):
        if txt == "i like your name" or txt == "i love your name":
            print("OMG Thank you so much")
            print("Someone once said my name sucks :(")
            print("But you proved them wrong :)")
            return True




        if txt == "hi" or txt == "hello":
            print("Hi, my name is Roger")
            return True
