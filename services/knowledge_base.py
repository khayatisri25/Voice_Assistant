KNOWLEDGE_BASE = {
    "python": (
        "Python is a high-level programming language known "
        "for its simple syntax and wide range of applications."
    ),

    "artificial intelligence": (
        "Artificial intelligence is the field of creating "
        "computer systems that can perform tasks that normally "
        "require human intelligence."
    ),

    "machine learning": (
        "Machine learning is a branch of artificial intelligence "
        "where computers learn patterns from data."
    ),

    "html": (
        "HTML stands for HyperText Markup Language. "
        "It is used to structure web pages."
    ),

    "css": (
        "CSS stands for Cascading Style Sheets. "
        "It is used to style web pages."
    ),

    "javascript": (
        "JavaScript is a programming language commonly used "
        "to create interactive web applications."
    ),

    "flask": (
        "Flask is a lightweight Python web framework."
    ),

    "database": (
        "A database is an organized collection of information "
        "that can be stored and retrieved electronically."
    )
}


def get_answer(question):
    question = question.lower()

    for topic, answer in KNOWLEDGE_BASE.items():

        if topic in question:
            return answer

    return (
        "I don't have that information in my local knowledge base. "
        "You can ask me to search the web."
    )