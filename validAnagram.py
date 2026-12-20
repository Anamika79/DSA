from collections import defaultdict

def validAnagram(str1,str2):
    l1 = len(str1)
    l2 = len(str2)

    if l1 != l2:
        return False
    else:
        d1 = defaultdict(int)
        d2 = defaultdict(int)

        for i in range(l1):
            d1[str1[i]] += 1
        for i in range(l2):
            d2[str2[i]] += 1

        if d1 == d2:
            return True
        else:
            return False

str1 = input()
str2 = input()

print(validAnagram(str1,str2))