import os
import sys
from typing import List

class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        ans = 0
        last_seen = [-1] * 26
        for i in range(n):
            curr = ord(s[i]) - ord('a')
            for c in range(26):
                if c == curr:
                    ans += i + 1
                else:
                    ans += last_seen[c] + 1
            last_seen[curr] = i
        return ans

def readDataSet(filename):
    dataset = []
    with open(filename, 'r') as file:
        content = file.read().strip()
        blocks = content.split('\n\n')
        for block in blocks:
            lines = block.split('\n')
            s = lines[0].split('=')[1].strip()[1:-2]
            dataset.append(s)
    return dataset

if __name__ == '__main__':
    if len(sys.argv) == 1:
        filename = os.path.splitext(__file__)[0] + '.txt'
    else:
        filename = sys.argv[1]
    dataset = readDataSet(filename)
    results = []
    solution = Solution()
    for s in dataset:
        results.append(solution.appealSum(s))
    for index, result in enumerate(results):
        print(f'Example {index + 1} : {result}')