dictionary = {
    "Yoruba": {
        "omi": ["Water"],
        "ile": ["House"],
        "ife": ["Love"],
        "ounje": ["Food"],
        "bawo": ["How are you?"]
    },

    "Mwaghavul": {
        "am": ["Water"],
        "tulu": ["House"],
        "dom": ["Love"],
        "bise": ["Food"],
        "mwalle": ["Welcome"]
    },

    "Tiv": {
        "ngeren": ["Water"],
        "va": ["Come"],
        "yo": ["Yam"],
        "Makaranta": ["School"],
        "abum": ["Groundnut"]
    },

    "Idoma": {
        "enyi": ["Water"],
        "ole": ["House"],
        "ndoaka": ["Love"],
        "odilae": ["Food"],
        "nma": ["Hello"]
    },

    "Ibibio": {
        "mmọñ": ["Water"],
        "ufọk": ["House"],
        "ima": ["Love"],
        "udɔñ": ["Food",],
        "ndem": ["Hello"]
    }
}

print("WELCOME TO NIGERIAN LANGUAGES DICTIONARY")

print("\nAvailable Languages:")
print("Yoruba")
print("Mwaghavul")
print("Hausa")
print("Idoma")
print("Ibibio")

language = input("\nWhich language do you want to search in? ").title()

if language in dictionary:

    word = input("Enter the word you want to search for: ").lower()

    if word in dictionary[language]:

        print("\nWord:", word)
        print("English Translation:", dictionary[language][word][0])

    else:
        print("Word not found in this language.")

else:
    print("Language not available.")
print("Matric No:""BHU/26/04/09/0030", "BHU/26/04/05/0082", "BHU/26/04/05/0029", "BHU/26/04/05/0050", "BHU/26/04/05/0112")

