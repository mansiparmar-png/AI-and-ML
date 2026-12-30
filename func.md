# AI-and-Python – Functions
1. Introduction to Function
Definition: A function is a block of reusable code that performs a specific task. It helps to reduce code repetition and makes programs easy to understand and maintain.

Advantages:
1. Code Reusability
2. Code Readability
3. Reduces Code Repetition
4. Easy Debugging
5. Easy Maintenance
2. Function Definition (def)
Definition: The def keyword is used to create or define a user-defined function in Python.
Logic:
- def – Defines a function.
- greet – Name of the function.
- () – Used for parameters.
- : – Starts the function body.
- greet() – Calls the function.

3. Function Calling
Definition: Function calling means executing a defined function whenever required in a program.

4. Parameters and Arguments
Definition: Parameters are variables defined in a function, while arguments are actual values passed to the function during calling.

def student(name, age):
    print("Name:", name)
    print("Age:", age)

student("Mansi", 21)

Logic:
- name, age are parameters.
- "Mansi", 21 are arguments.
- Arguments provide values to the function parameters.
5. Return Statement
Definition: The return statement is used to send a result from a function back to the calling location.


6. Difference Between print() and return
print(): Displays information on the screen.

return: Sends a value back from a function so that it can be used later.
print()	return
Displays output.	Returns a value.
Used to show information.	Used for further calculations.
Does not return the displayed value.	Sends the specified value back.
Function continues after print.	Ends function execution.

7. Docstrings
Definition: A docstring is a string used to describe the purpose and working of a function, class or module.

It is written using triple quotation marks (""" """).


8. Reusable Logic of Functions
Definition: Reusability means writing a function once and using it multiple times with different input values.