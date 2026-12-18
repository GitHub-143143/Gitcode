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
        for i in range(len(a)//2):
            maxi = max(maxi,a[i]+a[-1-i])
        return maxi