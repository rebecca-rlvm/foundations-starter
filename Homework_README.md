# Homework: Strings

## Objective
This homework will test how you manipulate and format strings to produce a specific output from user input. To do this, you will create a MadLib where the user can input words and see them printed within a passage. 

The Mad Lib you will be using is as follows:

______________________________________________________________________________________________________________________________
  &emsp;*[Name]* needed to do their computer science homework soon, time was *[verb ending in -ing]* out! They walked over to the *[place]* to try and concentrate, but when they got there, they saw two *[plural animals]* fighting like *[celebrity]* at a *[new place]*. 
  
  &emsp;"*[exclamation]*," they yelled, "What a *[adjective]* sight!"
  
  &emsp;But luckily, the sight filled *[same person’s name]* with so much *[emotion]*, that the homework got done in *[number]* hours!
______________________________________________________________________________________________________________________________

## Tasks

For this homework, you will complete three tasks:

1. Make the `get_input` function collect multiple user inputs and store them.
2. Make the  `print_passage` function correctly print out the MadLib with user inputs imbedded.
3. Make the `ending_prompt` function ask the user if they want to repeat, and then either repeat or print a formatted goodbye message.

### Task 1
For this part of the assignment, you will gather inputs for each part of speech needed in the text. You will program this within the `get_input` function. To do this, you will do the following steps:

1. Create a list containing all of the parts of speech needed (NOTE: Within the MadLib, there are two *[place]* inputs needed, so differentiation them, and the *[person's name]* only needs to listed once).
2. Create a loop that gets the input for each part of speech by asking "Give me a *[part of speech]*: ", and then stores the inputs in a global dictionary. The inputs will be stored as definitions for each parts of speech.

### Task 2
For this part of the assignment, you will be printing the Mad Lib with the users input. You will program this within the `print_passage` function. To do this, you will do the following steps:

1. Print "This is your Mad Lib, enjoy!"
2. Print 110 `*`
3. Print the Mad Lib using an f-string or series of f-strings, ensuring the following:
    - you maintained all the proper enters, tabs, and quotation marks
    - it prints title case for the person's and celebrity's name
    - it capitalizes the exclamation, as the phrase will start a sentence
    - it uses lowercase for every other word except *[place]* and *[new place]* which will stay unformated, as those may need to be capitalized, but may not
5. Print 110 `*`

### Task 3
For this part of the assignment, you will be asking the user if they want to play again. If they say yes, the whole code will loop, if they say no, you will print a fun goodbye message. You will program this within the `ending_prompt` function. To do this, you will do the following steps:

1. Get user input by asking "I hope it was funny! Do you wish to try again? (Y/n)"
2. If the user inputs "Y" loop the first two tasks.
3. If the user inputs "n", print "Goodbye! I hope you have a *[adjective]* day and find someone who likes *[celebrity]* as much as you!" using the user's previous inputs. Make sure it prints lowercase for the adjective and title case for the celebrity. Then, exit the code.

### Example Printout
```
Give me a name: Eliza
Give me a verb ending in -ing: jogging
Give me a place: casino
Give me a plural animals: chickens
Give me a celebrity: Andy Samberg
Give me a new place: grocery store
Give me a exclamation: Wowzers!
Give me a adjective: goofy
Give me a emotion: restlessness
Give me a number: 29
This is your Mad Lib, enjoy!
**************************************************************************************************************
	Eliza needed to do their computer science homework soon, time was jogging out! They walked over to the casino to try and concentrate, but when they got there, they saw two chickens fighting like Andy Samberg at a grocery store.
	"Wowzers!," they yelled, "What a goofy sight!"
	But luckily, the sight filled Eliza with so much restlessness, that the homework got done in 29 hours!
**************************************************************************************************************
I hope it was funny! Do you wish to try again? (Y/n)n
Goodbye! I hope you have a goofy day and find someone who likes Andy Samberg as much as you!
```
## Learning Outcomes
Once students complete this assignment, they should feel comfortable:
1. Using a dictionary to store strings by associating them with other strings.
2. Correctly formatting strings, even when using enters, tabs, or symbols like ".
3. Using extra formatting tricks like title case and multiplying characters.
