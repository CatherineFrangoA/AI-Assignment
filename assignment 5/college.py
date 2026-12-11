
def read_faq(path):
    faq = {}
    heading = None

    with open(path, "r") as file:
        for line in file:
            line = line.strip()

            if line.startswith("##"):
                heading = line.replace("#", "").strip().lower()
                faq[heading] = []

            elif heading and line:
                faq[heading].append(line)

    return faq

faq = read_faq("assignment 5/data/faq.md")

while True:
    question = input("You: ").lower()

    if question == "bye":
        print("Bot: Goodbye!")
        break

    found = False

    for heading, answers in faq.items():
        if heading in question:
            print("Bot:", " ".join(answers))
            found = True
            break

    if not found:
        print("Bot: Sorry, answer not found.")

