# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

import heapq

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        heap=[]

        for i, node in enumerate(lists):
            if node: # we need node reference and index too, otherwise heap sorts by memory addr
                # store node details as tuple
                heapq.heappush(heap,(node.val,i,node))
        
        dummy=ListNode()
        curr=dummy

        while heap:# pop min item
            val,i,node=heapq.heappop(heap)
            curr.next=node
            curr=node
            node=node.next
            if node:
                heapq.heappush(heap,(node.val,i,node))
        
        return dummy.next
        