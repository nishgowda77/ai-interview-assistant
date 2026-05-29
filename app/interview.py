from app.ai_engine import generate_question

def start_interview():

    score = 0

    print("Welcome to AI Interview Assistant")
    print("--------------------------------")

    while True:

        question = generate_question()

        if question is None:
            print("\nInterview Finished")
            print("Your Score:", score)
            break

        print("\nQuestion:", question)

        answer = input("Your Answer: ")

        if len(answer) > 5:
            print("Good Answer")
            score += 1
        else:
            print("Answer too short")