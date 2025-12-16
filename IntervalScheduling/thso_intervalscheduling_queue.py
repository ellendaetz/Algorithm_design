# With inspiration from chapter 4/5 in book [KT] and inspiration from Ellen

import io
import sys
from collections import deque

def main():
    # Simulate stdin using StringIO TODO delete
    with open('2.in', 'r') as f:
        sys.stdin = io.StringIO(f.read())

    n_intervals = int(input().strip())

    intervals = []
    for i in range(n_intervals):
        a, b = input().strip().split(" ")
        a, b = map(int, (a,b))
        intervals.append( (a,b) )

    intervals.sort(key=lambda x: x[1]) # to sort by finishing time, we define a key that points to the last item in tuple
    intervals = deque(intervals)
    accepted_jobs = 0
    
    highest_end_t = 0
    while intervals: # while list is not empty
        next_start_t = intervals[0][0]

        if (highest_end_t <= next_start_t):
            accepted_jobs += 1
            highest_end_t = intervals[0][1]
        intervals.popleft( )

    print(accepted_jobs)

if __name__ == "__main__":
    main()
    