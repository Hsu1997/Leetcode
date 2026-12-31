import os
import sys
from typing import List

class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        e1 = edges[0]
        e2 = edges[1]
        if e1[0] == e2[0] or e1[0] == e2[1]:
            return e1[0]
        else:
            return e1[1]
        return -1
    
def readDataSet(filename):
    dataset = []
    with open(filename, 'r') as file:
        content = file.read().strip()
        blocks = content.split('\n\n')
        for block in blocks:
            lines = block.split('\n')
            edges = [list(map(int, edge.split(','))) for edge in lines[0].split('=')[1].strip()[2:-3].split('},{')]
            dataset.append(edges)
    return dataset

if __name__ == '__main__':
    if len(sys.argv) == 1:
        filename = os.path.splitext(__file__)[0] + '.txt'
    else:
        filename = sys.argv[1]
    dataset = readDataSet(filename)
    results = []
    solution = Solution()
    for edges in dataset:
        results.append(solution.findCenter(edges))
    for index, result in enumerate(results):
        print(f'Example {index + 1} : {result}')