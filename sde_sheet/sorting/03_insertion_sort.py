def insertion_sort(nums):
    n = len(nums)

    for i in range(n):
        temp = 0
        j = i
        while(j > 0 and nums[j-1] > nums[j]):
            temp = nums[j-1]
            nums[j-1] = nums[j]
            nums[j] = temp

            j-=1
    return nums

nums = [13,46,24,52,20,9]
print(insertion_sort(nums)) 
