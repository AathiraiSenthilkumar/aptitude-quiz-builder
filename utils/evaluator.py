# Prompt tuning / validation

def improve_query(query):

    query = query.lower()

    replacements = {
        "profit": "profit and loss",
        "percent": "percentage",
        "ratio": "ratio and proportion"
    }

    for key, value in replacements.items():

        if key in query:
            query = query.replace(key, value)

    return query