def merge_sort(nums):
    if len(nums) <= 1:
        return nums
    
    mid = len(nums)//2
    left_nums = nums[:mid]
    right_nums = nums[mid:]

    left_sorted_nums = merge_sort(left_nums)
    right_sorted_nums = merge_sort(right_nums)

    return merge(left_sorted_nums, right_sorted_nums)

def merge(left_nums, right_nums):
    l,r = 0, 0
    n = len(left_nums)
    m = len(right_nums)
    res = []

    while (l < n and r < m):
        if left_nums[l] < right_nums[r]:
            res.append(left_nums[l])
            l+=1
        else:
            res.append(right_nums[r])
            r+=1
        
    res.extend(left_nums[l:])
    res.extend(right_nums[r:])

    return res
        
nums = [4,2,6,3,2,1,6,7,9,2,1]
print(merge_sort(nums))