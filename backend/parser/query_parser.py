import sqlparse
from sqlparse.sql import Identifier, IdentifierList
from sqlparse.tokens import Keyword


def extract_tables(statement):
    tables = []

    from_seen = False

    for token in statement.tokens:

        if from_seen:

            if isinstance(token, IdentifierList):
                for identifier in token.get_identifiers():
                    tables.append(identifier.get_name())

            elif isinstance(token, Identifier):
                tables.append(token.get_name())

            elif token.ttype is Keyword:
                break

        if token.ttype is Keyword and token.value.upper() == "FROM":
            from_seen = True

    return tables


def analyze_query(query):

    parsed = sqlparse.parse(query)

    if not parsed:
        return {"error": "Invalid Query"}

    statement = parsed[0]

    query_type = statement.get_type()

    tables = extract_tables(statement)

    return {
        "query_type": query_type,
        "tables": tables
    }