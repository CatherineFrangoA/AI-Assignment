
print("Hello! I am the College Helper.")
print("Type Bye to stop.")

while True:
    user = input("You: ").lower()

    if user == "bye":
        print("Bot: Goodbye!")
        break

    elif user == "library":
        print("Bot: The library is open from 8:30 AM to 6 PM.")

    elif user == "bus":
        print("Bot: Apply for a bus pass at the transport office.")

    else:
        print("Bot: I do not know. Please contact the office.")
