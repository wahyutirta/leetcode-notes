# 21. Merge Two Sorted Lists: Python version of 0021-merge-two-sorted-lists.java (same approach)
from typing import Optional


# Definition for singly-linked list. LeetCode provides this class.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        head_result = None
        tail_result = None
        tail_list1 = list1
        tail_list2 = list2

        while tail_list1 is not None or tail_list2 is not None:
            if tail_list1 is not None and tail_list2 is not None:
                if tail_list1.val <= tail_list2.val:
                    if head_result is None:
                        head_result = tail_list1
                        tail_result = tail_list1
                        tail_list1 = tail_list1.next
                    else:
                        tail_result.next = tail_list1
                        tail_result = tail_result.next
                        tail_list1 = tail_list1.next
                elif tail_list2.val <= tail_list1.val:
                    if head_result is None:
                        head_result = tail_list2
                        tail_result = tail_list2
                        tail_list2 = tail_list2.next
                    else:
                        tail_result.next = tail_list2
                        tail_result = tail_result.next
                        tail_list2 = tail_list2.next
            elif tail_list1 is not None:
                if head_result is None:
                    head_result = tail_list1
                    tail_result = tail_list1
                    tail_list1 = tail_list1.next
                else:
                    tail_result.next = tail_list1
                    tail_result = tail_result.next
                    tail_list1 = tail_list1.next
            else:
                if head_result is None:
                    head_result = tail_list2
                    tail_result = tail_list2
                    tail_list2 = tail_list2.next
                else:
                    tail_result.next = tail_list2
                    tail_result = tail_result.next
                    tail_list2 = tail_list2.next

        return head_result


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
    assert to_list(s.mergeTwoLists(build([1, 2, 4]), build([1, 3, 4]))) == [1, 1, 2, 3, 4, 4]
    assert to_list(s.mergeTwoLists(build([]), build([]))) == []
    assert to_list(s.mergeTwoLists(build([]), build([0]))) == [0]
    assert to_list(s.mergeTwoLists(build([5]), build([1, 2, 3]))) == [1, 2, 3, 5]
    print("21 Merge Two Sorted Lists: all tests passed")
