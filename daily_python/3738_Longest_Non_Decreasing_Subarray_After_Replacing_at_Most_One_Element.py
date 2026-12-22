import os
import sys
from typing import List

class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        ans = 1
        pre = 0
        l, r = 0, 0
        while l < n:
            r = l
            while r + 1 < n and nums[r] <= nums[r + 1]:
                r += 1
            res = r - l + 1
            ans = max(ans, min(n, res + 1))
            if l > 0 and (res == 1 or pre == 1 or nums[l-2] <= nums[l] or nums[l-1] <= nums[l+1]):
                ans = max(ans, pre + res)
            pre = res
            l = r + 1
        return ans

def readDataSet(filename):
    dataset = []
    with open(filename, 'r') as file:
        content = file.read().strip()
        blocks = content.split('\n\n')
        for block in blocks:
            lines = block.split('\n')
            nums = list(map(int, lines[0].split('=')[1].strip()[1:-2].split(',')))
            dataset.append(nums)
    return dataset

if __name__ == '__main__':
    if len(sys.argv) == 1:
        filename = os.path.splitext(__file__)[0] + '.txt'
    else:
        filename = sys.argv[1]
    dataset = readDataSet(filename)
    results = []
    solution = Solution()
    for nums in dataset:
        results.append(solution.longestSubarray(nums))
    for index, result in enumerate(results):
        print(f'Example {index + 1} : {result}')