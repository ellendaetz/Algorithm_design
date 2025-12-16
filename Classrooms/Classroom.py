# This solution implements: Interval Partitioning Algorithm
import heapq

class Activity: 
    # each activity has a start and finish time 
    def __init__(self, start, finish):
        self.start = start
        self.finish = finish
        

def interval_partition(n, k, activities): 

    max_activities = 0 # number of activities allocated 
    d = 1 # number of allocated classrooms 

    # initialize a priority queue 
    # (key=finish time, val=classroom)
    pq = []
    heapq.heappush(pq, (0,0)) # empty classroom

    """ while pq:
        finish, classroom = heapq.heappop(pq)
        print(f"finish time {finish} classroom {classroom}")
    """
    # sort the intervals by start time 
    sorted_act = sorted(activities, key=lambda activity: activity.start)

    #for activity in sorted_act: 
     #  print(f"{activity.start} {activity.finish}")

    while sorted_act: 

        # get the first activity 
        activity = sorted_act[0]
        
        finishtime = pq[0][0]
        classroom = pq[0][1]
        #print(f"activity: {activity.start} {activity.finish}")
        #print(f"finish time: {finishtime}")
        #print(f"classroom: {classroom}")

        # compatible: classroom finish before activity 
        if(finishtime <= activity.start): 

            # update the classrooms finish time 
            heapq.heapreplace(pq, (activity.finish, classroom))
            sorted_act.remove(activity)
            max_activities += 1
    
        else: # classroom is not compatible          

            if(d < k):
                heapq.heappush(pq, (activity.finish, d+1)) # activity in new classroom
                sorted_act.remove(activity)
                max_activities += 1
                d += 1
            else: 
                # print(pq)
                return max_activities

def main(): 

    # n number of activities 
    # k number of classrooms  
    n, k = map(int, input().split())
    
    # a list containing all activities 
    activities = []
    
    for i in range(n): 
        start, finish = map(int, input().split())
        activities.append(Activity(start, finish))

    result = interval_partition(n, k, activities)
    print(result)

if __name__ == "__main__":
    main()