ukwuani_dictionary = {
    "Mother":"Nne",
    "Father" : "Nna",
    "Child" : "Nwa",
    "Water":"Mmili",
    "Food":"Nli",
    "House":"ulo",
    "Book":"okpa",
    "School":"inokpa",
    "Child":"oyi",
    "plate":"ogo",
    "spoon":"ebu",
    "Sun":"eno",
    "Moon":"oya",
    "Star":"enyinyowo",
    "Love":"ihotu",
    "Friend":"okobia",
    "God":"ocho",
    "Name":"iye",
    "Market":"ohi",
}

while True:
    word = input("Enter an English word to translate to idoma (or type 'exit' to exit): ").lower()

    if word == "":
        print("Please enter an English word to translate to idoma.")
        continue

    if word.lower() == "exit":
        print("Goodbye!")
        break


    translation = ukwuani_dictionary.get(word)

    if translation:
        print(f"The Ukwuani translation of '{word}' is '{translation}'.")
    else:
        print("word not found in the dictionary.")
