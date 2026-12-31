"""
You are given two non-empty linked lists representing two non-negative integers. The digits are stored in reverse order, and each of their nodes contains a single digit. Add the two numbers and return the sum as a linked list.

You may assume the two numbers do not contain any leading zero, except the number 0 itself.

Example 1:

Input: l1 = [2,4,3], l2 = [5,6,4]
Output: [7,0,8]
Explanation: 342 + 465 = 807.

Example 2:

Input: l1 = [0], l2 = [0]
Output: [0]

Example 3:

Input: l1 = [9,9,9,9,9,9,9], l2 = [9,9,9,9]
Output: [8,9,9,9,0,0,0,1]

Constraints:

    The number of nodes in each linked list is in the range [1, 100].
    0 <= Node.val <= 9
    It is guaranteed that the list represents a number that does not have leading zeros.
"""
# Definition for singly-linked list.
from typing import Optional

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:

    # ── Attempt · 2026-12-31 ──────────────
    def addTwoNumbers_20261231(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        # since it is in reverse order
        # we need pointers at each without going to the end
        # we are returning a linked list, so we need to create a new list
        # this means we should use a dummy node
        # keep track of a carry
        # add until and condition fails on the two pointers
        # then put the longer one at the end

        dummy = ListNode(-1)

        l1_ptr, l2_ptr = l1, l2
        
        result_ptr = dummy
        
        carry = 0
        
        while l1_ptr and l2_ptr:
            # use the current carry before setting it
            current_value = (l1_ptr.val + l2_ptr.val + carry) % 10
            # set the carry for next run
            carry = (l1_ptr.val + l2_ptr.val + carry) // 10
            result_ptr.next = ListNode(current_value)
            result_ptr = result_ptr.next
            l1_ptr = l1_ptr.next
            l2_ptr = l2_ptr.next

        # now that we know there is only one list left, we just do the same thing again

        def append_list(node):
            nonlocal carry, result_ptr
            while node:
                current_value = (node.val + carry) % 10
                carry = (node.val + carry) // 10
                result_ptr.next = ListNode(current_value)
                result_ptr = result_ptr.next
                node = node.next

        append_list(l1_ptr)
        append_list(l2_ptr)

        # now for scenario of [9] + [1], we need to append something in front still
        # so if we see carry is 1, we append 1 to the end
        if carry == 1:
            result_ptr.next = ListNode(1)

        return dummy.next

    # ── Attempt · 2026-12-21 ──────────────
    def addTwoNumbers_20261221(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        # we are given each number in reverse order
        # so we just add from the beginning while both exist
        # do carries, then when it is no longer available, we just append the other
        # we use a dummy header because we are creating a linked list
        
        dummy_header = ListNode(-1)        
        l1_ptr = l1
        l2_ptr = l2
        dummy_ptr = dummy_header
        carry = 0
        while l1_ptr and l2_ptr:
            current_value = l1_ptr.val + l2_ptr.val + carry
            if current_value >= 10:
                carry = 1
            else:
                carry = 0
            current_value = (current_value) % 10
            dummy_ptr.next = ListNode(current_value)
            l1_ptr = l1_ptr.next
            l2_ptr = l2_ptr.next
            dummy_ptr = dummy_ptr.next
            
        # now that one of them is not existing
        # just put the rest into the list
        # actually they are the same code, so let's just write a helper
        def extend_linked_list(ptr):
            # we use variables not in this function, need to do nonlocal
            nonlocal carry, dummy_ptr
            while ptr:
                current_value = ptr.val + carry
                if current_value >= 10:
                    carry = 1
                else:
                    carry = 0
                current_value = (current_value) % 10
                dummy_ptr.next = ListNode(current_value)
                ptr = ptr.next
                dummy_ptr = dummy_ptr.next

        extend_linked_list(l1_ptr)
        extend_linked_list(l2_ptr)

        # handle left over carry
        if carry == 1:
            dummy_ptr.next = ListNode(carry)

        return dummy_header.next

    # ── Attempt · 2026-08-04 ──────────────
    def addTwoNumbers_20260804(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        # the numbers are reversed
        # so we add from the front
        l1t = l1
        l2t = l2
        carry = 0
        
        # use a dummy as result
        dummy = ListNode(-1)
        result = dummy
        # while both have value
        while l1t and l2t:
            # use the carry
            value = l1t.val + l2t.val + carry
            nodeValue = value % 10
            newNode = ListNode(nodeValue)
            result.next = newNode
            result = result.next
            # calc next carry
            carry = value // 10
            l1t = l1t.next
            l2t = l2t.next
        
        # if either l1t or l2t are not None, we just add them to the end
        while l1t:
            value = l1t.val + carry
            nodeValue = value % 10
            newNode = ListNode(nodeValue)
            result.next = newNode
            result = result.next
            carry = value // 10
            l1t = l1t.next
        while l2t:
            value = l2t.val + carry
            nodeValue = value % 10
            newNode = ListNode(nodeValue)
            result.next = newNode
            result = result.next
            carry = value // 10
            l2t = l2t.next
        
        if carry == 1:
            result.next = ListNode(1)

        return dummy.next

    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        # so we have to go to the end of both linked list. this screams postorder recursion
        # on re-read, it actually says the linked list is in reverse order
        # so we don't need to do that at all
        # in that case, we will do while both nodes exist

        l1t = l1
        l2t = l2
        carryover = 0
        resultList = ListNode(-1)
        resultTraversal = resultList

        # because this is in reverse order, this works regardless of size
        while l1t and l2t:
            digitSum = l1t.val + l2t.val
            digitSum+=carryover
            # only special case is if they add to above 10
            if digitSum >= 10:
                carryover = 1
            else:
                carryover = 0
            resultNode = ListNode(digitSum%10)
            resultTraversal.next = resultNode
            resultTraversal = resultTraversal.next
            l1t = l1t.next
            l2t = l2t.next
        
        # now that we are here, we should check if either of l1t or l2t are not None
        while l1t:
            digitSum = l1t.val + carryover
            if digitSum >= 10:
                carryover = 1
            else:
                carryover = 0
            resultNode = ListNode(digitSum%10)
            resultTraversal.next = resultNode
            resultTraversal = resultTraversal.next
            l1t = l1t.next

        # now that we are here, we should check if either of l1t or l2t are not None
        while l2t:
            digitSum = l2t.val + carryover
            if digitSum >= 10:
                carryover = 1
            else:
                carryover = 0
            resultNode = ListNode(digitSum%10)
            resultTraversal.next = resultNode
            resultTraversal = resultTraversal.next
            l2t = l2t.next

        # if carryover is still one, we need to put a one at the end

        if carryover == 1:
            resultNode = ListNode(1)
            resultTraversal.next = resultNode
            resultTraversal = resultTraversal.next
        
        return resultList.next
    
    def addTwoNumbers_20260705_elegant(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        # slightly cleaner version of linked list arithmetic
        # since the above literally just does 3 loops with the same code
        l1t = l1
        l2t = l2
        carryover = 0
        dummyResultNode = ListNode(-1)
        dummyTraversal = dummyResultNode

        while l1t or l2t or carryover:
            l1tVal = l2tVal = 0
            if l1t:
                l1tVal = l1t.val
            if l2t:
                l2tVal = l2t.val
            digitSum = l1tVal + l2tVal + carryover
            if digitSum >= 10:
                carryover = 1
            else:
                carryover = 0
            resultNode = ListNode(digitSum%10)
            dummyTraversal.next = resultNode
            dummyTraversal = dummyTraversal.next
            if l1t:
                l1t = l1t.next
            if l2t:
                l2t = l2t.next
        
        return dummyResultNode.next
