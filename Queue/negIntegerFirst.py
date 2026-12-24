from collections import deque

def NegInteger(lst,k):
    que = deque()
    left = 0
    track = []

    for i in range(k):
        if lst[i] < 0:
            que.append(i)

    if que:
        track.append(lst[que[0]])

    for i in range(k,len(lst)):
        left += 1
        if lst[i] < 0:
            que.append(i)
        while que and que[0] < left:
            que.popleft()
        track.append(lst[que[0]])
    return track
            
lst = list(map(int,input().split()))
k = int(input())

print(NegInteger(lst,k))