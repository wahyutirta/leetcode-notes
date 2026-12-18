/*
 * 2. Add Two Numbers (Medium)
 * https://leetcode.com/problems/add-two-numbers/
 *
 * Problem (in my words):
 *   I get two linked lists. Each list is a number with its digits in
 *   reverse order: the first node is the ones digit. I return the sum as a
 *   list, in the same reverse order.
 *   Example: l1 = [2,4,3], l2 = [5,6,4] -> [7,0,8]   (342 + 465 = 807)
 *   Example: l1 = [0], l2 = [0] -> [0]
 *   Example: l1 = [9,9,9,9,9,9,9], l2 = [9,9,9,9] -> [8,9,9,9,0,0,0,1]
 *   Limits: 1 to 100 nodes in each list
 *           0 <= Node.val <= 9
 *           no leading zeros, except the number 0
 *
 * Keywords -> what to loop:
 *   "linked list"    -> I walk node by node while one list has nodes or the
 *                       carry is not 0.
 *   "reverse order"  -> the ones digit comes first, so I add from the first node.
 */

/**
 * Definition for singly-linked list.
 * public class ListNode {
 *     int val;
 *     ListNode next;
 *     ListNode() {}
 *     ListNode(int val) { this.val = val; }
 *     ListNode(int val, ListNode next) { this.val = val; this.next = next; }
 * }
 */
class Solution {
    public ListNode addTwoNumbers(ListNode l1, ListNode l2) {
        ListNode tmp_l1 = l1;
        ListNode tmp_l2 = l2;

        Integer carry = 0;
        ListNode current_node = null;
        ListNode head = null;

        while ((tmp_l1 != null) || (tmp_l2 != null) || carry != 0) {
            int row_num = 0;
            int to_save = 0;
            if (tmp_l1 != null) {
                row_num += tmp_l1.val;
                tmp_l1 = tmp_l1.next;
            }

            if (tmp_l2 != null) {
                row_num += tmp_l2.val;
                tmp_l2 = tmp_l2.next;
            }
            to_save = (row_num + carry) % 10; // the digit to keep
            carry = (row_num + carry) / 10;   // the carry
            if (current_node == null) {
                current_node = new ListNode(to_save);
                head = current_node;
            } else {
                current_node.next = new ListNode(to_save);
                current_node = current_node.next;
            }
        }

        return head;
    }
}
