class Solution:
    def search(self, nums: List[int], target: int) -> int:
        min_index = self._find_min(nums)
        if self._is_on_right(nums, target):
            return self.binary_search(nums, target, min_index, len(nums) - 1)
        else:
            return self.binary_search(nums, target, 0, min_index - 1)

    def _is_on_right(self, nums, target):
        return target <= nums[-1]

    def _find_min(self, nums):
        lo, hi = -1, len(nums) - 1

        while lo + 1 < hi:
            mid = lo + (hi - lo) // 2
            if nums[mid] <= nums[-1]:
                hi = mid
            else:
                lo = mid
        return hi
        
    def binary_search(self, nums, target, left, right):
        lo = left - 1
        hi = right + 1
        
        while lo + 1 < hi:
            mid = lo + (hi-lo) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                lo = mid
            else:
                hi = mid
        return -1