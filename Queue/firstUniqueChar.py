from collections import defaultdict

def UniqueChar(s):
    dt = defaultdict(int)
    for i in range(len(s)):
        dt[s[i]] += 1

    for i in range(len(s)):
        if dt[s[i]] == 1:
            return i
    return -1

s = input()
print(UniqueChar(s))