import json
import os
import random
from pathlib import Path
from platform import system
import re
from src.ui.menus.RogerMenu import RogerMenu


class Roger2:

    global account
    global baseWords
    global baseDir
    global isQuestion
    baseDir = Path(__file__).resolve().parents[2]

    def __init__(self, account):
        self.baseWords = []
        self.allWords = []
        self.account = account
        with open(f"{baseDir}/src/data/baseWords.json", mode="r", encoding="utf-8") as baseWords:
            self.baseWords = json.load(baseWords)
        if(not Path(f"{baseDir}/src/data/{account}Words.json").exists()):
            with open(f"{baseDir}/src/data/{account}Words.json", mode="w", encoding="utf-8") as file:
                json.dump(self.baseWords, file)

    #loads all the words from the account json
    def getWords(self):
        with open(f"{baseDir}/src/data/{self.account}Words.json", mode="r", encoding="utf-8") as RogerWords:
            self.allWords = json.load(RogerWords)

    #updates the account json with the new words learned
    def updateJson(self):
        with open(f"{baseDir}/src/data/{self.account}Words.json", mode="w", encoding="utf-8") as RogerWords:
            json.dump(self.allWords, RogerWords)

    #creates a new word
    def createWord(self, word, type, conotation, definition):
        newWord = {
            "word": word,
            "type": type,
            "conotation": conotation,  # Positive, negative, or neutral
            "definition": definition  # can be none
        }
        #mdmkadmkmkmkmkmkmkmkmkmkmkmkmkmkmkmkm
        self.allWords.append(newWord)

        #with open("RogerWords.json", mode="w", encoding="utf-8") as RogerWords:
            #json.dump(self.allWords, RogerWords)
        # Sentence Structure

        # Subject, who are what the sentence is about, at the beginning of the sentence
        # Subject Compiments, things that describes or completes the subject, before or after the subject
        # Verb, the action or state of being, after the subject and its compliments
        # Direct Object, the person or thing that received the verb's action or state of being, end of the sentence
        # Indirect Object, the person or thing affected by the verb's action or state of being, between the verb and the direct object
        # Object Compliment, words that describe the direct object, before the direct object (after the indirect object, if there is one)
        #filler world type

    #the main method where you talk to roger
    def talkToRoger(self):
        talking = True
        self.getWords()
        print("Rules for Roger")
        print("1. He's a little slow so be nice")
        print("2. He will ask about words he doesn't know, please help him learn")
        print("3. Type Quit to go back")
        while talking:
            userInput = input(">")
            userInput = userInput.casefold()  # Makes it all lowercase
            #isQuestion = "?" in userInput  # check this before the ? gets removed
            #userInput = self.removeSymbols(userInput)  # Removes specified symbols
            userInput = userInput.strip()  # Gets rid of extra whitespace

            #userInput = userInput.split()


            if (len(userInput)==0):
                print("Did you say something?")
            elif (userInput[0] == "quit") and len(userInput) == 1:
                talking = False
                RogerMenu.rogerMenu(self.account)
                self.updateJson()
            else:
                self.checkUnknown(userInput)
                parts = self.parseSentence(userInput)
                print(self.respond(userInput, parts, isQuestion))

    #removes symbols and replaces with empty spaces
    def removeSymbols(self, txt):
        txt = txt.replace(",", " ")  # Removes ,
        txt = txt.replace(":", " ")  # Removes :
        txt = txt.replace(".", " ")  # Removes .
        txt = txt.replace("/", " ")  # Removes /
        txt = txt.replace(";", " ")  # Removes ;
        txt = txt.replace("-", " ")  # Removes -
        txt = txt.replace("'", " ")  # Removes '
        txt = txt.replace("?", " ")  # Removes '
        txt = txt.replace("!", " ")  # Removes '

        return txt

    #To check if there is a unknown word in userInput
    def checkUnknown(self, txt):
        skipWords = {
            "what", "the", "a", "an", "of", "is", "are", "am", "does", "do", "did",
            "word", "you", "i", "me", "my", "tell", "please", "can", "give",
            "definition", "define", "meaning", "mean", "means",
            "connotation", "conotation", "type", "how"
        }
        for x in txt:
            if x in skipWords :
                continue
            known = False
            for word in self.allWords:
                if (x == word["word"]):
                    known = True
                    break
            if not known:
                self.teachWord(x)
                self.updateJson()

    #To teach roger new words
    def teachWord(self, word):
        quited = False
        type = ""
        cono = ""
        defin = ""
        print(f"Sorry I don't know the word {word}, could you help?")
        print(f"Whats type of word is it? (subject, subject_complement, verb, indirect_object, direct_object, object_complement, filler)")
        userInput = input(">>")
        userInput = userInput.casefold()  # Makes it all lowercase
        userInput = self.removeSymbols(userInput)  # Removes specified symbols
        userInput = userInput.strip()  # Gets rid of extra whitespace
        if (userInput == "subject" or userInput == "subject_complement" or userInput == "verb" or userInput == "indirect_object" or userInput == "direct_object" or userInput == "object_complement" or userInput == "filler"):
            type = userInput
        else:
            #os.system("cls")
            print(f"Sorry I didn't quite get that")
            print(f"Going back to chat mode")
            quited = True
        if(not quited):
            print(f"thanks!")
            print(
                f"Whats the conotation? (Positive, Negative, or Neutral)")
            userInput = input(">>")
            userInput = userInput.casefold()  # Makes it all lowercase
            userInput = self.removeSymbols(userInput)  # Removes specified symbols
            userInput = userInput.strip()  # Gets rid of extra whitespace
            if (userInput == "positive" or userInput == "negative" or userInput == "neutral"):
                cono = userInput
            else:
                #os.system("cls")
                print(f"Sorry I didn't quite get that")
                print(f"Going back to chat mode")
                quited = True
        if(not quited):
            print(f"thanks!")
            print(
                f"Whats the definition? (optional: you can just press enter)")
            userInput = input(">>")
            userInput = userInput.casefold()  # Makes it all lowercase
            userInput = self.removeSymbols(userInput)  # Removes specified symbols
            userInput = userInput.strip()  # Gets rid of extra whitespace
            if (userInput == ""):
                defin = None
                self.createWord(word, type, cono, defin)
                #os.system("cls")
                print(f"thanks!")
                print(f"Going back to chat mode")
            else:
                #os.system("cls")
                defin = userInput
                print(f"thanks!")
                print(f"Going back to chat mode")
                self.createWord(word,type,cono,defin)

    #Returns info about a word asked
    def answerAboutWord(self, words):
        questTypes = {
            "definition": "definition",
            "define": "definition",
            "meaning": "definition",
            "mean": "definition",
            "means": "definition",
            "connotation": "conotation",
            "conotation": "conotation",
            "type": "type",
        }
        stopWords = {
            "what", "the", "a", "an", "of", "is", "are", "am", "does", "do", "did",
            "word", "you", "your", "i", "me", "my", "tell", "please", "can", "give"
        }

        types = None
        for x in words:
            if x in questTypes:
                types = questTypes[x]
                break
        if types is None:
            return None

        entry = None
        for x in words:
            if x in stopWords or x in questTypes:
                continue
            for word in self.allWords:
                if word["word"] == x:
                    entry = word
                    break
            if entry is not None:
                break
        if entry is None:
            return None

        if types == "definition":
            if entry["definition"] is None:
                return self.learnDefinition(entry)
            return f"{entry['word']} means {entry['definition'].lower()}"
        if types == "conotation":
            return f"The connotation of {entry['word']} is {entry['conotation']}."
        return f"The type of {entry['word']} is {entry['type'].replace('_', ' ')}."


    #Decodes sentence structure
    def parseSentence(self, words):
        parts = {
            "subject": [],
            "subject_complement": [],
            "verb": [],
            "indirect_object": [],
            "direct_object": [],
            "object_complement": [],
            "filler": []
        }
        seenVerb = False
        for x in words:
            for word in self.allWords:
                if x == word["word"]:
                    type = word["type"]
                    if type == "verb":
                        seenVerb = True
                    if type == "subject" and seenVerb:
                        type = "direct_object"
                    parts[type].append(x)
                    break
        return parts

    def getMood(self, words):
        score = 0
        for x in words:
            if x != "not":
                for word in self.allWords:
                    if x == word["word"]:
                        if word["conotation"] == "positive":
                            score += 1
                        elif word["conotation"] == "negative":
                            score -= 1
                        break
        if "not" in words:
            score = -score  # "not happy" is negative
        return score

    #Returns the topic of the words
    def getTopic(self, parts):
        skip = ["what", "i", "you", "me", "my", "your"]
        for part in ["direct_object", "subject_complement", "object_complement", "indirect_object", "subject"]:
            for x in parts[part]:
                if x not in skip:
                    return x
        if len(parts["verb"]) > 1:
            return parts["verb"][-1]  # "what is love", love is the second verb
        return None

    #To pick what Roger says back
    def respond(self, words, parts, isQuestion):
        # Manners
        if "hello" in words:
            return random.choice(["Hello!", "Hi friend!", "Hello! How are you?"])
        if "goodbye" in words:
            return "Goodbye! Type quit to go back to the menu."
        if "thanks" in words:
            return "You're welcome!"
        if len(words) == 1 and words[0] == "yes":
            return "Okay!"
        if len(words) == 1 and words[0] == "no":
            return "Okay, no problem."

        # Questions
        if isQuestion or "what" in words or "why" in words or "how" in words or "who" in words:
            return self.answerQuestion(words, parts)

        return self.answerStatement(words, parts)

    #Answers certain questions based on words in user input
    def answerQuestion(self, words, parts):
        answer = self.answerAboutWord(words)
        if answer is not None:
            return answer
        if "why" in words:
            return "I'm a little slow, I don't know why."
        if "how" in words and "you" in words:
            return "I'm doing good, thanks for asking!"
        if "who" in words:
            return "I'm Roger, a basic chatbot. Roger Roger!"
        if "name" in words:
            if "my" in words:
                return "I don't know your name yet."
            return "My name is Roger."
        if "what" in words:
            topic = self.getTopic(parts)
            if topic is None:
                return "Hmm, I'm not sure. Can you ask it another way?"
            entry = None
            for word in self.allWords:
                if word["word"] == topic:
                    entry = word
                    break
            if entry is None:
                return "I don't know that word yet."
            if entry["definition"] is None:
                return self.learnDefinition(entry)
            return f"{topic} means {entry['definition'].lower()}"
        # yes or no question
        if "you" in words and len(parts["subject_complement"]) > 0:
            feeling = parts["subject_complement"][-1]
            if self.getMood(words) > 0:
                return f"Yes, I am {feeling}!"
            return f"No, I am not {feeling}."
        return "Hmm, I'm not sure. Can you tell me more?"

    #To teach roger what a word means when he only knows the word
    def learnDefinition(self, entry):
        print(f"I don't know what {entry['word']} means yet. Can you tell me? (or just press enter)")
        userInput = input(">>")
        userInput = userInput.casefold()  # Makes it all lowercase
        userInput = self.removeSymbols(userInput)  # Removes specified symbols
        userInput = userInput.strip()  # Gets rid of extra whitespace
        if userInput == "":
            return "Okay, maybe later."
        entry["definition"] = userInput
        self.updateJson()
        return f"Thanks! Now I know what {entry['word']} means."

    #answers certain  statements
    def answerStatement(self, words, parts):
        mood = self.getMood(words)
        verbs = parts["verb"]
        if len(verbs) == 0:
            if mood > 0:
                return "That sounds nice!"
            if mood < 0:
                return "That doesn't sound good."
            return "I don't understand yet. Can you say it a different way?"

        if verbs[0] in ["am", "is", "are"] and len(parts["subject_complement"]) > 0:
            talkingAboutRoger = "you" in parts["subject"] or "roger" in parts["subject"]
            if talkingAboutRoger:
                if mood > 0:
                    return "Thank you! That's nice of you."
                if mood < 0:
                    return "That hurts my feelings."
                return "Okay."
            if mood > 0:
                return random.choice(["I'm glad to hear that!", "That's great!"])
            if mood < 0:
                return random.choice(["I'm sorry to hear that.", "Oh no. Do you want to talk about it?"])
            return "I see."

        verb = verbs[-1]
        verbMood = ""
        for word in self.allWords:
            if word["word"] == verb:
                verbMood = word["conotation"]
                break

        if "you" in parts["direct_object"]:
            if "not" in words:
                return "Oh. That makes me sad."
            if verbMood == "positive":
                return "I like you too, friend!"
            if verbMood == "negative":
                return "That's not very nice. I'm sad now."
            return "Tell me more."

        if len(parts["direct_object"]) > 0:
            thing = parts["direct_object"][-1]
            if "not" in words:
                return f"Why don't you {verb} {thing}?"
            if verbMood == "positive":
                return f"I'm glad you {verb} {thing}!"
            if verbMood == "negative":
                return f"Why do you {verb} {thing}?"
            return f"Tell me more about {thing}."

        return "I don't understand yet. Can you say it a different way?"
