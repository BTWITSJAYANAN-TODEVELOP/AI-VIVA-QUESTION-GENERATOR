def generate_viva_questions(keywords):
    questions = {"easy": [], "medium": [], "hard": []}

    for kw in keywords:
        questions["easy"].append(f"What is {kw}?")
        questions["medium"].append(
            f"Explain how {kw} is used in your project."
        )
        questions["hard"].append(
            f"Why did you choose {kw} over other techniques?"
        )

    return questions
