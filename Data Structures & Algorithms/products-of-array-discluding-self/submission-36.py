class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        nums_len=len(nums)

        if nums_len <=1:
            return nums

        left=[1 for _ in range(nums_len)]
        left[0]=nums[0]
        for i in range(1, nums_len):
            left[i]=nums[i]*left[i-1]
            
        
        right = [1 for _ in range(nums_len)]
        right[-1]=nums[-1]
        for i in range(nums_len-2, -1, -1):
            right[i]=right[i+1]*nums[i]

        ans = [1 for _ in range(nums_len)]
        ans[0]=right[1]
        ans[-1]=left[-2]

        for i in range(1, nums_len-1, 1):
            ans[i]=left[i-1]*right[i+1]

        return ans



        