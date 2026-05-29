from app.pdf_reader import extract_questions_from_pdf

questions = extract_questions_from_pdf("interview_questions.pdf")

index = 0

def generate_question():

    global index

    if index < len(questions):

        question = questions[index]
        index += 1

        return question

    else:
        return None