from collections import defaultdict

def twoSum(nums,target):
    dit = defaultdict(int)
    for i in range(len(nums)):
        comp = target - nums[i]
        if comp in dit:
            return [dit[comp],i]
        else:
            dit[nums[i]] = i

nums = list(map(int,input().split()))
target = int(input())
print(twoSum(nums,target))