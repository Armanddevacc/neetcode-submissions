# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head :
            return head
        out = ListNode(head.val)
        
        cur = head
        while cur :
            cur = cur.next
            if cur : out = ListNode(cur.val, out)
        return out