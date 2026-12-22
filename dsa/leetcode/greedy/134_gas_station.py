"""
134. Gas Station   ·   https://leetcode.com/problems/gas-station/
Pattern: greedy

There are n gas stations along a circular route, where the amount of gas at the
i-th station is gas[i].

You have a car with an unlimited gas tank. It costs cost[i] of gas to travel from
the i-th station to its next (i+1)-th station. You begin the journey with an empty
tank at one of the gas stations.

Given two integer arrays gas and cost, return the starting gas station's index if
you can travel around the circuit once in the clockwise direction, otherwise return
-1. If there exists a solution, it is guaranteed to be unique.

Example:
  gas = [1,2,3,4,5], cost = [3,4,5,1,2]  ->  3
  gas = [2,3,4],     cost = [3,4,3]       ->  -1

Constraints:
  n == gas.length == cost.length
  1 <= n <= 10^5
  0 <= gas[i], cost[i] <= 10^4
"""
# Write everything yourself from here — including any ListNode/TreeNode classes a
# problem needs. No shared data-model imports (whiteboard fidelity).
import math
from typing import List, Optional


class Solution:

    # ── Attempt · 2026-12-21 ──────────────
    def canCompleteCircuit_20261221(self, gas: List[int], cost: List[int]) -> int:
        # how do we maximize our gas here
        # gas is positive, cost is negative
        # [1,2,3,4,5]
        # [-3,-4,-5,-1,-2]
        # [-2,-2,-2,3,3]
        # we definitely cannot finish if sum(gas) < sum(cost)
        # now, where to start?
        # we obviously cannot start where total is less than 0
        # ah this is just that algorithm where if we fall below 0, reset

        if sum(gas) < sum(cost):
            return -1

        starting_index = 0
        total_gas = 0

        for i in range(len(gas)):
            current_gas = gas[i] - cost[i]
            total_gas+=current_gas
            if total_gas < 0:
                starting_index = i + 1
                total_gas = 0
        
        return starting_index

    # ── Attempt · 2026-11-03 ──────────────
    def canCompleteCircuit_20261103(self, gas: List[int], cost: List[int]) -> int:
        # this is just Kadane's algorithm disguised
        # we care for gas - cost
        # so start from the beginning, keep track of running sum of gas, if it ever drops to negative, remove this node from contention

        if sum(gas) - sum(cost) < 0:
            return -1
        
        running_gas = 0
        current_starting = 0

        for i in range(len(gas)):
            running_gas+=(gas[i]-cost[i])
            if running_gas < 0:
                current_starting = i + 1
                running_gas = 0

        return current_starting

    # ── Attempt · 2026-10-24 ──────────────
    def canCompleteCircuit_20261024(self, gas: List[int], cost: List[int]) -> int:
        # if total cost > total gas, it's just not possible
        # now with example 1, why is it 3 and why can it not be the others
        # we know total gas must be bigger than total cost, but does diff matter
        # gas  = [1,2,3,4,5]
        # cost = [3,4,5,1,2]
        # diff = [-2,-2,-2,3,3]
        # this tells us we go with the highest first diff, let's try this
        # -----------------
        # above approach is right to a point but this is just Kadane's
        # if total gas is negative, don't use it and go next

        if sum(gas) < sum(cost):
            return -1

        starting_point = 0
        total_gas = 0

        for i in range(len(gas)):
            total_gas+=(gas[i] - cost[i])
            if total_gas < 0:
                starting_point = i + 1
                total_gas = 0
        return starting_point

    # ── Attempt · 2026-09-21 ──────────────
    def gasStation_20260921(self, gas: List[int], cost: List[int]) -> int:
        # if we just pretend these two are summed up
        # [-2,-2,-2,3,3]
        # first thing is sum of cost must be equal or less than gas
        # we know it is not index 0, 1, 2 because it is less than 0
        # now let's look at example 2, [-1,-1,1] which falls under the first premise
        # this is Kadane's greedy algorithm, we find the first that meets this criteria

        if sum(gas) < sum(cost):
            return -1
        
        totalGas = 0
        startingPoint = 0

        for i in range(len(gas)):
            totalGas+=(gas[i] - cost[i])
            # if total is less than 0, we def cannot start here
            if totalGas < 0:
                startingPoint = i + 1
                totalGas = 0
        
        # if we moved to beyond end of the list, we also cannot complete
        if startingPoint == len(gas):
            return -1
        
        return startingPoint

    # ── Attempt · 2026-09-11 ──────────────
    def gasStation_20260911(self, gas: List[int], cost: List[int]) -> int:
        # we want to maximize our tank before the highest cost
        # this is a tactic, not really an algorithm cause I can't prove it always works
        # what we can do instead is just check if we can start at each index
        # netGas = gas[i] - cost[i], if we are at negative, we know we can't use this
        # essentially Kadane's algorithm

        if sum(gas) < sum(cost):
            return -1

        netGas = 0
        startingStation = 0
        for i in range(len(gas)):
            currentGas = gas[i] - cost[i]
            netGas+=currentGas
            if netGas < 0:
                netGas = 0
                startingStation = i + 1
            
        return startingStation

    # ── Attempt 1 · 2026-09-09 ────────────────────────────────────────────
    def gasStation(self, gas: List[int], cost: List[int]) -> int:
        # from example 2, we notice sum of gas must be >= sum of cost
        if sum(gas) < sum(cost):
            return -1
        
        # a few theories:
        # 1. start with as much gas as possible, but this does not always work so it's out
        # 2. start after the highest cost, meaning this allows us time to get as much gas as possible before we get there
        # so going with 2 is like doing maximum subarray basically, so variation of Kadane
        # e.g. if our net gain is less than 0, reset it
        totalGas = 0
        result = 0
        for i in range(len(gas)):
            netGas = gas[i] - cost[i]
            totalGas+=netGas
            # if we can't start here, go next
            if totalGas < 0:
                totalGas = 0
                result = i + 1
        
        return result
