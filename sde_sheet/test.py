def test_function(a):
    return a*a
# print(test_function(5))


def min_batches(nums):
    batch = 0
    for i in nums.keys():
        temp = 0
        if nums[i] %3 == 0:
            temp = nums[i]//3
            batch += temp
        elif nums[i]%2 == 0:
            temp = nums[i]//2
            batch += temp
        else:
            return -1

    return batch


nums = {2:4, 3:3}
print(min_batches(nums))