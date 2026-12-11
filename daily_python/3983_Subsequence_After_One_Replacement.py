import os
import sys
from typing import List

class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        m, n = len(s), len(t)
        unusedl = 0
        usedl = 0
        
        for i in range(n):
            curr = t[i]
            if s[usedl] == curr:
                usedl += 1
            usedl = max(usedl, unusedl + 1)
            if s[unusedl] == curr:
                unusedl += 1
            if unusedl >= m or usedl >= m:
                return True
        return False
    
def readDataSet(filename):
    dataset = []
    with open(filename, 'r') as file:
        content = file.read().strip()
        blocks = content.split('\n\n')
        for block in blocks:
            lines = block.split('\n')
            s = lines[0].split('=')[1].strip()[1:-2]
            t = lines[1].split('=')[1].strip()[1:-2]
            dataset.append((s, t))
    return dataset

if __name__ == '__main__':
    if len(sys.argv) == 1:
        filename = os.path.splitext(__file__)[0] + '.txt'
    else:
        filename = sys.argv[1]
    dataset = readDataSet(filename)
    results = []
    solution = Solution()
    for s, t in dataset:
        results.append(solution.canMakeSubsequence(s, t))
    for index, result in enumerate(results):
        print(f'Example {index + 1} : {result}')