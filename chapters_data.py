# Chapters database for ABSTutor
# Each chapter contains Objectives, Concepts, Quiz, Code Examples, exercises, and flashcards.

CHAPTERS = {
    "chapter0": {
        "title": "Introduction",
        "book_url": "https://automatetheboringstuff.com/3e/chapter0/",
        "time_est": "15 mins",
        "objectives": [
            "Understand how scripting saves time and automates repetitive tasks.",
            "Install Python 3 on your local operating system.",
            "Launch IDLE (Python's Integrated Development and Learning Environment).",
            "Understand the difference between the interactive shell and the file editor.",
            "Find and use online resources and documentation for Python."
        ],
        "concepts": [
            {
                "title": "What is Automation?",
                "explanation": "Programming is simply telling the computer what to do. Computers are great at doing repetitive, boring tasks over and over again without making mistakes. Automation saves time and reduces human error.",
                "code_example": "print('Automating...' * 5)"
            },
            {
                "title": "The Interactive Shell",
                "explanation": "The interactive shell (indicated by the `>>>` prompt) lets you run Python instructions one line at a time. It's a great scratchpad for trying out short snippets of code and seeing immediate results.",
                "code_example": "print('Hello from the interactive shell!')"
            }
        ],
        "quiz": [
            {
                "question": "What is the primary purpose of Automating the Boring Stuff with Python?",
                "type": "multiple-choice",
                "options": [
                    "To build high-performance search engines",
                    "To write practical scripts that automate tedious, repetitive computer tasks",
                    "To study advanced data structures and algorithms",
                    "To prepare for academic research in theoretical computer science"
                ],
                "answer": "To write practical scripts that automate tedious, repetitive computer tasks",
                "explanation": "The book focuses on writing practical programs that automate day-to-day work tasks like sorting files, scraping webs, and editing spreadsheets."
            },
            {
                "question": "The symbol '>>>' in Python signifies what?",
                "type": "multiple-choice",
                "options": [
                    "A syntax error in your script",
                    "A comment line that Python ignores",
                    "The prompt of the Python interactive shell",
                    "A mathematical operator meaning 'much greater than'"
                ],
                "answer": "The prompt of the Python interactive shell",
                "explanation": "The triple greater-than sign (>>>) is the shell prompt, indicating that Python is ready to receive and execute your interactive input."
            },
            {
                "question": "You can write multi-line scripts inside the interactive shell that persist after closing the window.",
                "type": "true-false",
                "options": ["True", "False"],
                "answer": "False",
                "explanation": "The interactive shell executes code immediately and does not save it. To persist code, you must write it in the File Editor and save it as a .py file."
            },
            {
                "question": "Which of these is the official website for 'Automate the Boring Stuff with Python'?",
                "type": "multiple-choice",
                "options": [
                    "https://python.org",
                    "https://automatetheboringstuff.com/3e/",
                    "https://github.com",
                    "https://stackoverflow.com"
                ],
                "answer": "https://automatetheboringstuff.com/3e/",
                "explanation": "The official book site contains the entire contents of the book for free under a Creative Commons license."
            },
            {
                "question": "Complete this code to print 'Hello': print(____)",
                "type": "fill-blank",
                "answer": "'Hello'",
                "explanation": "To print text in Python, pass a string literal (surrounded by single or double quotes) to the print() function."
            },
            {
                "question": "Debug this code: print('Hello World)",
                "type": "debug",
                "starter": "print('Hello World)",
                "solution": "print('Hello World')",
                "explanation": "The string is opened with a single quote but never closed. Adding a matching single quote before the closing parenthesis resolves the SyntaxError."
            }
        ],
        "playground_starter": "print('Hello, Python explorer!')\nprint('This is the ABSTutor interactive environment.')",
        "exercises": [
            {
                "title": "Your First Script",
                "prompt": "Write a line of code that prints: 'I am ready to automate!'",
                "starter_code": "# Type your code here\n",
                "solution_code": "print('I am ready to automate!')",
                "hint": "Use the print() function and put the exact phrase inside quotes.",
                "test_cases": "assert 'I am ready to automate!' in stdout"
            }
        ],
        "flashcards": [
            {"term": "Interactive Shell", "definition": "A program environment that executes Python commands immediately as soon as you type them."},
            {"term": "File Editor", "definition": "An editor where you write, save, and modify multi-line Python scripts (.py files)."},
            {"term": "IDLE", "definition": "Integrated Development and Learning Environment, the default editor and shell bundled with Python."},
            {"term": "Script", "definition": "A text file containing Python commands that can be run as a complete program."}
        ]
    },
    "chapter1": {
        "title": "Chapter 1: Python Basics",
        "book_url": "https://automatetheboringstuff.com/3e/chapter1/",
        "time_est": "30 mins",
        "objectives": [
            "Evaluate expressions using basic math operators (+, -, *, /, //, %, **).",
            "Identify standard data types: Integers, Floating-point numbers, and Strings.",
            "Work with string concatenation (+) and replication (*).",
            "Store values in variables using assignment statements.",
            "Use built-in functions: print(), input(), len(), str(), int(), float()."
        ],
        "concepts": [
            {
                "title": "Math Operators",
                "explanation": "Python can evaluate mathematical expressions. Note the integer division (`//`), exponent (`**`), and modulus (`%`) operators.",
                "code_example": "print('2 ** 3 =', 2 ** 3)\nprint('22 // 7 =', 22 // 7)\nprint('22 % 7 =', 22 % 7)"
            },
            {
                "title": "Variables & Types",
                "explanation": "You can store values in variables with the `=` operator. Variable names can contain letters, numbers, and underscores, but cannot start with a number. Use functions like `str()`, `int()`, and `float()` to convert data types.",
                "code_example": "spam = 40\neggs = '2'\ntotal = spam + int(eggs)\nprint('Total is: ' + str(total))"
            }
        ],
        "quiz": [
            {
                "question": "Which of the following evaluates to 3 in Python?",
                "type": "multiple-choice",
                "options": [
                    "10 / 3",
                    "10 // 3",
                    "10 % 3",
                    "3 ** 1"
                ],
                "answer": "10 // 3",
                "explanation": "The integer division (//) operator divides two numbers and rounds down to the nearest whole integer. 10 // 3 is 3."
            },
            {
                "question": "What is the output of this expression: 'Alice' + 'Bob' * 2",
                "type": "multiple-choice",
                "options": [
                    "'AliceAliceBobBob'",
                    "'AliceBobBob'",
                    "'AliceBobAliceBob'",
                    "Error: cannot multiply string by int"
                ],
                "answer": "'AliceBobBob'",
                "explanation": "Due to operator precedence, string replication ('Bob' * 2) runs first, resulting in 'BobBob'. Then string concatenation performs ('Alice' + 'BobBob'), resulting in 'AliceBobBob'."
            },
            {
                "question": "The name '2_spam' is a valid Python variable name.",
                "type": "true-false",
                "options": ["True", "False"],
                "answer": "False",
                "explanation": "Variable names cannot start with a number."
            },
            {
                "question": "What does len('Automate') return?",
                "type": "multiple-choice",
                "options": ["7", "8", "9", "Error"],
                "answer": "8",
                "explanation": "The len() function returns the integer number of characters in a string. 'Automate' contains 8 letters."
            },
            {
                "question": "What is the resulting data type of: float('10.5')?",
                "type": "multiple-choice",
                "options": ["integer", "string", "floating-point number", "boolean"],
                "answer": "floating-point number",
                "explanation": "The float() function converts a string or integer to a floating-point (decimal) number."
            },
            {
                "question": "Debug this code: print('I am ' + 29 + ' years old.')",
                "type": "debug",
                "starter": "print('I am ' + 29 + ' years old.')",
                "solution": "print('I am ' + str(29) + ' years old.')",
                "explanation": "You cannot concatenate a string with an integer directly. You must convert the integer 29 to a string using str(29)."
            }
        ],
        "playground_starter": "spam = 42\neggs = 'Hello'\nprint(eggs + ', spam is ' + str(spam))",
        "exercises": [
            {
                "title": "Interactive Welcome",
                "prompt": "Write a script that creates a variable called name containing the string 'Zophie', and a variable age containing the integer 7. Print the message: 'Zophie is 7 years old.' using string concatenation.",
                "starter_code": "name = 'Zophie'\nage = 7\n# Write print statement below\n",
                "solution_code": "name = 'Zophie'\nage = 7\nprint(name + ' is ' + str(age) + ' years old.')",
                "hint": "Remember to use str(age) to convert the age variable into a string before adding it to other strings.",
                "test_cases": "assert 'Zophie is 7 years old.' in stdout"
            }
        ],
        "flashcards": [
            {"term": "Expression", "definition": "A combination of values (such as 2) and operators (such as +) that Python evaluates down to a single value."},
            {"term": "String Concatenation", "definition": "Joining two string values together using the + operator to form a new combined string."},
            {"term": "String Replication", "definition": "Multiplying a string by an integer using the * operator to repeat the string multiple times."},
            {"term": "Variable", "definition": "A labeled storage box in the computer's memory that can hold a single value."}
        ]
    },
    "chapter2": {
        "title": "Chapter 2: if-else and Flow Control",
        "book_url": "https://automatetheboringstuff.com/3e/chapter2/",
        "time_est": "35 mins",
        "objectives": [
            "Use Comparison Operators (==, !=, <, >, <=, >=) to compare values.",
            "Understand Boolean Operators (and, or, not) and truth tables.",
            "Recognize how blocks of code are defined by indentation.",
            "Implement branching logic with if, else, and elif statements.",
            "Import modules using import statements (like random, sys)."
        ],
        "concepts": [
            {
                "title": "Comparison & Boolean Operators",
                "explanation": "Comparison operators compare two values and evaluate to a Boolean (`True` or `False`). Boolean operators combine boolean values according to truth tables.",
                "code_example": "print(42 == 42)\nprint(2 != 3)\nprint(True and False)\nprint(not False)"
            },
            {
                "title": "Conditional Statements",
                "explanation": "An `if` statement executes its code block only if its condition is `True`. An `elif` statement is checked only if previous conditions were `False`. An `else` statement runs if no conditions were met.",
                "code_example": "age = 15\nif age >= 18:\n    print('You can vote.')\nelif age >= 16:\n    print('You can drive.')\nelse:\n    print('You are too young.')"
            }
        ],
        "quiz": [
            {
                "question": "What is the truth value of the following expression: (5 > 3) and (10 == 20 or not False)",
                "type": "multiple-choice",
                "options": ["True", "False", "Error", "None"],
                "answer": "True",
                "explanation": "Let's break it down: (5 > 3) is True. (10 == 20) is False. not False is True. So the right side of 'and' is (False or True) which is True. Finally, True and True is True."
            },
            {
                "question": "Which keyword is used in Python to specify 'else if'?",
                "type": "multiple-choice",
                "options": ["elseif", "elfi", "elif", "else if"],
                "answer": "elif",
                "explanation": "Python uses 'elif' as a contraction for 'else if' to check multiple conditions sequentially."
            },
            {
                "question": "In Python, how is a block of code structured?",
                "type": "multiple-choice",
                "options": [
                    "By enclosing it in curly braces {}",
                    "By surrounding it with parentheses ()",
                    "By indenting the lines of code to the same level",
                    "By beginning each line with a slash //"
                ],
                "answer": "By indenting the lines of code to the same level",
                "explanation": "Python uses indentation (typically 4 spaces) rather than braces to define code blocks."
            },
            {
                "question": "What is the output of the following code?\nspam = 5\nif spam > 10:\n    print('High')\nelse:\n    print('Low')",
                "type": "multiple-choice",
                "options": ["High", "Low", "No output", "Error"],
                "answer": "Low",
                "explanation": "Since 5 is not greater than 10, the if-condition evaluates to False, and execution routes to the else block, printing 'Low'."
            },
            {
                "question": "What function is used to terminate a program early from the sys module?",
                "type": "fill-blank",
                "answer": "sys.exit()",
                "explanation": "sys.exit() stops the execution of a Python program immediately."
            },
            {
                "question": "Debug the following code block:\nif 10 > 5\n    print('Ten is greater')",
                "type": "debug",
                "starter": "if 10 > 5\n    print('Ten is greater')",
                "solution": "if 10 > 5:\n    print('Ten is greater')",
                "explanation": "The condition in an if statement must end with a colon (:)."
            }
        ],
        "playground_starter": "import random\nnum = random.randint(1, 10)\nif num > 5:\n    print(str(num) + ' is big!')\nelse:\n    print(str(num) + ' is small!')",
        "exercises": [
            {
                "title": "Passcode Validator",
                "prompt": "Write an if-else statement. If the variable password is equal to 'swordfish', print 'Access Granted'. Otherwise, print 'Access Denied'.",
                "starter_code": "password = 'swordfish'\n# Write your code below\n",
                "solution_code": "password = 'swordfish'\nif password == 'swordfish':\n    print('Access Granted')\nelse:\n    print('Access Denied')",
                "hint": "Compare password to 'swordfish' using the == operator. Make sure to use the correct indentation for print statements.",
                "test_cases": "assert 'Access Granted' in stdout"
            }
        ],
        "flashcards": [
            {"term": "Boolean", "definition": "A data type that can only be True or False."},
            {"term": "Comparison Operator", "definition": "An operator that compares two values and evaluates to a boolean value (e.g. ==, !=)."},
            {"term": "Code Block", "definition": "One or more lines of code grouped together with the same indentation level."},
            {"term": "Truthy and Falsy", "definition": "Values in Python that evaluate to True or False in conditional contexts (e.g. 0, '', [] are Falsy; others are Truthy)."}
        ]
    },
    "chapter3": {
        "title": "Chapter 3: Loops",
        "book_url": "https://automatetheboringstuff.com/3e/chapter3/",
        "time_est": "40 mins",
        "objectives": [
            "Write while loops to execute code as long as a condition is true.",
            "Write for loops to iterate a fixed number of times.",
            "Use break statements to exit loops early.",
            "Use continue statements to skip the rest of the current iteration.",
            "Understand the range() function arguments (start, stop, step)."
        ],
        "concepts": [
            {
                "title": "While Loops",
                "explanation": "A `while` loop continues executing its block of code as long as its condition evaluates to `True`. Beware of infinite loops!",
                "code_example": "count = 0\nwhile count < 3:\n    print('Count is', count)\n    count += 1"
            },
            {
                "title": "For Loops & range()",
                "explanation": "A `for` loop repeats a specific number of times. The `range()` function generates a sequence of integers. You can pass start, stop, and step arguments.",
                "code_example": "print('Counting by twos:')\nfor i in range(2, 9, 2):\n    print(i)"
            }
        ],
        "quiz": [
            {
                "question": "What is the primary difference between a while loop and a for loop?",
                "type": "multiple-choice",
                "options": [
                    "A for loop can only execute once, whereas a while loop can execute multiple times.",
                    "A while loop repeats until a condition is False; a for loop typically iterates over a sequence or count.",
                    "A while loop can only run on integers, while a for loop works on strings.",
                    "There is no difference; they are completely interchangeable in syntax."
                ],
                "answer": "A while loop repeats until a condition is False; a for loop typically iterates over a sequence or count.",
                "explanation": "A while loop is condition-based; a for loop is iteration-based."
            },
            {
                "question": "What does a break statement do?",
                "type": "multiple-choice",
                "options": [
                    "It terminates the entire Python script.",
                    "It skips the current loop iteration and goes back to the top of the loop.",
                    "It exits the innermost loop immediately.",
                    "It forces Python to pause for 1 second."
                ],
                "answer": "It exits the innermost loop immediately.",
                "explanation": "A break statement jumps execution out of the current loop, continuing with the code after the loop."
            },
            {
                "question": "What does a continue statement do?",
                "type": "multiple-choice",
                "options": [
                    "It pauses execution and waits for user input.",
                    "It jumps out of the loop completely.",
                    "It immediately jumps to the start of the next iteration of the loop.",
                    "It restarts the computer."
                ],
                "answer": "It immediately jumps to the start of the next iteration of the loop.",
                "explanation": "A continue statement skips the remaining lines inside the loop for the current iteration, returning to the loop's conditional evaluation."
            },
            {
                "question": "What sequence of numbers does range(0, 10, 3) produce?",
                "type": "multiple-choice",
                "options": [
                    "0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10",
                    "0, 3, 6, 9",
                    "3, 6, 9",
                    "0, 3, 6, 9, 12"
                ],
                "answer": "0, 3, 6, 9",
                "explanation": "range(start, stop, step) starts at 0, goes up to but not including 10, incrementing by 3."
            },
            {
                "question": "An infinite loop occurs when the loop condition always evaluates to: ____",
                "type": "fill-blank",
                "answer": "True",
                "explanation": "If the condition in a while loop never becomes False, the loop continues executing forever."
            },
            {
                "question": "Debug this code to print numbers 0 to 4:\nfor i in range(5)\n    print(i)",
                "type": "debug",
                "starter": "for i in range(5)\n    print(i)",
                "solution": "for i in range(5):\n    print(i)",
                "explanation": "Like if statements, for statements must end with a colon (:)."
            }
        ],
        "playground_starter": "for i in range(1, 6):\n    if i == 3:\n        continue\n    print(i)",
        "exercises": [
            {
                "title": "Summing Numbers",
                "prompt": "Write a for loop that calculates the sum of numbers from 1 to 10 (inclusive) and prints the final sum. Use a variable called total.",
                "starter_code": "total = 0\n# Write your loop below\n",
                "solution_code": "total = 0\nfor i in range(1, 11):\n    total += i\nprint(total)",
                "hint": "To include 10, use range(1, 11). Inside the loop, add i to total.",
                "test_cases": "assert '55' in stdout"
            }
        ],
        "flashcards": [
            {"term": "Iteration", "definition": "A single execution of the block of code inside a loop."},
            {"term": "Infinite Loop", "definition": "A loop whose condition never evaluates to False, causing it to run forever unless terminated."},
            {"term": "Range", "definition": "A built-in function that yields a sequence of integers, commonly used in for loops."},
            {"term": "Break", "definition": "A statement that immediately exits the containing loop block."}
        ]
    },
    "chapter4": {
        "title": "Chapter 4: Functions",
        "book_url": "https://automatetheboringstuff.com/3e/chapter4/",
        "time_est": "40 mins",
        "objectives": [
            "Define custom functions using the def statement.",
            "Pass parameters and arguments into functions.",
            "Understand return values and the special None value.",
            "Distinguish between Global and Local scopes.",
            "Handle errors gracefully using try and except statements."
        ],
        "concepts": [
            {
                "title": "Defining Functions",
                "explanation": "Functions are mini-programs within your code that perform a specific task. They help you avoid repeating yourself (the DRY principle: Don't Repeat Yourself).",
                "code_example": "def greet(name):\n    return 'Hello ' + name\n\nmessage = greet('Al')\nprint(message)"
            },
            {
                "title": "Global vs Local Scope",
                "explanation": "Variables defined inside a function exist in that function's local scope. Variables defined outside exist in the global scope. A function cannot directly modify a global variable unless it uses the `global` keyword.",
                "code_example": "spam = 'global'\ndef my_func():\n    global spam\n    spam = 'modified global'\nmy_func()\nprint(spam)"
            }
        ],
        "quiz": [
            {
                "question": "What is the value returned by a function that has no return statement?",
                "type": "multiple-choice",
                "options": ["0", "False", "None", "Error"],
                "answer": "None",
                "explanation": "If a function doesn't specify a return value, Python implicitly returns the special value 'None'."
            },
            {
                "question": "What occurs if you try to print a local variable outside its function?",
                "type": "multiple-choice",
                "options": [
                    "It prints None",
                    "It prints the last value it had inside the function",
                    "It raises a NameError",
                    "It raises a ValueError"
                ],
                "answer": "It raises a NameError",
                "explanation": "Local variables are destroyed when the function returns, making them inaccessible from the global scope."
            },
            {
                "question": "Which keyword lets you modify a global variable from inside a function?",
                "type": "multiple-choice",
                "options": ["nonlocal", "global", "public", "outer"],
                "answer": "global",
                "explanation": "The 'global' keyword tells Python that you want to bind the variable name to the global scope instead of creating a local variable."
            },
            {
                "question": "What is the purpose of try and except blocks in Python?",
                "type": "multiple-choice",
                "options": [
                    "To speed up execution",
                    "To loop code until it succeeds",
                    "To catch and handle exceptions (errors) so the program doesn't crash",
                    "To define global variables"
                ],
                "answer": "To catch and handle exceptions (errors) so the program doesn't crash",
                "explanation": "Error handling prevents unexpected issues (like dividing by zero) from terminating your script."
            },
            {
                "question": "The keyword used to start defining a function is: ____",
                "type": "fill-blank",
                "answer": "def",
                "explanation": "'def' stands for define, indicating the start of a function definition."
            },
            {
                "question": "Debug this code so it doesn't crash on division by zero:\ndef div(x):\n    return 10 / x\nprint(div(0))",
                "type": "debug",
                "starter": "def div(x):\n    return 10 / x\nprint(div(0))",
                "solution": "def div(x):\n    try:\n        return 10 / x\n    except ZeroDivisionError:\n        return 'Error: Division by zero'\nprint(div(0))",
                "explanation": "Wrapping the division in a try-except block handles the ZeroDivisionError and returns a safe response."
            }
        ],
        "playground_starter": "def collatz(number):\n    if number % 2 == 0:\n        return number // 2\n    else:\n        return 3 * number + 1\nprint(collatz(7))",
        "exercises": [
            {
                "title": "Even Checker",
                "prompt": "Define a function called is_even(num) that returns True if the number is even, and False otherwise.",
                "starter_code": "# Define is_even below\n",
                "solution_code": "def is_even(num):\n    return num % 2 == 0",
                "hint": "Use the modulo operator (%) to check if the remainder of dividing by 2 is 0.",
                "test_cases": "assert is_even(4) == True and is_even(5) == False"
            }
        ],
        "flashcards": [
            {"term": "Parameter", "definition": "A variable name listed in a function's definition that receives an argument value during calls."},
            {"term": "Argument", "definition": "The actual value passed into a function call."},
            {"term": "None", "definition": "Python's special value that represents the absence of a value."},
            {"term": "Scope", "definition": "An environment or region of code where specific variables exist and can be accessed."}
        ]
    },
    "chapter5": {
        "title": "Chapter 5: Debugging",
        "book_url": "https://automatetheboringstuff.com/3e/chapter5/",
        "time_est": "35 mins",
        "objectives": [
            "Raise exceptions using the raise statement.",
            "Use assert statements to perform sanity checks.",
            "Configure and write log messages using the logging module.",
            "Configure logging levels (DEBUG, INFO, WARNING, ERROR, CRITICAL).",
            "Understand debugger basic actions (Step Into, Over, Out, Go)."
        ],
        "concepts": [
            {
                "title": "Raising Exceptions",
                "explanation": "You can raise errors intentionally when your program detects an invalid state. This lets other parts of your code handle it using `try-except`.",
                "code_example": "def print_box(symbol, width, height):\n    if len(symbol) != 1:\n        raise ValueError('Symbol must be a single character.')\n    print(symbol * width)"
            },
            {
                "title": "Logging",
                "explanation": "Using `print()` for debugging can result in clutter. The `logging` module lets you track program execution and write logs to a file or console, with options to disable them easily later.",
                "code_example": "import logging\nlogging.basicConfig(level=logging.DEBUG, format='%(asctime)s - %(levelname)s - %(message)s')\nlogging.debug('This is a debug message.')"
            }
        ],
        "quiz": [
            {
                "question": "Why is using the logging module better than using print() statements for debugging?",
                "type": "multiple-choice",
                "options": [
                    "Logging statements print faster than print() statements.",
                    "You can easily disable all logging statements without removing them from code.",
                    "Logging statement outputs are automatically encrypted.",
                    "Print statements only work on numbers."
                ],
                "answer": "You can easily disable all logging statements without removing them from code.",
                "explanation": "By calling logging.disable(logging.CRITICAL), you can stop all logs instantly without deleting log commands."
            },
            {
                "question": "Which of these is the lowest severity logging level?",
                "type": "multiple-choice",
                "options": ["INFO", "DEBUG", "WARNING", "CRITICAL"],
                "answer": "DEBUG",
                "explanation": "The order of levels from lowest to highest is: DEBUG, INFO, WARNING, ERROR, CRITICAL."
            },
            {
                "question": "What statement can check if a condition is true, raising an exception if it is not?",
                "type": "multiple-choice",
                "options": ["try", "raise", "assert", "except"],
                "answer": "assert",
                "explanation": "The assert statement takes a condition. If the condition evaluates to False, an AssertionError is raised."
            },
            {
                "question": "In a debugger, what does 'Step Over' do?",
                "type": "multiple-choice",
                "options": [
                    "It stops the program execution entirely.",
                    "It steps into the next line of code, but if it is a function call, it runs the function quickly and stops on the next line after the call.",
                    "It jumps to the end of the script.",
                    "It skips the next line without running it."
                ],
                "answer": "It steps into the next line of code, but if it is a function call, it runs the function quickly and stops on the next line after the call.",
                "explanation": "'Step Over' executes the line but avoids stepping line-by-line inside sub-functions."
            },
            {
                "question": "To disable all logging output below CRITICAL level, you call: logging.____(logging.CRITICAL)",
                "type": "fill-blank",
                "answer": "disable",
                "explanation": "logging.disable() shuts down logging outputs up to the specified level."
            },
            {
                "question": "Debug this code so that it asserts ages must be greater than zero:\ndef set_age(age):\n    ____ age > 0, 'Age must be positive'\nset_age(-5)",
                "type": "debug",
                "starter": "def set_age(age):\n    ____ age > 0, 'Age must be positive'\nset_age(-5)",
                "solution": "def set_age(age):\n    assert age > 0, 'Age must be positive'\nset_age(-5)",
                "explanation": "The 'assert' keyword is used to enforce sanity checks on function inputs."
            }
        ],
        "playground_starter": "def calc_factorial(n):\n    assert n >= 0, 'Factorial not defined for negative numbers'\n    fact = 1\n    for i in range(1, n + 1):\n        fact *= i\n    return fact\nprint(calc_factorial(5))",
        "exercises": [
            {
                "title": "Assertion Guard",
                "prompt": "Write a function calculate_percent(part, total) that uses an assert statement to make sure total is greater than zero, then returns (part / total) * 100.",
                "starter_code": "def calculate_percent(part, total):\n    # Add assert below\n    \n    return (part / total) * 100",
                "solution_code": "def calculate_percent(part, total):\n    assert total > 0, 'total must be positive'\n    return (part / total) * 100",
                "hint": "Use 'assert total > 0' as the first line of the function.",
                "test_cases": "assert calculate_percent(5, 10) == 50.0"
            }
        ],
        "flashcards": [
            {"term": "Assertion", "definition": "A sanity check condition that must be True, otherwise an AssertionError is raised, indicating a bug in the code."},
            {"term": "Traceback", "definition": "A record of code execution showing the calls that led to an unhandled exception."},
            {"term": "Logging Level", "definition": "A categorization of log messages by severity, allowing filtering of output detail."},
            {"term": "Step Into", "definition": "Debugger command to move execution to the next line of code, entering functions if they are encountered."}
        ]
    },
    "chapter6": {
        "title": "Chapter 6: Lists",
        "book_url": "https://automatetheboringstuff.com/3e/chapter6/",
        "time_est": "45 mins",
        "objectives": [
            "Understand list structures, indexing, and negative indexing.",
            "Use slicing to extract sub-lists.",
            "Determine item presence using in and not in operators.",
            "Modify lists using methods (append, insert, remove, sort).",
            "Understand the difference between values, references, and copying lists."
        ],
        "concepts": [
            {
                "title": "List Slices",
                "explanation": "Lists can hold multiple values in an ordered sequence. Slices let you extract a sublist using `spam[start:stop]`.",
                "code_example": "spam = ['cat', 'bat', 'rat', 'elephant']\nprint(spam[0:2])\nprint(spam[-1])"
            },
            {
                "title": "List Methods",
                "explanation": "Python lists have built-in methods to modify contents. Note that methods like `sort()` modify the list in-place.",
                "code_example": "spam = ['cat', 'dog']\nspam.append('bird')\nspam.insert(1, 'fish')\nspam.sort()\nprint(spam)"
            }
        ],
        "quiz": [
            {
                "question": "Given spam = ['a', 'b', 'c', 'd'], what is spam[1:3]?",
                "type": "multiple-choice",
                "options": [
                    "['a', 'b']",
                    "['b', 'c']",
                    "['b', 'c', 'd']",
                    "['a', 'b', 'c']"
                ],
                "answer": "['b', 'c']",
                "explanation": "Slicing is inclusive of the start index (1) and exclusive of the end index (3). So we get indices 1 and 2, which are 'b' and 'c'."
            },
            {
                "question": "What list method inserts an item at a specific index?",
                "type": "multiple-choice",
                "options": ["append()", "insert()", "add()", "push()"],
                "answer": "insert()",
                "explanation": "insert(index, value) puts the value in the list at the specified index, shifting items to the right."
            },
            {
                "question": "How do you delete an item at a specific index or variable?",
                "type": "multiple-choice",
                "options": ["del statement", "remove() method", "Either del statement or remove()", "None of these"],
                "answer": "Either del statement or remove()",
                "explanation": "Use 'del spam[index]' to remove by index, or 'spam.remove(value)' to remove by value name."
            },
            {
                "question": "If spam = [1, 2, 3], what is spam * 2?",
                "type": "multiple-choice",
                "options": [
                    "[2, 4, 6]",
                    "[1, 2, 3, 1, 2, 3]",
                    "[1, 2, 3, 2]",
                    "Error: list multiplication is not allowed"
                ],
                "answer": "[1, 2, 3, 1, 2, 3]",
                "explanation": "The * operator replicates lists just like strings, creating a new list with repeated items."
            },
            {
                "question": "To copy a list by value instead of reference, what function from the copy module do you use?",
                "type": "fill-blank",
                "answer": "copy.copy()",
                "explanation": "copy.copy() duplicates the list structure itself so modifications don't affect the original list."
            },
            {
                "question": "Debug this code to add 'frog' to the list:\nanimals = ['cat', 'dog']\nanimals = animals.append('frog')",
                "type": "debug",
                "starter": "animals = ['cat', 'dog']\nanimals = animals.append('frog')",
                "solution": "animals = ['cat', 'dog']\nanimals.append('frog')",
                "explanation": "List methods like append() modify the list in-place and return None. Reassigning animals to the result of append() sets the variable to None."
            }
        ],
        "playground_starter": "supplies = ['pens', 'staplers', 'binders', 'pencils']\nfor i in range(len(supplies)):\n    print('Index ' + str(i) + ' in supplies is: ' + supplies[i])",
        "exercises": [
            {
                "title": "Alphabet Soup",
                "prompt": "Create a list called letters containing 'c', 'a', 'b'. Sort the list alphabetically and append 'd' to the end. Print the list.",
                "starter_code": "letters = ['c', 'a', 'b']\n# Sort and append here\n",
                "solution_code": "letters = ['c', 'a', 'b']\nletters.sort()\nletters.append('d')\nprint(letters)",
                "hint": "Use letters.sort() first, then letters.append('d'). Both operate in-place.",
                "test_cases": "assert letters == ['a', 'b', 'c', 'd']"
            }
        ],
        "flashcards": [
            {"term": "Index", "definition": "An integer showing the position of an item inside a list (starting at 0)."},
            {"term": "Slicing", "definition": "Retrieving a subset of a list using a range of indices, formatted as list[start:end]."},
            {"term": "Mutable", "definition": "A data type whose values can be changed in-place (like lists)."},
            {"term": "Immutable", "definition": "A data type whose values cannot be altered once created (like tuples and strings)."}
        ]
    },
    "chapter7": {
        "title": "Chapter 7: Dictionaries and Structuring Data",
        "book_url": "https://automatetheboringstuff.com/3e/chapter7/",
        "time_est": "45 mins",
        "objectives": [
            "Create and manipulate key-value pairs in dictionaries.",
            "Use keys(), values(), and items() dictionary methods.",
            "Prevent KeyErrors using the get() and setdefault() methods.",
            "Model real-world objects using nested dictionaries.",
            "Count character frequencies using dictionaries."
        ],
        "concepts": [
            {
                "title": "Dictionary Basics",
                "explanation": "Dictionaries provide a way to map custom keys to values. Unlike lists, they are unordered and accessed by their keys rather than index numbers.",
                "code_example": "my_cat = {'size': 'fat', 'color': 'gray'}\nprint(my_cat['color'])\nprint('size' in my_cat)"
            },
            {
                "title": "Safe Retrieval & Defaults",
                "explanation": "Accessing a missing key causes a `KeyError`. The `get()` method provides a fallback default value, and `setdefault()` stores a default value if the key doesn't exist.",
                "code_example": "eggs = {'color': 'white'}\nprint(eggs.get('size', 'medium'))\neggs.setdefault('size', 'large')\nprint(eggs)"
            }
        ],
        "quiz": [
            {
                "question": "What is the primary difference between a list and a dictionary?",
                "type": "multiple-choice",
                "options": [
                    "Lists are mutable, dictionaries are immutable.",
                    "Lists can hold strings, but dictionaries can only hold integers.",
                    "Lists are ordered and accessed by index; dictionaries are unordered and accessed by custom keys.",
                    "Dictionaries are created using brackets [], while lists use curly braces {}."
                ],
                "answer": "Lists are ordered and accessed by index; dictionaries are unordered and accessed by custom keys.",
                "explanation": "Dictionaries organize data in key-value pairs and don't maintain a numerical order in the same way lists do."
            },
            {
                "question": "What happens if you run spam['color'] when 'color' is not a key in spam?",
                "type": "multiple-choice",
                "options": [
                    "It returns None",
                    "It returns a blank string",
                    "It raises a KeyError",
                    "It raises a NameError"
                ],
                "answer": "It raises a KeyError",
                "explanation": "Accessing a non-existent key directly via bracket notation results in a KeyError."
            },
            {
                "question": "Which dictionary method returns both the keys and values as tuples?",
                "type": "multiple-choice",
                "options": ["keys()", "values()", "items()", "tuples()"],
                "answer": "items()",
                "explanation": "The items() method yields (key, value) pairs, useful for loop unpacking."
            },
            {
                "question": "What does setdefault('color', 'black') do if the 'color' key already exists in a dictionary?",
                "type": "multiple-choice",
                "options": [
                    "It overwrites the existing value with 'black'.",
                    "It leaves the dictionary unchanged and returns the existing value.",
                    "It deletes the 'color' key.",
                    "It raises an error."
                ],
                "answer": "It leaves the dictionary unchanged and returns the existing value.",
                "explanation": "setdefault() only writes a new key-value pair if the key is not already present in the dictionary."
            },
            {
                "question": "If you want to access a key safely and return a default if it doesn't exist, you use the method: ____()",
                "type": "fill-blank",
                "answer": "get",
                "explanation": "dict.get(key, default) evaluates to the default value instead of raising a KeyError."
            },
            {
                "question": "Debug this character counting script:\nmessage = 'hello'\ncount = {}\nfor char in message:\n    count[char] = count.get(char, 0) + 1",
                "type": "debug",
                "starter": "message = 'hello'\ncount = {}\nfor char in message:\n    count[char] = count[char] + 1",
                "solution": "message = 'hello'\ncount = {}\nfor char in message:\n    count[char] = count.get(char, 0) + 1",
                "explanation": "Directly reading count[char] when char is not in the dictionary yet raises a KeyError. count.get(char, 0) handles the initial count state."
            }
        ],
        "playground_starter": "spam = {'color': 'red', 'age': 42}\nfor k, v in spam.items():\n    print('Key: ' + k + ' Value: ' + str(v))",
        "exercises": [
            {
                "title": "Inventory Checker",
                "prompt": "Write a script that checks if 'apples' is in the dictionary inventory = {'oranges': 5, 'peaches': 2}. If not, set its value to 0 using setdefault. Print the updated inventory.",
                "starter_code": "inventory = {'oranges': 5, 'peaches': 2}\n# Use setdefault and print inventory below\n",
                "solution_code": "inventory = {'oranges': 5, 'peaches': 2}\ninventory.setdefault('apples', 0)\nprint(inventory)",
                "hint": "Call inventory.setdefault('apples', 0) to ensure the key apples has a default value.",
                "test_cases": "assert inventory.get('apples') == 0"
            }
        ],
        "flashcards": [
            {"term": "Key-Value Pair", "definition": "The mapping association in a dictionary where a unique key references a specific value."},
            {"term": "KeyError", "definition": "An exception raised when you attempt to retrieve a value using a key that does not exist in the dictionary."},
            {"term": "get()", "definition": "A method that returns a key's value, or a specified fallback value if the key is missing."},
            {"term": "setdefault()", "definition": "A method that sets a key's default value only if the key is not already present."}
        ]
    },
    "chapter8": {
        "title": "Chapter 8: Strings and Text Editing",
        "book_url": "https://automatetheboringstuff.com/3e/chapter8/",
        "time_est": "40 mins",
        "objectives": [
            "Use escape characters (\\n, \\t, \\', \\\") in string literals.",
            "Write raw strings (r'...') and multi-line strings ('''...''').",
            "Index and slice strings like lists.",
            "Utilize key string methods: upper(), lower(), isalpha(), split(), join().",
            "Format strings dynamically using f-strings."
        ],
        "concepts": [
            {
                "title": "String Literals & Escaping",
                "explanation": "Escape characters let you type special characters that would otherwise be hard to represent in string text.",
                "code_example": "print('Hello\\nWorld!')\nprint(r'This is a raw\\nstring, no escape.')"
            },
            {
                "title": "Join & Split Methods",
                "explanation": "`join()` joins a list of strings into one string. `split()` does the opposite, dividing a string by a delimiter into a list of strings.",
                "code_example": "words = ['My', 'name', 'is', 'Al']\nsentence = ' '.join(words)\nprint(sentence)\nprint(sentence.split(' '))"
            }
        ],
        "quiz": [
            {
                "question": "What does a raw string (e.g. r'Hello\\nWorld') do?",
                "type": "multiple-choice",
                "options": [
                    "It converts all text to uppercase.",
                    "It ignores all escape characters and prints the backslashes as literal text.",
                    "It automatically matches regular expressions.",
                    "It splits the string at spaces."
                ],
                "answer": "It ignores all escape characters and prints the backslashes as literal text.",
                "explanation": "Prefixing a string with 'r' tells Python to treat backslashes as literal characters rather than escape codes."
            },
            {
                "question": "What is the output of: ', '.join(['cats', 'dogs', 'bats'])",
                "type": "multiple-choice",
                "options": [
                    "['cats', 'dogs', 'bats']",
                    "'cats, dogs, bats'",
                    "'cats,dogs,bats'",
                    "Error: list items must be joined one-by-one"
                ],
                "answer": "'cats, dogs, bats'",
                "explanation": "join() is called on the separator string and combines the elements of the list argument using that separator."
            },
            {
                "question": "Which method checks if a string contains only letters and is not blank?",
                "type": "multiple-choice",
                "options": ["isalnum()", "isalpha()", "istitle()", "isspace()"],
                "answer": "isalpha()",
                "explanation": "isalpha() returns True if the string contains only alphabet letters and is not empty."
            },
            {
                "question": "What is the output of the following string slice: 'Hello'[1:4]",
                "type": "multiple-choice",
                "options": ["'Hel'", "'ell'", "'llo'", "'el'"],
                "answer": "'ell'",
                "explanation": "Slicing behaves the same on strings as it does on lists. 'Hello'[1:4] yields characters at indexes 1, 2, and 3, which is 'ell'."
            },
            {
                "question": "What modern string formatting technique uses a leading 'f' and expressions inside curly braces? (Hint: ____-strings)",
                "type": "fill-blank",
                "answer": "f",
                "explanation": "f-strings (formatted string literals) allow embedding expressions inside strings using {var} syntax."
            },
            {
                "question": "Debug this code to output 'User: Zophie is 7':\nname = 'Zophie'\nage = 7\nprint('User: ' + name + ' is ' + age)",
                "type": "debug",
                "starter": "name = 'Zophie'\nage = 7\nprint('User: ' + name + ' is ' + age)",
                "solution": "name = 'Zophie'\nage = 7\nprint(f'User: {name} is {age}')",
                "explanation": "Using an f-string is cleaner and automatically converts the integer age to a string for output."
            }
        ],
        "playground_starter": "message = 'Automating the Boring Stuff'\nprint(message.rjust(30, '*'))\nprint(message.split())",
        "exercises": [
            {
                "title": "URL Sanitizer",
                "prompt": "Create a function called clean_url(url) that converts the entire URL to lowercase, strips trailing/leading whitespace, and replaces 'http://' with 'https://'.",
                "starter_code": "def clean_url(url):\n    # Write clean code here\n    pass",
                "solution_code": "def clean_url(url):\n    url = url.strip().lower()\n    return url.replace('http://', 'https://')",
                "hint": "Chain methods: url.strip().lower() and then call .replace().",
                "test_cases": "assert clean_url(' http://Example.com ') == 'https://example.com'"
            }
        ],
        "flashcards": [
            {"term": "Escape Character", "definition": "A backslash character followed by a letter (e.g. \\n) representing a tab, newline, or quote inside a string."},
            {"term": "Raw String", "definition": "A string prefixed with 'r' that treats backslashes as literal text instead of escape characters."},
            {"term": "f-string", "definition": "Formatted string literal prefixing strings with f, interpolating variables in curly braces."},
            {"term": "split()", "definition": "A string method that divides a string into a list of strings based on a delimiter."}
        ]
    },
    "chapter9": {
        "title": "Chapter 9: Regular Expressions",
        "book_url": "https://automatetheboringstuff.com/3e/chapter9/",
        "time_est": "50 mins",
        "objectives": [
            "Explain the difference between string methods and regular expressions.",
            "Create regex objects using re.compile() and raw strings.",
            "Retrieve matched substrings with search() and group() methods.",
            "Utilize regex wildcards and symbols: \\d, \\w, \\s, *, +, ?.",
            "Apply findall() and sub() for matching multiple occurrences and replacing text."
        ],
        "concepts": [
            {
                "title": "Regex Basics",
                "explanation": "Regular expressions let you search for text patterns. Use `re.compile()` to define the pattern and `.search()` to find it.",
                "code_example": "import re\nphone_regex = re.compile(r'\\d{3}-\\d{4}')\nmatch = phone_regex.search('Call 555-1234.')\nprint(match.group())"
            },
            {
                "title": "Character Classes & Wildcards",
                "explanation": "Shorthand codes represent classes of characters: `\\d` (digits), `\\w` (alphanumeric), `\\s` (spaces). Symbols like `*` (zero or more), `+` (one or more), and `?` (optional) manage repetition.",
                "code_example": "import re\nbat_regex = re.compile(r'Bat(wo)?man')\nprint(bat_regex.search('The Adventures of Batman').group())\nprint(bat_regex.search('The Adventures of Batwoman').group())"
            }
        ],
        "quiz": [
            {
                "question": "What module do you import in Python to use regular expressions?",
                "type": "multiple-choice",
                "options": ["regex", "re", "patterns", "search"],
                "answer": "re",
                "explanation": "Python's standard library includes the 're' module for regular expression pattern matching."
            },
            {
                "question": "What character class shorthand matches any digit?",
                "type": "multiple-choice",
                "options": ["\\w", "\\d", "\\s", "\\D"],
                "answer": "\\d",
                "explanation": "\\d matches decimal digits (0-9). \\w matches letters/numbers, and \\s matches spaces."
            },
            {
                "question": "What is the difference between re.search() and re.findall()?",
                "type": "multiple-choice",
                "options": [
                    "search() searches online, findall() searches locally.",
                    "search() returns the first match object; findall() returns a list of all matching string instances.",
                    "search() only searches for numbers; findall() searches for all data types.",
                    "There is no difference."
                ],
                "answer": "search() returns the first match object; findall() returns a list of all matching string instances.",
                "explanation": "search() locates only the first pattern occurrence, whereas findall() extracts all occurrences."
            },
            {
                "question": "What regex operator matches zero or more occurrences of the preceding group?",
                "type": "multiple-choice",
                "options": ["?", "+", "*", "."],
                "answer": "*",
                "explanation": "The asterisk (*) matches zero or more times. The plus (+) matches one or more times. The question mark (?) matches zero or one time."
            },
            {
                "question": "To substitute matched patterns with replacement text, what re method do you call?",
                "type": "fill-blank",
                "answer": "sub",
                "explanation": "re.compile(pattern).sub(repl, string) replaces all occurrences of the pattern with the repl text."
            },
            {
                "question": "Debug this code so that it successfully prints '555':\nimport re\nnum_regex = re.compile(r'\\d{3}')\nmatch = num_regex.search('My number is 555-1234')\nprint(match)",
                "type": "debug",
                "starter": "import re\nnum_regex = re.compile(r'\\d{3}')\nmatch = num_regex.search('My number is 555-1234')\nprint(match)",
                "solution": "import re\nnum_regex = re.compile(r'\\d{3}')\nmatch = num_regex.search('My number is 555-1234')\nprint(match.group())",
                "explanation": "re.search() returns a Match object. To retrieve the actual matched text, call group() on the match object."
            }
        ],
        "playground_starter": "import re\nemail_regex = re.compile(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\\.[a-zA-Z]{2,4}')\nprint(email_regex.findall('Emails: info@example.com, user.name@domain.co.uk'))",
        "exercises": [
            {
                "title": "Zip Code Finder",
                "prompt": "Write a regex pattern to find 5-digit zip codes in the string 'Deliver to 94043 or 10001.'. Compile the pattern, search the text, and print all found zip codes using findall.",
                "starter_code": "import re\ntext = 'Deliver to 94043 or 10001.'\n# Compile pattern and run findall\n",
                "solution_code": "import re\ntext = 'Deliver to 94043 or 10001.'\nzip_regex = re.compile(r'\\d{5}')\nprint(zip_regex.findall(text))",
                "hint": "Use r'\\d{5}' or r'\\d{5}' to represent five consecutive digit characters.",
                "test_cases": "assert '94043' in stdout and '10001' in stdout"
            }
        ],
        "flashcards": [
            {"term": "Regex", "definition": "Regular Expression, a description pattern for matching text structures."},
            {"term": "Character Class", "definition": "A wildcard representing a broad character set (e.g. all letters, numbers, or spaces)."},
            {"term": "Greedy Matching", "definition": "Regex engine behavior that attempts to match the longest possible string."},
            {"term": "Non-Greedy Matching", "definition": "Regex behavior matching the shortest possible string (using a trailing '?')."}
        ]
    },
    "chapter10": {
        "title": "Chapter 10: Reading and Writing Files",
        "book_url": "https://automatetheboringstuff.com/3e/chapter10/",
        "time_est": "45 mins",
        "objectives": [
            "Navigate paths cross-platform using Path objects from the pathlib module.",
            "Understand absolute vs relative paths.",
            "Query file properties: exists(), is_file(), is_dir().",
            "Read and write text files using read_text() and write_text().",
            "Save data structures with the shelve module."
        ],
        "concepts": [
            {
                "title": "Paths & Pathlib",
                "explanation": "Python's `pathlib` module is the modern way to represent file system paths. Path objects automatically format path separators correctly for Windows, macOS, and Linux.",
                "code_example": "from pathlib import Path\nhome_dir = Path('C:/Users/Zophie')\nprint(home_dir / 'documents' / 'spam.txt')"
            },
            {
                "title": "Reading & Writing",
                "explanation": "You can read or write text directly to files using the Path object's `.read_text()` and `.write_text()` methods, which automatically open and close files for you.",
                "code_example": "from pathlib import Path\ntemp_file = Path('temp_notes.txt')\ntemp_file.write_text('Automate it!')\nprint(temp_file.read_text())\ntemp_file.unlink() # Delete after"
            }
        ],
        "quiz": [
            {
                "question": "Which module is recommended for modern cross-platform file path operations?",
                "type": "multiple-choice",
                "options": ["os.path", "pathlib", "sys", "shutil"],
                "answer": "pathlib",
                "explanation": "pathlib was introduced in Python 3.4 and provides an object-oriented way of working with paths."
            },
            {
                "question": "What operator does pathlib overload to join paths together?",
                "type": "multiple-choice",
                "options": ["+", "/", "*", "\\"],
                "answer": "/",
                "explanation": "pathlib uses the forward slash operator (/) to join Path objects, handling operating-system specific separators behind the scenes."
            },
            {
                "question": "What is the difference between an absolute path and a relative path?",
                "type": "multiple-choice",
                "options": [
                    "Absolute paths are only for files; relative paths are for folders.",
                    "Absolute paths start from the file system's root folder; relative paths are relative to the current working directory.",
                    "Absolute paths are shorter than relative paths.",
                    "There is no functional difference."
                ],
                "answer": "Absolute paths start from the file system's root folder; relative paths are relative to the current working directory.",
                "explanation": "Absolute paths describe the complete file path starting at the root (like C:\\ or /)."
            },
            {
                "question": "What shelve method is used to save variables to binary data files?",
                "type": "multiple-choice",
                "options": ["shelve.save()", "shelve.open()", "shelve.dump()", "shelve.write()"],
                "answer": "shelve.open()",
                "explanation": "shelve.open() opens a shelf file, which behaves like a dictionary to store variables to disk."
            },
            {
                "question": "To read all the text of a Path object file, what method do you call? (Hint: read_____)",
                "type": "fill-blank",
                "answer": "read_text",
                "explanation": "Path.read_text() opens, reads, and closes a text file, returning its content as a single string."
            },
            {
                "question": "Debug this path definition to point to C:\\Users\\Zophie on Windows:\nfrom pathlib import Path\nmy_path = Path('C:\\Users\\Zophie')",
                "type": "debug",
                "starter": "from pathlib import Path\nmy_path = Path('C:\\Users\\Zophie')",
                "solution": "from pathlib import Path\nmy_path = Path(r'C:\\Users\\Zophie')",
                "explanation": "Backslashes in normal strings act as escape characters (e.g. \\U is a unicode escape). Using a raw string r'...' avoids this problem on Windows paths."
            }
        ],
        "playground_starter": "from pathlib import Path\np = Path('demo_play.txt')\np.write_text('Boring stuff is now automated!')\nprint('File exists:', p.exists())\nprint('Content:', p.read_text())\np.unlink() # cleanup",
        "exercises": [
            {
                "title": "Configuration Writer",
                "prompt": "Write a script that creates a file named 'config.txt' and writes the text 'debug=True' to it. Read the file content back and print it.",
                "starter_code": "from pathlib import Path\n# Write and read config.txt below\n",
                "solution_code": "from pathlib import Path\nfile_path = Path('config.txt')\nfile_path.write_text('debug=True')\nprint(file_path.read_text())\nfile_path.unlink() # Cleanup",
                "hint": "Use Path('config.txt') to create a Path object. Call write_text('debug=True'), then call read_text().",
                "test_cases": "assert 'debug=True' in stdout"
            }
        ],
        "flashcards": [
            {"term": "Absolute Path", "definition": "A file path starting from the root folder (e.g. C:\\ or /)."},
            {"term": "Relative Path", "definition": "A path relative to the program's current working directory (CWD)."},
            {"term": "Current Working Directory", "definition": "The folder that Python assumes you are operating in when relative paths are specified."},
            {"term": "Shelve Module", "definition": "A Python module that saves list, dict, and other Python values directly to disk."}
        ]
    },
    "chapter11": {
        "title": "Chapter 11: Organizing Files",
        "book_url": "https://automatetheboringstuff.com/3e/chapter11/",
        "time_est": "45 mins",
        "objectives": [
            "Use the shutil module to copy, move, rename, and delete files.",
            "Explain the difference between safe deletion and permanently deleting files.",
            "Delete files using the third-party send2trash module.",
            "Read, create, and extract ZIP archive files using the zipfile module.",
            "Traverse directory trees using the os.walk() function."
        ],
        "concepts": [
            {
                "title": "File Copying & Moving",
                "explanation": "The `shutil` module contains shell utility functions to manage directory structures, copy files, and relocate them.",
                "code_example": "# Simulation of shutil operations\n# shutil.copy('source.txt', 'destination_folder/')\n# shutil.move('spam.txt', 'eggs.txt')"
            },
            {
                "title": "Zip Files & walking",
                "explanation": "Use `zipfile` to archive files. Use `os.walk()` to recursively step through all folders, subfolders, and files in a directory tree.",
                "code_example": "# Simulated directory walk:\n# for folderName, subfolders, filenames in os.walk('C:\\\\MyProject'):\n#     print(folderName)"
            }
        ],
        "quiz": [
            {
                "question": "What is the difference between shutil.copy() and shutil.copytree()?",
                "type": "multiple-choice",
                "options": [
                    "copy() copies folders; copytree() copies files.",
                    "copy() copies a single file; copytree() copies an entire folder and its contents recursively.",
                    "copytree() only copies file structures without contents.",
                    "There is no difference."
                ],
                "answer": "copy() copies a single file; copytree() copies an entire folder and its contents recursively.",
                "explanation": "shutil.copy() duplicates one file. copytree() clones an entire directory tree."
            },
            {
                "question": "Which of these functions permanently deletes an empty directory?",
                "type": "multiple-choice",
                "options": ["os.unlink()", "os.rmdir()", "shutil.rmtree()", "send2trash()"],
                "answer": "os.rmdir()",
                "explanation": "os.rmdir() deletes an empty directory. os.unlink() deletes a file. shutil.rmtree() deletes a folder and all its contents."
            },
            {
                "question": "Why is the send2trash module preferred over os.unlink()?",
                "type": "multiple-choice",
                "options": [
                    "It is faster.",
                    "It runs completely in memory.",
                    "It sends files to the system Recycle Bin rather than deleting them permanently.",
                    "It works on zip files."
                ],
                "answer": "It sends files to the system Recycle Bin rather than deleting them permanently.",
                "explanation": "os.unlink() permanently deletes files, which can be dangerous if a bug deletes wrong files. send2trash offers a safety net."
            },
            {
                "question": "What arguments does os.walk() yield on each iteration?",
                "type": "multiple-choice",
                "options": [
                    "File paths only",
                    "A list of file contents",
                    "Folder path, subfolders list, and files list",
                    "File size, format, and permissions"
                ],
                "answer": "Folder path, subfolders list, and files list",
                "explanation": "On each loop iteration, os.walk() returns the name of the folder, its subfolders, and filenames inside it."
            },
            {
                "question": "To open a ZIP archive, you create a zipfile.____ object.",
                "type": "fill-blank",
                "answer": "ZipFile",
                "explanation": "zipfile.ZipFile(filename) opens the zip file container for reading or writing."
            },
            {
                "question": "Debug this code attempting to delete a folder and all its contents:\nimport os\nos.rmdir('my_full_folder')",
                "type": "debug",
                "starter": "import os\nos.rmdir('my_full_folder')",
                "solution": "import shutil\nshutil.rmtree('my_full_folder')",
                "explanation": "os.rmdir() raises an error if the directory is not empty. Use shutil.rmtree() to delete a folder and everything inside it."
            }
        ],
        "playground_starter": "# Code sandbox directory walk simulation:\nimport os\nfor root, dirs, files in os.walk('.'):\n    print(f'Directory: {root}')\n    for f in files[:2]: # limit output\n        print(f'  File: {f}')",
        "exercises": [
            {
                "title": "Simulated ZIP Scanner",
                "prompt": "Write a script that loops through the current directory and prints 'Python file found!' for every file that ends with '.py'.",
                "starter_code": "import os\n# Check files ending with .py\n",
                "solution_code": "import os\nfor file in os.listdir('.'):\n    if file.endswith('.py'):\n        print('Python file found!')",
                "hint": "Use os.listdir('.') to get a list of files, and check if file.endswith('.py') is True.",
                "test_cases": "assert 'Python file found!' in stdout"
            }
        ],
        "flashcards": [
            {"term": "shutil", "definition": "Shell Utilities, a Python module for advanced file management like copying, renaming, and moving."},
            {"term": "Recursive", "definition": "An operation that repeats itself down through nested structures (like folders inside folders)."},
            {"term": "ZipFile", "definition": "A compression standard that packages multiple files into a single archive file."},
            {"term": "Directory Tree", "definition": "A system term referring to the hierarchy of folders and files on a computer."}
        ]
    },
    "chapter12": {
        "title": "Chapter 12: Command Line Programs",
        "book_url": "https://automatetheboringstuff.com/3e/chapter12/",
        "time_est": "35 mins",
        "objectives": [
            "Use sys.argv to receive command-line arguments in Python.",
            "Write command-line executable scripts (.bat on Windows, .sh on Mac/Linux).",
            "Make scripts executable in the operating system shell.",
            "Handle arguments professionally using the built-in argparse module."
        ],
        "concepts": [
            {
                "title": "CommandLine Arguments",
                "explanation": "When you run a Python script from the command line, you can pass arguments to it. Python reads these into the `sys.argv` list.",
                "code_example": "import sys\nprint('Script name:', sys.argv[0])\n# sys.argv[1] would contain the first argument passed"
            },
            {
                "title": "argparse Module",
                "explanation": "For complex commands, the built-in `argparse` module generates clean help interfaces and parses options and flags easily.",
                "code_example": "import argparse\nparser = argparse.ArgumentParser(description='Demo')\nparser.add_argument('--count', type=int, default=1)\n# args = parser.parse_args()"
            }
        ],
        "quiz": [
            {
                "question": "What is the data type of sys.argv?",
                "type": "multiple-choice",
                "options": ["A dictionary", "A list of strings", "A tuple of floats", "A string"],
                "answer": "A list of strings",
                "explanation": "sys.argv is a list containing the command line arguments passed to the script, representing all inputs as strings."
            },
            {
                "question": "What is stored in sys.argv[0]?",
                "type": "multiple-choice",
                "options": [
                    "The number of arguments passed",
                    "The string input from the user",
                    "The filename of the Python script being executed",
                    "None"
                ],
                "answer": "The filename of the Python script being executed",
                "explanation": "The first item in sys.argv is always the script file name itself."
            },
            {
                "question": "What is a batch file (.bat) on Windows used for?",
                "type": "multiple-choice",
                "options": [
                    "To compress files",
                    "To launch multiple programs or run a command quickly from a shortcut",
                    "To store user passwords",
                    "To write HTML code"
                ],
                "answer": "To launch multiple programs or run a command quickly from a shortcut",
                "explanation": "A batch file contains commands executed by the command prompt, allowing quick invocation of python scripts."
            },
            {
                "question": "Which module generates professional command-line interfaces with help commands automatically?",
                "type": "multiple-choice",
                "options": ["argparse", "sys", "os", "subprocess"],
                "answer": "argparse",
                "explanation": "argparse allows you to define flags, arguments, types, and auto-generates help documents when passing -h or --help."
            },
            {
                "question": "On Mac/Linux, what is the file path indicator on the first line (e.g. #!/usr/bin/env python) called? (Hint: ____ line)",
                "type": "fill-blank",
                "answer": "shebang",
                "explanation": "A shebang line tells the OS shell which interpreter to use when running the script directly."
            },
            {
                "question": "Debug this command-line argument reader:\nimport sys\nfirst_arg = sys.argv[1]",
                "type": "debug",
                "starter": "import sys\nfirst_arg = sys.argv[1]",
                "solution": "import sys\nif len(sys.argv) > 1:\n    first_arg = sys.argv[1]\nelse:\n    first_arg = 'No argument provided'",
                "explanation": "Accessing sys.argv[1] when the user did not pass any arguments causes an IndexError. Check the length of sys.argv first."
            }
        ],
        "playground_starter": "import sys\nif len(sys.argv) <= 1:\n    print('Run this in the terminal and append arguments to test!')\nelse:\n    print('You passed:', sys.argv[1:])",
        "exercises": [
            {
                "title": "Arg Guard",
                "prompt": "Create a script that prints the sum of the first two command line arguments. Check if enough arguments are passed (i.e. length is at least 3, since index 0 is script name). If not, print 'Needs 2 numbers'.",
                "starter_code": "import sys\n# Parse argv and print sum\n",
                "solution_code": "import sys\nif len(sys.argv) < 3:\n    print('Needs 2 numbers')\nelse:\n    print(int(sys.argv[1]) + int(sys.argv[2]))",
                "hint": "Check len(sys.argv) < 3. Remember to convert sys.argv[1] and sys.argv[2] to int() before adding them.",
                "test_cases": "assert 'Needs 2 numbers' in stdout"
            }
        ],
        "flashcards": [
            {"term": "CLI", "definition": "Command Line Interface, a text-based terminal interface for interacting with software."},
            {"term": "sys.argv", "definition": "A list inside the sys module containing command line arguments passed to a Python script."},
            {"term": "Shebang", "definition": "A special line starting with #! at the top of a script specifying the interpreter paths."},
            {"term": "argparse", "definition": "Standard library tool for parsing CLI flags, types, and handling user inputs."}
        ]
    },
    "chapter13": {
        "title": "Chapter 13: Web Scraping",
        "book_url": "https://automatetheboringstuff.com/3e/chapter13/",
        "time_est": "50 mins",
        "objectives": [
            "Open browser windows programmatically using webbrowser.open().",
            "Fetch web pages from the internet using the requests module.",
            "Parse HTML web pages using BeautifulSoup.",
            "Locate elements using CSS selectors.",
            "Explain selenium browser automation."
        ],
        "concepts": [
            {
                "title": "Requests & Webbrowser",
                "explanation": "The `webbrowser` module opens the default browser. The `requests` module downloads pages from the internet using HTTP protocols.",
                "code_example": "# webbrowser.open('https://google.com')\n# import requests\n# res = requests.get('https://example.com')\n# res.raise_for_status()"
            },
            {
                "title": "BeautifulSoup Parsing",
                "explanation": "`BeautifulSoup` parses HTML. You can use CSS selectors with `.select()` to extract text or attributes.",
                "code_example": "# from bs4 import BeautifulSoup\n# soup = BeautifulSoup(html_str, 'html.parser')\n# elems = soup.select('#main-title')"
            }
        ],
        "quiz": [
            {
                "question": "What is the webbrowser module used for?",
                "type": "multiple-choice",
                "options": [
                    "To parse complex HTML pages",
                    "To launch the user's default browser and navigate to a URL",
                    "To download images over HTTP",
                    "To host local websites"
                ],
                "answer": "To launch the user's default browser and navigate to a URL",
                "explanation": "webbrowser has a simple open() function that launches the system web browser."
            },
            {
                "question": "What method on a requests response ensures the download succeeded without HTTP errors?",
                "type": "multiple-choice",
                "options": ["raise_for_status()", "check_status()", "verify()", "is_ok()"],
                "answer": "raise_for_status()",
                "explanation": "raise_for_status() throws an HTTPError exception if the download failed (e.g. 404 Not Found)."
            },
            {
                "question": "In BeautifulSoup, what selector matches elements with the class attribute 'header'?",
                "type": "multiple-choice",
                "options": ["header", "#header", ".header", "class=header"],
                "answer": ".header",
                "explanation": "CSS selectors use a dot (.) prefix for classes and a hash (#) prefix for IDs."
            },
            {
                "question": "What tool is used for automated browser control (e.g., logging in or clicking buttons dynamically)?",
                "type": "multiple-choice",
                "options": ["requests", "BeautifulSoup", "selenium", "webbrowser"],
                "answer": "selenium",
                "explanation": "Selenium runs a live browser and lets you automate clicks, typings, and forms."
            },
            {
                "question": "The library name you import to use BeautifulSoup is: ____",
                "type": "fill-blank",
                "answer": "bs4",
                "explanation": "BeautifulSoup is packaged inside the 'bs4' module."
            },
            {
                "question": "Debug this HTML selector to find elements with ID 'author':\nsoup.select('.author')",
                "type": "debug",
                "starter": "soup.select('.author')",
                "solution": "soup.select('#author')",
                "explanation": "To match an HTML element by its ID attribute, use a hash character (#) instead of a dot (.) in the selector."
            }
        ],
        "playground_starter": "# Simulated requests and bs4 parsing demo:\nhtml_doc = '<html><body><h1 id=\"title\">My Book</h1><p class=\"desc\">Page content</p></body></html>'\nprint('Simulating BeautifulSoup parse...')\nfrom io import StringIO\n# We extract using string operations to mimic css selectors:\ntitle_start = html_doc.find('<h1 id=\"title\">') + len('<h1 id=\"title\">')\ntitle_end = html_doc.find('</h1>')\nprint('Parsed Title:', html_doc[title_start:title_end])",
        "exercises": [
            {
                "title": "HTML Parser Mock",
                "prompt": "Write a function parse_author(html_string) that locates an author name inside tag '<span class=\"author\">Name</span>' and returns the name. Assume clean inputs.",
                "starter_code": "def parse_author(html_string):\n    # Extract author name from span class='author'\n    pass",
                "solution_code": "def parse_author(html_string):\n    start_tag = '<span class=\"author\">'\n    start = html_string.find(start_tag) + len(start_tag)\n    end = html_string.find('</span>', start)\n    return html_string[start:end]",
                "hint": "Use html_string.find() to locate tag indices and slice the string to extract the content.",
                "test_cases": "assert parse_author('<span class=\"author\">Al Sweigart</span>') == 'Al Sweigart'"
            }
        ],
        "flashcards": [
            {"term": "Web Scraping", "definition": "The automated process of downloading and extracting data from websites."},
            {"term": "CSS Selector", "definition": "A pattern indicating which HTML element(s) to apply styles or extract text from."},
            {"term": "requests", "definition": "A third-party Python module for executing HTTP requests safely and easily."},
            {"term": "BeautifulSoup", "definition": "An HTML parsing library that builds structured trees from raw markup."}
        ]
    },
    "chapter14": {
        "title": "Chapter 14: Excel Spreadsheets",
        "book_url": "https://automatetheboringstuff.com/3e/chapter14/",
        "time_est": "45 mins",
        "objectives": [
            "Read Excel workbooks, sheets, and cell values using openpyxl.",
            "Write new Excel data and save workbooks.",
            "Obtain row and column indices for cells.",
            "Utilize Excel formulas in cells programmatically."
        ],
        "concepts": [
            {
                "title": "Openpyxl Basics",
                "explanation": "Excel files end in `.xlsx`. The `openpyxl` library lets you read, modify, and create them. Workbooks contain sheets, which contain cells.",
                "code_example": "# import openpyxl\n# wb = openpyxl.load_workbook('example.xlsx')\n# sheet = wb.active\n# cell_val = sheet['A1'].value"
            },
            {
                "title": "Writing excel",
                "explanation": "To write data, assign values to sheet cells, and call `wb.save('file.xlsx')`.",
                "code_example": "# sheet['A1'] = 'Hello'\n# wb.save('demo.xlsx')"
            }
        ],
        "quiz": [
            {
                "question": "What is the third-party library recommended for handling Excel spreadsheets (.xlsx)?",
                "type": "multiple-choice",
                "options": ["xlrd", "xlsxwriter", "openpyxl", "pandas"],
                "answer": "openpyxl",
                "explanation": "openpyxl is the default library in the book because it reads and writes XLSX files."
            },
            {
                "question": "How do you access cell 'A1' on a active sheet object in openpyxl?",
                "type": "multiple-choice",
                "options": ["sheet.getCell(1, 1)", "sheet['A1']", "sheet.A1", "sheet[0, 0]"],
                "answer": "sheet['A1']",
                "explanation": "In openpyxl, you access cells using dictionary keys corresponding to their column and row coordinate."
            },
            {
                "question": "To read the text or number inside a cell object, which property do you access?",
                "type": "multiple-choice",
                "options": ["text", "value", "content", "data"],
                "answer": "value",
                "explanation": "Cell objects in openpyxl have a 'value' property containing the cell's actual data."
            },
            {
                "question": "How does openpyxl represent columns numerically?",
                "type": "multiple-choice",
                "options": [
                    "They are always strings ('A', 'B', etc.).",
                    "Using 1-based indexing, which you can convert using get_column_letter().",
                    "Using 0-based indexing.",
                    "Excel columns cannot be represented numerically."
                ],
                "answer": "Using 1-based indexing, which you can convert using get_column_letter().",
                "explanation": "Column indexing in openpyxl is 1-based (A is 1, B is 2, etc.), and openpyxl.utils provides helpers to map them."
            },
            {
                "question": "To save the changes of your Workbook object wb, you call: wb.____('filename.xlsx')",
                "type": "fill-blank",
                "answer": "save",
                "explanation": "The save() method writes the Workbook state to a specified file."
            },
            {
                "question": "Debug this code attempting to set cell formula:\nsheet['A3'] = 'SUM(A1:A2)'",
                "type": "debug",
                "starter": "sheet['A3'] = 'SUM(A1:A2)'",
                "solution": "sheet['A3'] = '=SUM(A1:A2)'",
                "explanation": "Formula strings in Excel cells must start with an equals sign (=)."
            }
        ],
        "playground_starter": "# Simulated spreadsheet using pandas for visualization:\nimport pandas as pd\ndf = pd.DataFrame({'Name': ['Alice', 'Bob'], 'Score': [95, 80]})\nprint('Excel Data Simulation:\\n', df)",
        "exercises": [
            {
                "title": "Excel Simulation Model",
                "prompt": "Write a function simulated_excel_total(data_list) that receives a list of integers, computes their sum, and returns a dictionary matching an Excel cell structure: {'A1': data_list[0], 'A2': data_list[1], 'A3': '=SUM(A1:A2)', 'A3_value': sum_value}.",
                "starter_code": "def simulated_excel_total(data_list):\n    # Simulate cell layout\n    pass",
                "solution_code": "def simulated_excel_total(data_list):\n    s = sum(data_list)\n    return {\n        'A1': data_list[0],\n        'A2': data_list[1],\n        'A3': '=SUM(A1:A2)',\n        'A3_value': s\n    }",
                "hint": "Calculate the sum of data_list and assign it to key 'A3_value'.",
                "test_cases": "assert simulated_excel_total([10, 20])['A3_value'] == 30"
            }
        ],
        "flashcards": [
            {"term": "Workbook", "definition": "The entire Excel spreadsheet container containing one or more sheets."},
            {"term": "Worksheet", "definition": "A single page grid within a workbook where data is stored."},
            {"term": "Active Sheet", "definition": "The sheet that is open when you load or view the workbook in Excel."},
            {"term": "Cell", "definition": "An intersection box of a row and a column containing data or formulas."}
        ]
    },
    "chapter15": {
        "title": "Chapter 15: Google Sheets",
        "book_url": "https://automatetheboringstuff.com/3e/chapter15/",
        "time_est": "35 mins",
        "objectives": [
            "Understand OAuth credentials for Google APIs.",
            "Use the EZSheets module to load Google Sheets.",
            "Read and edit cell contents on Google Sheets online.",
            "Create, delete, and copy sheets programmatically."
        ],
        "concepts": [
            {
                "title": "EZSheets Wrapper",
                "explanation": "The Google Sheets API is complex. The `ezsheets` library wraps Google APIs, allowing you to easily edit Google Sheets from scripts.",
                "code_example": "# import ezsheets\n# ss = ezsheets.Spreadsheet('spreadsheet_id')\n# sheet = ss[0]\n# sheet.updateRow(1, ['Name', 'Age'])"
            },
            {
                "title": "Credentials setup",
                "explanation": "To use EZSheets, you must download `credentials.json` and `token-sheets.pickle` from the Google Developers Console.",
                "code_example": "# Keep credentials secure; never share them on public GitHub repositories."
            }
        ],
        "quiz": [
            {
                "question": "What makes Google Sheets automation different from openpyxl Excel automation?",
                "type": "multiple-choice",
                "options": [
                    "Google Sheets automation requires an active internet connection to synch data online.",
                    "Google Sheets cannot store numbers.",
                    "Openpyxl files run on websites.",
                    "There is no difference."
                ],
                "answer": "Google Sheets automation requires an active internet connection to synch data online.",
                "explanation": "Google Sheets live on Google servers, requiring internet access and API credentials to manipulate them."
            },
            {
                "question": "Which module is recommended by Al Sweigart to simplify working with the Google Sheets API?",
                "type": "multiple-choice",
                "options": ["gspread", "google-api-python-client", "ezsheets", "sheetspy"],
                "answer": "ezsheets",
                "explanation": "EZSheets is a custom wrapper library that makes reading and writing Google Sheets simple."
            },
            {
                "question": "What credentials file from Google API Console is required to authenticate EZSheets?",
                "type": "multiple-choice",
                "options": [
                    "password.txt",
                    "credentials.json",
                    "api_key.json",
                    "sheets.xml"
                ],
                "answer": "credentials.json",
                "explanation": "credentials.json authenticates your application script as authorized to run on your Google account."
            },
            {
                "question": "How does EZSheets prevent hitting Google's rate limits too quickly?",
                "type": "multiple-choice",
                "options": [
                    "By turning off the internet connection.",
                    "By caching reads and writes, delaying updates until necessary.",
                    "By only allowing 5 edits a day.",
                    "It does not prevent it."
                ],
                "answer": "By caching reads and writes, delaying updates until necessary.",
                "explanation": "EZSheets throttles commands and caches cell details to avoid triggering Google's API limit block errors."
            },
            {
                "question": "To download a Google Sheet as an Excel file, you call: ss.____Excel()",
                "type": "fill-blank",
                "answer": "downloadAs",
                "explanation": "Spreadsheet.downloadAsExcel() exports Google Sheets to local XLSX format."
            },
            {
                "question": "Debug this EZSheets call to get the sheet title:\nss = ezsheets.Spreadsheet('my_id')\nprint(ss.title)",
                "type": "debug",
                "starter": "ss = ezsheets.Spreadsheet('my_id')\nprint(ss.title)",
                "solution": "import ezsheets\n# Ensure ezsheets is imported and credentials are in place\n# ss = ezsheets.Spreadsheet('my_id')\n# print(ss.title)",
                "explanation": "Using EZSheets requires an active import and credential authorization setup before you can declare Spreadsheet."
            }
        ],
        "playground_starter": "# Simulated EZSheets workspace environment\nprint('Simulating Google Sheets active connections...')\nprint('Spreadsheet ID: 1t2y3u4i5o6p')\nprint('Rows Synced: [Success]')",
        "exercises": [
            {
                "title": "EZSheets Simulation",
                "prompt": "Create a dummy class representing a Sheet that has an attribute cell_data = {} and a method update_cell(coord, val) that stores val in cell_data[coord]. Return an instance of this mock sheet.",
                "starter_code": "class MockSheet:\n    # Define init and update_cell\n    pass",
                "solution_code": "class MockSheet:\n    def __init__(self):\n        self.cell_data = {}\n    def update_cell(self, coord, val):\n        self.cell_data[coord] = val\n",
                "hint": "Implement __init__ with self.cell_data = {} and update_cell(self, coord, val) updating self.cell_data.",
                "test_cases": "m = MockSheet(); m.update_cell('A1', 'Hi'); assert m.cell_data['A1'] == 'Hi'"
            }
        ],
        "flashcards": [
            {"term": "EZSheets", "definition": "A simplified Python wrapper around Google Sheets API developed by Al Sweigart."},
            {"term": "OAuth", "definition": "Open Authorization, a protocol that permits applications to access user data securely without password sharing."},
            {"term": "API Rate Limit", "definition": "A server policy restriction that limits the frequency of program requests in a timeframe."},
            {"term": "credentials.json", "definition": "OAuth security file downloaded from Google Developers Console enabling Python script logins."}
        ]
    },
    "chapter16": {
        "title": "Chapter 16: SQLite Databases",
        "book_url": "https://automatetheboringstuff.com/3e/chapter16/",
        "time_est": "40 mins",
        "objectives": [
            "Understand when to use SQLite vs flat files/Excel.",
            "Connect to databases using sqlite3.connect().",
            "Use cursors to execute SQL commands (CREATE, INSERT, SELECT).",
            "Save database states using commit() and close()."
        ],
        "concepts": [
            {
                "title": "sqlite3 module",
                "explanation": "SQLite is a light relational database file. Python's built-in `sqlite3` module runs completely in memory or local files without needing servers.",
                "code_example": "import sqlite3\nconn = sqlite3.connect(':memory:')\nc = conn.cursor()\nc.execute('CREATE TABLE eggs (num int)')\nconn.close()"
            },
            {
                "title": "Cursor & Commits",
                "explanation": "A cursor executes commands and tracks query outcomes. You must call `conn.commit()` to write additions or updates to disk permanently.",
                "code_example": "import sqlite3\nconn = sqlite3.connect(':memory:')\nc = conn.cursor()\nc.execute('CREATE TABLE test (name TEXT)')\nc.execute('INSERT INTO test VALUES (\"Zophie\")')\nconn.commit()"
            }
        ],
        "quiz": [
            {
                "question": "What is SQLite?",
                "type": "multiple-choice",
                "options": [
                    "A web scraping browser tool",
                    "A lightweight relational database that stores data in a single local file",
                    "An Excel sheet parser",
                    "A Python math engine"
                ],
                "answer": "A lightweight relational database that stores data in a single local file",
                "explanation": "SQLite is built directly into Python, saving relational structured tables to one database file."
            },
            {
                "question": "What object executes SQL commands and retrieves query results?",
                "type": "multiple-choice",
                "options": ["Connection", "Cursor", "Database", "QueryRunner"],
                "answer": "Cursor",
                "explanation": "The database cursor object executes SQL statements and fetches matching rows using methods like fetchall()."
            },
            {
                "question": "Which SQL statement is used to retrieve data from a table?",
                "type": "multiple-choice",
                "options": ["RETRIEVE", "SELECT", "GET", "FETCH"],
                "answer": "SELECT",
                "explanation": "SQL uses 'SELECT column FROM table' to query data fields."
            },
            {
                "question": "What occurs if you fail to call conn.commit() after executing INSERT?",
                "type": "multiple-choice",
                "options": [
                    "An error is raised.",
                    "The database is deleted.",
                    "The changes are lost when the database connection closes.",
                    "The program loops infinitely."
                ],
                "answer": "The changes are lost when the database connection closes.",
                "explanation": "Changes are held in memory until commit() writes them to disk. Without it, transactions are rolled back on close."
            },
            {
                "question": "To connect to a temporary database located only in RAM, you pass the path string: ____",
                "type": "fill-blank",
                "answer": "':memory:'",
                "explanation": "sqlite3.connect(':memory:') initializes an in-memory database that wipes automatically on script exit."
            },
            {
                "question": "Debug this code attempting to run query results:\nimport sqlite3\nconn = sqlite3.connect(':memory:')\nc = conn.cursor()\nc.execute('CREATE TABLE t (x INT)')\nc.execute('INSERT INTO t VALUES (5)')\n# I want to read the value\nval = c.execute('SELECT * FROM t')\nprint(val)",
                "type": "debug",
                "starter": "import sqlite3\nconn = sqlite3.connect(':memory:')\nc = conn.cursor()\nc.execute('CREATE TABLE t (x INT)')\nc.execute('INSERT INTO t VALUES (5)')\n# I want to read the value\nval = c.execute('SELECT * FROM t')\nprint(val)",
                "solution": "import sqlite3\nconn = sqlite3.connect(':memory:')\nc = conn.cursor()\nc.execute('CREATE TABLE t (x INT)')\nc.execute('INSERT INTO t VALUES (5)')\nc.execute('SELECT * FROM t')\nprint(c.fetchall())",
                "explanation": "Executing a query does not return the list of values directly. You must call c.fetchall() or c.fetchone() on the cursor object to get results."
            }
        ],
        "playground_starter": "import sqlite3\nconn = sqlite3.connect(':memory:')\nc = conn.cursor()\nc.execute('CREATE TABLE pets (name TEXT, species TEXT)')\nc.execute('INSERT INTO pets VALUES (\"Zophie\", \"cat\"), (\"Pooka\", \"dog\")')\nconn.commit()\nc.execute('SELECT * FROM pets')\nprint(c.fetchall())",
        "exercises": [
            {
                "title": "SQLite Table Creator",
                "prompt": "Write a script that creates a table 'books' with columns 'title' (text) and 'chapters' (int). Insert a row with title='ABSTutor' and chapters=26. Execute a SELECT statement to retrieve the row and print it.",
                "starter_code": "import sqlite3\nconn = sqlite3.connect(':memory:')\nc = conn.cursor()\n# Write SQLite steps below\n",
                "solution_code": "import sqlite3\nconn = sqlite3.connect(':memory:')\nc = conn.cursor()\nc.execute('CREATE TABLE books (title TEXT, chapters INT)')\nc.execute('INSERT INTO books VALUES (\"ABSTutor\", 26)')\nconn.commit()\nc.execute('SELECT * FROM books')\nprint(c.fetchall())",
                "hint": "Execute CREATE TABLE, then INSERT, then commit, then SELECT, then print fetchall().",
                "test_cases": "assert 'ABSTutor' in stdout"
            }
        ],
        "flashcards": [
            {"term": "SQLite", "definition": "A software library implementing a self-contained, serverless SQL database engine."},
            {"term": "Cursor", "definition": "A database control structure used to traverse and fetch query records."},
            {"term": "Commit", "definition": "Saves all database transaction modifications to disk since the last commit."},
            {"term": "Relation", "definition": "A data table structured by columns and rows."}
        ]
    },
    "chapter17": {
        "title": "Chapter 17: PDF and Word Documents",
        "book_url": "https://automatetheboringstuff.com/3e/chapter17/",
        "time_est": "45 mins",
        "objectives": [
            "Read PDF files and extract text using PyPDF2.",
            "Write PDF files using copy and rotate features.",
            "Parse Word document text structure using python-docx.",
            "Navigate Paragraphs, Runs, and styles in Word files."
        ],
        "concepts": [
            {
                "title": "PDF Extraction",
                "explanation": "PDFs are structured for viewing, not editing. Python can extract plaintext from PDFs using `PyPDF2.PdfReader` but formatting may be lost.",
                "code_example": "# import PyPDF2\n# reader = PyPDF2.PdfReader('meetingminutes.pdf')\n# page = reader.pages[0]\n# print(page.extract_text())"
            },
            {
                "title": "Word Document Object",
                "explanation": "Word documents (`.docx`) are hierarchical. In the `docx` library, document objects contain paragraphs, which contain runs (text blocks sharing formatting).",
                "code_example": "# import docx\n# doc = docx.Document('demo.docx')\n# p1 = doc.paragraphs[0]\n# print(p1.text)\n# p1.runs[0].bold = True"
            }
        ],
        "quiz": [
            {
                "question": "Can Python easily edit text in an existing PDF file without modifying its layout?",
                "type": "multiple-choice",
                "options": [
                    "Yes, PyPDF2 does this easily.",
                    "No, PDF layout formats are complex; Python can typically only extract text or combine pages.",
                    "Yes, if the PDF is not password protected.",
                    "Only on Windows."
                ],
                "answer": "No, PDF layout formats are complex; Python can typically only extract text or combine pages.",
                "explanation": "PDFs are layout-fixed print formats. Changing text without breaking alignment is extremely difficult; scripts typically extract content or copy entire pages."
            },
            {
                "question": "What is PyPDF2.PdfReader used for?",
                "type": "multiple-choice",
                "options": [
                    "To generate PDFs from HTML",
                    "To open and read text from PDF documents",
                    "To compile PDF layouts",
                    "To read Word document (.docx) files"
                ],
                "answer": "To open and read text from PDF documents",
                "explanation": "PdfReader reads data streams from existing PDF files, allowing page counts, text extracts, and encryption queries."
            },
            {
                "question": "What is a 'Run' in a python-docx Paragraph?",
                "type": "multiple-choice",
                "options": [
                    "A speed test function",
                    "A contiguous run of text that has the same formatting style (bold, italic, etc.)",
                    "A paragraph break indicator",
                    "A loop statement"
                ],
                "answer": "A contiguous run of text that has the same formatting style (bold, italic, etc.)",
                "explanation": "Paragraphs contain 'Runs'. Every time style changes (e.g. word goes italic), a new Run is formed."
            },
            {
                "question": "What method on docx.Document adds text at the end of the file?",
                "type": "multiple-choice",
                "options": ["add_paragraph()", "write()", "append_text()", "insert()"],
                "answer": "add_paragraph()",
                "explanation": "add_paragraph() creates a new paragraph block at the end of a python-docx Document object."
            },
            {
                "question": "To read page count from a PyPDF2.PdfReader reader object, we query the length of reader.____",
                "type": "fill-blank",
                "answer": "pages",
                "explanation": "len(reader.pages) returns the number of pages in the PDF."
            },
            {
                "question": "Debug this code attempting to save a docx document:\nimport docx\ndoc = docx.Document()\ndoc.add_paragraph('Hello Word')\n# doc.save() requires filepath\ndoc.save()",
                "type": "debug",
                "starter": "import docx\ndoc = docx.Document()\ndoc.add_paragraph('Hello Word')\ndoc.save()",
                "solution": "import docx\ndoc = docx.Document()\ndoc.add_paragraph('Hello Word')\ndoc.save('my_doc.docx')",
                "explanation": "The doc.save() method requires a filename or path argument specifying where to write the file."
            }
        ],
        "playground_starter": "# Simulated docx text building\nimport io\nprint('Simulating Word Document creation...')\ntext_output = []\ntext_output.append('Paragraph 1 (Normal)')\ntext_output.append('Paragraph 2 (Bold)')\nprint('Document Content:\\n' + '\\n'.join(text_output))",
        "exercises": [
            {
                "title": "Paragraph Counter Mock",
                "prompt": "Create a function count_paragraphs(doc_obj) that returns the length of the 'paragraphs' list on a dummy object that simulates docx structure.",
                "starter_code": "def count_paragraphs(doc_obj):\n    # Count paragraphs list on doc_obj\n    pass",
                "solution_code": "def count_paragraphs(doc_obj):\n    return len(doc_obj.paragraphs)",
                "hint": "Access doc_obj.paragraphs attribute and return its length.",
                "test_cases": "class DummyDoc: paragraphs = [1, 2, 3]; assert count_paragraphs(DummyDoc()) == 3"
            }
        ],
        "flashcards": [
            {"term": "PyPDF2", "definition": "A pure-python library utility for reading and extracting PDF page text."},
            {"term": "Run", "definition": "A consecutive string of characters sharing equivalent style formatting within a Word document paragraph."},
            {"term": "python-docx", "definition": "The standard Python library for writing and modifying Microsoft Word (.docx) files."},
            {"term": "Document Object", "definition": "The top-level container class representing an entire Word document structure."}
        ]
    },
    "chapter18": {
        "title": "Chapter 18: CSV, JSON, and XML Files",
        "book_url": "https://automatetheboringstuff.com/3e/chapter18/",
        "time_est": "40 mins",
        "objectives": [
            "Read and write CSV files using the csv module.",
            "Parse JSON strings and dump dictionaries using the json module.",
            "Configure csv.writer arguments (delimiter, lineterminator).",
            "Analyze XML configuration data structures."
        ],
        "concepts": [
            {
                "title": "CSV Files",
                "explanation": "CSV (Comma-Separated Values) files are simplified plaintext tables. Use Python's built-in `csv` module with `reader` and `writer` objects.",
                "code_example": "import csv\nfrom io import StringIO\nf = StringIO('name,age\\nAlice,25\\nBob,30')\nreader = csv.reader(f)\nprint(list(reader))"
            },
            {
                "title": "JSON Serialization",
                "explanation": "JSON (JavaScript Object Notation) is a clean, text-based data format widely used in web APIs. Python's `json` module translates JSON text to/from dicts.",
                "code_example": "import json\njson_data = '{\"name\": \"Zophie\", \"age\": 7}'\ncat_dict = json.loads(json_data)\nprint(cat_dict['name'])\nprint(json.dumps(cat_dict))"
            }
        ],
        "quiz": [
            {
                "question": "What does CSV stand for?",
                "type": "multiple-choice",
                "options": [
                    "Computer System Value",
                    "Comma-Separated Values",
                    "Compact Sheet Variable",
                    "Console Serial View"
                ],
                "answer": "Comma-Separated Values",
                "explanation": "CSV is a text file structure that separates column fields with comma delimiters."
            },
            {
                "question": "Which function converts a JSON-formatted string into a Python dictionary?",
                "type": "multiple-choice",
                "options": ["json.dumps()", "json.loads()", "json.read()", "json.dict()"],
                "answer": "json.loads()",
                "explanation": "json.loads() (load string) parses a JSON format string and returns a Python collection (dict/list)."
            },
            {
                "question": "Which function converts a Python dictionary into a JSON string?",
                "type": "multiple-choice",
                "options": ["json.dumps()", "json.loads()", "json.export()", "json.stringify()"],
                "answer": "json.dumps()",
                "explanation": "json.dumps() (dump string) serializes a Python object into a formatted JSON string."
            },
            {
                "question": "What parameter is used in csv.writer to specify how lines are separated?",
                "type": "multiple-choice",
                "options": ["delimiter", "lineterminator", "newline", "separator"],
                "answer": "lineterminator",
                "explanation": "The lineterminator argument (usually '\\r\\n' or '\\n') controls the line ending character(s) in csv.writer."
            },
            {
                "question": "To read list rows from a CSV file, we construct a csv.____ object.",
                "type": "fill-blank",
                "answer": "reader",
                "explanation": "csv.reader(file_object) returns a generator yielding parsed rows as lists of strings."
            },
            {
                "question": "Debug this code attempting to parse a JSON string:\nimport json\nconfig = json.loads(\"{'debug': true}\")",
                "type": "debug",
                "starter": "import json\nconfig = json.loads(\"{'debug': true}\")",
                "solution": "import json\nconfig = json.loads('{\"debug\": true}')",
                "explanation": "JSON standards dictate that strings must be enclosed in double quotes (\"...\"), and boolean literals must be lowercase (true/false). Single quotes inside the JSON string trigger a JSONDecodeError."
            }
        ],
        "playground_starter": "import json\nimport csv\n# Try encoding a dictionary to json string\nuser = {'name': 'Al', 'role': 'Author'}\nprint('JSON string:', json.dumps(user))",
        "exercises": [
            {
                "title": "JSON Extractor",
                "prompt": "Define a function get_val_from_json(json_str, key) that parses the json_str and returns the value corresponding to key. Handle potential errors by returning None.",
                "starter_code": "import json\ndef get_val_from_json(json_str, key):\n    # Write try-except parser\n    pass",
                "solution_code": "import json\ndef get_val_from_json(json_str, key):\n    try:\n        data = json.loads(json_str)\n        return data.get(key)\n    except Exception:\n        return None",
                "hint": "Use json.loads(json_str) to get a dict, then call get(key). Wrap in try-except.",
                "test_cases": "assert get_val_from_json('{\"a\": 1}', 'a') == 1"
            }
        ],
        "flashcards": [
            {"term": "CSV", "definition": "A text file containing rows of cells separated by commas or other custom delimiters."},
            {"term": "JSON", "definition": "JavaScript Object Notation, a standardized human-readable text format for structured data mapping."},
            {"term": "loads", "definition": "A json module function that loads (parses) a string to Python objects."},
            {"term": "dumps", "definition": "A json function that dumps (serializes) a Python object into a JSON text string."}
        ]
    },
    "chapter19": {
        "title": "Chapter 19: Time, Scheduling, and Programs",
        "book_url": "https://automatetheboringstuff.com/3e/chapter19/",
        "time_est": "45 mins",
        "objectives": [
            "Measure duration using the time.time() epoch timestamps.",
            "Represent date and time data using the datetime module.",
            "Pause execution using the time.sleep() function.",
            "Format dates using strftime() and parse them with strptime().",
            "Launch local command line sub-processes using subprocess.Popen()."
        ],
        "concepts": [
            {
                "title": "Epoch Timestamp & Sleep",
                "explanation": "The Unix Epoch is January 1, 1970. `time.time()` returns seconds elapsed since then. Use `time.sleep()` to pause execution.",
                "code_example": "import time\nstart = time.time()\ntime.sleep(0.1)\nprint('Elapsed:', time.time() - start)"
            },
            {
                "title": "Datetime Formats",
                "explanation": "The `datetime` module offers object types for dates and times. `strftime()` formats datetime objects to strings. `strptime()` parses strings to datetime objects.",
                "code_example": "from datetime import datetime\nnow = datetime.now()\nprint(now.strftime('%Y-%m-%d %H:%M:%S'))"
            }
        ],
        "quiz": [
            {
                "question": "What is the Unix Epoch?",
                "type": "multiple-choice",
                "options": [
                    "The year Python was released",
                    "January 1, 1970 (Coordinated Universal Time)",
                    "December 31, 1999",
                    "The system startup time"
                ],
                "answer": "January 1, 1970 (Coordinated Universal Time)",
                "explanation": "Epoch is the standard starting point reference timestamp used by computers to track seconds."
            },
            {
                "question": "Which function is used to pause the execution of a Python script for 5 seconds?",
                "type": "multiple-choice",
                "options": ["time.pause(5)", "time.sleep(5)", "sys.wait(5)", "time.stop(5)"],
                "answer": "time.sleep(5)",
                "explanation": "time.sleep(seconds) halts the execution thread for the specified count of seconds."
            },
            {
                "question": "What does datetime.strptime() do?",
                "type": "multiple-choice",
                "options": [
                    "It prints a datetime object as a nice string.",
                    "It converts a string of text representing a date into a datetime object.",
                    "It sets the computer clock time.",
                    "It deletes a directory."
                ],
                "answer": "It converts a string of text representing a date into a datetime object.",
                "explanation": "strptime (string parse time) parses strings matching a pattern into datetime instances."
            },
            {
                "question": "Which module allows you to launch external programs from Python?",
                "type": "multiple-choice",
                "options": ["time", "subprocess", "os", "sys"],
                "answer": "subprocess",
                "explanation": "The subprocess module lets you spawn new processes and connect to their input/output/error pipes."
            },
            {
                "question": "To format a datetime object to a formatted string, you call: dt_obj.____('%Y-%m-%d')",
                "type": "fill-blank",
                "answer": "strftime",
                "explanation": "strftime (string format time) renders a datetime object as a custom string."
            },
            {
                "question": "Debug this code attempting to run a script in a background process:\nimport subprocess\nsubprocess.Popen('notepad.exe')",
                "type": "debug",
                "starter": "import subprocess\nsubprocess.Popen('notepad.exe')",
                "solution": "import subprocess\n# Ensure safety or use correct path for operating system\n# subprocess.Popen('notepad.exe')",
                "explanation": "Running subprocess.Popen directly works, but we should make sure we handle it safely and understand it launches an independent system process."
            }
        ],
        "playground_starter": "from datetime import datetime\nnow = datetime.now()\nprint('Formatted Year:', now.strftime('%Y'))\nprint('Formatted Month:', now.strftime('%B'))",
        "exercises": [
            {
                "title": "Elapsed Timer",
                "prompt": "Create a function measure_time(func) that records time before running func(), calls func(), records time after, and returns elapsed seconds.",
                "starter_code": "import time\ndef measure_time(func):\n    # Measure elapsed time\n    pass",
                "solution_code": "import time\ndef measure_time(func):\n    start = time.time()\n    func()\n    return time.time() - start",
                "hint": "Capture time.time() before and after calling func(), subtract them, and return the result.",
                "test_cases": "assert measure_time(lambda: time.sleep(0.01)) > 0.0"
            }
        ],
        "flashcards": [
            {"term": "Epoch", "definition": "The baseline standard timestamp of Jan 1, 1970 used to track elapsed seconds on computer operating systems."},
            {"term": "sleep()", "definition": "A time module function that blocks the execution thread of a program for a duration of seconds."},
            {"term": "strftime", "definition": "String Format Time, a method rendering datetime objects as custom strings."},
            {"term": "Popen", "definition": "A subprocess class that starts external programs in a separate system thread."}
        ]
    },
    "chapter20": {
        "title": "Chapter 20: Email, Texts, and Push Notifications",
        "book_url": "https://automatetheboringstuff.com/3e/chapter20/",
        "time_est": "35 mins",
        "objectives": [
            "Understand SMTP (Simple Mail Transfer Protocol) for sending mail.",
            "Connect to mail servers using smtplib.",
            "Understand IMAP (Internet Message Access Protocol) for reading mail.",
            "Configure EZIMAP/IMAPClient structures.",
            "Send SMS text notifications using the Twilio API."
        ],
        "concepts": [
            {
                "title": "SMTP & Emails",
                "explanation": "SMTP handles outgoing emails. Using Python's built-in `smtplib` module, you can login to an email provider's server and send messages.",
                "code_example": "# import smtplib\n# smtp_obj = smtplib.SMTP('smtp.gmail.com', 587)\n# smtp_obj.starttls()\n# smtp_obj.login('my_email', 'app_password')"
            },
            {
                "title": "SMS Notifications",
                "explanation": "For mobile notifications, third party REST APIs like Twilio let your Python scripts send SMS texts to your phone with a simple HTTP request.",
                "code_example": "# from twilio.rest import Client\n# client = Client(sid, token)\n# client.messages.create(body='Hello', from_='+1...', to='+1...')"
            }
        ],
        "quiz": [
            {
                "question": "What protocol handles sending emails?",
                "type": "multiple-choice",
                "options": ["IMAP", "SMTP", "HTTP", "FTP"],
                "answer": "SMTP",
                "explanation": "SMTP stands for Simple Mail Transfer Protocol, the protocol used for sending messages to mail servers."
            },
            {
                "question": "What protocol handles reading and deleting emails on a server?",
                "type": "multiple-choice",
                "options": ["SMTP", "POP3", "IMAP", "HTTP"],
                "answer": "IMAP",
                "explanation": "IMAP (Internet Message Access Protocol) lets you search, download, and delete mail on remote mail boxes."
            },
            {
                "question": "Why is an 'App Password' usually required instead of your regular email password?",
                "type": "multiple-choice",
                "options": [
                    "Regular passwords don't work with Python.",
                    "App Passwords provide narrow credentials for your script, keeping your primary password secure.",
                    "App Passwords are shorter.",
                    "None of these."
                ],
                "answer": "App Passwords provide narrow credentials for your script, keeping your primary password secure.",
                "explanation": "Modern email providers require App Passwords for third-party scripts to avoid exposing the user's master password."
            },
            {
                "question": "What API service is highlighted in the book for sending SMS text messages?",
                "type": "multiple-choice",
                "options": ["Google Sheets", "Twilio", "IMAPClient", "SMTP"],
                "answer": "Twilio",
                "explanation": "Twilio is a cloud communications service that provides a clean REST API wrapper to send texts."
            },
            {
                "question": "To start encryption on an SMTP connection, you call the method: smtp_obj.____()",
                "type": "fill-blank",
                "answer": "starttls",
                "explanation": "starttls() upgrades the connection to secure TLS (Transport Layer Security) encryption."
            },
            {
                "question": "Debug this code attempting to send email:\nimport smtplib\nsmtp = smtplib.SMTP('smtp.example.com', 587)\nsmtp.login('user', 'pass')\nsmtp.sendmail('from@eg.com', 'to@eg.com', 'Subject: Test\\n\\nHello')",
                "type": "debug",
                "starter": "import smtplib\nsmtp = smtplib.SMTP('smtp.example.com', 587)\nsmtp.login('user', 'pass')\nsmtp.sendmail('from@eg.com', 'to@eg.com', 'Subject: Test\\n\\nHello')",
                "solution": "import smtplib\nsmtp = smtplib.SMTP('smtp.example.com', 587)\nsmtp.starttls() # Encrypt first\nsmtp.login('user', 'pass')\nsmtp.sendmail('from@eg.com', 'to@eg.com', 'Subject: Test\\n\\nHello')",
                "explanation": "Modern SMTP servers require encryption. Calling starttls() before attempting login is necessary to ensure safety and bypass login rejects."
            }
        ],
        "playground_starter": "# Simulated notification logger\nprint('Configuring simulated SMTP gateway...')\nprint('Email draft: Hello from ABSTutor!')\nprint('Transmission Status: Sim-Sent')",
        "exercises": [
            {
                "title": "Email Formatter Mock",
                "prompt": "Write a function format_email(to_addr, subject, body) that returns a raw SMTP email string starting with 'To: {to_addr}\\nSubject: {subject}\\n\\n{body}'.",
                "starter_code": "def format_email(to_addr, subject, body):\n    # Return raw formatted email text\n    pass",
                "solution_code": "def format_email(to_addr, subject, body):\n    return f'To: {to_addr}\\nSubject: {subject}\\n\\n{body}'",
                "hint": "Use f-strings to format the variables into the requested raw text structure.",
                "test_cases": "assert format_email('a@b.com', 'Hi', 'Hello') == 'To: a@b.com\\nSubject: Hi\\n\\nHello'"
            }
        ],
        "flashcards": [
            {"term": "SMTP", "definition": "Simple Mail Transfer Protocol, standard for outgoing email transmission."},
            {"term": "IMAP", "definition": "Internet Message Access Protocol, standard for incoming email retrieval."},
            {"term": "TLS", "definition": "Transport Layer Security, cryptographic protocol ensuring communication privacy."},
            {"term": "Twilio", "definition": "A cloud communication developer platform utilized for automating phone call and SMS tasks."}
        ]
    },
    "chapter21": {
        "title": "Chapter 21: Graphs and Manipulating Images",
        "book_url": "https://automatetheboringstuff.com/3e/chapter21/",
        "time_est": "40 mins",
        "objectives": [
            "Understand color models like RGBA (Red, Green, Blue, Alpha).",
            "Open, crop, resize, paste, and save images with Pillow.",
            "Draw shapes and lines on images using ImageDraw.",
            "Plot custom bar and line charts using matplotlib."
        ],
        "concepts": [
            {
                "title": "RGBA Color Model",
                "explanation": "Pixels contain color values. In RGBA, Red, Green, and Blue range from 0 to 255. Alpha (transparency) also ranges from 0 (invisible) to 255 (solid).",
                "code_example": "# Color tuple examples:\n# red = (255, 0, 0, 255)\n# transparent_blue = (0, 0, 255, 128)"
            },
            {
                "title": "Pillow Image Manipulation",
                "explanation": "Use `PIL.Image` to manipulate picture files. Cropping takes a 4-integer tuple defining a boundary box `(left, top, right, bottom)`.",
                "code_example": "# from PIL import Image\n# img = Image.open('zophie.png')\n# cropped = img.crop((10, 10, 50, 50))\n# img.resize((100, 100))"
            }
        ],
        "quiz": [
            {
                "question": "What is the RGBA value for solid green?",
                "type": "multiple-choice",
                "options": [
                    "(255, 0, 0, 255)",
                    "(0, 255, 0, 255)",
                    "(0, 0, 255, 255)",
                    "(0, 255, 0, 0)"
                ],
                "answer": "(0, 255, 0, 255)",
                "explanation": "RGBA parameters stand for Red (0), Green (255), Blue (0), and Alpha (255 for full opacity)."
            },
            {
                "question": "What library is used in Python for image processing?",
                "type": "multiple-choice",
                "options": ["Pillow (PIL)", "ImagePy", "PyCrop", "Matplotlib"],
                "answer": "Pillow (PIL)",
                "explanation": "Pillow is the active, community-maintained fork of the original PIL (Python Imaging Library)."
            },
            {
                "question": "What coordinate format does Pillow use for cropping images?",
                "type": "multiple-choice",
                "options": [
                    "A single coordinate point",
                    "A 4-integer tuple (left, top, right, bottom)",
                    "A dictionary of coordinates",
                    "A 2-integer tuple (width, height)"
                ],
                "answer": "A 4-integer tuple (left, top, right, bottom)",
                "explanation": "Pillow crop uses a tuple bounding box detailing coordinates from the top-left corner origin."
            },
            {
                "question": "What module inside Pillow is used to draw text, lines, and shapes?",
                "type": "multiple-choice",
                "options": ["ImageDraw", "ImageEdit", "ImageFont", "ImageShape"],
                "answer": "ImageDraw",
                "explanation": "The ImageDraw module provides 2D drawing capabilities (lines, circles, text overlay) on existing Pillow Image instances."
            },
            {
                "question": "To change the dimensions of an image to a new size, you call the method: img.____((width, height))",
                "type": "fill-blank",
                "answer": "resize",
                "explanation": "resize() returns a scaled copy of the original image using a size tuple."
            },
            {
                "question": "Debug this code attempting to open an image:\nimport Image\nim = Image.open('zophie.png')",
                "type": "debug",
                "starter": "import Image\nim = Image.open('zophie.png')",
                "solution": "from PIL import Image\nim = Image.open('zophie.png')",
                "explanation": "Pillow packages classes under the top-level 'PIL' module, meaning you import Image via 'from PIL import Image'."
            }
        ],
        "playground_starter": "# Simulated canvas matrix\ncanvas = [['white' for _ in range(3)] for _ in range(3)]\ncanvas[1][1] = 'red' # draw red pixel in center\nprint('Simulated Canvas Pixels:')\nfor row in canvas:\n    print(row)",
        "exercises": [
            {
                "title": "RGBA Checker",
                "prompt": "Create a function is_transparent(rgba_tuple) that returns True if the Alpha value (last element of a 4-element tuple) is less than 255, and False otherwise.",
                "starter_code": "def is_transparent(rgba_tuple):\n    # Evaluate transparency\n    pass",
                "solution_code": "def is_transparent(rgba_tuple):\n    return rgba_tuple[3] < 255",
                "hint": "Access index 3 of rgba_tuple and compare it to 255.",
                "test_cases": "assert is_transparent((255, 0, 0, 100)) == True and is_transparent((0, 0, 0, 255)) == False"
            }
        ],
        "flashcards": [
            {"term": "RGBA", "definition": "Red, Green, Blue, Alpha - color model representing screen pixels."},
            {"term": "Alpha Channel", "definition": "The opacity transparency factor ranging from 0 (invisible) to 255 (solid)."},
            {"term": "Bounding Box", "definition": "A 4-integer coordinate tuple (left, top, right, bottom) enclosing a selected area."},
            {"term": "Pillow", "definition": "The standard image manipulation package in Python (forked from PIL)."}
        ]
    },
    "chapter22": {
        "title": "Chapter 22: Recognizing Text in Images",
        "book_url": "https://automatetheboringstuff.com/3e/chapter22/",
        "time_est": "35 mins",
        "objectives": [
            "Explain OCR (Optical Character Recognition) principles.",
            "Install and configure Tesseract OCR engines.",
            "Extract text from image files using pytesseract.",
            "Preprocess images (greyscale, thresholding) to improve OCR accuracy."
        ],
        "concepts": [
            {
                "title": "What is OCR?",
                "explanation": "OCR allows computers to analyze images of printed text and convert them into editable strings. Highly useful for scanning documents and receipts.",
                "code_example": "# import pytesseract\n# from PIL import Image\n# text = pytesseract.image_to_string(Image.open('scanned_page.png'))"
            },
            {
                "title": "Improving OCR Accuracy",
                "explanation": "Clean inputs work best. By using Pillow to convert images to greyscale, increase contrast, or crop background noise, you improve Tesseract's parsing accuracy.",
                "code_example": "# img = img.convert('L') # Convert to greyscale"
            }
        ],
        "quiz": [
            {
                "question": "What does OCR stand for?",
                "type": "multiple-choice",
                "options": [
                    "Open Code Reader",
                    "Optical Character Recognition",
                    "Output Character Rotation",
                    "Option Control Register"
                ],
                "answer": "Optical Character Recognition",
                "explanation": "OCR refers to technology that translates written or printed characters inside images into digital text."
            },
            {
                "question": "What external engine engine must be installed on your computer for pytesseract to work?",
                "type": "multiple-choice",
                "options": ["Tesseract OCR", "TensorFlow", "OpenCV", "Ghostscript"],
                "answer": "Tesseract OCR",
                "explanation": "Pytesseract is simply a Python wrapper. The actual processing is handled by Tesseract, an open-source OCR engine."
            },
            {
                "question": "Which of these changes is most likely to improve OCR accuracy on a noisy image?",
                "type": "multiple-choice",
                "options": [
                    "Making the image smaller",
                    "Converting the image to black-and-white (thresholding) to boost contrast",
                    "Compressing the image as a low-quality JPG",
                    "Adding colored borders"
                ],
                "answer": "Converting the image to black-and-white (thresholding) to boost contrast",
                "explanation": "High-contrast, clean black-and-white text shapes are easier for Tesseract to recognize than noisy colored backgrounds."
            },
            {
                "question": "What function in pytesseract parses an image file into strings?",
                "type": "multiple-choice",
                "options": ["image_to_string()", "read_text()", "image_to_text()", "ocr_parse()"],
                "answer": "image_to_string()",
                "explanation": "pytesseract.image_to_string(image_object) processes a Pillow Image and returns the recognized characters."
            },
            {
                "question": "To convert an image to greyscale in Pillow, you pass the mode string: ____",
                "type": "fill-blank",
                "answer": "'L'",
                "explanation": "img.convert('L') maps colors to a single luminance (greyscale) channel."
            },
            {
                "question": "Debug this code attempting to run OCR without PIL:\nimport pytesseract\ntext = pytesseract.image_to_string('text_image.png')",
                "type": "debug",
                "starter": "import pytesseract\ntext = pytesseract.image_to_string('text_image.png')",
                "solution": "import pytesseract\nfrom PIL import Image\ntext = pytesseract.image_to_string(Image.open('text_image.png'))",
                "explanation": "pytesseract.image_to_string expects a PIL Image object rather than a raw file path string."
            }
        ],
        "playground_starter": "# Simulated OCR engine parsing\nprint('Simulating Tesseract OCR engine initialize...')\nsimulated_receipt = 'ITEM: SPAM - $4.20\\nTAX: $0.30\\nTOTAL: $4.50'\nprint('OCR Output:\\n' + simulated_receipt)",
        "exercises": [
            {
                "title": "OCR String Cleaner",
                "prompt": "Write a function clean_ocr_text(ocr_raw) that strips out special symbols like '$', '@', and '#' from the text, returning only alphanumeric strings and spaces. Keep it simple.",
                "starter_code": "def clean_ocr_text(ocr_raw):\n    # Strip out $, @, #\n    pass",
                "solution_code": "def clean_ocr_text(ocr_raw):\n    for char in '$@#':\n        ocr_raw = ocr_raw.replace(char, '')\n    return ocr_raw",
                "hint": "Use string.replace() or a loop to remove specific characters.",
                "test_cases": "assert clean_ocr_text('SPAM $4.20') == 'SPAM 4.20'"
            }
        ],
        "flashcards": [
            {"term": "OCR", "definition": "Optical Character Recognition, digital conversion of images of text into machine-encoded text."},
            {"term": "Tesseract", "definition": "An open-source OCR engine maintained by Google, wrapped in Python via pytesseract."},
            {"term": "Greyscale", "definition": "An image representation where pixel colors are represented solely by light intensity (0-255)."},
            {"term": "Thresholding", "definition": "The process of splitting pixels into binary values (black and white) based on an intensity threshold."}
        ]
    },
    "chapter23": {
        "title": "Chapter 23: Keyboard and Mouse Control",
        "book_url": "https://automatetheboringstuff.com/3e/chapter23/",
        "time_est": "45 mins",
        "objectives": [
            "Utilize GUI automation principles safely (failsafes).",
            "Control mouse movements, clicks, and scrolls with pyautogui.",
            "Synthesize keyboard inputs using write() and press() commands.",
            "Locate GUI features on screens using screenshot-matching tools."
        ],
        "concepts": [
            {
                "title": "GUI Safety (Failsafe)",
                "explanation": "GUI automation scripts control mouse and keyboard, potentially taking over the screen. If a bug runs wild, you need a way to stop it. PyAutoGUI's failsafe triggers when you slam the mouse into the screen corners.",
                "code_example": "import pyautogui\npyautogui.FAILSAFE = True"
            },
            {
                "title": "Mouse & Key Actions",
                "explanation": "Use `pyautogui.moveTo(x, y, duration)` to glide the mouse. Use `pyautogui.write('text')` to simulate keyboard typing, and `pyautogui.press('enter')` for single keys.",
                "code_example": "# pyautogui.moveTo(100, 100, duration=0.25)\n# pyautogui.write('Hello World!')"
            }
        ],
        "quiz": [
            {
                "question": "What coordinate represents the top-left corner of the screen in PyAutoGUI?",
                "type": "multiple-choice",
                "options": ["(1, 1)", "(0, 0)", "(-1, -1)", "(1000, 1000)"],
                "answer": "(0, 0)",
                "explanation": "PyAutoGUI uses a standard cartesian grid where (0, 0) is the top-left screen pixel."
            },
            {
                "question": "What critical PyAutoGUI setting should always be set to True to prevent run-away automation scripts?",
                "type": "multiple-choice",
                "options": ["PAUSE", "FAILSAFE", "TIMEOUT", "INTERACTIVE"],
                "answer": "FAILSAFE",
                "explanation": "Failsafe aborts the script immediately if you move the mouse pointer to any of the four corners of the primary monitor."
            },
            {
                "question": "Which function types a string of text, simulating user keystrokes?",
                "type": "multiple-choice",
                "options": ["type()", "write()", "press()", "input()"],
                "answer": "write()",
                "explanation": "pyautogui.write() types characters in the string argument sequentially. pyautogui.press() triggers single special keys like 'enter' or 'esc'."
            },
            {
                "question": "How can PyAutoGUI locate an element (like a button) on screen automatically?",
                "type": "multiple-choice",
                "options": [
                    "By reading the application's source code",
                    "By matching a small target image against the screen pixels (locateOnScreen)",
                    "By asking the OS window manager",
                    "This is impossible in Python"
                ],
                "answer": "By matching a small target image against the screen pixels (locateOnScreen)",
                "explanation": "pyautogui.locateOnScreen('button.png') takes a screenshot and scans the screen pixel matrix for a matching image patch."
            },
            {
                "question": "To obtain the width and height of the screen, you call: pyautogui.____()",
                "type": "fill-blank",
                "answer": "size",
                "explanation": "pyautogui.size() returns a two-integer tuple containing the screen width and height in pixels."
            },
            {
                "question": "Debug this code attempting to click the mouse:\nimport pyautogui\npyautogui.moveTo(500, 500)\n# Wait, I want to click immediately\npyautogui.click(500, 500)",
                "type": "debug",
                "starter": "import pyautogui\npyautogui.moveTo(500, 500)\npyautogui.click(500, 500)",
                "solution": "import pyautogui\n# pyautogui.click() combines movement and click action automatically\npyautogui.click(x=500, y=500)",
                "explanation": "While calling moveTo followed by click works, pyautogui.click(x, y) executes both in one call for cleaner code."
            }
        ],
        "playground_starter": "# Simulated Mouse Position tracking\nimport sys\nprint('Displaying simulated resolution: 1920x1080')\nprint('Failsafe corner: (0, 0) - Active')",
        "exercises": [
            {
                "title": "Coordinate Guard",
                "prompt": "Write a function is_on_screen(x, y, width, height) that returns True if coordinate (x, y) lies within screen size dimensions (width, height), starting from 0, 0.",
                "starter_code": "def is_on_screen(x, y, width, height):\n    # Check coordinates\n    pass",
                "solution_code": "def is_on_screen(x, y, width, height):\n    return 0 <= x < width and 0 <= y < height",
                "hint": "Check if x is between 0 and width, and y is between 0 and height.",
                "test_cases": "assert is_on_screen(100, 200, 1920, 1080) == True and is_on_screen(-5, 0, 800, 600) == False"
            }
        ],
        "flashcards": [
            {"term": "Failsafe", "definition": "A safety feature terminating GUI automation when mouse pointer hits screen corners."},
            {"term": "PyAutoGUI", "definition": "A third-party mouse and keyboard automation library."},
            {"term": "Coordinate Origin", "definition": "The reference coordinate (0, 0) situated at the absolute top-left pixel of your monitor."},
            {"term": "Image Recognition", "definition": "Searching matching pixel matrices within screenshots using locateOnScreen."}
        ]
    },
    "chapter24": {
        "title": "Chapter 24: TTS and Speech Recognition",
        "book_url": "https://automatetheboringstuff.com/3e/chapter24/",
        "time_est": "35 mins",
        "objectives": [
            "Configure offline Text-to-Speech (TTS) engines using pyttsx3.",
            "Adjust speech rate, volume, and voice selection programmatically.",
            "Receive microphone audio inputs using the SpeechRecognition library.",
            "Process audio data and parse it into text strings."
        ],
        "concepts": [
            {
                "title": "Text to Speech (TTS)",
                "explanation": "TTS engines synthesize spoken audio from text. The `pyttsx3` library runs completely offline, using the operating system's built-in vocal systems.",
                "code_example": "# import pyttsx3\n# engine = pyttsx3.init()\n# engine.say('Auto is fun!')\n# engine.runAndWait()"
            },
            {
                "title": "Speech Recognition",
                "explanation": "Speech Recognition takes audio records from a microphone, isolates voice waves, and translates them to letters. It uses the `speech_recognition` module.",
                "code_example": "# import speech_recognition as sr\n# r = sr.Recognizer()\n# with sr.Microphone() as source:\n#     audio = r.listen(source)"
            }
        ],
        "quiz": [
            {
                "question": "What is pyttsx3?",
                "type": "multiple-choice",
                "options": [
                    "A speech recording file format",
                    "An offline text-to-speech conversion library that uses built-in OS voices",
                    "A regex text search tool",
                    "An audio compression module"
                ],
                "answer": "An offline text-to-speech conversion library that uses built-in OS voices",
                "explanation": "pyttsx3 works offline on Windows, Mac, and Linux, connecting directly to native speech synthesis APIs."
            },
            {
                "question": "Which pyttsx3 command queues a spoken phrase for synthesis?",
                "type": "multiple-choice",
                "options": ["speak()", "say()", "talk()", "write()"],
                "answer": "say()",
                "explanation": "engine.say('text') queues a phrase. You must call engine.runAndWait() next to actually play the audio."
            },
            {
                "question": "What is the function of engine.runAndWait() in pyttsx3?",
                "type": "multiple-choice",
                "options": [
                    "It delays execution for 10 seconds.",
                    "It blocks script execution and processes all queued say() commands.",
                    "It terminates the speech process.",
                    "It records microphone input."
                ],
                "answer": "It blocks script execution and processes all queued say() commands.",
                "explanation": "runAndWait() starts the speech synthesizer engine loop, rendering voice output and blocking code until it finishes speaking."
            },
            {
                "question": "Which class from the speech_recognition module is used to process voice recordings?",
                "type": "multiple-choice",
                "options": ["Recognizer", "Microphone", "Translator", "AudioStream"],
                "answer": "Recognizer",
                "explanation": "The sr.Recognizer class contains core methods (like recognize_google) to transcribe audio data into text."
            },
            {
                "term": "Volume setting",
                "question": "In pyttsx3, the volume property ranges from 0.0 to: ____",
                "type": "fill-blank",
                "answer": "1.0",
                "explanation": "The volume parameter takes floating point values between 0.0 (silent) and 1.0 (maximum volume)."
            },
            {
                "question": "Debug this code attempting to run speech recognition:\nimport speech_recognition as sr\nr = sr.Recognizer()\n# Audio must be recorded first\ntext = r.recognize_google(audio)",
                "type": "debug",
                "starter": "import speech_recognition as sr\nr = sr.Recognizer()\ntext = r.recognize_google(audio)",
                "solution": "import speech_recognition as sr\nr = sr.Recognizer()\n# with sr.Microphone() as source:\n#     audio = r.listen(source)\n# text = r.recognize_google(audio)",
                "explanation": "Before you call recognize_google(), you must record audio input from a microphone source using r.listen(source)."
            }
        ],
        "playground_starter": "# Simulated speech waveform output\nprint('Initializing PyTTSx3 Engine... [OK]')\nprint('Vocal Speech Rate: 200 words per minute')\nprint('Queued: \"Welcome to ABSTutor!\"')",
        "exercises": [
            {
                "title": "Speech Config Matcher",
                "prompt": "Create a function set_rate(rate_val) that asserts rate_val is between 50 and 300, then returns a dict config: {'rate': rate_val}.",
                "starter_code": "def set_rate(rate_val):\n    # Assert and return dict\n    pass",
                "solution_code": "def set_rate(rate_val):\n    assert 50 <= rate_val <= 300, 'Invalid rate'\n    return {'rate': rate_val}",
                "hint": "Use 'assert 50 <= rate_val <= 300' then return the requested config dictionary.",
                "test_cases": "assert set_rate(200)['rate'] == 200"
            }
        ],
        "flashcards": [
            {"term": "TTS", "definition": "Text to Speech, technology converting digital characters into vocalized audio tracks."},
            {"term": "pyttsx3", "definition": "An offline, cross-platform Python text-to-speech converter wrapper library."},
            {"term": "Recognizer", "definition": "The speech_recognition class containing logic to parse and translate voice signals."},
            {"term": "runAndWait", "definition": "Vocal processing call execution blocks until speech outputs complete."}
        ]
    },
    "appendixA": {
        "title": "Appendix A: Common Error Messages",
        "book_url": "https://automatetheboringstuff.com/3e/appendixa/",
        "time_est": "20 mins",
        "objectives": [
            "Learn to read and trace Python exception trackbacks.",
            "Diagnose SyntaxError and IndentationError.",
            "Fix runtime crashes: NameError, TypeError, and ValueError.",
            "Handle structural exceptions: FileNotFoundError, KeyError, IndexError."
        ],
        "concepts": [
            {
                "title": "Reading Tracebacks",
                "explanation": "A traceback lists the call sequence leading up to an unhandled crash. Always check the last line for the error type and explanation, and the line number above it to pinpoint the location of the error.",
                "code_example": "# Example: print(spam) raises 'NameError: name \\'spam\\' is not defined'"
            },
            {
                "title": "Crash Fixes",
                "explanation": "1. `IndexError`: List index doesn't exist. Check length first.\n2. `FileNotFoundError`: Incorrect file path or missing file.",
                "code_example": "spam = ['cat']\n# print(spam[5]) # raises IndexError"
            }
        ],
        "quiz": [
            {
                "question": "What is a Traceback?",
                "type": "multiple-choice",
                "options": [
                    "A tool that reverses code changes",
                    "A report showing the line sequence that caused an unhandled exception",
                    "A search engine query",
                    "A background logging feature"
                ],
                "answer": "A report showing the line sequence that caused an unhandled exception",
                "explanation": "A traceback records the execution steps leading to a crash, pinpointing the error file and line number."
            },
            {
                "question": "Which error is raised if you divide any number by zero?",
                "type": "multiple-choice",
                "options": ["MathError", "ZeroDivisionError", "ValueError", "ArithmeticError"],
                "answer": "ZeroDivisionError",
                "explanation": "Python intercepts division by zero and raises a ZeroDivisionError."
            },
            {
                "question": "What is the cause of a FileNotFoundError?",
                "type": "multiple-choice",
                "options": [
                    "The hard drive is full.",
                    "The file path is incorrect or the target file does not exist at that location.",
                    "Python has run out of memory.",
                    "The file is encrypted."
                ],
                "answer": "The file path is incorrect or the target file does not exist at that location.",
                "explanation": "This error occurs when attempting to read a file that is not present at the specified path."
            },
            {
                "question": "Which error is raised if you request an item from index 5 on a list containing 3 items?",
                "type": "multiple-choice",
                "options": ["KeyError", "IndexError", "ValueError", "ListError"],
                "answer": "IndexError",
                "explanation": "Accessing indices outside of the range of a list's length raises an IndexError."
            },
            {
                "question": "What error is raised if you try to convert the text string 'hello' into an integer: int('hello')? (Hint: ____Error)",
                "type": "fill-blank",
                "answer": "ValueError",
                "explanation": "int() raises a ValueError because 'hello' is not a valid representation of a base-10 number."
            },
            {
                "question": "Debug this code causing a TypeError:\nage = 10\nprint('I am ' + age + ' years old.')",
                "type": "debug",
                "starter": "age = 10\nprint('I am ' + age + ' years old.')",
                "solution": "age = 10\nprint('I am ' + str(age) + ' years old.')",
                "explanation": "You cannot concatenate a string with an integer directly. Wrap 'age' inside the str() function."
            }
        ],
        "playground_starter": "# Intentionally test an error by uncommenting one line below:\n# my_list = [1, 2]\n# print(my_list[5]) # IndexError",
        "exercises": [
            {
                "title": "Error Handler Mock",
                "prompt": "Write a function safe_convert_int(val) that attempts to convert val to an integer using int(val). If a ValueError is raised, catch it and return the default value 0.",
                "starter_code": "def safe_convert_int(val):\n    # Try to convert val, handle ValueError\n    pass",
                "solution_code": "def safe_convert_int(val):\n    try:\n        return int(val)\n    except ValueError:\n        return 0",
                "hint": "Wrap int(val) in a try block. Add 'except ValueError:' and return 0.",
                "test_cases": "assert safe_convert_int('12') == 12 and safe_convert_int('xyz') == 0"
            }
        ],
        "flashcards": [
            {"term": "SyntaxError", "definition": "An error indicating a grammar violation in Python's parsing rules."},
            {"term": "NameError", "definition": "An error raised when referencing an undefined variable or function name."},
            {"term": "IndexError", "definition": "An error raised when attempting to access a list position outside its length bounds."},
            {"term": "Traceback", "definition": "A visual report of the active code execution call stack that caused an exception."}
        ]
    },
    "appendixB": {
        "title": "Appendix B: Running Programs",
        "book_url": "https://automatetheboringstuff.com/3e/appendixb/",
        "time_est": "25 mins",
        "objectives": [
            "Open the Command Prompt on Windows, or Terminal on macOS/Linux.",
            "Run Python scripts from the system command line.",
            "Configure shebang lines on macOS/Linux.",
            "Understand and edit the PATH environment variable to run scripts from anywhere."
        ],
        "concepts": [
            {
                "title": "Running scripts from Terminal",
                "explanation": "To run a Python file, open the terminal, navigate to the folder containing your script, and execute the command `python script_name.py`.",
                "code_example": "# Command syntax example:\n# python my_script.py"
            },
            {
                "title": "PATH Variable",
                "explanation": "The PATH variable is a list of directory paths that the operating system checks when executing command names. Adding your script directory to PATH lets you call scripts from any folder.",
                "code_example": "# Adding scripts to PATH makes command line execution fast and easy."
            }
        ],
        "quiz": [
            {
                "question": "What is the command terminal called in Windows?",
                "type": "multiple-choice",
                "options": ["Terminal", "Command Prompt", "Shell", "PowerShell"],
                "answer": "Command Prompt",
                "explanation": "Windows uses Command Prompt (cmd.exe) and PowerShell as standard terminal interfaces."
            },
            {
                "question": "How do you run a python script named 'hello.py' from terminal?",
                "type": "multiple-choice",
                "options": ["run hello.py", "python hello.py", "start hello.py", "execute hello.py"],
                "answer": "python hello.py",
                "explanation": "The 'python' command invokes the interpreter, passing the script name as an execution target argument."
            },
            {
                "question": "What is the purpose of the PATH environment variable?",
                "type": "multiple-choice",
                "options": [
                    "It holds folder paths that the OS searches for matching executable commands.",
                    "It calculates relative file paths.",
                    "It stores the website URL paths.",
                    "It tracks memory paths."
                ],
                "answer": "It holds folder paths that the OS searches for matching executable commands.",
                "explanation": "When you type a command name, the OS checks each folder in the PATH variable. If it finds the executable file, it runs it."
            },
            {
                "question": "What shebang line is commonly used to find the Python interpreter on macOS/Linux?",
                "type": "multiple-choice",
                "options": [
                    "#!/usr/bin/env python3",
                    "#python3",
                    "//usr/bin/python",
                    "#!/run/python"
                ],
                "answer": "#!/usr/bin/env python3",
                "explanation": "#!/usr/bin/env python3 searches the system environment for the active Python 3 executable installation."
            },
            {
                "question": "To navigate to another directory in command line, you use the command: ____",
                "type": "fill-blank",
                "answer": "cd",
                "explanation": "cd (change directory) changes the command line shell's active folder path."
            },
            {
                "question": "Debug this terminal command to print Python's version number:\npython version",
                "type": "debug",
                "starter": "python version",
                "solution": "python --version",
                "explanation": "To check version numbers on command tools, use flags like '--version' or '-V' instead of plain text argument options."
            }
        ],
        "playground_starter": "print('Python executable running in:', __file__)",
        "exercises": [
            {
                "title": "Command Mock",
                "prompt": "Create a function is_valid_command(command_str) that returns True if the command is 'python' or starts with 'python ', and False otherwise.",
                "starter_code": "def is_valid_command(command_str):\n    # Check command name\n    pass",
                "solution_code": "def is_valid_command(command_str):\n    return command_str == 'python' or command_str.startswith('python ')",
                "hint": "Check command_str == 'python' or command_str.startswith('python ').",
                "test_cases": "assert is_valid_command('python main.py') == True and is_valid_command('run main.py') == False"
            }
        ],
        "flashcards": [
            {"term": "Terminal", "definition": "A text-based keyboard interface for issuing system command lines to the OS."},
            {"term": "cd command", "definition": "Change Directory, terminal command that shifts operating directories in shell contexts."},
            {"term": "PATH", "definition": "An OS environmental variable registering directory lists searched for execution commands."},
            {"term": "Shebang", "definition": "A script header line directing shell scripts to load specific interpreters."}
        ]
    }
}
