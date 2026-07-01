def evaluate_postfix(postfix):
    stack = []
    steps = []

    for token in postfix:
        if token.isdigit():
            stack.append(int(token))
            steps.append((token, stack.copy()))

        elif token in "+-*/":
            if len(stack) < 2:
                return None, steps, "Invalid expression"

            b = stack.pop()
            a = stack.pop()

            if token == "+":
                result = a + b
            elif token == "-":
                result = a - b
            elif token == "*":
                result = a * b
            elif token == "/":
                result = a / b

            stack.append(result)
            steps.append((f"{a} {token} {b}", stack.copy()))

        else:
            return None, steps, "Cannot evaluate because variables are present"

    if len(stack) == 1:
        return stack[0], steps, "Evaluation successful"

    return None, steps, "Invalid expression"