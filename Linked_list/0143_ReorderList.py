class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        mid=head
        right=head
        while right and right.next:
            mid=mid.next
            right=right.next.next
        second=mid.next
        prev=None
        mid.next=None
        while second:
            temp=second.next
            second.next=prev
            prev=second
            second=temp
        second=prev
        first=head
        while second:
            tem1=first.next
            tem2=second.next
            first.next=second
            second.next=tem1
            first=tem1
            second=tem2