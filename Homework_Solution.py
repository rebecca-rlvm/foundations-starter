
def get_input():
    """ This function will retrieve the input for each part of the MadLib, and store them in a dictionary. """
# Delete "pass" and type your code below
   
# Creates a list containing all the needed parts of speech
    parts_of_speech = ["name", "verb ending in -ing", "place", "plural animals", "celebrity", "new place", "exclamation", "adjective", "emotion", "number"]
# Creates an empty global dictionary
    global dictn
    dictn = {}
# Loops to get user answer for each part of speech and stores them in the global dictionary
    for i in parts_of_speech:
        x = input(f"Give me a {i}: ")
        dictn[i]=str(x)
    
def print_passage():
    """ This function will use the definitions in the dictionary to printout the full passage. """
# Delete "pass" and type your code below 

# Prints the intro statement and formatting
    print("This is your Mad Lib, enjoy!")
    print(110*"*")
# Prints the complete MadLib with user inputs
    print(f"\t{dictn["name"].title()} needed to do their computer science homework soon, time was {dictn["verb ending in -ing"].lower()} out! They walked over to the {dictn["place"]} to try and concentrate, but when they got there, they saw two {dictn["plural animals"].lower()} fighting like {dictn["celebrity"].title()} at a {dictn["new place"]}.")
    print(f"\t\"{dictn["exclamation"].capitalize()},\" they yelled, \"What a {dictn["adjective"].lower()} sight!\"")
    print(f"\tBut luckily, the sight filled {dictn["name"].title()} with so much {dictn["emotion"].lower()}, that the homework got done in {dictn["number"].lower()} hours!")
# Prints the ending formatting
    print(110*"*")

def ending_prompt():
    """ This function will print out the ending prompt, asking the user if they want to choose words again. """
# Delete "pass" and type your code below 
  
# Gets user input to see if the user wants to repeat the MadLib 
    x = input("I hope it was funny! Do you wish to try again? (Y/n) ")
# Loops if the user says "Y'
    if x == "Y":
        get_input()
        print_passage()
        ending_prompt()
# Prints ending message if the user says "n"
    if x == "n":
        print(f"Goodbye! I hope you have a {dictn["adjective"].lower()} day and find someone who likes {dictn["celebrity"].title()} as much as you!")
        exit

# Do not edit below this comment

def main():
    get_input()
    print_passage()
    ending_prompt()

if __name__ == "__main__":
    main()
