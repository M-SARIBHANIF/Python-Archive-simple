class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i, nums in enumerate(nums):
            diff = target - nums
            if diff in seen:
                return (seen[diff],i)
            seen[nums] = i
        return None
    
class Solution:
    def twoSum(self, nums, target):
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] + nums[j] == target:
                    return [i, j]
                
def two(nums,target):
    seen = {}
    for i, in enumerate (nums):
        diff = target - nums
        if diff in seen:
            return (seen[diff],i)
        seen[nums] = i
        return None