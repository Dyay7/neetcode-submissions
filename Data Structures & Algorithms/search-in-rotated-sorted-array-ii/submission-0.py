class Solution:
    def search(self, nums: List[int], target: int) -> bool:
        # Closed search interval: [lo, hi]
        lo = 0
        hi = len(nums) - 1

        while lo <= hi:
            mid = lo + (hi - lo) // 2

            # Found target
            if nums[mid] == target:
                return True

            # Case 1:
            # Left half [lo ... mid] is strictly increasing,
            # so we know this side is sorted.
            if nums[lo] < nums[mid]:

                # Target lies inside the sorted left half
                if nums[lo] <= target < nums[mid]:
                    hi = mid - 1
                else:
                    # Target must be on the other side
                    lo = mid + 1

            # Case 2:
            # Right half [mid ... hi] is strictly increasing.
            elif nums[lo] > nums[mid]:

                # Target lies inside the sorted right half
                if nums[mid] < target <= nums[hi]:
                    lo = mid + 1
                else:
                    # Target must be on the left side
                    hi = mid - 1

            # Case 3:
            # nums[lo] == nums[mid]
            #
            # Because duplicates are allowed, we cannot tell
            # which side contains the rotation point.
            #
            # Example:
            # [1, 1, 1, 3, 1]
            #
            # So discard one duplicate and continue.
            else:
                lo += 1

        return False
