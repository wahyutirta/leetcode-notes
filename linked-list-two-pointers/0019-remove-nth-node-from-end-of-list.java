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
    public ListNode removeNthFromEnd(ListNode head, int n) {
        // ListNode prev = null;
        ListNode dummyNode = new ListNode(0);
        dummyNode.next = head;
        ListNode curr = dummyNode;
        ListNode nextNode = dummyNode;
        int gapToMove = 0;

        while(nextNode != null) {
            nextNode = nextNode.next;
            gapToMove = gapToMove + 1;

            if(gapToMove > n + 1) {
                curr = curr.next;
                gapToMove = gapToMove - 1;
            }

            if (nextNode == null) {
                ListNode toRemove = curr.next;
                if (toRemove != null) {
                    curr.next = toRemove.next;
                }
            }
        }
        return dummyNode.next;
    }
}
