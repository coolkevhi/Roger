import json

from src.ui.menus.RogerMenu import RogerMenu


class Roger2:

    global account

    def __init__(self, account):
        self.allWords = []
        self.account = account

    def getWords(self):
        with open("RogerWords.json", mode="r", encoding="utf-8") as RogerWords:
            self.allWords = json.load(RogerWords)

    def createWord(self, word, type, conotation):
        newWord = {
            "word": word,
            "type": type,
            "conotation": conotation  # Positive, negative, or neutral
        }

        self.allWords.append(newWord)

        with open("RogerWords.json", mode="w", encoding="utf-8") as RogerWords:
            json.dump(self.allWords, RogerWords)
        # Sentence Structure

        # Subject, who are what the sentence is about, at the beginning of the sentence
        # Subject Compiments, things that describes or completes the subject, before or after the subject
        # Verb, the action or state of being, after the subject and its compliments
        # Direct Object, the person or thing that received the verb's action or state of being, end of the sentence
        # Indirect Object, the person or thing affected by the verb's action or state of being, between the verb and the direct object
        # Object Compliment, words that describe the direct object, before the direct object (after the indirect object, if there is one)

        # I dont know if I should make a filler world type

    def talkToRoger(self):
        talking = True
        print("Rules for Roger")
        print("1. He's a little slow so be nice")
        print("2. He will ask about words he doesn't know, please help him learn")
        print("3. Type Quit to go back")
        while talking:
            userInput = input(">")
            userInput = userInput.casefold()  # Makes it all lowercase
            userInput = self.removeSymbols(userInput)  # Removes specified symbols
            userInput = userInput.strip()  # Gets rid of extra whitespace

            userInput = userInput.split()
            if (userInput[0] == "quit") and len(userInput) == 1:
                talking = False
                RogerMenu.rogerMenu(self.account)

    def removeSymbols(self, txt):
        txt = txt.replace(",", " ")  # Removes ,
        txt = txt.replace(":", " ")  # Removes :
        txt = txt.replace(".", " ")  # Removes .
        txt = txt.replace("/", " ")  # Removes /
        txt = txt.replace(";", " ")  # Removes ;
        txt = txt.replace("-", " ")  # Removes -
        txt = txt.replace("'", " ")  # Removes '

        return txt




