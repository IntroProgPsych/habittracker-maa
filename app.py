questions = [
    {"text": "How many days a week do you go to bed at the same time?", "habit": "sleep"} ,
    {"text":"How many days a week do you sleep at least 7 hours per night", "habit": "sleep"} ,
    {"text":"How many days a week do you avoid screens before bed?", "habit": "sleep"} ,

    {"text":"How many days a week do you exercise?", "habit": "exercise"} ,
    {"text":"How many days a week do you walk of move a lot?", "habit": "exercise"} ,
    {"text":"How many days a week do you stretch?", "habit": "exercise"} ,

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
                print ("Please enter a number between 0 and 7: ")
            else:
                return answer 
        except ValueError: 
            print("Please enter a valid number!")

def main():
    print("Starting application...")

    scores = {
    "sleep": 0,
    "exercise":0,
    "eating": 0,
    "mindfulness": 0,
    "social": 0
    }

    for question in questions:
        value = ask_question(question["text"])
        scores[question["habit"]] += value

    print("\nResults:")
    for habit in scores:
        score = scores[habit]
        level = interpret_score(score)
        print(f"{habit}: {score} --> {level}")

if __name__ == "__main__":
    main()
