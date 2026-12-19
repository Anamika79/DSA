from collections import defaultdict

nums = list(map(int, input().split()))
n = len(nums)

k = int(input())

def max_sum_subarray(nums,k):
    mp = defaultdict(int)
    i = 0
    max_sum = 0
    curr_sum = 0
    left = 0

    while i<k:
        curr_sum += nums[i]
        mp[nums[i]] += 1
        i += 1

    if len(mp) == k:
        max_sum = curr_sum

    for i in range(k,n):
        mp[nums[i]] += 1
        mp[nums[left]] -= 1
        if mp[nums[left]] == 0:
            del mp[nums[left]]

        curr_sum += nums[i]
        curr_sum -= nums[left]

        if len(mp) == k:
            max_sum = max(max_sum,curr_sum)
        left += 1

    return max_sum

print(max_sum_subarray(nums,k))