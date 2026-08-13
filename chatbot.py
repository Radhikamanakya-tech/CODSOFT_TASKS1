print("===================================")
print("      CODSOFT AI CHATBOT")
print("===================================")
print("Bot: Hello! Main aapka chatbot hoon.")
print("Bot: Exit karne ke liye 'bye' type karo.\n")

while True:
    user = input("You: ").lower().strip()

    if user in ["hello", "hi", "hey"]:
        print("Bot: Hello! Kaise ho?")

    elif "how are you" in user:
        print("Bot: Main bilkul theek hoon! Aap kaise ho?")

    elif "your name" in user or "who are you" in user:
        print("Bot: Mera naam CODSOFT AI Chatbot hai.")

    elif "help" in user:
        print("Bot: Main basic questions ka answer de sakta hoon.")

    elif "thank" in user:
        print("Bot: You're welcome!")

    elif user == "bye":
        print("Bot: Goodbye! Have a nice day!")
        break

    else:
        print("Bot: Sorry, mujhe ye samajh nahi aaya.")