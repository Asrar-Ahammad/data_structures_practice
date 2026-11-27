def bubble_sort(nums):
    n = len(nums)
    didSwap = False

    for i in range(n-1,0,-1):
        temp = 0
        for j in range(i):
            if nums[j] > nums[j+1]:
                didSwap = True
                temp = nums[j]
                nums[j] = nums[j+1]
                nums[j+1] = temp

        if didSwap == False:
            break 
    return nums



nums = [13,46,24,52,20,9]
print(bubble_sort(nums))        
        