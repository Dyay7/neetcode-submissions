class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        
        res = []

        def backtrack(i):
            if i == len(nums):
                res.append(nums.copy())
                return

            for j in range(i, len(nums)):
                if j > i and nums[i] == nums[j]:
                    continue
                
                nums[i], nums[j] = nums[j], nums[i]
                backtrack(i+1)
            for j in range(len(nums) - 1, i, -1):
                nums[j], nums[i] = nums[i], nums[j]

        nums.sort()
        backtrack(0)
        return res
