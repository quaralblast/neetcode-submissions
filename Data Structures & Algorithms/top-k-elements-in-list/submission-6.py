'''
Based on occurrances not number

- way to count frequencies (default dict)
- we need k numbers so we go through list k times
- for each k find the highest frequency element not already in list
'''
from collections import defaultdict
import math

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        out = []   
        occurrances = defaultdict(int)

        for num in nums:
            occurrances[num] += 1
        
        for i in range(k):
            highest = -math.inf
            for idx, num in enumerate(nums):
                if occurrances[num] > occurrances[highest] and num not in out:
                    highest = num
            out.append(highest)

        return out