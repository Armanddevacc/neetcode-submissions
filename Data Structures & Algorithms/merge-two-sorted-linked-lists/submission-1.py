# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        out = None
        if not list1 and not list2 :
            return out
        if not list1 :
            return list2
        elif not list2 :
            return list1
        elif list1.val > list2.val :
            out = ListNode(list2.val, self.mergeTwoLists(list1, list2.next))
        else :
            out = ListNode(list1.val, self.mergeTwoLists(list1.next, list2))

        return out
        