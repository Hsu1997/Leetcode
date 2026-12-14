import os
import sys
from typing import List

class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        ans = 0
        dp = grid[0]
        for i in range(1, m):
            res = grid[i][:]
            for j in range(1, n - 1):
                res[j] = min(dp[j-1], dp[j], dp[j+1]) + 1 if grid[i][j] == 1 else 0
                ans += max(res[j] - 1, 0)
            dp = res
        dp = grid[m-1]
        for i in range(m - 2, -1, -1):
            res = grid[i][:]
            for j in range(1, n - 1):
                res[j] = min(dp[j-1], dp[j], dp[j+1]) + 1 if grid[i][j] == 1 else 0
                ans += max(res[j] - 1, 0)
            dp = res
        return ans

def readDataSet(filename):
    dataset = []
    with open(filename, 'r') as file:
        content = file.read().strip()
        blocks = content.split('\n\n')
        for block in blocks:
            lines = block.split('\n')
            grid = [list(map(int, row.split(','))) for row in lines[0].split('=')[1].strip()[2:-3].split('},{')]
            dataset.append(grid)
    return dataset

if __name__ == '__main__':
    if len(sys.argv) == 1:
        filename = os.path.splitext(__file__)[0] + '.txt'
    else:
        filename = sys.argv[1]
    dataset = readDataSet(filename)
    results = []
    solution = Solution()
    for grid in dataset:
        results.append(solution.countPyramids(grid))
    for index, result in enumerate(results):
        print(f'Example {index + 1} : {result}')