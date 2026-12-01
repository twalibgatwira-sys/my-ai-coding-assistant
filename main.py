print("Welcome to my AI coding assistant")
print("I am your personal codinng helper.")
name=input("Whats your name?")
print("Helloimport time
import sys

def typing_effect(text, speed=0.04):
    for letter in text:
        sys.stdout.write(letter)
        sys.stdout.flush()
        time.sleep(speed)
    print()

typing_effect("Hello! I am your AI Coding Assistant.")
typing_effect("Ask me anything about coding!")

while True:
    question = input("\nYou: ").lower()

    if question == "hello":
        typing_effect("Hello! How can I help you?")

    elif question == "what is python":
        typing_effect("Python is a programming language.")

    elif question == "what is html":
        typing_effect("HTML is used to create web pages.")

    elif question == "bye":
        typing_effect("Goodbye! Happy coding!")
        break

    else:
        typing_effect("I don't know that yet. Teach me!")",name)
print("Lets start coding together!")
