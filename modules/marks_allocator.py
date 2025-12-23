def allocate_marks(questions):
    """
    Allocates viva marks based on difficulty level.
    Easy   -> 2 marks each
    Medium -> 5 marks each
    Hard   -> 10 marks each
    Maximum total = 20
    """

    total = (
        len(questions["easy"]) * 2 +
        len(questions["medium"]) * 5 +
        len(questions["hard"]) * 10
    )

    # Cap marks to 20
    return min(total, 20)
