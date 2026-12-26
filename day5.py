def two_sum(nums,target):
    seen=dict()
    for i in range(len(nums)):
        if target-nums[i] in seen:
            return [seen[target-nums[i]],i]
        seen[nums[i]]=i
    
assert two_sum([2, 7, 11, 15], 9) == [0, 1]
assert two_sum([3, 2, 4], 6) == [1, 2]
assert two_sum([3, 3], 6) == [0, 1]
assert two_sum([1, 2, 3], 10) is None
print("all tests passed")