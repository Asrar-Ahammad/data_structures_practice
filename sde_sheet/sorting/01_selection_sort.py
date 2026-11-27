def selection_sort(nums):
    n = len(nums)
    
    for i in range(n-1):
        temp = 0
        min = i
        for j in range(i,n):
            if nums[j] < nums[min]:
                min = j
                
        temp = nums[min]
        nums[min] = nums[i]
        nums[i] = temp

    return nums


nums = [13,46,24,52,20,9]
print(selection_sort(nums))        
        
        