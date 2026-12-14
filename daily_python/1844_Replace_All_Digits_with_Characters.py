import os
import sys
from typing import List

class Solution:
    def replaceDigits(self, s: str) -> str:
        n = len(s)
        ans = []
        for i in range(1, n, 2):
            ans.append(s[i-1])
            ans.append(chr(ord(s[i-1]) + int(s[i])))
        if n % 2 == 1:
            ans.append(s[n-1])
        return "".join(ans)
    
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
        results.append(solution.replaceDigits(s))
    for index, result in enumerate(results):
        print(f'Example {index + 1} : {result}')