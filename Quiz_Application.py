class QuizApplication:

    def __init__(self):

        self.questionsListMeduim = [
    {
        "question": "What is the capital of India?",
        "options": [
            "Mumbai",
            "Delhi",
            "Chennai",
            "Kolkata"
        ],
        "answer": 2
    },

    {
        "question": "What is 10 + 20?",
        "options": [
            "10",
            "20",
            "30",
            "40"
        ],
        "answer": 3
    },

    {
        "question": "Who developed Python?",
        "options": [
            "Dennis Ritchie",
            "James Gosling",
            "Guido van Rossum",
            "Bjarne Stroustrup"
        ],
        "answer": 3
    }
]
        self.questionsListEasy = [
    {
        "question": '''What will "print('Hello' + 'World')" print?''',
        "options": [
            "Hello World",
            "HelloWorld ",
            "Error",
            "Hello+World"
        ],
        "answer": 2
    },

    {
        "question": "Which of the following data types is mutable in Python?",
        "options": [
            "int",
            "float",
            "tuple",
            "list"
        ],
        "answer": 4
    },

    {
        "question": "Which of the following is the correct way to create a variable in Python?",
        "options": [
            " variable x = 5",
            "x = 5",
            "int x = 5",
            "create x and assign 5 to it"
        ],
        "answer": 2
    }
]
        self.questionsListHard = [
    {
        "question": " What is the output of print(3 * 'abc')?",
        "options": [
            "3abc",
            "3 * abc",
            "abcabcabc",
            "Cannot multiply int with str"
        ],
        "answer": 3
    },

    {
        "question": "Which keyword is used to define an anonymous function in Python?",
        "options": [
            "lambda",
            "enumurate",
            "walrus function",
            "map"
        ],
        "answer": 1
    },

    {
        "question": "What does the __init__ method represent in a Python class?",
        "options": [
            "decorator",
            "static method",
            "constructor",
            "getter / setter"
        ],
        "answer": 3
    }
]
        
        self.difficulty = 2

        self.whichQuestionList = self.questionsListMeduim

        self.previousScoresList = []
        self.action = None

        while self.action != 13:

            self.showMenu()

            if self.action == 1:

                self.startQuiz()

            elif self.action == 2:

                self.viewPreviousScores()

            elif self.action == 3:

                self.addQuestion()

            elif self.action == 4:

                self.displayAllQuestions()

            elif self.action == 5:

                self.deleteQuestion()
            
            elif self.action == 6:

                self.shuffleQuestions()

            elif self.action == 7:

                self.difficultyLevels()

            elif self.action == 8:

                self.timerMode()

            elif self.action == 9:

                self.highestScore()

            elif self.action == 10:

                self.quizStatistics()

            elif self.action == 11:

                self.saveToFile()

            elif self.action == 12:

                self.loadFromFile()

            elif self.action == 13:

                self.terminate()


    def showMenu(self):

        print('''
            ========== Quiz Application ==========
              
            1. Start Quiz
            2. View Previous Scores
            3. Add Question
            4. Display All Questions
            5. Delete Question
            6. Shuffle Questions
            7. Difficulty Levels
            8. Timer Mode
            9. Highest Score
            10. Quiz Statistics
            11. Save Scores to File
            12. Load Scores from File
            13. Exit
              
            ======================================
              ''')

        choice = input("Enter the choice : ").strip()

        if not choice:

            print("---> Please select any option.")
            return
        
        try:

            self.action = int(choice)

            if self.action < 1 or self.action > 13:

                print("---> Invalid Option Selected, Option must be between 1 and 13.")
                return

        except ValueError:

            print("---> Invalid Choice.") 
            self.action = None

    def startQuiz(self):

        print('''
            ---> Quiz starts with default questions.
              ''')
        
        questionNumber = 1

        score = 0
        total = len(self.whichQuestionList)

        name = input("Enter the player name : ").strip()

        if not name:

            print("---> Please enter a name first.")
            return

        for ques in self.whichQuestionList:

            print(f'''
                Question {questionNumber} :
                {ques["question"]}

                1. {ques["options"][0]}
                2. {ques["options"][1]}
                3. {ques["options"][2]}
                4. {ques["options"][3]}

                  ''')
            
            inputAnswer = input("Enter your Answer : ").strip()
            

            if not inputAnswer:

                print("---> Please select an answer.")
                return

            try:

                answer = int(inputAnswer)

                if answer < 1 or answer > 4:

                    print("---> Answer option must be between 1 and 4.")
                    return

            except ValueError:

                print("---> Invalid Option choosed.")
                return

            questionNumber += 1

            if answer == ques["answer"]:

                score += 1
                print("Correct!")
                
            else:

                print(f'''
                    Wrong!
                    Correct Answer : {ques["options"][ques["answer"] - 1]}
                      ''')

        print(f'''
            Quiz Finished
              
            Correct Answers : {score}
            Wrong Answers   : {total - score}
            Score           : {score}/{total}
            Percentage      : {round((score / total) * 100 , 2)}%
              ''')
        
        print(f'''
            ========== Final Report ==========

            Player Name      : {name}
            Questions Asked  : {total}
            Correct Answers  : {score}
            Wrong Answers    : {total - score}
            Percentage       : {round((score / total) * 100 , 2)}%
            Result           : {"Pass" if round((score / total) * 100 , 2) >= 50 else "Fail"}

            ==================================
              ''')
        
        temp = {}

        temp.update({"name" : name})
        temp.update({"score" : score})
        temp.update({"total" : total})
        temp.update({"percentage" : round((score / total) * 100 , 2)})

        self.previousScoresList.append(temp)

    def viewPreviousScores(self):

        if not self.previousScoresList:

            print("---> No previous Score history found, Play the game to create Score.")
            return
        
        attemptCount = 1

        print('''
            ------ Previous Scores ------
              
              ''')
        
        for attempt in self.previousScoresList:

            print(f'''
                Attempt {attemptCount} : {attempt["score"]}/{attempt["total"]}
                  ''')
            
            attemptCount += 1

        print('''
            -----------------------------
              ''')
        
    def addQuestion(self):

        question = input("Enter Question : ").strip()

        if not question:

            print("---> Please give a question to add.")
            return
        
        if question[-1] != "?":

            question += "?"

        opt1 = input("Option 1 : ").strip()

        if not opt1:

            print("---> No option was given.")
            return
        
        opt2 = input("Option 2 : ").strip()

        if not opt2:

            print("---> No option was given.")
            return
        
        opt3 = input("Option 3 : ").strip()

        if not opt3:

            print("---> No option was given.")
            return
        
        opt4 = input("Option 4 : ").strip()

        if not opt4:

            print("---> No option was given.")
            return
        
        correctOpt = input("Enter Correct Option Number : ").strip()

        if not correctOpt:

            print("---> Enter a correct option number.")
            return
        
        if not correctOpt.isnumeric() or not (1 <= int(correctOpt) <= 4):

            print("Option is not Valid.")
            return
        
        print("---> Question added successfully.")

        temp = {
            "question" : question,
            "options" : [
                opt1,
                opt2,
                opt3,
                opt4
            ],
            "answer" : int(correctOpt)
        }

        self.whichQuestionList.append(temp)

    def displayAllQuestions(self):

        questionNumber = 1

        for ques in self.whichQuestionList:

            print(f'''
                Question {questionNumber}:
                {ques["question"]}
                  ''')
            
            questionNumber += 1
    
    def deleteQuestion(self):

        questionNumber = input("Enter the question number : ").strip()

        if not questionNumber:

            print("---> Please enter the question number first.")
            return
        
        if not questionNumber.isnumeric() or not (0 < int(questionNumber) <= len(self.whichQuestionList)):

            print("---> Invalid question Number entered.")
            return
        
        print("---> Question deleted successfully.")

        questionNumber = int(questionNumber)
        
        self.whichQuestionList.pop(questionNumber - 1)

    
    def shuffleQuestions(self):

        import random

        random.shuffle(self.whichQuestionList)

        print("---> Questions has been shuffled successfully.")

    def difficultyLevels(self):

        print('''
            Difficulty Levels
            1. Easy Quiz
            2. Medium Quiz ( Default Difficulty )
            3. Hard Quiz 
              ''')
        
        choice = input("Enter difficulty number : ").strip()

        if not choice:

            print("---> Please enter a difficulty level first.")
            return 
        
        if not choice.isnumeric():

            print("---> Invalid option.")
            return 
        
        self.difficulty = int(choice)

        if 1 <= self.difficulty <= 3:

            if self.difficulty == 1:

                diff = "Easy"
                self.whichQuestionList = self.questionsListEasy

            elif self.difficulty == 2:

                diff = "Meduim"
                self.whichQuestionList = self.questionsListMeduim

            else:

                diff = "Hard"
                self.whichQuestionList = self.questionsListHard
        
            print(f'''
                Difficulty set to {diff}
                All Options has been updated to new difficulty.
                  ''')
        
        else:

            print("---> Selection must be from 1 to 3.")
        
            self.difficulty = 2
            self.whichQuestionList = self.questionsListMeduim
        

    def timerMode(self):

        import time

        if not self.whichQuestionList:
            print("---> No questions available.")
            return

        name = input("Enter Player Name : ").strip()

        if not name:
            print("---> Please enter a name first.")
            return

        print("---> Quiz Starting in Timer Mode (10 seconds per question).")

        score = 0
        total = len(self.whichQuestionList)
        questionNumber = 1

        for ques in self.whichQuestionList:

            print(f'''
                Question {questionNumber}
                {ques["question"]}

                1. {ques["options"][0]}
                2. {ques["options"][1]}
                3. {ques["options"][2]}
                4. {ques["options"][3]}
                    ''')

            start = time.time()

            inputAnswer = input("Enter your Answer : ").strip()

            end = time.time()
            timeTaken = round(end - start, 2)

            print(f"You took {timeTaken} seconds.")

            if timeTaken > 10:
                print(f'''
                    Time's Up!
                    Correct Answer : {ques["options"][ques["answer"] - 1]}
                        ''')

                questionNumber += 1
                continue

            if not inputAnswer:
                print("---> No answer selected.")
                questionNumber += 1
                continue

            if not inputAnswer.isnumeric():
                print("---> Invalid Option.")
                questionNumber += 1
                continue

            answer = int(inputAnswer)

            if answer < 1 or answer > 4:
                print("---> Answer must be between 1 and 4.")
                questionNumber += 1
                continue

            if answer == ques["answer"]:
                score += 1
                print("Correct!")
            else:
                print(f'''
                    Wrong!
                    Correct Answer : {ques["options"][ques["answer"] - 1]}
                    ''')

            questionNumber += 1

        percentage = round((score / total) * 100, 2)

        print(f'''
            ========== Final Report ==========

            Player Name      : {name}
            Questions Asked  : {total}
            Correct Answers  : {score}
            Wrong Answers    : {total - score}
            Percentage       : {percentage}%
            Result           : {"Pass" if percentage >= 50 else "Fail"}

            ==================================
                ''')

        temp = {
            "name": name,
            "score": score,
            "total": total,
            "percentage": percentage
        }

        self.previousScoresList.append(temp)

    def highestScore(self):

        if not self.previousScoresList:

            print("---> No previous scores had been saved.")
            return
        
        topScorer = None
        maximumPercentage = float('-inf')

        for score in self.previousScoresList:

            if score["percentage"] > maximumPercentage:

                maximumPercentage = score["percentage"]
                topScorer = score
        
        print(f'''
            Highest Scorer
              
            Player      : {topScorer["name"]}
            Score       : {topScorer["score"]}/{topScorer["total"]}
            Percentage  : {topScorer["percentage"]}%
              ''')
    
    def quizStatistics(self):

        if not self.previousScoresList:

            print("---> No previous scores had been saved.")
            return
        
        topScore = float('-inf')
        leastScore = float('inf')

        totalscore = 0

        for scores in self.previousScoresList:

            totalscore += scores["score"]

            if scores["score"] > topScore:

                topScore = scores["score"]
            
            if scores["score"] < leastScore:

                leastScore = scores["score"]

        print(f'''
            Total Attempts      : {len(self.previousScoresList)}  
            Highest Score       : {topScore}/{len(self.whichQuestionList)}
            Lowest Score        : {leastScore}/{len(self.whichQuestionList)}
            Average Score       : {round(totalscore / len(self.previousScoresList) , 2)}/{len(self.whichQuestionList)}
              
              ''')

    def saveToFile(self):

        if not self.previousScoresList:

            print("---> No previous Scores has been saved yet..")
            return
        
        with open("QuizFile.txt" , "w") as file:

            for score in self.previousScoresList:

                file.write(
                    f'{score["name"]}|{score["score"]}|{score["total"]}|{score["percentage"]}\n'
                )

        print("---> All the Quiz Scores has been saved successfully.!")

    def loadFromFile(self):
        
        with open("QuizFile.txt" , "r") as file:

            data = file.readlines()

            if not data:

                print("---> No records has been saved yet.")
                return
            
            self.previousScoresList = []

            for line in data:

                line = line.strip()

                parts = line.split("|")

                temp = {}

                temp = {
                    "name" : parts[0],
                    "score" : int(parts[1]),
                    "total" : int(parts[2]),
                    "percentage" : float(parts[3])
                }

                self.previousScoresList.append(temp)

            print("---> All the records has been loaded successfully.")

    def terminate(self):

        print("---> Program terminated successfully.")

quiz = QuizApplication()
