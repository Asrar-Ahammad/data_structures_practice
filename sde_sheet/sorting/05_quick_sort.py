def partition(nums, low, high):
    pivot = low
    i = low
    j = high

    while i < j:
        while (nums[i] <= nums[pivot] and i <= high-1):
            i+=1
        while (nums[j] > nums[pivot] and j >= low + 1):
            j-=1
        if i < j:
            nums[i],nums[j] = nums[j], nums[i]
    
    nums[pivot], nums[j] = nums[j], nums[pivot]
    return j


def quick_sort(nums, low, high):
    if low < high:
        p_index = partition(nums, low, high)

        quick_sort(nums, low, p_index -1)
        quick_sort(nums, p_index+1, high)

    return nums

nums = [4,2,6,3,2,1,6,7,9,2,1]
low = 0
high = len(nums) - 1
print(quick_sort(nums, low, high))