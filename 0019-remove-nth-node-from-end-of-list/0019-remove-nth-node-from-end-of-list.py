# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        temp=ListNode(0)
        temp.next=head
        p=temp
        q=temp
        if head.next is None:
            return None
        for _ in range(n):
            q=q.next
        while q.next is not None:
            q=q.next
            p=p.next
        
        p.next=p.next.next
        return temp.next

        