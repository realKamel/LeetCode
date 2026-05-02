from re import L
from typing import List, Optional


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def rotateRight(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:

        if k == 0 or head is None or head.next is None:
            return head

        list: List[int] = []

        temp = head

        while temp is not None:
            list.append(temp.val)
            temp = temp.next

        k %= len(list)

        if k == 0:
            return head
        
        index = len(list) - k
        
        newHead = ListNode(list[index])

        temp = newHead

        for i in range(index + 1, len(list)):
            temp.next = ListNode(list[i])
            temp = temp.next

        for i in range(0, index):
            temp.next = ListNode(list[i])
            temp = temp.next

        return newHead


test1 = ListNode(1, ListNode(2, ListNode(3, ListNode(4, ListNode(5)))))
# test1 = ListNode(1, ListNode(2))


result = Solution().rotateRight(head=test1, k=2)

while result is not None:
    print(result.val, end=" ")
    result = result.next
