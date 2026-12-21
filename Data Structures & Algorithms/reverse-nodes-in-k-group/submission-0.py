# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy  = ListNode()
        dummy.next = head
        group_prev = dummy
        group_next = dummy

        while True:
            t = group_prev
            for _ in range(k):
                if t.next:
                    t = t.next
                else:
                    return dummy.next
            group_next = t.next
            h = group_prev.next
            pre = None
            cur = h
            for _ in range(k):
                nxt = cur.next
                cur.next = pre
                pre = cur
                cur = nxt

            group_prev.next = pre
            h.next = group_next

            group_prev = h
