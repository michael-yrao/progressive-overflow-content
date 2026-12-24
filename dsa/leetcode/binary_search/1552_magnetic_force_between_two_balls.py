"""
1552. Magnetic Force Between Two Balls   ·   https://leetcode.com/problems/magnetic-force-between-two-balls/
Pattern: binary_search

Given `position[]` (positions of baskets on a line) and `m` balls, place the m balls
into baskets so the MINIMUM distance between any two balls is as LARGE as possible.
Return that maximum-possible minimum distance.

Example: position=[1,2,3,4,7], m=3 -> 3  (place at 1, 4, 7 -> gaps 3,3 -> min 3).
Example: position=[5,4,3,2,1,1000000000], m=2 -> 999999999.

Constraints: 1 <= position[i] <= 1e9, 2 <= m <= len(position) <= 1e5.
"""
# Write everything yourself from here — including any ListNode/TreeNode classes a
# problem needs. No shared data-model imports (whiteboard fidelity).
from typing import List, Optional


class Solution:

    # ── Attempt · 2026-12-23 ──────────────
    def maxDistance_20261223(self, position: List[int], ball_count: int) -> int:
        # maximizing the min = binary search
        # count of position just tells how many buckets we have
        # but the position values themselves are important
        # what is also very important is the order of the position
        # 1. we should have it sorted if it is not
        # now we know the index is not important, but the value is
        # 2. we know we always place at the first ball, say we are targetting x for the min distance, we will try to place a ball every x away until we hit m
        # then we keep going until we maximize this value
        # maximizing = max boundary binary search
        
        position.sort()

        # keep getting this wrong, we are doing boundary on the answer
        # which is between 1 and position[-1] - position[0]
        l, r = 1, position[-1] - position[0]

        def can_achieve(distance):
            # we always place a ball at te first value
            num_balls = 1
            latest_ball = position[0]
            # go from this value and place distance and plus until we hit m balls
            for i in range(1,len(position)):
                # if current position - latest ball position is >= distance, we can place a ball
                if position[i] - latest_ball >= distance:
                    num_balls+=1
                    latest_ball = position[i]
            return num_balls >= ball_count
            
        
        while l < r:
            m = (l + r + 1) // 2
            # if possible, keep as an answer
            # go up so we can try to maximize it
            if can_achieve(m):
                l = m
            else:
                r = m - 1

        return l

    # ── Attempt · 2026-11-30 ──────────────
    def maxDistance_20261130(self, position: List[int], m: int) -> int:
        # number of balls are always 2 or more
        # so in example 1, we note that position is sorted
        # what that means is in a sorted position array and m = 2
        # we always place them at position 0 and position len - 1
        # we are trying to maximize an answer, this is max boundary binary search on the answer

        # sort to ensure we can always use position 0 and len - 1
        position.sort()

        n = len(position)
        
        l, r = 1, position[-1] - position[0] 

        def can_place(d):
            # we always place a ball at the start
            latest_position = position[0]
            num_balls = 1

            # go through the array and if current location - latest >= d, we place a ball
            for i in range(1,n):
                current_position = position[i]
                if current_position - latest_position >= d:
                    latest_position = current_position
                    num_balls+=1
                if num_balls >= m:
                    return True
            
            return False
        
        while l < r:
            # plus 1 to bias the upper bound
            mid = (l + r + 1) // 2

            # if we are able to place m balls with min force of mid
            # we keep it as an answer
            if can_place(mid):
                l = mid
            else:
                r = mid - 1

        return l

    # ── Attempt · 2026-11-01 ──────────────
    def maxDistance_20261101(self, position: List[int], m: int) -> int:
        # we leverage the min as a way for us to do binary search
        # e.g. if min is good, try to go higher
        # so this is max boundary binary search on the solution
        # we are given position is always 2 or more
        # so l is at min at 1 and r is at most at last index - first
        # so we know 1 ball is always on the left and 1 ball is always on the right
        # sort first, then assume these
        position.sort()

        l, r = 1, position[-1] - position[0]

        def can_place_with_min(distance):
            # we know we place a ball at start and end always when we optimize
            # but here, we are just seeing if distance is achievable
            # so start with 1 ball at 0, and try to fit the rest distance apart
            num_balls = m - 1
            last_position = 0
            for i in range(1,len(position)):
                if position[i] - position[last_position] >= distance:
                    last_position = i
                    num_balls-=1
            return num_balls <= 0
            
        
        while l < r:
            mid = (l + r + 1) // 2
            if can_place_with_min(mid):
                l = mid
            else:
                r = mid - 1

        return l

    # ── Attempt · 2026-10-02 ──────────────
    def maxDistance_20261002(self, position: List[int], m: int) -> int:
        # if we ignore the fact that we have only n number of buckets, we would be just placing based on position[0] to position[-1], e.g. one at each end and repeat by cutting by half dependent on how many balls, which means this is a solution based binary search
        # and that we need to sort
        # so the maximum force we can possibly get is position[-1] - position[0], this is our upper bound
        # min bound, we'll say it is 1 since position is given to be min of 2
        # we are trying to maximize the the force, so this is max boundary

        position.sort()

        l, r = 1, position[-1] - position[0]

        def can_achieve(force):
            # we always place a ball at the beginning since that is the best min boundary
            latest_ball = position[0]
            ball_counter = 1
            # we can then just loop through and just place balls to get force
            # if we can't, we return false
            for i in range(1,len(position)):
                # if we can place ball here to achieve force, place it
                if position[i] - latest_ball >= force:
                    latest_ball = position[i]
                    ball_counter+=1
            # we can means we can put m balls to achieve this force
            return ball_counter>=m

        while l < r:
            # mid is the force we are seeing if we can achieve
            mid = (l + r + 1) // 2
            
            if can_achieve(mid):
                l = mid
            else:
                r = mid - 1
        
        return l

    # ── Attempt · 2026-09-22 ──────────────
    def maxDistance_20260922(self, position: List[int], m: int) -> int:
        # the entire array's position is kinda irrelevant
        # the picture in example 1 is what we'd like to visualize, which means we need to sort first
        # now with this sorted, we are trying to maximize the min magnetic force after placing m balls
        # so let's ignore the baskets for now
        # if we can put balls anywhere, this would just be binary search based on wherever we lock down m
        # so we try to do the same thing still, but since we can't place m just anywhere, we ask if it is possible to get this result. we want to maximize so we want to do max boundary binary search
        # if we look at example 1, it actually uses the positions, not the indices, so we do binary search on the answer

        position.sort()

        l, r = 1, position[-1] - position[0]

        # in order to see if we can achieve this force
        # we need to place m number of balls here
        # we always place a node on the bottom because this is the smallest we can do
        # then from here, we check if placing a ball in the next index can give us force
        # if yes, place it, otherwise, move on
        # we do need to keep track of how many balls we placed
        def canAchieve(force):
            lastBallPosition = position[0]
            ballsPlaced = 1
            # position[-1] + 1, so we include position[-1]
            for i in range(1, len(position)):
                if position[i] - lastBallPosition >= force:
                    lastBallPosition = position[i]
                    ballsPlaced+=1
            
            return ballsPlaced >= m
        

        while l < r:
            mid = (l + r + 1) // 2
            # if we are able to place all balls and achieve mid, keep as result
            if canAchieve(mid):
                l = mid
            else:
                r = mid - 1
        
        return l

    # ── Attempt 1 · 2026-09-20 ────────────────────────────────────────────
    def maxDistance(self, position: List[int], m: int) -> int:
        # so we want to maximize the force that we can get from placing m balls in these positions
        # so binary search on the result, so 1 is our lower bound given that n and m are both 2 at the smallest possible and position[len(position) - 1] - position[0] is our upperbound
        # since we are looking for the max force we can get, this is max boundary
        
        # it seems like the number in each index holds no significance
        # other than to say where the buckets are, so we just sort
        
        position.sort()
        
        left = 1
        right = position[-1] - position[0]

        def canAchieveForce(force):
            # example 1 gives us 3 off the bat as the first force that calls this
            # we always place a ball at the start
            # now we have to go through the entire array to check if this force is achievable
            latestBasket = position[0]
            ballCounter = 1
            incr = 1
            while incr < len(position) and ballCounter < m:
                currentBasket = position[incr]
                # if magnetic force between currentBasket and latestBasket is >= force
                # we can place a ball here
                if currentBasket - latestBasket >= force:
                    latestBasket = currentBasket
                    ballCounter+=1
                incr+=1
            
            return ballCounter == m

        while left < right:
            middle = (left + right + 1) // 2
            # if we can achieve this, keep as result and try to go higher
            if canAchieveForce(middle):
                left = middle
            else:
                right = middle - 1
        
        return left
