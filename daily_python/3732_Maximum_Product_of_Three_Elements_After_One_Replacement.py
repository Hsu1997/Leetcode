import os
import sys
from typing import List

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        m1 = 0
        m2 = 0
        for i in nums:
            i = abs(i)
            if i > m1:
                m1, m2 = i, m1
            elif i > m2:
                m2 = i
        return m1 * m2 * 100000
    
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
        results.append(solution.maxProduct(nums))
    for index, result in enumerate(results):
        print(f'Example {index + 1} : {result}')