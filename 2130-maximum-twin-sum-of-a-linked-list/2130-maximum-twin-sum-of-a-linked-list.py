# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def pairSum(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: int
        """
        a = []
        temp = head
        maxi = 0
        while temp:
            a.append(temp.val)
            temp = temp.next
        low , high = 0 , len(a)-1
        while low <= high:
            maxi = max(maxi,a[low]+a[high])
            low += 1
            high -= 1
        return maxi