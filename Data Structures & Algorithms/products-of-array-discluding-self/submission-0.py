'''
nums = [1,2,4,6]
out = [48, 24, 12, 8]

1*2*4*6 = 48

48 / 1 = 48
48 / 2 = 24
48 / 4 = 12
48 / 6 = 8

nums = [-1,0,1,2,3]
total  = 0 

0 / -1 = 0 
0 / 0
O(n^2) -> O(n)

Algo:
    if nums has a zero:
        get two products: one with every char one ommitting first seen zero
    else:
        get 1 product
    loop through nums again
        for num in nums
            if not zero
                append total / num to output
            if zero
                append total ommitting first seen zero
'''

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        out = []

        total = 1
        total_w_zero = 1

        if 0 in nums:
            zero_index = nums.index(0)
            for idx, num in enumerate(nums):
                if idx != zero_index:
                    total *= num
                    total_w_zero *= num
                else:
                    total *= num
        else:
            for num in nums:
                total *= num

        for num in nums:
            if num != 0:
                out.append(total // num)
            else:
                out.append(total_w_zero)
        
        return out