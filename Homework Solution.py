
def get_input():
    # parts_of_speech = ["person's name", "verb ending in -ing", "place", "plural animals", "celebrity", "place", "exclamation", "adjective", "emotion", "number"]
    parts_of_speech = ["person's name", "verb ending in -ing", "place"]
    dictn = {}
    for i in parts_of_speech:
        x= input(f"Give me a {i}: ")
        dictn[i]=[x]
    
def print_passage():
    pass

def ending_prompt():
    pass

def main():
    get_input()

if __name__ == "__main__":
    main()
