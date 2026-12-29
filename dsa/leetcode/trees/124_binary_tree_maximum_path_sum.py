"""
A path in a binary tree is a sequence of nodes where each pair of adjacent nodes in the sequence has an edge connecting them. A node can only appear in the sequence at most once. Note that the path does not need to pass through the root.

The path sum of a path is the sum of the node's values in the path.

Given the root of a binary tree, return the maximum path sum of any non-empty path.

Example 1:

Input: root = [1,2,3]
Output: 6
Explanation: The optimal path is 2 -> 1 -> 3 with a path sum of 2 + 1 + 3 = 6.

Example 2:

Input: root = [-10,9,20,null,null,15,7]
Output: 42
Explanation: The optimal path is 15 -> 20 -> 7 with a path sum of 15 + 20 + 7 = 42.

Constraints:

    The number of nodes in the tree is in the range [1, 3 * 104].
    -1000 <= Node.val <= 1000
"""
# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
import math
from typing import Optional


class Solution:

    # ── Attempt · 2026-12-28 ──────────────
    def maxPathSum_20261228(self, root: Optional[TreeNode]) -> int:
        # we have a few choices here
        # left, right, left + right
        # we don't care for either sides if they are negative
        # we can't just blindly add left and right but this is clearly postorder
        # since we have to get the leaf first to get the children's sum
        # we need a max, so we need a helper and an outside variable
        max_path = -math.inf

        def postorder_dfs(node):
            nonlocal max_path
            # hit the bottom, return 0
            if not node:
                return 0

            # first run to return here would be at the leaf
            # we don't care for negatives so do max of 0 and the value
            left_value = max(0,postorder_dfs(node.left))
            right_value = max(0,postorder_dfs(node.right))

            # update max path
            max_path = max(max_path, node.val + left_value + right_value)
            
            # pass max of either of these + current node back up to caller
            return node.val + max(left_value, right_value)

        postorder_dfs(root)
        return max_path

    # ── Attempt · 2026-12-04 ──────────────
    def maxPathSum_20261204(self, root: Optional[TreeNode]) -> int:
        # we are saying we want to do the max sum of left + parent + max sum of right and keep track of a maximum value
        # this means we need a helper to keep track
        # this is postorder since we want to know the max of the leaves before making a decision on the current

        # since, value can be -1000, initialize max to -math.inf
        maximum_path = -math.inf

        def dfs(node):
            nonlocal maximum_path
            if not node:
                return 0

            # first time we are here, this is a leaf node
            left_max = max(0,dfs(node.left))
            right_max = max(0,dfs(node.right))
            current_max = node.val + left_max + right_max
            maximum_path = max(maximum_path, current_max)
            # we don't pass everything back, we pass the max of left and right
            return node.val + max(left_max, right_max)
            

        dfs(root)
        return maximum_path

    # ── Attempt · 2026-09-03 ──────────────
    def maxPathSum_20260903(self, root: Optional[TreeNode]) -> int:
        # we want basically a max left and a max right and then add them
        maxSum = -math.inf
        def dfs(root):
            nonlocal maxSum
            if not root:
                return 0
            
            # if either size has sum of less than 0, just don't include it
            leftSide = max(0,dfs(root.left))
            rightSide = max(0,dfs(root.right))
            maxSum = max(maxSum, root.val + leftSide + rightSide)
            return root.val + max(leftSide, rightSide)
        
        dfs(root)
        return maxSum # type: ignore

    # ── Attempt · 2026-08-21 ──────────────
    # ── RECOGNITION — fill BEFORE coding, before the coach says anything ──
    #   shape cues seen →
    #   technique →
    #   discriminator (why this, not the nearest neighbour) →
    def maxPathSum_20260821(self, root: Optional[TreeNode]) -> int:
        # looks like we need to keep track of a maxSum
        # compare and update it as we go through the DFS
        maxSum = -math.inf

        def findMaxSum(node):
            nonlocal maxSum
            if not node:
                return 0
            
            # if leftSum is less than 0, we don't include leftSum
            leftSum = findMaxSum(node.left)
            # if rightSum is less than 0, we don't include rightSum
            rightSum = findMaxSum(node.right)

            leftSum = max(0, leftSum)
            rightSum = max(0, rightSum)

            maxSum = max(maxSum, node.val + leftSum + rightSum)
            return node.val + max(leftSum, rightSum)
        
        findMaxSum(root)
        return maxSum # type: ignore

    # ── Attempt · 2026-07-23 ──────────────
    def maxPathSum_20260723(self, root: Optional[TreeNode]) -> int:
        maxSum = -math.inf

        def dfs(node):
            nonlocal maxSum
            if not node:
                return 0
            
            leftSum = max(0,dfs(node.left))
            rightSum = max(0,dfs(node.right))
            maxSum = max(maxSum, node.val + leftSum + rightSum)
            return max(node.val + leftSum, node.val + rightSum)
        
        dfs(root)
        return maxSum # type: ignore

    # ── Attempt · 2026-07-13 ──────────────
    def maxPathSum_20260713(self, root: Optional[TreeNode]) -> int:
        maxPath = -math.inf

        def postorderDFS(node):
            nonlocal maxPath
            # DFS problem
            # need to keep track of max I believe so we can just pass that through the recursion

            if not node:
                return 0
            
            leftSum = max(postorderDFS(node.left),0)
            rightSum = max(postorderDFS(node.right),0)

            maxPath = max(maxPath, node.val + leftSum + rightSum)

            return node.val + max(leftSum, rightSum)
        
        postorderDFS(root)
        return maxPath # type: ignore

    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        # so this is definitely DFS since we can only go down a path and not repeat
        # and we basically wanna do max(leftPath, rightPath) to pass to the root
        # so postorder DFS

        maxPath = -math.inf

        def dfs(node):
            nonlocal maxPath
            if not node:
                return 0

            # add max to remove any negative sums
            leftPath = max(dfs(node.left),0)
            rightPath = max(dfs(node.right),0)

            maxPath = max(maxPath, node.val + leftPath + rightPath)

            return node.val + max(leftPath, rightPath)
        
        dfs(root)
        return maxPath # type: ignore
