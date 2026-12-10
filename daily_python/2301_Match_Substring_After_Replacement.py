import os
import sys
import heapq
from typing import List

class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n, m = len(s), len(sub)
        def id(c: str) -> int:
            if ord('0') <= ord(c) <= ord('9'):
                return ord(c) - ord('0')
            elif ord('a') <= ord(c) <= ord('z'):
                return ord(c) - ord('a') + 10
            else:
                return ord(c) - ord('A') + 36
        s = [id(x) for x in s]
        sub = [id(x) for x in sub]
        mapping = [[0] * 62 for _ in range(62)]
        for u, v in mappings:
            mapping[id(u)][id(v)] = 1
        for i in range(62):
            mapping[i][i] = 1
        for start in range(n - m + 1):
            for i in range(m):
                if not mapping[sub[i]][s[start + i]]:
                    break
                if i == m - 1:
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
            sub = lines[1].split('=')[1].strip()[1:-2]
            mappings = [list(m.split("','")) for m in lines[2].split('=')[1].strip()[3:-4].split("'},{'")]
            dataset.append((s, sub, mappings))
    return dataset

if __name__ == '__main__':
    if len(sys.argv) == 1:
        filename = os.path.splitext(__file__)[0] + '.txt'
    else:
        filename = sys.argv[1]
    dataset = readDataSet(filename)
    results = []
    solution = Solution()
    for s, sub, mappings in dataset:
        results.append(solution.matchReplacement(s, sub, mappings))
    for index, result in enumerate(results):
        print(f'Example {index + 1} : {result}')