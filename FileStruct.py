with open("my.txt", "r", encoding="utf-8", errors="ignore") as file:
    print(file.read())

    with open("my.txt", "a", encoding="utf-8", errors="ignore")as file:
        file.write("\nwelcome to plp")
        