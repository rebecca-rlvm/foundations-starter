## Activity (Student Materials)
For this activity you will modify the following list so that it contains every number 1 through 15 in ascending order.

List: 
`[“seven”, 12, 3, 4, “1”, 11, 6]`

Task - Write a code that will:
1. Put the list in ascending order using the sort function. You are only allowed to modify individual elements if needed (you CANNOT clear the whole list and retype all the numbers).
2. Add the missing numbers in the correct spots so that the list contains every number 1-15, without removing any numbers or using the sort function again.

## Learning Goals
Students will learn how to avoid the following common misconceptions concerning lists:
  - difference between insert, append, extend
  - remembering to count from zero for indices, and how to count them in general
  - making sure all the numbers aren’t strings before performing list.sort()

In short, students will be learning a couple ways to modify and manipulate lists.

## Instructor Guide

This activity should be done individually or in small groups. 

The correct way for a student to complete this activity is:
1. Replace the strings with integers
2. Sort the strings using the list.sort() function
3. Insert the missing numbers using insert for all but 13-15, in which extend or append could also be used. Note that students can use a loop to accomplish this as well.

The instructor should follow the following steps to lead the activity:

1. The instructor should first introduce the project by reading through the activity instructions and making sure everyone understands what is being asked of them.
2. The students should then be given time to complete part 1 (5-10 minutes). This part is first testing the ability of the students to recognize the requirements for the sort function to work, and then testing their ability to successfully identify the indices of the strings and replace them with their number form. The instructor should check in at the beginning (after 1-2 minutes) to make sure people are on the right track and understand that they cannot sort the function until they modify it, why this is the case, and what exactly needs to be modified. 
3. After the students appear to have finished the first part, the instructor should go over the answer, explaining how to replace the bad elements and why this is necessary. The instructor should insure that everyone understands part 1 before moving on.
4. Then, there should be more independent work time for part 2 (10-15 minutes), with teacher circulation during this time. The students will need to successfully insert numbers at exact indices. There are many different strategies to do this, so the instructor should avoid guiding students to just one answer and instead simply remind the students of the existence of insert, append, and extend. The instructor should try and allow the students to determine the difference between these three, but if they are legitimately struggling, they should remind them. Another place that people may struggle is by miscounting the indices, as the numbers in the list are not the number of the indices. Again, the instructor should try to avoid telling students this as they circulate, but if a student appears to have reached a roadblock, they can feel free to remind them.
5. Once everyone has finished, there should be a sharing of different strategies. The list is designed so that insert, append, and extend can all be used. If nobody mentions one of them, the instructor should show the class how that function could have been used. The insert function can be used to add any of the missing values, and is needed for most of them (during this part the instructor should clarify index counting in case people messed it up). The append function can be used to individually add one of the three missing numbers at the end of the sequence, or the extend function can be used in its place to add all three at once. The instructor should ensure the students understand that these two functions only add elements to the end and the instructor did not just choose to use it for the ending numbers. Students may wish to use the extend function to add multiple values to the middle, but they will learn this is not possible. Perhaps some students will choose to code a loop instead of individually adding each value, and this should be encouraged and explored if it is not brought up. The students should see that individually adding numbers at specific values can be annoying, but there are ways to make it better depending on your needs.
6. The instructor can then congratulate the class on a completed exercise, and move on.
