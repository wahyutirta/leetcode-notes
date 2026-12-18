# 19. Remove Nth Node From End of List (Medium)
# https://leetcode.com/problems/remove-nth-node-from-end-of-list/
#
# Problem (in my words):
#   I get the head of a linked list and a number n. I remove the n-th node
#   from the end, and I return the head.
#   Example: [1,2,3,4,5], n = 2 -> [1,2,3,5]
#   Example: [1], n = 1 -> []
#   Example: [1,2], n = 1 -> [1]
#   Limits: 1 <= number of nodes <= 30
#           0 <= Node.val <= 100
#           1 <= n <= number of nodes
#
# Keywords -> what to loop:
#   "linked list"   -> I walk node by node until null.
#   "from the end"  -> two pointers with a gap of n + 1, from a dummy node.

# 19. Remove Nth Node From End of List: Python version of 0019-remove-nth-node-from-end-of-list.java (same approach)
from typing import Optional


# Definition for singly-linked list. LeetCode provides this class.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # prev = None
        dummy_node = ListNode(0)
        dummy_node.next = head
        curr = dummy_node
        next_node = dummy_node
        gap_to_move = 0

        while next_node is not None:
            next_node = next_node.next
            gap_to_move = gap_to_move + 1

            if gap_to_move > n + 1:
                curr = curr.next
                gap_to_move = gap_to_move - 1

            if next_node is None:
                to_remove = curr.next
                if to_remove is not None:
                    curr.next = to_remove.next
        return dummy_node.next


if __name__ == "__main__":
    def build(values):
        dummy = ListNode()
        tail = dummy
        for v in values:
            tail.next = ListNode(v)
            tail = tail.next
        return dummy.next

    def to_list(node):
        out = []
        while node is not None:
            out.append(node.val)
            node = node.next
        return out

    s = Solution()
    assert to_list(s.removeNthFromEnd(build([1, 2, 3, 4, 5]), 2)) == [1, 2, 3, 5]
    assert to_list(s.removeNthFromEnd(build([1]), 1)) == []
    assert to_list(s.removeNthFromEnd(build([1, 2]), 1)) == [1]
    # removing the head
    assert to_list(s.removeNthFromEnd(build([1, 2]), 2)) == [2]
    assert to_list(s.removeNthFromEnd(build([1, 2, 3, 4, 5]), 5)) == [2, 3, 4, 5]
    print("19 Remove Nth Node From End of List: all tests passed")
