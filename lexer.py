import re

def lexical_analysis(expression):
    pattern = r'[a-zA-Z_][a-zA-Z0-9_]*|\d+|[+\-*/=()]'
    tokens = re.findall(pattern, expression)

    result = []

    for token in tokens:
        if token.isdigit():
            result.append((token, "Number"))
        elif token.isidentifier():
            result.append((token, "Identifier"))
        elif token == "=":
            result.append((token, "Assignment Operator"))
        elif token in "+-*/":
            result.append((token, "Arithmetic Operator"))
        elif token in "()":
            result.append((token, "Parenthesis"))

    return result