def detect_intent(question):

    question = question.lower().strip()


    troubleshooting_keywords = [
        "not working",
        "doesn't work",
        "does not work",
        "failed",
        "error",
        "issue",
        "problem",
        "can't",
        "cannot",
        "unable",
        "no internet",
        "no connection",
        "internet not working",
        "wifi not working",
        "router is on",
        "connected but no internet",
        "why",
        "reason",
        "fix",
        "solve",
        "help",
        "no connection",
        "not connecting",
        "not detected",
        "cannot communicate",
        "cannot access",
        "cannot see",
        "not showing",
        "not communicating",
        "connected but",
        "communicate",
        "talk to",
        "see each other",
        "detect",
        "recognize",
        "connected but",
        "cable",
        "plugged",
        "plug in",
        "same network but",
        "cannot share"
    ]


    procedure_keywords = [
        "how to",
        "steps",
        "procedure",
        "process",
        "guide",
        "setup",
        "set up",
        "configure",
        "install",
        "enable",
        "turn on"
    ]


    definition_keywords = [
        "what is",
        "meaning",
        "define",
        "explain",
        "describe"
    ]


    # Troubleshooting first
    for word in troubleshooting_keywords:
        if word in question:
            return "troubleshooting"


    for word in procedure_keywords:
        if word in question:
            return "procedure"


    for word in definition_keywords:
        if word in question:
            return "definition"


    return "procedure"