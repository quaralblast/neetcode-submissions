'''
go through list and count occurrences
go through list and insert highest at front
'''
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        occurrances = defaultdict(int)
        topkfreq = []
        nums.insert(0,float('-inf'))
        
        for i in nums:
            occurrances[i] += 1

        for i in range(k):
            highest = nums[0]

            for j in occurrances:
                if j not in topkfreq and occurrances[j] >= occurrances[highest]:
                    highest = j
            topkfreq.append(highest)

        return topkfreq