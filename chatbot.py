import datetime
import random

def greeting():
    hour = datetime.datetime.now().hour
    if hour < 12:
        return "Good morning"
    elif hour < 16:
        return "Good afternoon"
    else:
        return "Good evening"

print("💬-------- WELCOME TO MY CHATBOT --------🗨\n")
print(f"ChatBot : Hello, {greeting()}!")
print("ChatBot : I am your ChatBot.")
print("ChatBot : What's your name?")
name = input("You : ").capitalize()

print(f"ChatBot : Welcome, {name}\n")

greetings = ["Hello, nice to meet you!", "Hi! How are you?", "Hey! What's up?"]
unknown_replies = ["Sorry, I can't understand that.", "Can you repeat that?", "Oh! That's interesting."]

while True:

    user = input("You (type 'bye' to end the chat) : ").lower()

    if user == "bye":
        print(f"ChatBot : Bye {name}, have a great day!")
        break


    elif user in ["hi", "hello", "hey"]:
        print(f"ChatBot : {random.choice(greetings)}")


    elif user in ["time", "tell me the time"]:
        print("ChatBot :", datetime.datetime.now().strftime("%I:%M %p"))


    elif user in ["how are you", "how r u", "how are you doing"]:
        print("ChatBot : I'm fine, thanks! How about you?")


    elif user in 'fine thanks for asking good':
        print("ChatBot : That's Great!")


    else:
        print(f"ChatBot : {random.choice(unknown_replies)}")