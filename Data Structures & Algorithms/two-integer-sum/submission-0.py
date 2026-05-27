'''
Hashmap
[3,4,5,6] 7
is 7-3 = 4 in hashmap?
no then add 3:0 to hashmap
is 7-4 = 3 in hashmap?
yes so return [hashmap[7-4],index]
'''

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i, j in enumerate(nums):
            print(target - j)
            if (target - j) in seen:
                return list([seen[target-j], i])
            seen[j] = i
         