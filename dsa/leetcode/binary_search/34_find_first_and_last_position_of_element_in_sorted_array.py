"""
34. Find First and Last Position of Element in Sorted Array   ·   https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/
Pattern: binary_search

Given an array of integers `nums` sorted in non-decreasing order, find the starting
and ending position of a given `target` value.

If `target` is not found in the array, return `[-1, -1]`.

You must write an algorithm with O(log n) runtime complexity.

Example 1:
  Input:  nums = [5,7,7,8,8,10], target = 8
  Output: [3, 4]

Example 2:
  Input:  nums = [5,7,7,8,8,10], target = 6
  Output: [-1, -1]

Example 3:
  Input:  nums = [], target = 0
  Output: [-1, -1]

Constraints:
  0 <= nums.length <= 10^5
  -10^9 <= nums[i] <= 10^9
  nums is a non-decreasing array.
  -10^9 <= target <= 10^9
"""
# Write everything yourself from here — including any ListNode/TreeNode classes a
# problem needs. No shared data-model imports (whiteboard fidelity).
from typing import List, Optional


class Solution:

    # ── Attempt · 2027-01-01 ──────────────
    def searchRange_20270101(self, nums: List[int], target: int) -> List[int]:
        # Time: O(log n) — just two binary searches, O(logn) each
        # Space: O(1) — extra space is result only
        # min and max boundary
        # so we just need determine rules on how to move
        # min boundary:
        # if we see the number, we keep it but we assume it can be smaller
        # so we move left, thus r = m, keeping the current index as solution
        # if it is bigger than target, we move r = m - 1
        # otherwise move l = m + 1
        # max boundary:
        # if we see the number, we keep it but we assume it can be bigger
        # so we move right, thus l = m, keeping current index as solution
        # if it is bigger than the target, we move r = m - 1
        # otherwise move l = m + 1
        
        if len(nums) == 0:
            return [-1,-1]

        result = []
        
        len_nums = len(nums)

        l, r = 0, len_nums - 1
        while l < r:
            m = (l + r) // 2
            if nums[m] == target:
                r = m
            elif nums[m] > target:
                r = m - 1
            else:
                l = m + 1

        if nums[l] != target:
            return [-1,-1]
        result.append(l)

        l, r = 0, len_nums - 1
        while l < r:
            m = (l + r + 1) // 2
            if nums[m] == target:
                l = m
            elif nums[m] > target:
                r = m - 1
            else:
                l = m + 1

        result.append(l)
        return result

    # ── Attempt · 2026-12-21 ──────────────
    def searchRange_20261221(self, nums: List[int], target: int) -> List[int]:
        # find first occurence and last occurence of a number
        # first occurence is min boundary
        # last occurence is max boundary
        # now what is the difference between these two things
        # [5,7,7,8,8,8,10]; 8
        #  l     m     r
        # if we are looking for min boundary here
        # what tells us that nums[m] is good to keep or not
        # its equal to the number, so it must be a candidate
        # since we want to minimize it, if it equals, we go left
        # if it is smaller, we obviously go up, so greater or equal go left
        # now for upper bound, we start at the middle 8, we keep it as candidate and go right to maximize the boundary
        # if the number is smaller, we go up
        # if number is bigger, we go down

        if len(nums) == 0:
            return [-1,-1]

        def min_bound_search():
            l, r = 0, len(nums) - 1
            while l < r:
                
                m = (l + r) // 2
                # greater or equal, go left, keeping this as candidate
                if nums[m] >= target:
                    r = m
                # m is smaller, so we ignore this number and go up
                else:
                    l = m + 1
            return l

        def max_bound_search():
            l, r = 0, len(nums) - 1
            while l < r:
                m = (l + r + 1) // 2
                # if smaller or equal, go up to maximize the boundary
                if nums[m] <= target:
                    l = m
                # if bigger, we just move down
                else:
                    r = m - 1
            return l

        min_index = min_bound_search()
        max_index = max_bound_search()

        if nums[min_index] == target and nums[max_index] == target:
            return [min_index, max_index]
        return [-1,-1]

    # ── Attempt · 2026-12-18 ──────────────
    def searchRange_20261218(self, nums: List[int], target: int) -> List[int]:
        # non-deceasing is just increasing with potential for duplicates
        # finding start and end of a given value means we want to do min boundary and max boundary binary search
        # for both min and max boundary, l is where we end up with our solution
        n = len(nums)

        if n == 0:
            return [-1,-1]
        
        def min_binary_search():
            l, r = 0, n - 1
            
            while l < r:
                m = (l + r) // 2
                # [5,7,7,8,8,10]
                #  l     m   r
                # min boundary, thus we prioritize lower bounds
                # so if m is equal or bigger than target, we want to move the array to the left
                if nums[m] >= target:
                    r = m
                else:
                    # now because we know nums[m] < target, we move l up
                    l = m + 1
            return l
        
        def max_binary_search():
            l, r = 0, n - 1
            
            while l < r:
                m = (l + r + 1) // 2
                # [5,7,7,8,8,10]
                #  l     m   r 
                # max boundary, thus we prioritize upper bounds
                # so if m is equal or smaller than target, we want to move the array to the right
                if nums[m] <= target:
                    l = m
                else:
                    r = m - 1
            return l


        min_bound = min_binary_search()
        max_bound = max_binary_search()
        if nums[min_bound] == target and nums[max_bound] == target:
            return [min_bound, max_bound]
        return [-1,-1]

    # ── Attempt · 2026-09-26 ──────────────
    def searchRange_20260926(self, nums: List[int], target: int) -> List[int]:
        # binary search, first and last means we do both min boundary and max boundary
        # [5,7,7,8,8,9,9,10] ; 8
        #  l       m     r

        result = [-1,-1]

        l, r = 0, len(nums) - 1

        while l < r:
            m = (l + r) // 2
            # if value is less, we need to move up, which is obvious for both cases
            # but if it is equal, we keep as candidate and move r down
            # if value is bigger, we need to move r down as down
            if nums[m] >= target:
                r = m
            else:
                l = m + 1
        
        if l < len(nums) and nums[l] == target:
            result[0] = l

        l, r = 0, len(nums) - 1

        while l < r:
            m = (l + r + 1) // 2
            # if value is less, we need to move up, which is obvious for both cases
            # but if it is equal, we keep as candidate and move l up
            # if value is bigger, we need to move r down as down
            if nums[m] <= target:
                l = m
            else:
                r = m - 1
        
        if l < len(nums) and nums[l] == target:
            result[1] = l
        
        return result

    # ── Attempt · 2026-09-16 ──────────────
    def searchRange_20260916(self, nums: List[int], target: int) -> List[int]:
        # min boundary and max boundary binary search

        if not nums:
            return [-1,-1]

        result = []

        # min boundary, find the target with the smallest index
        # criteria to move up or down here is if m < 8, it is outside of potential range
        # [5,7,7,8,8,10]
        #  l   m r

        l, r = 0, len(nums) - 1

        while l < r:
            m = (l + r) // 2
            # if not answer, move up
            if nums[m] < target:
                l = m + 1
            else:
                r = m
        
        if nums[l] == target:
            result.append(l)
        else:
            result.append(-1)
        
        l, r = 0, len(nums) - 1

        while l < r:
            m = (l + r + 1) // 2
            if nums[m] > target:
                r = m - 1
            else:
                l = m
        
        if nums[l] == target:
            result.append(l)
        else:
            result.append(-1)
        
        return result

    # ── Attempt 1 · 2026-09-06 ────────────────────────────────────────────
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        # we have to find this number twice
        # so let's do one min boundary and one max boundary
        # this is sorted, so we just shrink like normal binary search

        result = []

        # min boundary
        l, r = 0, len(nums) - 1

        while l < r:
            m = (l + r)//2
            # if too small, this can't be the start
            # so move l up
            if nums[m] < target:
                l = m + 1
            else:
                r = m
        
        if l >= 0 and l < len(nums) and nums[l] == target:
            result.append(l)
        else:
            result.append(-1)

        l, r = 0, len(nums) - 1

        # [5,7,7,8,8,10]
        #          l r
        while l < r:
            m = (l + r + 1)//2
            # if too big, this can't be the end
            # so move r down
            if nums[m] > target:
                r = m - 1
            else:
                l = m
        
        if l >= 0 and l < len(nums) and nums[l] == target:
            result.append(l)
        else:
            result.append(-1)
        
        return result
