/*
 * 21. Merge Two Sorted Lists (Easy)
 * https://leetcode.com/problems/merge-two-sorted-lists/
 *
 * Problem (in my words):
 *   I get two sorted linked lists. I join their nodes into one sorted list,
 *   and I return its head.
 *   Example: [1,2,4], [1,3,4] -> [1,1,2,3,4,4]
 *   Example: [], [] -> []
 *   Example: [], [0] -> [0]
 *   Limits: 0 to 50 nodes in each list
 *           -100 <= Node.val <= 100
 *           each list is sorted
 *
 * Keywords -> what to loop:
 *   "linked list"   -> I walk node by node while one list has nodes.
 *   "merge sorted"  -> each step takes the smaller node.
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
    public ListNode mergeTwoLists(ListNode list1, ListNode list2) {
        ListNode headResult = null;
        ListNode tailResult = null;
        ListNode tailList1 = list1;
        ListNode tailList2 = list2;

        while (tailList1 != null || tailList2 != null) {
            if (tailList1 != null && tailList2 != null) {
                if (tailList1.val <= tailList2.val) {
                    if (headResult == null) {
                        headResult = tailList1;
                        tailResult = tailList1;
                        tailList1 = tailList1.next;
                    } else {
                        tailResult.next = tailList1;
                        tailResult = tailResult.next;
                        tailList1 = tailList1.next;
                    }
                } else if (tailList2.val <= tailList1.val) {
                    if (headResult == null) {
                        headResult = tailList2;
                        tailResult = tailList2;
                        tailList2 = tailList2.next;
                    } else {
                        tailResult.next = tailList2;
                        tailResult = tailResult.next;
                        tailList2 = tailList2.next;
                    }
                }
            } else if (tailList1 != null) {
                if (headResult == null) {
                    headResult = tailList1;
                    tailResult = tailList1;
                    tailList1 = tailList1.next;
                } else {
                    tailResult.next = tailList1;
                    tailResult = tailResult.next;
                    tailList1 = tailList1.next;
                }
            } else {
                if (headResult == null) {
                    headResult = tailList2;
                    tailResult = tailList2;
                    tailList2 = tailList2.next;
                } else {
                    tailResult.next = tailList2;
                    tailResult = tailResult.next;
                    tailList2 = tailList2.next;
                }
            }
        }

        return headResult;
    }
}
