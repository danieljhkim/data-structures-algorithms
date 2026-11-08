import heapq
import random
import math
import bisect
from typing import *
from math import inf, factorial, gcd, lcm
from functools import lru_cache, cache
from heapq import heapify, heappush, heappop
from itertools import accumulate, permutations, combinations
from collections import Counter, deque, defaultdict, OrderedDict


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Node:
    def __init__(self, val=None, children=None):
        self.val = val
        self.children = children


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    # 3904. Smallest Stable Index II
    def firstStableIndex(self, nums: list[int], k: int) -> int:
        max_left, min_right = [], []
        big, small, N = -inf, inf, len(nums)
        for i in range(N):
            big = max(big, nums[i])
            small = min(small, nums[(N - i - 1)])
            max_left.append(big)
            min_right.append(small)

        min_right.reverse()
        for i in range(N):
            val = max_left[i] - min_right[i]
            if val <= k:
                return i
        return -1

    # 1882. Process Tasks Using Servers
    def assignTasks(self, servers: list[int], tasks: list[int]) -> list[int]:
        avail = [(w, i) for i, w in enumerate(servers)]
        heapq.heapify(avail)
        wait, ans, cur = [], [], 0

        for j, t in enumerate(tasks):
            cur = max(cur, j)
            if not avail:
                cur = max(cur, wait[0][0])
            while wait and wait[0][0] <= cur:
                _, w, i = heapq.heappop(wait)
                heapq.heappush(avail, (w, i))
            w, i = heapq.heappop(avail)
            ans.append(i)
            heapq.heappush(wait, (cur + t, w, i))
        return ans


def test_solution():
    s = Solution()


if __name__ == "__main__":
    test_solution()
