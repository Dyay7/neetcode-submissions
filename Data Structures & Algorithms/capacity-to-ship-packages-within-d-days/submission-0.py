class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        #lo = -1
        lo = min(weights) - 1
        hi = sum(weights)

        while lo + 1 < hi:
            mid = lo + (hi-lo) // 2
            if self._packages_shipped(capacity=mid, days=days, weights=weights):
                hi = mid
            else:
                lo = mid
        return hi
    
    def _packages_shipped(self, capacity, days, weights):
        current_weight = 0
        days_used = 1

        for w in weights:
            if w > capacity:
                return False
            if w + current_weight <= capacity:
                current_weight += w 
            else:
                days_used += 1
                current_weight = w

        return days_used <= days

            