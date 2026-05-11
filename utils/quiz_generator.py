def generate_quiz(topic, difficulty):

    quiz_data = {

        "easy": [
            {
                "question": f"What is {topic}?",
                "options": [
                    "Mathematics Concept",
                    "Animal",
                    "Movie",
                    "Car"
                ],
                "answer": "Mathematics Concept"
            }
        ],

        "medium": [
            {
                "question": f"{topic} belongs to which category?",
                "options": [
                    "Aptitude",
                    "Sports",
                    "Music",
                    "Cinema"
                ],
                "answer": "Aptitude"
            }
        ],

        "hard": [
            {
                "question": f"Advanced problem related to {topic}?",
                "options": [
                    "Option A",
                    "Option B",
                    "Option C",
                    "Option D"
                ],
                "answer": "Option A"
            }
        ]
    }

    return quiz_data[difficulty]