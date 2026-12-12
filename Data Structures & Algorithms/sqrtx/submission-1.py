class Solution:
    def mySqrt(self, x: int) -> int:
        lo, hi = 0, x + 1
        while lo + 1 < hi:
            m = lo + (hi - lo) // 2
            if m * m <= x:
                lo = m
            else:
                hi = m
        return lo

