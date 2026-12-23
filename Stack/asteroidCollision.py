def asteroidCollision(ast):
    stk = []

    for i in range(len(ast)):
        alive = True
        while stk and ast[i]<0 and stk[-1]>0:
            if abs(stk[-1]) == abs(ast[i]):
                stk.pop()
                alive = False
            elif abs(stk[-1]) < abs(ast[i]):
                stk.pop()
            else:
                alive = False
                break

        if alive:
            stk.append(ast[i])
    return stk

ast = list(map(int,input().split()))
print(asteroidCollision(ast))