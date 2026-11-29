/**
 * Definition for singly-linked list.
 * class ListNode {
 *     constructor(val = 0, next = null) {
 *         this.val = val;
 *         this.next = next;
 *     }
 * }
 */

class Solution {
    /**
     * @param {ListNode} head
     * @return {ListNode}
     */
    reverseList(head) {
        let ans = head
        let prev = null
        while (ans) {
            let temp = ans.next
            
            ans.next = prev
            prev = ans
            ans = temp

        }
        return prev
    }
}
