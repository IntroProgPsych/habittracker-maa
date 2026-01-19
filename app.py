#import all the modules you need, below this line

#write any functions you need, below this line
def interpret_score(score) :
    if score >= 12 :
        return "high"
    elif score >= 6 :
        return "moderate"
    else:
        return "low"
def ask_question(text):
    while True:
        try:
            answer = int(input(text + " "))
            if answer < 0 or answer > 7:
                print (" Please enter a number between 0 and 7: ")
            else:
                return answer 
        except ValueError: 
            print("Please enter a valid number!") 
#use the main() function for your program, define all other functions above main
#use print statements such as this one, to mark important points in the application, to help you with debugging
def main (): 
print("Starting application...")
print("Habit tracker\n")

    questions = [
        {"text": "How many days a week do you go to bed at the same time?", "habit": "sleep"} ,
        {"text":"How many days a week do you sleep at least 7 hours per night", "habit": "sleep"} ,
        {"text":"How many days a week do you avoid screens before bed?", "habit": "sleep"} ,

        {"text":"How many days a week do you exercise?", "habit": "exercise"} ,
        {"text":"How many days a week do you walk of move a lot?", "habit": "exercise"} ,
        {"text":"How many days a week do you strech?", "habit": "exercise"} ,

        {"text":"How many days a week do you eat health meals?", "habit": "eating"} ,
        {"text":"How many days a week do you eat fruits or vegetables?", "habit": "eating"} ,
        {"text":"How many days a week do you drink enough water?", "habit": "eating"} ,

        {"text":"How many days a week do you relax or meditate ?", "habit": "mindfulness"} ,
        {"text":"How many days a week do you take breaks?", "habit": "mindfulness"} ,
        {"text":"How many days a week do you feel calm?", "habit": "mindfulness"} ,

        {"text":"How many days a week do you spend time with others?", "habit": "social"} ,
        {"text":"How many days a week do you talk to friends or family?", "habit": "social"} ,
        {"text":"How many days a week do you feel supported?", "habit": "social"} ,

    ]
    scores = {
    "sleep": 0,
    "exercise":0,
    "eating": 0,
    "mindfulness": 0,
    "social": 0 
    }

    for q in questions:
        value= ask_question(q["text"])
        scores[q["habit"]] += value

    print("\nResults:")
    for habit in scores:
        score = scores[habit]
        level = interpret_score(score)
        print(habit + " Score", score, "->", level)
        
    
#please do not change the lines below, they are needed for your tests to work properly
#write all your code in the current file, and all your tests in the tests.py file
    main()
