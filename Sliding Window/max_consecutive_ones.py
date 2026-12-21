def max_consecutive_ones(nums,k):
    left = 0
    right = 0
    max_length = 0
    zeroes = 0

    for right in range(len(nums)):
        if nums[right] == 0:
            zeroes += 1

        while zeroes > k:
            if nums[left] == 0:
                zeroes -= 1
            left += 1
        max_length = max(right-left+1,max_length)
    return max_length

nums = list(map(int,input().split()))
k = int(input())

print(max_consecutive_ones(nums,k))