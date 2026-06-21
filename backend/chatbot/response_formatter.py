def format_response(answer, intent):

    # If answer already indicates no info
    if answer is None:
        return "Sorry, I don't have enough information about this topic."

    if intent == "troubleshooting":
        return answer

    elif intent == "procedure":
        return f"Follow these steps:\n\n{answer}"

    else:
        return answer