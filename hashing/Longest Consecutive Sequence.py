from collections import defaultdict
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hashset = set(nums)
        final = 0
        for each in hashset:
            if (each-1) in hashset:
                continue
            curr = each
            res = 0
            while curr in hashset:
                res += 1
                curr += 1
            final = max(final, res) 
        return final
