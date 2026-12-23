class Solution:
    def makesquare(self, matchsticks: List[int]) -> bool:
        total_length = sum(matchsticks)

        # A square must have 4 sides of equal length.
        # If the total length is not divisible by 4, it is impossible.
        if total_length % 4 != 0:
            return False

        # Target length of each side of the square.
        length = total_length // 4

        # Track the current accumulated length of each of the 4 sides.
        sides = [0] * 4

        # Process larger matchsticks first because they are harder to fit.
        # This helps us eliminate invalid combinations earlier.
        matchsticks.sort(reverse=True)

        def dfs(i):
            # i is the index of the current matchstick to place.

            # Base case: all matchsticks have been successfully placed.
            # Since no side exceeds the target length and we have used
            # every matchstick, all 4 sides must have the correct length.
            if i == len(matchsticks):
                return True

            # Try placing the current matchstick on each of the 4 sides.
            for side in range(4):

                # Only place the matchstick if it fits on this side
                # without exceeding the target length.
                if sides[side] + matchsticks[i] <= length:

                    # 1. MAKE A CHOICE:
                    # Add the current matchstick to this side.
                    sides[side] += matchsticks[i]

                    # 2. EXPLORE:
                    # Recursively try to place the remaining matchsticks.
                    # If a valid square is found, propagate True upwards.
                    if dfs(i + 1):
                        return True

                    # 3. BACKTRACK:
                    # The previous choice did not lead to a solution.
                    # Undo the addition to restore the previous state
                    # before trying the next side.
                    sides[side] -= matchsticks[i]

                # OPTIMIZATION (symmetry pruning):
                # If we failed to find a solution using an empty side,
                # trying another empty side would be equivalent.
                # Empty sides are interchangeable, so skip the rest.
                if sides[side] == 0:
                    break

            # None of the possible placements for the current
            # matchstick led to a valid square.
            # Return False so the previous recursive call can backtrack.
            return False

        # Start the recursive search with the first matchstick.
        return dfs(0)