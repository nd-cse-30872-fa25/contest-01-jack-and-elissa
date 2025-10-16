# Challenge 1A

import sys

for line in sys.stdin:
    if not line.strip():
        continue

    nums = list(map(int, line.strip().split()))     # get stream of nums

    # empty list -- return 0
    if not nums:
        print(0)
        continue

    count = 0
    max_height = float('-inf')

    for num in reversed(nums):          # check east to west for max -- reverse list
        if num > max_height:
            count += 1
            max_height = num

    print(count)