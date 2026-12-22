def duplicateRemoval(str):
    stk = []
    for i in range(len(str)):
        if stk and stk[-1] == str[i]:
            stk.pop()
        else:
            stk.append(str[i])
    return "".join(stk)

str = input()
print(duplicateRemoval(str))