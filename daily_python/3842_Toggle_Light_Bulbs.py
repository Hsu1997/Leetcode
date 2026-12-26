import os
import sys
from typing import List
from collections import Counter

class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        m = Counter(bulbs)
        ans = []
        for x, c in m.items():
            if c % 2 == 1:
                ans.append(x)
        ans.sort()
        return ans
    
def readDataSet(filename):
    dataset = []
    with open(filename, 'r') as file:
        content = file.read().strip()
        blocks = content.split('\n\n')
        for block in blocks:
            lines = block.split('\n')
            bulbs = list(int(x) for x in lines[0].split('=')[1].strip()[1:-2].split(','))
            dataset.append(bulbs)
    return dataset

if __name__ == '__main__':
    if len(sys.argv) == 1:
        filename = os.path.splitext(__file__)[0] + '.txt'
    else:
        filename = sys.argv[1]
    dataset = readDataSet(filename)
    results = []
    solution = Solution()
    for bulbs in dataset:
        results.append(solution.toggleLightBulbs(bulbs))
    for index, result in enumerate(results):
        print(f'Example {index + 1} : {result}')