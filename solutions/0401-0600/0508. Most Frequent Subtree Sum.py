from collections import defaultdict
from typing import List, Optional

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findFrequentTreeSum(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []

        # A dictionary to store the frequency of each subtree sum
        freq = defaultdict(int)

        # A helper function to calculate the subtree sum recursively
        def get_subtree_sum(node):
            if not node:
                return 0

            subtree_sum = node.val + get_subtree_sum(node.left) + get_subtree_sum(node.right)
            freq[subtree_sum] += 1

            return subtree_sum

        get_subtree_sum(root)

        # Find the maximum frequency
        max_freq = max(freq.values())

        # Return all subtree sums with maximum frequency
        return [subtree_sum for subtree_sum in freq.keys() if freq[subtree_sum] == max_freq]
