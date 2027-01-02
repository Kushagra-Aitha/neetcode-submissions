# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        length=0
        curr=head
        while curr:
            length+=1
            curr=curr.next
        
        if length==1:
            return None
        
        remove=length-n+1 # Which node to remove from start position

        if remove==1:
            return head.next

        p=1
        prev=None
        curr=head
        while p!=remove:
            p+=1
            prev=curr
            curr=curr.next
        prev.next=curr.next

        return head     # Return entire list

            


        

        