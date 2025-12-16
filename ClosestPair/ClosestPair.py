from ctypes import pointer
import math

# Point holding the x and y coordinates
class Point: 
    
    def __init__(self, x, y):
        self.x = float(x)
        self.y = float(y)

# Find the distance between two points
def euclidean(point1, point2): 

    distance = math.sqrt((point1[0] - point2[0]) ** 2 + (point1[1] - point2[1]) ** 2)

    return distance

# this runs through all the points in O(n^2)
def bruteforce(Px):
    # print("bruteforce")
    closest_pair = None
    min_dist = float('inf')
    N = len(Px)
    for i in range(N): 
        for j in range(i+1, N): 
            dist = euclidean(Px[i], Px[j])
            if dist < min_dist:
                min_dist = dist
                closest_pair = (Px[i], Px[j])
    return closest_pair        

# recursive implementation of dividing the points and finding closest pair
def divide_and_conquer(Px, Py):

    min_pair = ()
    min_dist = float('inf')

    N = len(Px) 

    # test 1 point input 
    
    # base case = if there are less than 3 points bruteforce
    if (N <= 3): 
        return bruteforce(Px)
    
    # Construct Qx, Qy and Rx and Ry 
    mid = N // 2
    Qx = Px[:mid]
    Rx = Px[mid:]
    # Qx and Rx sorted by y-coordinates
    Qy = sorted(Qx, key = lambda point: point[1]) 
    Ry = sorted(Rx, key = lambda point: point[1]) 
    
    # Recursively find the closest points 
    # (q0*,q1*) = Closest-Pair-Rec(Qx, Qy)
    # (r0*,r1*) = Closest-Pair-Rec(Rx, Ry)
    (q0, q1) = divide_and_conquer(Qx, Qy)
    (r0, r1) = divide_and_conquer(Rx, Ry)

    # minimum distances and pairs left and right
    q_dist = euclidean(q0, q1)
    r_dist = euclidean(r0, r1)
    q_pair = (q0, q1)
    r_pair = (r0, r1)
    
    results = [(q_dist, q_pair), (r_dist, r_pair)] 
    min_dist = min(q_dist, r_dist)

    if (min_dist == q_dist): 
        min_pair = q_pair
    else: 
        min_pair = r_pair 

    #“The real question is: Are there points q ∊ Q and r ∊ R for which d(q, r) < d?”
    # Construct Sy
    Sy = [] # Points closer than d to vertical line: sorted by y-coordinates
    mx_x = Px[ N//2][0]  # maximum x-coordinate of a point in set Q
    for p in Py: 
        if mx_x - min_dist <= p[0] <= mx_x + min_dist: 
            Sy.append(p)

    # Find the closest pair 
    for i in range(len(Sy)):
        for j in range(1, min(15, len(Sy) - i)):
            p, q = Sy[i], Sy[i + j]
            distance = euclidean(p, q)
            # Update the best pair if a closer distance is found
            if distance < min_dist: 
                min_pair = (p, q)
                min_dist = distance

    return min_pair


def main(): 

    P = [] # all points 

    # load data
    num_points = int(input())
    
    # read the float x, y and store as tuple in sorted order 
    for i in range(num_points): 

            x, y = map(float, input().split())
            point = (x,y)
            P.append(point) 
    
    Px = sorted(P, key = lambda point: point[0]) # sort by x-coordinate
    Py = sorted(P, key = lambda point: point[1]) # sort by y-coordinate
    
    min_pair = divide_and_conquer(Px, Py)
    
    print(f"{min_pair[0][0]} {min_pair[0][1]}")
    print(f"{min_pair[1][0]} {min_pair[1][1]}")

if __name__ == "__main__":
    main()



