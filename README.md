# CSC110 Foundations Path | Homework and Activity Goals

## In Class Activity Objective

The goal of the **in class activity** is to help students learn how to properly modify a list. By the end of this activity, students will be able to identify bugs when modifying a list, especially when using iteration.

### In Class Activity | Steps & Instructor Guide
1. The list can be provided or created, and the order of the artist names should be the order in which they're performing.
 
2. The first function will include using a for loop or while loop to remove names from the artist list. Using this, they will use the `remove()` function to see how bugs can be created when trying to remove absent artists.

3. The second function will be focused on using functions to add new artists into the list. This will include the `insert()` function.

The theme of this exercise is **musical artists on a festival set list**. Some artists have to cancel and must be removed from the list. Some artists can be a replacement and will be added to the list.

The first task is to remove an artist in the defined `cancel` function. However, the code for this function is incorrect and will not work properly.
 * Ask students what they think will happen when using this function in main.
   * Responses will show students' familiarity with list modification and understanding of the interpreter
 * Run the incorrect code to use the function
This function attempts to use a for loop to remove an object from the list. It attempts to use the variable "name" in the for loop, which instead checks the indexes. `"For [0,1,2] in list, remove"` The result of this is that as the list is being iterated over, object indexes are changing, and three out of five of them have been removed.
 * Change the code into a correct version. Ex:
   ```
   if name in artist:
      artist.remove(name)
   ```

The second task is to add an artist using the `insert` in the defined `addNew` function. The goal of this is to add an artist into a specific spot on the performance setlist.
 * Students can first get 2-3 minutes to complete on their own
 * Explanation of the insert function
     * e.g "index first, object second"
     * Adding an object into a specific spot in the list
   ```
    if name not in artist:
        artist.insert(spot, name)
   ```
  
## Homework Objective
The goal of the **homework** is to...

_underlined_
*italicized*
**bolded**
## Homework | Student Instructions
The theme of this homework is a **weather report** of Western Massachusetts.

In this homework we are going to use nested loops to record information from three different lists. The report will include three things: A chart of each counties weather over the course of a week, the county and day of the week with the lowest temperature, and the county with the highest average temperature. The task is to complete the necessary functions to acquire that information, and then print a report. 

The lists of county names, temperatures, and days of the week are set. You cannot alter them:

```
    counties = ["Berkshire", "Franklin", "Hampden", "Hampshire"]

    temp = [[49, 37, 42, 49, 48], <- Berkshire
            [58, 44, 46, 54, 55], <- Franklin
            [56, 43, 45, 52, 53], <- Hampden
            [56, 44, 45, 52, 52]] <- Hampshire
            
    days = ["Mon.", "Tues.", "Wed.", "Thur.", "Fri."] 
``` 

### Before you code: A PLAN
You should **code a plan** prior to completing each function. If you don't plan the idea before using the keyboard, you might get a bit lost. If you need help, you MUST show your plan first.
  * It should be made before editing the program.
  * Your plan should include the potential errors you considered in your logic.

## Your Tasks:
  1) Make the `weekly_temp` function to create a chart of the each counties weather over five days.
  2) Make the `low_temp` function to find the county with the county that had the lowest temperature and which day.
  3) Make the `avg` function to find the county with the highest average temperature.
  4) Complete the `main` function.

## Using strings, characters, and loops with lists
  * 1
  * 2
  * 3
  * 4
  
## Task 1: weekly_temp
The `weekly_temp` function only takes the lists `counties` and `temp` and does the following:
### define the function

For this problem, you need to define the function. It takes two parameters and returns nothing. It only needs to print the chart. 
 1. Print the column name row with the words "County Mon Tue Wed Thu Fri"
    * Note: there should be four spaces in between County and Monday
 2. Print the name of each county, and the corresponding weather from the `temp` list
    * there should be 10 spaces in between the name of the county and its temperatures
    * Each temperature should be followed by two spaces
       * Hint: you will need to use an f string in your print statement
The result for this function should be
```
County    Mon Tue Wed Thu Fri
Berkshire  49  37  42  49  48  
Franklin   58  44  46  54  55  
Hampden    56  43  45  52  53  
Hampshire  56  44  45  52  52
```
## Task 2: low_temp
The `low_temp` function takes all three lists as parameters, and returns the county name, day of the week, and lowest temperature.
1. Use a nested loop to check each individual temperature in the `temp` list.
2. Use an if statement to find the lowest temperature
   * **Hint**: You should have already assumed that the lowest temperature is the very first one
   * Set the lowest number as the current county temperature
   * Record the day and county

## Task 3: avg
The `avg` function takes the `county` and `temp` lists as parameters, and returns the highest average temperature along with the county name.
 * For this task, you will need to use the `mean` function from the statistics module.
 * Find which list in `temp` has the highest average
 * Record the average and the county

## Task 4: main
Complete the following steps after the included line:
 1. Use `weekly_temp` to print the temperature chart.
 2. Call to `low_temp` to record the county name, lowest temperature, and day of the week
  * Example of a following print statement: `Philadelphia had the lowest temperature of 78 degrees on Thu.`
 3. Call to `avg` to record the county name and highest average temperature
  * Example of a following print statement: `Boston had the highest average temperature of 67.4 degrees.`


## Example Result
```
This will include an example chart with different temps and cities + the above example print statement results
```

## STEPS TO SOLVE THE HOMEWORK
Something similar to the one from HW05

# ---------------------------------------------------
## Deadlines -

| What’s due | Deadline |
|---|---|
| Proposal | Monday, November 16, 2026 |
| Design | Monday, November 23, 2026 |
| Prototype I | Monday, November 30, 2026 |
| Prototype II | Monday, December 7, 2026 |
| Demo Day (optional) | Monday, December 14, 2026 |
| Final submission | **Tuesday, December 22, 2026, at 3:00 p.m.** |

The final submission deadline is firm.


## Prototypes and final submission


For each prototype and the final submission, commit and push your work to GitHub, then submit your repository through the corresponding Gradescope assignment. Your repository should contain the current versions of both artifacts, all files needed to run your code, and a `README.md`. Use the README to list the homework learning outcomes and the mistakes or misconceptions addressed by the activity. Explain how to run the code and where to find the activity materials.

Keep the starter code (for example, `[Name]_HW.py`) separate from the example solution. Include any supporting Python files, images, or other materials. If your activity uses a physical manipulative, include a digital copy or enough information for an instructor to reproduce it.

| Milestone | What to submit |
|---|---|
| **Prototype I** | A working draft of the homework’s core task and a first version of the activity’s main exercise or prompts. Include a brief outline of how the instructor will run the activity. |
| **Prototype II · Homework** | Submit a near-complete draft with the learning outcomes, full student instructions, draft starter code, and a draft or detailed outline of the example solution. A reader should be able to follow the assignment from start to finish. |
| **Prototype II · In-class activity** | Submit a near-complete draft with the learning goals, materials list, step-by-step instructor guide, and draft student materials for each step. Include notes on what student responses or actions would reveal about the misconceptions you identified. A reader should be able to walk through the activity from start to finish. |
| **Demo Day** | Bring a near-complete version of your materials. Be ready to show how students would get started on the homework or walk through part of the activity. |
| **Final submission** | The complete homework instructions, learning outcomes, starter code, and working example solution. Include the finished instructor guide, student materials, README, and supporting files. |
