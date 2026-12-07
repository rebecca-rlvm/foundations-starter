
def get_input():
    """ This function will retrieve the input for each part of the MadLib, and store them in a dictionary. """
# Delete "pass" and type your code below
    parts_of_speech = ["name", "verb ending in -ing", "place", "plural animals", "celebrity", "new place", "exclamation", "adjective", "emotion", "number"]
    global dictn
    dictn = {}
    for i in parts_of_speech:
        x = input(f"Give me a {i}: ")
        dictn[i]=str(x)
    
def print_passage():
    """ This function will use the definitions in the dictionary to printout the full passage. """
# Delete "pass" and type your code below 
    print("This is your Mad Lib, enjoy!")
    print(110*"*")
    print(f"\t{dictn["name"]} needed to do their computer science homework soon, time was {dictn["verb ending in -ing"]} out! They walked over to the {dictn["place"]} to try and concentrate, but when they got there, they saw two {dictn["plural animals"]} fighting like {dictn["celebrity"]} at a {dictn["new place"]}.")
    print(f"\t\"{dictn["exclamation"]},\" they yelled, \"What a {dictn["adjective"]} sight!\"")
    print(f"\tBut luckily, the sight filled  with so much {dictn["name"]}, that the homework got done in {dictn["number"]} hours!")
    print(110*"*")

def ending_prompt():
    """ This function will print out the ending prompt, asking the user if they want to choose words again. """
# Delete "pass" and type your code below 
    x = input("I hope it was funny! Do you wish to try again? (Y/n)")
    if x == "Y":
        get_input()
        print_passage()
        ending_prompt()
    if x == "n":
        print(f"Goodbye! I hope you have a {dictn["adjective"]} day and find someone who likes {dictn["celebrity"]} as much as you!")
        exit

# Do not edit below this comment

def main():
    get_input()
    print_passage()
    ending_prompt()

if __name__ == "__main__":
    main()
