
def get_input():
""" This function will retrieve the input for each part of the MadLib, and store them in a dictionary. """
# Delete "pass" and type your code below
    parts_of_speech = ["person's name", "verb ending in -ing", "place", "plural animals", "celebrity", "new place", "exclamation", "adjective", "emotion", "number"]
    dictn = {}
    for i in parts_of_speech:
        x = input(f"Give me a {i}: ")
        dictn[i]=[x]
    
def print_passage():
""" This function will use the definitions in the dictionary to printout the full passage. """
# Delete "pass" and type your code below 
    pass

def ending_prompt():
""" This function will print out the ending prompt, asking the user if they want to choose words again. """
# Delete "pass" and type your code below 
    pass

# Do not edit below this comment

def main():
    get_input()
    print_passage()
    ending_prompt()

if __name__ == "__main__":
    main()
