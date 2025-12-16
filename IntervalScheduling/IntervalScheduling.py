from collections import deque

# This solution implement earliest finish algorithm 

class Interval: 
    
    def __init__(self, start, finish):
        self.start = start
        self.finish = finish

def earliest_finish(intervals): 

    # sort the list by earliest finish 
    sorted_intervals = sorted(intervals, key=lambda interval: interval.finish) # list pops from left in O(n)
    sorted_intervals = deque(sorted_intervals) # dequeu pops from left in O(c) time 

    count = 0
    prev_finish = 0
    
    # use a while loop because we moderate the list - removes elements
    while sorted_intervals: 
        
        # get the first interval always
        interval = sorted_intervals[0] 

        # add interval to solution
        if (prev_finish <= interval.start):  
            count = count + 1
            prev_finish = interval.finish # update the finish time
            interval = sorted_intervals.popleft()
            
        else: 
            sorted_intervals.popleft()

    print(count)

def main(): 

    # number of intervals 
    n = int(input().strip())
    intervals = []

    for i in range(n): 
        start, finish = map(int, input().split())
        interval_instance = Interval(start, finish)
        intervals.append(interval_instance)

    # call the algorithm
    earliest_finish(intervals)
   
    
if __name__ == "__main__":
    main()