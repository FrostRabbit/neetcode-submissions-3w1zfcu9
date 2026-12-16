# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists: return None
        def merge(l1,l2):
            head = cur = ListNode()
            while l1 and l2:
                if l1.val < l2.val:
                    cur.next = l1
                    l1 = l1.next
                else:
                    cur.next = l2
                    l2 = l2.next
                
                cur = cur.next
            if l1:
                cur.next = l1
            if l2:
                cur.next = l2
            return head.next
        n = len(lists)

        while n // 2 > 0:
            merged = []
            n = n // 2
            k = 0
            for i in range(n):
                a = lists[k]
                b = lists[k+1]
                merged.append(merge(a,b))
                k += 2
            
            if len(lists) % 2 == 1: merged.append(lists[-1])
            lists = merged
            n = len(lists)

        return lists[0]
