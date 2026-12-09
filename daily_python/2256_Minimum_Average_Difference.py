import os
import sys
from typing import List

class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        total = sum(nums)
        res = 0
        ans = n
        mind = total + 1
        for i in range(n - 1):
            res += nums[i]
            total -= nums[i]
            if abs(res // (i + 1) - total // (n - i - 1)) < mind:
                ans = i
                mind = abs(res // (i + 1) - total // (n - i - 1))
        res += nums[n - 1]
        if abs(res // n) < mind:
            return n - 1
        return ans
    
def readDataSet(filename):
    dataset = []
    with open(filename, 'r') as file:
        content = file.read().strip()
        blocks = content.split('\n\n')
        for block in blocks:
            lines = block.split('\n')
            nums = list(map(int,lines[0].split('=')[1].strip()[1:-2].split(',')))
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
        results.append(solution.minimumAverageDifference(nums))
    for index, result in enumerate(results):
        print(f'Example {index + 1} : {result}')