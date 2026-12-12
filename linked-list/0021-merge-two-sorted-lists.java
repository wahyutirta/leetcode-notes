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
