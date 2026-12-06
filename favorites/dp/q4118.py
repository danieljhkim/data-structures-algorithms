from functools import cache
from math import inf
import bisect

"""4118. Minimum Operations to Make Mountain Array I

You are given an integer array nums of length n.

In one operation, you may increment or decrement any element of nums by 1.

All elements of nums must remain positive (at least 1) after every operation.

An array is called a mountain array if there exists an index peak such that 0 < peak < n - 1 and:

nums[0] < nums[1] < ... < nums[peak]
nums[peak] > nums[peak + 1] > ... > nums[n - 1]
Return the minimum number of operations required to transform nums into a mountain array. If it is impossible, return -1.


similar question: 2263. Make Array Non-decreasing or Non-increasing
"""


class Solution:
    # 4118. Minimum Operations to Make Mountain Array I
    def minOperations(self, nums: list[int]) -> int:
        def _side_costs(vals):
            groups = []
            clamp_cost = total = 0
            costs, tops = [], []

            def median(g):
                return g[0][(len(g[0]) - 1) // 2]

            for c in vals:
                if c < 1:
                    clamp_cost += 1 - c
                    c = 1
                groups.append([[c], 0])
                while len(groups) > 1 and median(groups[-2]) > median(groups[-1]):
                    b, a = groups.pop(), groups.pop()
                    total -= a[1] + b[1]
                    merged = a[0]
                    for x in b[0]:
                        bisect.insort(merged, x)
                    m = merged[(len(merged) - 1) // 2]
                    cost = sum(abs(x - m) for x in merged)
                    groups.append([merged, cost])
                    total += cost
                costs.append(total + clamp_cost)
                tops.append(median(groups[-1]))
            return costs, tops

        n = len(nums)
        if n < 3:
            return -1
        L, topL = _side_costs([nums[i] - i for i in range(n)])
        Rr, tRr = _side_costs([nums[i] - (n - 1 - i) for i in range(n - 1, -1, -1)])
        R, topR = Rr[::-1], tRr[::-1]
        best = float("inf")
        for p in range(1, n - 1):
            need = max(
                topL[p - 1] + p, topR[p + 1] + (n - 1 - p)
            )  # peak above both sides
            best = min(best, L[p - 1] + R[p + 1] + max(0, need - nums[p]))
        return best

    # 2263. Make Array Non-decreasing or Non-increasing
    def convertArray(self, nums: list[int]) -> int:
        nset = sorted(set(nums))
        N, S = len(nums), len(nset)

        def helper(nums):
            @cache
            def dp(sid, idx):
                if idx == N:
                    return 0
                if sid == S:
                    return inf
                res = min(
                    dp(sid + 1, idx), dp(sid, idx + 1) + abs(nset[sid] - nums[idx])
                )
                return res

            res = dp(0, 0)
            dp.cache_clear()
            return res

        return min(helper(nums), helper(nums[::-1]))
