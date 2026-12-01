"""
Problem: Add two numbers
Difficulty: Medium
Source: https://leetcode.com/problems/add-two-numbers/description/

Approach:

"""

class ListNode:
    def __init__(self, val: int = 0, next: ListNode | None = None):
        self.val = val
        self.next = next

    @property
    def to_lst(self) -> list[int]:
        lst = []
        current_node = self
        while current_node is not None:
            lst.append(current_node.val)
            current_node = current_node.next
        return lst

    @staticmethod
    def buildLinkedList(lst: list[int]) -> ListNode:
        if not lst:
            raise ValueError("List should be non-empty")
        return ListNode._buildLinkedList(lst, 0, len(lst) - 1)

    @staticmethod
    def _buildLinkedList(lst: list[int], current_i: int, max_i: int) -> ListNode | None:
        if current_i <= max_i:
            return ListNode(value=lst[current_i], next=ListNode._buildLinkedList(lst, current_i + 1, max_i))
        return None




class Solution:

    def addTwoNumbers(self, l1: ListNode, l2: ListNode) -> ListNode: