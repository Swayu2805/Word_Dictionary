def main():
    Word_Dictionary = {
        'hi': 'a way of greeting',
        'eyes': 'an organ for seeing',
        'earth': 'a planet in space',
    }

    while True:
        word = input("Enter a word (or press Enter to quit): ")

        if word == "":
            break

        if word in Word_Dictionary:
            print(word, ":", Word_Dictionary[word])
        else:
            print("Word not found in dictionary.")

main()
