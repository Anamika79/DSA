def validParantheses(str):
    stk = []
    for i in range(len(str)):
        if str[i] == '(' or str[i] == '{' or str[i] == '[':
            stk.append(str[i])
        else:
            if not stk:
                return False
            if str[i] == ')' and stk[-1] == '(':
                stk.pop()
            elif str[i] == ']' and stk[-1] == '[':
                stk.pop()
            elif str[i] == '}' and stk[-1] == '{':
                stk.pop()
            else:
                return False
    if stk:
        return False
    else:
        return True

str = input()
print(validParantheses(str))