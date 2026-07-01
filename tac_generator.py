def generate_tac(postfix, variable=None):
    stack = []
    tac = []
    temp_count = 1

    for token in postfix:
        if token not in "+-*/":
            stack.append(token)
        else:
            b = stack.pop()
            a = stack.pop()

            temp = f"t{temp_count}"
            temp_count += 1

            tac.append(f"{temp} = {a} {token} {b}")
            stack.append(temp)

    if variable and stack:
        tac.append(f"{variable} = {stack[-1]}")

    return tac