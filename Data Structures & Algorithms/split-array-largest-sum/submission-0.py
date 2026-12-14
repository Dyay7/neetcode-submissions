class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        def can_split(largest):
            subarrays = 1
            current_sum = 0

            for num in nums:
                if current_sum + num <= largest:
                    current_sum += num
                else:
                    subarrays += 1
                    current_sum = num

                    if subarrays > k:
                        return False

            return True

        # lo = known impossible
        # hi = known possible
        lo = max(nums) - 1
        hi = sum(nums)

        while lo + 1 < hi:
            mid = lo + (hi - lo) // 2

            if can_split(mid):
                hi = mid
            else:
                lo = mid

        return hi