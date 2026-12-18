# 2. Add Two Numbers (Medium)
# https://leetcode.com/problems/add-two-numbers/
#
# Problem (in my words):
#   I get two linked lists. Each list is a number with its digits in
#   reverse order: the first node is the ones digit. I return the sum as a
#   list, in the same reverse order.
#   Example: l1 = [2,4,3], l2 = [5,6,4] -> [7,0,8]   (342 + 465 = 807)
#   Example: l1 = [0], l2 = [0] -> [0]
#   Example: l1 = [9,9,9,9,9,9,9], l2 = [9,9,9,9] -> [8,9,9,9,0,0,0,1]
#   Limits: 1 to 100 nodes in each list
#           0 <= Node.val <= 9
#           no leading zeros, except the number 0
#
# Keywords -> what to loop:
#   "linked list"    -> I walk node by node while one list has nodes or the
#                       carry is not 0.
#   "reverse order"  -> the ones digit comes first, so I add from the first node.

# 2. Add Two Numbers: Python version of 0002-add-two-numbers.java (same approach)
from typing import Optional


# Definition for singly-linked list. LeetCode provides this class.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        tmp_l1 = l1
        tmp_l2 = l2

        carry = 0
        current_node = None
        head = None

        while (tmp_l1 is not None) or (tmp_l2 is not None) or carry != 0:
            row_num = 0
            to_save = 0
            if tmp_l1 is not None:
                row_num += tmp_l1.val
                tmp_l1 = tmp_l1.next

            if tmp_l2 is not None:
                row_num += tmp_l2.val
                tmp_l2 = tmp_l2.next
            to_save = (row_num + carry) % 10  # the digit to keep
            carry = (row_num + carry) // 10   # the carry
            if current_node is None:
                current_node = ListNode(to_save)
                head = current_node
            else:
                current_node.next = ListNode(to_save)
                current_node = current_node.next

        return head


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
    assert to_list(s.addTwoNumbers(build([2, 4, 3]), build([5, 6, 4]))) == [7, 0, 8]
    assert to_list(s.addTwoNumbers(build([0]), build([0]))) == [0]
    assert to_list(s.addTwoNumbers(build([9, 9, 9, 9, 9, 9, 9]), build([9, 9, 9, 9]))) == [8, 9, 9, 9, 0, 0, 0, 1]
    # final carry
    assert to_list(s.addTwoNumbers(build([5]), build([5]))) == [0, 1]
    # too many digits for any Java number type
    assert to_list(s.addTwoNumbers(build([1] + [0] * 99 + [1]), build([5]))) == [6] + [0] * 99 + [1]
    print("2 Add Two Numbers: all tests passed")
