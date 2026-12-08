class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        remainder={}

        for i, num in enumerate(nums):
            remainder[target-num] = i

        for i, num in enumerate(nums):
            if num in remainder and i !=remainder[num]:
                return [i, remainder[num]]
        
        return []
        
        