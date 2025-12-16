# This solution implements: Interval Partitioning Algorithm
import heapq
from unittest import result

class Activity: 
    # each activity has a start and finish time 
    def __init__(self, start, finish):
        self.start = start
        self.finish = finish
        

def interval_partition(n, k, activities): 

    res = []
    free_classrooms = []
    pq = []

    # intialize free classrooms [1, 2]
    for i in range(1, k + 1):
        free_classrooms.append((i, 0)) 

    # sort the intervals by start time 
    sorted_act = sorted(activities, key=lambda activity: activity.start)

    # for activity in sorted_act: 
      # print(f"{activity.start} {activity.finish}")

    while sorted_act: 

        # get the first activity 
        activity = sorted_act[0]

        if free_classrooms: # if there are free classrooms

            # print("still free classrooms: ")
            (classroom, init_finish) = free_classrooms.pop()
          
            # print(f"classroom init: {classroom} {init_finish} ")

            if(init_finish <= activity.start): 

                # update the classrooms finish time 
                heapq.heappush(pq, (activity.finish, classroom))   
                res.append((classroom, activity))           
                sorted_act.remove(activity)          
    
        else: # if there are no free classrooms        

            # print("all classroom are already in use:")

            prev_finish = pq[0][0]
            prev_classroom = pq[0][1]
            # print(f"classroom : {prev_classroom} {prev_finish}")
            # print(f"activity {activity.start} {activity.finish}")

            # compare the min finish time with activity start
            if(prev_finish <= activity.start): 

                # update the classrooms latest finish time 
                heapq.heapreplace(pq, (activity.finish, prev_classroom))
                res.append((prev_classroom, activity))
                sorted_act.remove(activity)   
            
            else: 

                sorted_act.remove(activity)

    return len(res)

def main(): 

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