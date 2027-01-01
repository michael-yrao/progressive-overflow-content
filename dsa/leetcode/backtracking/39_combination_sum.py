"""
39. Combination Sum   ·   https://leetcode.com/problems/combination-sum/
Pattern: backtracking

Given an array of distinct integers candidates and a target integer target, return a
list of all unique combinations of candidates where the chosen numbers sum to target.
You may return the combinations in any order.

The same number may be chosen from candidates an unlimited number of times. Two
combinations are unique if the frequency of at least one of the chosen numbers is
different.

The test cases are generated such that the number of unique combinations that sum up to
target is less than 150 combinations for the given input.

Example 1:
  Input: candidates = [2,3,6,7], target = 7
  Output: [[2,2,3],[7]]
  Explanation: 2 and 3 are candidates, and 2 + 2 + 3 = 7. Note that 2 can be used
  multiple times. 7 is a candidate, and 7 = 7. These are the only two combinations.

Example 2:
  Input: candidates = [2,3,5], target = 8
  Output: [[2,2,2,2],[2,3,3],[3,5]]

Example 3:
  Input: candidates = [2], target = 1
  Output: []

Constraints:
  1 <= candidates.length <= 30
  2 <= candidates[i] <= 40
  All elements of candidates are distinct.
  1 <= target <= 40
"""
# Write everything yourself from here — including any ListNode/TreeNode classes a
# problem needs. No shared data-model imports (whiteboard fidelity).
from typing import List, Optional


class Solution:

    # ── Attempt · 2026-12-31 ──────────────
    def combinationSum_20261231(self, candidates: List[int], target: int) -> List[List[int]]:
        # Time: O(2^(n+d)) — sorting gives us O(nlogn), target / min gives us d, and that is the max
        #   for choice where we choose the digit and then n for the choices we choose to skip so
        #   O(nlogn + 2^(n+d))
        # Space: O(n + d) — call stack is at most d + n
        # all combinations, so clearly backtracking
        # now we want unique combinations, and same number can be chosen multiple times
        # so we should sort first so we can easily tell whether we use this element or not
        # also this means duplicate numbers are pretty much useless, so we just skip over them if we see them
        # this would be good to do choose or not choose on current node
        # path: current set of numbers
        # state: we need to know which node we are trying to decide to use, so current index, current total sum or maybe the current goal. let's go with current total
        # validity/choice: if using this number does not go over the target, use it, otherwise do not. and move the pointer to the first index that is not equal to it
        # base case: if total sum equals target, add to result and return to the stack call, if index goes past candidates, return to the stack call

        result = []

        len_candidates = len(candidates)
        
        candidates.sort()

        def backtrack(path, current_index, current_total):
            # base cases
            if current_total == target:
                result.append(path.copy())
                return
            if current_index >= len_candidates:
                return

            # validity/choices
            # choose to use this node
            if current_total + candidates[current_index] <= target:
                path.append(candidates[current_index])
                current_total+=candidates[current_index]
                # do not move the index since we can still use it
                backtrack(path,current_index,current_total)
                path.pop()
                current_total-=candidates[current_index]
            # skip until current index is no longer same as current number
            original_number = candidates[current_index]
            while current_index < len_candidates and candidates[current_index] == original_number:
                current_index+=1
            backtrack(path,current_index,current_total)

        backtrack([],0,0)

        return result

    # ── Attempt · 2026-10-05 ──────────────
    def combinationSum_20261005(self, candidates: List[int], target: int) -> List[List[int]]:
        # first thing to note is to sort
        # path: current values on way to sum to target
        # state: index of current candidate, current target (to not have to do sum each call)
        # decision: pick or not pick the number
        # validity: 
        #   if pick: sum including it must be <= current target
        #   if not pick: go until the index is no longer pointing to same number
        # base case: if current target == 0, add to result. if index >= len, return

        candidates.sort()

        result = []

        def backtrack(path, current_index, current_target):
            if current_target == 0:
                result.append(path.copy())
                return
            
            if current_index >= len(candidates):
                return
            
            if candidates[current_index] <= current_target:
                path.append(candidates[current_index])
                backtrack(path, current_index, current_target - candidates[current_index])
                path.pop()
            
            while current_index + 1 < len(candidates) and candidates[current_index] == candidates[current_index + 1]:
                current_index+=1
            
            backtrack(path, current_index + 1, current_target)
        
        backtrack([], 0, target)
        return result

    # ── Attempt · 2026-09-25 ──────────────
    def combinationSum_20260925(self, candidates: List[int], target: int) -> List[List[int]]:
        # all combination sum, backtracking
        # path = current array so far
        # state = current candidate index
        # choice = choose or not choose to use index
        # validity = state < len(candidates) and sum(path) + choice <= target
        # base case = sum(path) == target (valid) ; indexState >= len(candidates) (invalid)

        result = []

        def backtrack(path, indexState):
            if indexState >= len(candidates):
                return
            if sum(path) == target:
                result.append(path)
                return
            
            # validity and choose to use
            if indexState < len(candidates) and sum(path) + candidates[indexState] <= target:
                # path + [] creates new array so no need for copy
                backtrack(path + [candidates[indexState]], indexState)
            
            # choose not to use
            backtrack(path, indexState+1)
        
        backtrack([],0)

        return result

    # ── Attempt 1 · 2026-09-23 ────────────────────────────────────────────
    def combinationSum_v1(self, candidates: List[int], target: int) -> List[List[int]]:
        # all combinations where chosen numbers sum to target
        # we can also choose a number infinite amount of times
        # path = current array
        # state = current index of candidates
        # choice = choose or not use this candidate at index state
        # validity = sum(path) + index state <= target
        # base case = sum(path) == target and if index is out of range

        candidates.sort()
        
        result = []

        def backtrack(path, indexState):
            if indexState >= len(candidates):
                return
            if sum(path) == target:
                result.append(path)
                return
            # if we are able to pick this candidate, pick it
            if sum(path) + candidates[indexState] <= target:
                backtrack(path + [candidates[indexState]], indexState)

            # regardless of whether we can pick it or not, go next
            backtrack(path.copy(), indexState + 1)
            
        backtrack([], 0)

        return result
    
    def combinationSum_v2(self, candidates: List[int], target: int) -> List[List[int]]:
        # all combinations where chosen numbers sum to target
        # we can also choose a number infinite amount of times
        # path = current array
        # state = smallest value allowed
        # choice = which number goes next
        # validity = number >= smallestState sum(path) + choice <= target
        # base case = sum(path) == target

        candidates.sort()
        
        result = []

        def backtrack(path, smallestState):
            if sum(path) == target:
                result.append(path)
                return
            
            for number in candidates:
                # if valid, do both choices
                if number >= smallestState and sum(path) + number <= target:
                    # path + [number] creates a new array so no need for copy
                    backtrack(path + [number], number)
        
        backtrack([], candidates[0])

        return result
