from collections import defaultdict

def countAnagrams(str1,str2):
    len1 = len(str1)
    len2 = len(str2)
    if len2>len1:
        return []

    left = 0 
    lst = []
    dt1 = defaultdict(int)
    for i in range(len2):
        dt1[str2[i]] += 1 #fixed

    dt2 = defaultdict(int)
    for i in range(len2):
        dt2[str1[i]] += 1

    if dt1 == dt2:
        lst.append(left)

    for i in range(len2,len1):
        dt2[str1[i]] += 1
        dt2[str1[left]] -= 1
        if dt2[str1[left]] == 0:
            del dt2[str1[left]]
        left += 1

        if dt2 == dt1:
            lst.append(left)

    return lst

str1 = input()
str2 = input()

print(countAnagrams(str1,str2))

