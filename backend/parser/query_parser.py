import sqlparse


def analyze_query(query):
    parsed = sqlparse.parse(query)

    if not parsed:
        return {"error": "Invalid Query"}

    statement = parsed[0]

    query_type = statement.get_type()

    return {
        "query_type": query_type
    }