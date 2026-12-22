import os
import sys

class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        n = len(s)
        ptr = 0
        for word in words:
            for c in word:
                if ptr < n and c == s[ptr]:
                    ptr += 1
                else:
                    return False
            if ptr == n:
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
            words = lines[1].split('=')[1].strip()[2:-3].split('","')
            dataset.append((s, words))
    return dataset

if __name__ == '__main__':
    if len(sys.argv) == 1:
        filename = os.path.splitext(__file__)[0] + '.txt'
    else:
        filename = sys.argv[1]
    dataset = readDataSet(filename)
    results = []
    solution = Solution()
    for s, words in dataset:
        results.append(solution.isPrefixString(s, words))
    for index, result in enumerate(results):
        print(f'Example {index + 1} : {result}')