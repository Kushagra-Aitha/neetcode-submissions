# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow,fast=head,head.next

        while fast and fast.next:
            fast=fast.next.next
            slow=slow.next
        
        # temp1=head
        temp2=slow.next
        slow.next=None

        # Now need 2 pointers again
        # Reverse second half
        prev=None
        curr=temp2

        while curr:
            nxt=curr.next
            curr.next=prev
            prev=curr
            curr=nxt
        
        p1=head
        p2=prev

        # merge the halves
        while p2:
            nxt1 = p1.next
            nxt2 = p2.next

            p1.next = p2
            p2.next = nxt1

            p1=nxt1
            p2=nxt2

        

        