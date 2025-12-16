import bisect

# This algorithm is a dynamic programming algorithm

class Interval: 
    
    def __init__(self, start, finish, weight):
        self.start = start
        self.finish = finish
        self.weight = weight

        
# This method finds the latest compatible interval for interval j 
def opt_j(intervals):
        
        prev_intervals = []
        
        #  Intervals list is already sorted by finishing time! 
        #  List of all finishing and starting times. 
        starts = [interval.start for interval in intervals]
        finishes = [interval.finish for interval in intervals]
        weights = [interval.weight for interval in intervals]

        for i in range(len(intervals)): 
            index = bisect.bisect(finishes, starts[i]) - 1
            prev_intervals.append(index) 
        
        # if there are no elements in the list return -1 
        # remember intervals are 0 indexed - first interval is indexed 0 
        return prev_intervals

# Iterative solution 
def m_compute_opt(pj, intervals): 
        
    # initial 
    N = len(intervals)
    M = [0] * N 
    M[0] = intervals[0].weight

    for j in range(1, N): 
             
        if(pj[j] == -1):
            wi = intervals[j].weight 
        else: 
            wi = intervals[j].weight +  M[pj[j]]
        M[j] = max(wi, M[j-1])

    return M[-1] # last element in M

def main(): 

        n = int(input().strip())
        intervals = []

        for i in range(n): 
            start, finish, weight = map(int, input().split())
            interval_instance = Interval(start, finish, weight)
            intervals.append(interval_instance)

        # sort by finishing time (increasing) - log_n 
        intervals.sort(key = lambda interval: interval.finish) 
        prev_intervals = opt_j(intervals)

        result = m_compute_opt(prev_intervals, intervals)
        print(result)

if __name__ == "__main__":
    main()