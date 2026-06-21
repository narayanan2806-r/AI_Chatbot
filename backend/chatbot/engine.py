from backend.chatbot.intent import detect_intent
from backend.chatbot.retriever import retrieve_context
from backend.chatbot.response_formatter import format_response


def chat(question):

    # Detect user intention
    intent = detect_intent(question)


    # Retrieve relevant knowledge
    context = retrieve_context(question, intent)


    if context is None:
     return "Sorry, I don't have enough information about this topic."


    # Format answer
    answer = format_response(
        context,
        intent
    )


    return answer