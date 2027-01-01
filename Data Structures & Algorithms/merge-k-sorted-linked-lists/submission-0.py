# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        
        def merge(list1, list2):
            dummy = ListNode()
            curr = dummy
            while list1 and list2 :
                if list1.val < list2.val : 
                    curr.next = list1
                    list1 = list1.next
                else : 
                    curr.next = list2
                    list2 = list2.next

                curr = curr.next
            if list1 :
                curr.next = list1
            if list2 :
                curr.next = list2
            return dummy.next


        def mergeSort(lists):
            k = len(lists)
            if k == 0 :
                return None
            if k == 1 : 
                return lists[0]
            else :
                m = k // 2
                return merge(mergeSort(lists[:m]), mergeSort(lists[m:]))

        return mergeSort(lists)
        