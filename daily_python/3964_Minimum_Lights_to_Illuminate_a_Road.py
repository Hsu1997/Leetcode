import os
import sys
from typing import List

class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        reachable = -1
        for i in range(n):
            if lights[i] > 0:
                reachable = max(reachable, i + lights[i])
            elif i > reachable:
                lights[i] = -1
        reachable = n
        for i in range(n - 1, -1, -1):
            if lights[i] > 0:
                reachable = min(reachable, i - lights[i])
            elif lights[i] < 0 and i >= reachable:
                lights[i] = 0
        l = 0
        ans = 0
        for i in range(n):
            if lights[i] == -1:
                l += 1
            else:
                ans += (l + 2) // 3
                l = 0
        ans += (l + 2) // 3
        return ans
    
def readDataSet(filename):
    dataset = []
    with open(filename, 'r') as file:
        content = file.read().strip()
        blocks = content.split('\n\n')
        for block in blocks:
            lines = block.split('\n')
            lights = list(map(int, lines[0].split('=')[1].strip()[1:-2].split(',')))
            dataset.append(lights)
    return dataset

if __name__ == '__main__':
    if len(sys.argv) == 1:
        filename = os.path.splitext(__file__)[0] + '.txt'
    else:
        filename = sys.argv[1]
    dataset = readDataSet(filename)
    results = []
    solution = Solution()
    for lights in dataset:
        results.append(solution.minLights(lights))
    for index, result in enumerate(results):
        print(f'Example {index + 1} : {result}')