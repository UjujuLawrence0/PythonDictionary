ibibio_dictionary = {
    "Sister":"Eyenaka",
    "Husband":"Ebe",
    "Wife":"Nwan",
    "Food":"Inidia",
    "Time":"Ini",
    "Praise":"Itoro",
    "Book":"Nwed",
    "School":"Ufok Nwed",
    "House":"Ufok",
    "Good Morning":"Emesiere",
    "Rice":"Edesi",
    "Chief":"Obong",
    "Hand":"Ubok",
    "Leg":"Ukot",
    "Eyes":"Eyin",
    "Water":"Mmon",
    "Rain":"Edim",
    "Back":"Edem",
    "Plate":"Usan",
    "Market":"Udua",
}

while True:
    word = input("Enter an English word to translate to ibibio (or type 'exit' to exit): ").strip()

    if word == "":
        print("Please enter an English word to translate to ibibio.")
        continue

    if word.lower() == "exit":
        print("Goodbye!")
        break
    if word.islower():streamlit --version

    word = word.title()
    
    translation = ibibio_dictionary.get(word)

    if translation:
        print(f"The Ibibio translation of '{word}' is '{translation}'.")
    else:
        print("word not found in the dictionary.")
