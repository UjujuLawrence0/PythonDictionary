yoruba_dictionary = {
    "Good Morning":"E Kaaaro",
    "Good Afternoon":"E kaasan",
    "Good Evening":"E kuurole",
    "Thank You":"Ese",
    "Food":"Ounje",
    "House":"Ile",
    "Yes":"Beeni",
    "No":"Rara",
    "Water":"Omi",
    "Book":"Iwe",
    "Friend":"Ore",
    "Love":"Ife",
    "Happiness":"Ayo",
    "Child":"Omo",
    "Mother":"Iya",
    "Father":"Baba",
    "School":"Ile-eko",
    "Day":"Ojo",
    "Money":"Owo",
    "Name":"Oruko",
}

while True:
    word = input("Enter an English word to translate to yoruba (or type 'exit' to exit): ").strip()

    if word == "":
        print("Please enter an English word to translate to yoruba.")
        continue

    if word.lower() == "exit":
        print("Goodbye!")
        break
    if word.islower():streamlit --version

    word = word.title()
    
    translation = yoruba_dictionary.get(word)

    if translation:
        print(f"The yoruba translation of '{word}' is '{translation}'.")
    else:
        print("word not found in the dictionary.")
