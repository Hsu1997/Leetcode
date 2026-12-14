import os
import sys
from typing import List

class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        ans = 0
        ptr = 0
        while ptr < n:
            if hamsters[ptr] == 'H':
                if ptr + 1 < n and hamsters[ptr+1] == '.':
                    ans += 1
                    ptr += 2
                elif ptr - 1 >= 0 and hamsters[ptr - 1] == '.':
                    ans += 1
                else:
                    return -1
            ptr += 1
        return ans

def readDataSet(filename):
    dataset = []
    with open(filename, 'r') as file:
        content = file.read().strip()
        blocks = content.split('\n\n')
        for block in blocks:
            lines = block.split('\n')
            hamsters = lines[0].split('=')[1].strip()[1:-2]
            dataset.append(hamsters)
    return dataset

if __name__ == '__main__':
    if len(sys.argv) == 1:
        filename = os.path.splitext(__file__)[0] + '.txt'
    else:
        filename = sys.argv[1]
    dataset = readDataSet(filename)
    results = []
    solution = Solution()
    for hamsters in dataset:
        results.append(solution.minimumBuckets(hamsters))
    for index, result in enumerate(results):
        print(f'Example {index + 1} : {result}')