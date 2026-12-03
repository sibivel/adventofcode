import sys

import sys
import collections
inputs = [line.strip() for line in sys.stdin]

nums = [int(n) for n in inputs]
counter = collections.Counter(nums)
print(counter.most_common())
    
    

    
    
