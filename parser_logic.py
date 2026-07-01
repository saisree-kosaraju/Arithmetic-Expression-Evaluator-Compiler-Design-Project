def precedence(op):
    if op in ["+", "-"]:
        return 1
    if op in ["*", "/"]:
        return 2
    return 0


def check_syntax(tokens):
    if not tokens:
        return False, "Expression is empty"

    balance = 0
    prev = None

    for token, token_type in tokens:
        if token == "(":
            balance += 1
        elif token == ")":
            balance -= 1

        if balance < 0:
            return False, "Invalid parentheses"

        if token in "+-*/" and prev in "+-*/":
            return False, "Two operators cannot appear together"

        prev = token

    if balance != 0:
        return False, "Parentheses are not balanced"

    if tokens[-1][0] in "+-*/":
        return False, "Expression cannot end with operator"

    return True, "Expression is syntactically correct"


def infix_to_postfix(tokens):
    output = []
    stack = []

    for token, token_type in tokens:
        if token_type in ["Number", "Identifier"]:
            output.append(token)

        elif token == "(":
            stack.append(token)

        elif token == ")":
            while stack and stack[-1] != "(":
                output.append(stack.pop())
            stack.pop()

        elif token in "+-*/":
            while stack and stack[-1] != "(" and precedence(stack[-1]) >= precedence(token):
                output.append(stack.pop())
            stack.append(token)

    while stack:
        output.append(stack.pop())

    return output