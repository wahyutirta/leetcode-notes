/*
 * 206. Reverse Linked List (Easy)
 * https://leetcode.com/problems/reverse-linked-list/
 *
 * Problem (in my words):
 *   I get the head of a linked list. I reverse the list, and I return the
 *   new head.
 *   Example: [1,2,3,4,5] -> [5,4,3,2,1]
 *   Example: [1,2] -> [2,1]
 *   Example: [] -> []
 *   Limits: 0 to 5000 nodes
 *           -5000 <= Node.val <= 5000
 *
 * Keywords -> what to loop:
 *   "linked list"  -> I walk node by node until null.
 *   "reverse"      -> bookmark next, turn curr.next, move prev, move curr.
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
    public ListNode reverseList(ListNode head) {
        ListNode prev = null;
        ListNode current = head;
        ListNode nextHead = null;

        while(current != null) {
            nextHead = current.next;

            current.next = prev;
            prev = current;
            current = nextHead;
        }

        return prev;
    }
}
