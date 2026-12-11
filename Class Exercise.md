## Activity - Student Materials
For this activity you will modify the following list so that it lists every number 1 through 15.

List: 
`[“seven”, 12, 3, 4, “1”, 11, 6]`

Task - Write a code that will:
1. Put the list in ascending order using the sort function, but you are only allowed to modify individual elements (you CANNOT clear the whole list and retype all the numbers).
2. Add the missing numbers in the correct spots so that the list contains every number 1-15, without removing any numbers or using the sort function again.

## Learning Goals
Students will learn how to avoid the following common misconceptions concerning lists:
  - difference between insert, append, extend
  - remembering to count from zero for indices, and how to count them in general
  - making sure all the numbers aren’t strings before performing list.sort()

In short, students will be learning a couple ways to modify and manipulate lists.

## Instructor Guide

This activity should be done individually or in small groups. The students should first be given time to complete part 1 (5-10 minutes), after the problem is introduced. The steps the students should follow are to replace the strings with integers and then sort the list. This is first testing the ability of the students to recognize the requirements for the sort function to work, and then testing their ability to successfully identify the indices of strings, delete the bad ones, and a re-insert the correct versions. The instructor should check in at the beginning to make sure people are on the right track and understand that they cannot sort the function until they modify it, and what exactly needs to be modified. Make sure they understand it is to do with the casting of the numbers as integers. Then, the instructor should let the students try and figure out how to delete specific indices and where to count from, but if there are struggles, guide the students towards this answer. Ensure that the students understand that indices count from zero if they continuously miscount.

Then, once everyone understands, there should be more independent work time for part 2 (10-15 minutes), with teacher circulation during this time. The students will need to successfully insert numbers at exact indices. Once everyone has finished, there should be a sharing of different strategies. The list is designed so that insert, append, and extend can all be used. If nobody mentions one of them, the instructor should show the class how that function could have been used. The insert function can be used to add any of the missing values, and is needed for most of them (this is also a case where the students must be careful about counting indices; the numbers are not actually at their number index). Students may wish to use the extend function to add multiple values to the middle, but they will learn this is not possible. The append function can be used to individually add one of the two missing numbers at the end of the sequence, or the extend function can be used in its place. Ensure the students understand that these two functions only add lists to the end and you did not just choose to use it for the ending numbers. Perhaps some students will choose to code a loop instead of individually adding each value, and this should be encouraged and explored if it is not brought up. The students should see that individually adding numbers at specific values can be annoying, but there are ways to make it better depending on your needs.

The instructor can then congratulate the class on a completed exercise, and move on.

Although there are only two steps, there are many places where things could go wrong. First, it is important that students replace the non-string numbers with strings before they sort the numbers. Then, the students must remember to specify where they are adding new numbers, counting from zero, along with the difference between insert, append, and extend. By the end of this activity the students should feel more comfortable with some aspects of list manipulation.
