/*
 * 19. Remove Nth Node From End of List (Medium)
 * https://leetcode.com/problems/remove-nth-node-from-end-of-list/
 *
 * Problem (in my words):
 *   I get the head of a linked list and a number n. I remove the n-th node
 *   from the end, and I return the head.
 *   Example: [1,2,3,4,5], n = 2 -> [1,2,3,5]
 *   Example: [1], n = 1 -> []
 *   Example: [1,2], n = 1 -> [1]
 *   Limits: 1 <= number of nodes <= 30
 *           0 <= Node.val <= 100
 *           1 <= n <= number of nodes
 *
 * Keywords -> what to loop:
 *   "linked list"   -> I walk node by node until null.
 *   "from the end"  -> two pointers with a gap of n + 1, from a dummy node.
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
