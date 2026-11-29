mwaghavul_dictionary = {
    "Water":"Am",
    "Seed":"Aa",
    "Pregnancy":"Aak",
    "Amen":"Aamin",
    "You":"Gha",
    "Hand":"Baal",
    "Tomorrow":"Daar",
    "Dog":"As",
    "Stick":"Kam",
    "Groundnut":"Kcm",
    "Tree":"Pel",
    "Flower":"Pel",
    "Road":"Ar",
    "Night":"Par",
    "Salt":"Kiin",
    "Mountain":"Giit",
    "Shwar":"Laugh",
    "Give":"Cin",
    "Pierce":"Sul",
    "Slaughter":"Fet",
}

while True:
    word = input("Enter an English word to translate to mwaghavul (or type 'exit' to exit): ").strip()

    if word == "":
         print("Please enter an English word to translate to mwaghavul.")
         continue
    
    if word.lower() == "exit":
         print("Goodbye!")
         break
    if word.islower():streamlit --version

    word = word.title()

    translation = mwaghavul_dictionary.get(word)

    if translation:
         print(f"The Idoma translation of '{word}' is '{translation}'.")
    else:
          print("word not found in the dictionary.")
