from __future__ import annotations
from typing import Tuple
from random import randint, seed

"""
Problem: Add two numbers
Difficulty: Medium
Source: https://leetcode.com/problems/add-two-numbers/description/

Approach:
Use recursion to add pairs of ListNode values.
"""

class ListNode:
    def __init__(self, val: int = 0, next: ListNode | None = None):
        self.val = val
        self.next = next

    @property
    def to_lst(self) -> list[int]:
        lst = []
        current_node: ListNode | None = self
        while current_node is not None:
            lst.append(current_node.val)
            current_node = current_node.next
        return lst

    @property
    def to_num(self) -> int:
        num = 0
        power = 0
        current_node: ListNode | None = self

        while current_node is not None:
            num += (current_node.val * 10**power)
            power += 1
            current_node = current_node.next

        return num


    @staticmethod
    def buildLinkedList(lst: list[int]) -> ListNode | None:
        if not lst:
            return None
        return ListNode._buildLinkedList(lst, 0, len(lst))

    @staticmethod
    def _buildLinkedList(lst: list[int], current_i: int, lst_len: int) -> ListNode | None:
        if current_i < lst_len:
            return ListNode(val=lst[current_i], next=ListNode._buildLinkedList(lst, current_i + 1, lst_len))
        return None


class Solution:


    # t1 and t2 are assumed to be single-digit integers (0-9)
    def _sumWithCarry(self, t1: int, t2: int) -> Tuple[int, int]:
        return ((t1 + t2) % 10, (t1 + t2) // 10) 


    def addTwoNumbers(self, l1: ListNode, l2: ListNode) -> ListNode:
        return self._addTwoNumbers(l1, l2, 0)


    def _addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None, carry: int) -> ListNode | None:

        if l1 is None and l2 is None:
            return None

        v1 = 0 if l1 is None else l1.val
        v2 = 0 if l2 is None else l2.val

        _sum, next_carry = self._sumWithCarry(v1, v2)
        _sum += carry

        next_l1 = None if l1 is None else l1.next
        next_l2 = None if l2 is None else l2.next
        
        return ListNode(
            val=_sum,
            next=self._addTwoNumbers(next_l1, next_l2, next_carry)
        )

_seed = 45
seed(_seed)
solution = Solution()

for _ in range(10):
    lst_1 = [randint(0, 9) for _ in range(randint(5, 12))]
    lst_2 = [randint(0, 9) for _ in range(randint(10, 20))]

    lst_node_1 = ListNode.buildLinkedList(lst_1)
    lst_node_2 = ListNode.buildLinkedList(lst_2)

    result_node = solution.addTwoNumbers(lst_node_1, lst_node_2)

    print(f"{lst_node_1.to_num} + {lst_node_2.to_num} = {result_node.to_num}")
    assert lst_node_1.to_num + lst_node_2.to_num == result_node.to_num

lst_1 = [2, 4, 3]
lst_2 = [5, 6, 4]

lst_node_1 = ListNode.buildLinkedList(lst_1)
lst_node_2 = ListNode.buildLinkedList(lst_2)

result_node = solution.addTwoNumbers(lst_node_1, lst_node_2)

print(f"{lst_node_1.to_num} + {lst_node_2.to_num} = {result_node.to_num}")
assert lst_node_1.to_num + lst_node_2.to_num == result_node.to_num