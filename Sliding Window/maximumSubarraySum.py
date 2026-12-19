nums = list(map(int, input().split()))
k = int(input())

n = len(nums)

def max_subarray_sum(nums, k):
    win_sum = 0
    for i in range(k):
        win_sum += nums[i]

    max_sum = win_sum
    for j in range(k,n):
        win_sum = win_sum + nums[j] - nums[j-k]
        max_sum = max(max_sum,win_sum)
        
    return max_sum
print(max_subarray_sum(nums,k))




# def max_subarray_sum2(nums,k):
#     win_sum = 0
#     max_sum = 0
#     seen = set()

#     for i in range(n):
#         win_sum += nums[i]

#         if i>=k:
#             win_sum -= nums[i-k]
#         if i>=k-1:
#             max_sum = max(max_sum,win_sum)

#     return max_sum

# print(max_subarray_sum2(nums, k))
