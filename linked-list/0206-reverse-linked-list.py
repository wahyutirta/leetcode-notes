# 206. Reverse Linked List (Easy)
# https://leetcode.com/problems/reverse-linked-list/
#
# Problem (in my words):
#   I get the head of a linked list. I reverse the list, and I return the
#   new head.
#   Example: [1,2,3,4,5] -> [5,4,3,2,1]
#   Example: [1,2] -> [2,1]
#   Example: [] -> []
#   Limits: 0 to 5000 nodes
#           -5000 <= Node.val <= 5000
#
# Keywords -> what to loop:
#   "linked list"  -> I walk node by node until null.
#   "reverse"      -> bookmark next, turn curr.next, move prev, move curr.

# 206. Reverse Linked List: Python version of 0206-reverse-linked-list.java (same approach)
from typing import Optional


# Definition for singly-linked list. LeetCode provides this class.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        current = head
        next_head = None

        while current is not None:
            next_head = current.next

            current.next = prev
            prev = current
            current = next_head

        return prev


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
    assert to_list(s.reverseList(build([1, 2, 3, 4, 5]))) == [5, 4, 3, 2, 1]
    assert to_list(s.reverseList(build([1, 2]))) == [2, 1]
    assert to_list(s.reverseList(build([1]))) == [1]
    assert to_list(s.reverseList(build([]))) == []
    print("206 Reverse Linked List: all tests passed")
