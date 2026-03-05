import random as r

# Develop our questioner function

def quiz_runner(question, answer):
    user_input = input(f"{question}?").strip().capitalize()
    if user_input == answer:
        print(f"correct. The answer is {answer}.")
        return 1
    else:
        print(f"{user_input} is wrong. The answer is {answer}.")
        return 0

# develop our quiz runner function

def run_quiz():
    questions = [("When is Nigeria independence", "1960"),
                 ("what is the capital of lagos", "Ikeja"),
                 ("what is the smallest prime number", "2"),
                 ("which planet is known as the red planet", "Mars"),
                 ("what gas do plants absorb from the atmosphere", "Carbon dioxide")]
    r.shuffle(questions)
    total_score =0

    for i, (q,a) in enumerate(questions,1):
        print(f"Question {i}.")
        my_score = quiz_runner(q,a)
        total_score += my_score
    print(f"you have come to the end of the quiz\nYou scored {total_score}/{len(questions)} ")

    if total_score >= len(questions)/2:
            grade = "passed"
    else:
            grade = "failed"
    print(f"you {grade} the test.")

    
run_quiz() 