from tkinter import *

dictionary = {
     "Yoruba": {
        "hello": "bawo ni",
        "thank you": "ẹ ṣé",
        "yes": "bẹ́ẹ̀ni",
        "no": "bẹ́ẹ̀ kọ́",
        "water": "omi",
        "food": "ounjẹ",
        "house": "ilé",
        "mother": "ìyá",
        "father": "bàbá",
        "child": "ọmọ",
        "friend": "ọ̀rẹ́",
        "book": "ìwé",
        "school": "ilé-ẹ̀kọ́",
        "market": "ọjà",
        "eat": "jẹ",
        "go": "lọ",
        "come": "wá",
        "sun": "òòrùn",
        "rain": "òjò",
        "dog": "ajá",
         },
         
    "Mwaghavul": {
        "water": "am",
        "house": "tulu",
       "love": "dom",
       "food" : "bi-se",
       "welcome" : "mwalle"
       "come": "ji"
       "rain": "fwan"
      "go": "so`"
      "eat": "se`"
      "school": "makaranta"
      "father": "pun"
      "mother": "ma`"
      "yes" : "i`"
      "farm": "bwan"
      "potatoe": "lawur"
      "dog": "as"
      "light": "wus"
      "fire": "wus"
      "wash": "fwang"
      "clean": "fwang"
    },
    
    "Tiv": {
       "water" : "ngeren",
       "come" : "va",
       "yam" : "yo",
        "school": "Makaranta",
      "groundnut" : "abum"
    },
    
    "Idoma": {
        "enyi": "water",
        "ole": "house",
        "ndoaka": "love",
        "odilae": "food",
        "nma": "hello"
    },

    "Ibibio": {
        "water" :"mmọñ",
        "house" :"ufọk",
        "love": "ima",
       "food" : "udɔñ",
       "hello" : "ndem"
    }

}


def translate_word():
    word = entry.get().lower()
    lang_from = choice1.get()
    lang_to = choice2.get()
    languages = ["English", "Yoruba", "Mwaghavul", "Tiv",  "Idoma", "Ibibio"]

    if lang_from not in languages or lang_to not in languages:
        result.set("Please select both languages.")
    elif lang_from == lang_to:
        result.set("Translation: " + word)
    else:
        english_word = ""

       
        if lang_from == "English":
            if word in dictionary["Yoruba"]:
                english_word = word
        else:
            for key in dictionary[lang_from]:
                if dictionary[lang_from][key] == word:
                    english_word = key

       
        if english_word == "":
            result.set("Word not found in dictionary.")
        elif lang_to == "English":
            result.set("Translation: " + english_word)
        else:
            result.set("Translation: " + dictionary[lang_to][english_word])


window = Tk()
window.title("Dictionary Application")
window.geometry("500x250")

entry = Entry(window)
entry.pack()

result = StringVar()
result_label = Label(window, textvariable=result)
result_label.pack()

choice1 = StringVar(value="Select a language to translate from")
dropdown_from = OptionMenu(
    window, choice1, "English", "Yoruba", "Mwaghavul", "Tiv",  "Idoma", "Ibibio"
)
dropdown_from.pack()

choice2 = StringVar(value="Select a language to translate to")
dropdown_to = OptionMenu(
    window, choice2, "English", "Yoruba", "Mwaghavul", "Tiv",  "Idoma", "Ibibio"
)
dropdown_to.pack()

button = Button(window, text="Translate", command=translate_word)
button.pack()

window.mainloop()