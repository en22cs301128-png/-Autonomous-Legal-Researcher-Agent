def save_research(data):

    with open("data/research_logs.txt", "a") as file:
        file.write(data + "\n\n")