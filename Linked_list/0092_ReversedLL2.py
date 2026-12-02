class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:
        dummy=ListNode(0,head)
        prev1=dummy
        cur=head
        for i in range (left-1):
            prev1=cur
            cur=cur.next
        prev=None
        for i in range (right-left+1):
            temp=cur.next
            cur.next=prev
            prev=cur
            cur=temp
        prev1.next.next=cur
        prev1.next=prev
        return dummy.next