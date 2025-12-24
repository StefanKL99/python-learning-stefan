# Trivia Game

# list of quesitons
# store the answers
# randomly pick questions
# ask the questions
# see if they are correct
# keep track of score
# tell user their score

import random

questions = {
    "What is the keywor to define a function in Python?": "def",
    "Which dta type is used to store True or False values?": "boolean",
    "What is the connect file extensiom for Python files?": ".py",
    "Which symbol is used to comment in Python?": "#",
    "What function is used to get input from the user?": "input",
    "How do you start a for loop in Python?": "for",
    "What is the output of 2 ** 3 in Python?": "8",
    "What keyword is used to import a module in Python?": "import",
    "What does the len() function return?": "length", 
    "What is the reuslt of 10 // 3 in Python?": "3",
} # thi is called a Dictionary: "key" : "value",


def python_trivia_game():
    questions_list = list(questions.keys()) # keys or values are all the questions in the dictionary above.
    total_questions = 5 # variable - the number of questions I want to select
    score = 0 # variable - set to 0 for now

    selected_questions = random.sample(questions_list, total_questions) # sample can take a list and select k values unique from that list 
    print(selected_questions)

python_trivia_game()