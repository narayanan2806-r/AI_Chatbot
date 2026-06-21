from backend.chatbot.engine import chat


def get_answer(user_question):

    answer = chat(user_question)

    return answer