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

    # 3364. Minimum Positive Sum Subarray
    def minimumSumSubarray(self, nums: List[int], l: int, r: int) -> int:
        prefix = [0]
        for n in nums:
            prefix.append(prefix[-1] + n)

        N = len(prefix)
        best = inf
        for i, n in enumerate(prefix):
            left = i + l
            right = i + r
            for j in range(left, right + 1):
                if j >= N:
                    break
                total = prefix[j] - n
                if total > 0:
                    best = min(best, total)
        return best if best is not inf else -1

    def countDominantElements(self, nums: list[int]) -> int:
        if len(nums) == 1:
            return 1
        ans = 0
        for i, n in enumerate(nums):
            cnt = total = 0
            if i > 0:
                total += nums[i - 1]
                cnt += 1
            if i < len(nums) - 1:
                total += nums[i + 1]
                cnt += 1
            if total / cnt <= n:
                ans += 1
        return ans

    def earliestActivationTimes(
        self, n: int, edges: list[list[int]], req: list[int]
    ) -> list[int]:
        adj = [[] for _ in range(n)]
        for u, v, d in edges:
            adj[u].append((d, v))

        heap = [(0, 0)]
        scores = [0] * n
        ans = [-1] * n
        req[0] = 1
        while heap:
            d, cur = heapq.heappop(heap)
            scores[cur] += 1
            if req[cur] == scores[cur] and ans[cur] == -1:
                ans[cur] = d
                for dist, nei in adj[cur]:
                    heapq.heappush(heap, (dist + d, nei))

        return ans

    def assignUmbrella(self, rain: list[int]) -> list[str]:
        ans = []
        a, b, N = 0, 0, len(rain)
        for i, n in enumerate(rain):
            if n == 1:
                if i < N - 1 and rain[i + 1] == 1 and a <= b:
                    a += 1
                    ans.append("Alice")
                else:
                    b += 1
                    ans.append("Bob")
            else:
                ans.append("None")
        return ans

    def minRange(self, a: int, b: int, c: int) -> int:
        find = lambda a, b, c: max(a, b, c) - min(a, b, c)

        def dfs(res):
            cur = find(*res)
            cands = [
                (res[1] + res[2], res[1], res[2]),
                (res[0], res[0] + res[2], res[2]),
                (res[0], res[1], res[0] + res[1]),
            ]
            for c in cands:
                if find(*c) < cur:
                    cur = min(cur, dfs(c))
            return cur

        return dfs((a, b, c))

    def minMergedInteger(self, nums: list[int]) -> int:
        def helper(left, right):
            shift = 10
            while shift <= right:
                shift *= 10
            return left * shift + right

        ans = inf
        for i in range(0, len(nums) - 1, 2):
            ans = min(ans, helper(nums[i], nums[i + 1]))

        return ans

    # 46. Permutations
    def permute(self, nums: List[int]) -> List[List[int]]:
        N = len(nums)
        ans = []

        def backtrack(cur, pos):
            if pos == N - 1:
                ans.append(list(cur))
                return
            for i in range(pos, N):
                cur[i], cur[pos] = cur[pos], cur[i]
                backtrack(cur, pos + 1)
                cur[i], cur[pos] = cur[pos], cur[i]

        backtrack(nums, 0)
        return ans

    # 46. Permutations
    def permute(self, nums: List[int]) -> List[List[int]]:
        N = len(nums)
        ans, dq = [], deque(nums)

        def backtrack(dq, cur):
            if len(cur) == N:
                ans.append(list(cur))
                return
            n = len(dq)
            for _ in range(n):
                cur.append(dq.pop())
                backtrack(dq, cur)
                dq.appendleft(cur.pop())

        backtrack(dq, [])
        return ans

    # 88. Merge Sorted Array
    def merge_2(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        dq = deque()
        idx1 = idx2 = 0

        while idx2 < n:
            val1 = inf if idx1 >= m else nums1[idx1]
            if dq:
                val1 = dq.popleft()
                if idx1 < m:
                    dq.append(nums1[idx1])

            if val1 <= nums2[idx2]:
                nums1[idx1] = val1
            else:
                nums1[idx1] = nums2[idx2]
                idx2 += 1
                if val1 is not inf:
                    dq.appendleft(val1)
            idx1 += 1

        while dq:
            if idx1 < m:
                dq.append(nums1[idx1])
            nums1[idx1] = dq.popleft()
            idx1 += 1

    # 88. Merge Sorted Array
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        nums1.reverse()
        idx, idx1, idx2 = (
            0,
            len(nums1) - m,  # wrong muscle memory: idx1 = len(nums1) - m - 1
            n - 1,
        )

        while idx1 < m + n and idx2 >= 0:
            if nums1[idx1] > nums2[idx2]:
                nums1[idx] = nums1[idx1]
                idx1 += 1
            else:
                nums1[idx] = nums2[idx2]
                idx2 -= 1
            idx += 1

        while idx2 >= 0:
            nums1[idx] = nums2[idx2]
            idx2 -= 1
            idx += 1

        nums1.reverse()

    # 198. House Robber
    def rob(self, nums: List[int]) -> int:  # top-down
        N = len(nums)

        @cache
        def dp(is_prev, cur):
            if cur == N:
                return 0

            res = dp(False, cur + 1)
            if is_prev:
                return res
            return max(dp(True, cur + 1) + nums[cur], res)

        return dp(False, 0)

    # 198. House Robber
    def rob(self, nums: List[int]) -> int:  # bottom-up recursion
        N = len(nums)
        dp = [[0, 0] for _ in range(N + 1)]
        dp[N - 1][1] = nums[-1]

        def recurs(cur):
            if cur == -1:
                return
            dp[cur][1] = max(dp[cur + 1][0] + nums[cur], dp[cur][1])
            dp[cur][0] = max(dp[cur + 1][0], dp[cur + 1][1])
            recurs(cur - 1)

        recurs(N - 2)
        return max(dp[0])

    # 198. House Robber
    def rob(self, nums: List[int]) -> int:  # topdown optimized
        N = len(nums)

        def dp(cur):  # returns: took, not_took
            if cur == N:
                return 0, 0
            yes, no = dp(cur + 1)
            return max(yes, no + nums[cur]), max(no, yes)

        return max(dp[0])

    # 75. Sort Colors
    def sortColors(self, nums: List[int]) -> None:  # dfs, just for fun
        N = len(nums)

        def dfs(idx, left, right):
            if idx == N:
                return N - 1
            n = nums[idx]
            nums[idx] = 1
            if n == 0:
                nums[left] = 0
                left += 1
            r = dfs(idx + 1, left, right)
            if n == 2:
                nums[r] = 2
                r -= 1
            return r

        dfs(0, 0, N - 1)


def test_solution():
    s = Solution()


if __name__ == "__main__":
    test_solution()
