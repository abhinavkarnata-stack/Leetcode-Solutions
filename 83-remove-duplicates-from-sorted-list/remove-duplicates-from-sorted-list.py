# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        # Duplicates are adjacent because the list is sorted.
        # Traverse with current while it and its next node exist.
        # If their values match, skip the next node; otherwise advance.
        # Return head. Time: O(n); extra space: O(1).
        current = head
        while current and current.next:
            if current.val == current.next.val:
                current.next = current.next.next
            else:
                current = current.next
        return head
        