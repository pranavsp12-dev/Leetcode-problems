# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        carry=0
        sum=0
        temp=ListNode(0)
        curr=temp
        while l1 is not None or l2 is not None or carry>0:
            sum=carry
            if l1 is not None:
                sum+=l1.val
                l1=l1.next
            if l2 is not None:
                sum+=l2.val
                l2=l2.next
            digit=sum%10
            carry=sum//10
            curr.next=ListNode(digit)
            curr=curr.next
        return temp.next


            
            

        