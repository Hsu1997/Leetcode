import os
import sys
import heapq
from typing import List

class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        n = len(nums)
        pos = {nums[x] : x for x in range(n)}
        for x, y in operations:
            nums[pos[x]] = y
            pos[y] = pos[x]
        return nums
    
def readDataSet(filename):
    dataset = []
    with open(filename, 'r') as file:
        content = file.read().strip()
        blocks = content.split('\n\n')
        for block in blocks:
            lines = block.split('\n')
            nums = list(map(int, lines[0].split('=')[1].strip()[1:-2].split(',')))
            operations = [list(map(int, operation.split(','))) for operation in lines[1].split('=')[1].strip()[2:-3].split('}, {')]
            dataset.append((nums, operations))
    return dataset

if __name__ == '__main__':
    if len(sys.argv) == 1:
        filename = os.path.splitext(__file__)[0] + '.txt'
    else:
        filename = sys.argv[1]
    dataset = readDataSet(filename)
    results = []
    solution = Solution()
    for nums, operations in dataset:
        results.append(solution.arrayChange(nums, operations))
    for index, result in enumerate(results):
        print(f'Example {index + 1} : {result}')