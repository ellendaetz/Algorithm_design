import math
import sys,io
try: from test_all import run_test_case, test_all
except: pass 
#Inspired by book p 132 and https://www.youtube.com/watch?v=6u_hWxbOc7E
"""
P = list of all points eg [ Point(x, y), Point(x, y) ] (unsorted)

P_x = list of points sorted by x value eg [ Point(x, y), Point(x, y) ] (smallest to largest)
P_y = list of points sorted by y value eg [ Point(x, y), Point(x, y) ] (smallest to largest)

Q_x = list of points sorted by x value. Subset of P (left side)
Q_y = list of points sorted by y value. Subset of P (left side)

R_x = list of points sorted by x value. Subset of P (right side)
R_y = list of points sorted by y value. Subset of P (right side)
"""

class Point:
    def __init__(self, x, y) -> None:
        self.x = x
        self.y = y
        
    def __str__(self) -> str:
        return str(self.x) + ' ' + str(self.y) 
    
    def __repr__(self):
        return self.__str__()
    
def dist(p1, p2):
    #returns eucludian dist as float
    return math.sqrt((p2.x-p1.x)**2 + (p2.y-p1.y)**2) 

def closet_pair(P):
    P_x = sorted(P, key=lambda point: (point.x, point.y)) #TODO: .copy?
    P_y = sorted(P, key=lambda point: (point.y, point.x))
    p_0, p_1 = closest_pair_rec(P_x, P_y)
    return p_0, p_1

def closest_pair_brute(P_x, P_y):
    # for pairs in points:
        # compare all distances
    # return smallest 
    closest_pair = [Point(0,0), Point(0,0)]
    min_dist = float('inf') # for first compare
    # TODO: Optimize by not comparing same twice
    for p1 in P_x:
        for p2 in P_y:
            if p1 != p2: # dont compare point with itself
                d = dist(p1, p2)
                if d < min_dist:
                    min_dist = d
                    closest_pair = [p1, p2]

    return closest_pair

def closest_pair_rec(P_x, P_y):
    if len(P_x) <= 3 or len(P_y) <= 3:
        p_0, p_1 = closest_pair_brute(P_x, P_y)
        return (p_0, p_1)
    
    # construct Q_x, Q_y, R_x, R_y 
    mid_idx = len(P_x)//2

    Q = P_x[:mid_idx]
    Q_x = sorted(Q, key=lambda point: (point.x, point.y))
    Q_y = sorted(Q, key=lambda point: (point.y, point.x))

    R = P_x[mid_idx:]
    R_x = sorted(R, key=lambda point: (point.x, point.y))
    R_y = sorted(R, key=lambda point: (point.y, point.x))
    
    mid_point = Q_x[-1] # last element in the list is the furthest to the right
    q_0, q_1 = closest_pair_rec(Q_x, Q_y)
    r_0, r_1 = closest_pair_rec(R_x, R_y)

    δ = min( dist(q_0, q_1), dist(r_0, r_1) )
    xstar = mid_point.x

    def within_δ_of_L(point): # TODO Perhaps try eddas method
        if abs( xstar - point.x ) <= δ:  # Close interval, thus = sign
            # Py for p in Py:
                # if(max x - min distancen <= P(0) <= )
            return True
        
    S = list( filter(within_δ_of_L, P_y) ) 
    # Seems S_y is constructed correctly comparing to ELDAS solution
    S_y = sorted(S, key=lambda point: (point.y, point.x))

    min_dist = float('inf')
    s = Point(float("-inf"), float("-inf")) # Make sure these BIG when calc dist if not changed
    sprime = Point(float("inf"), float("inf")) 

    # With help from ELDAS solution
    for i in range(len(S_y)):
        end = min(15, len(S_y) - i)
        for j in range(1, end):
            p = S_y[i]
            q = S_y[i + j]
            distance = dist(p, q)
            # Update the best pair if a closer distance is found
            if distance < min_dist: 
                s, sprime = (p, q)
                min_dist = distance

     
    if dist(s, sprime) < δ: # If these are not changed in above for loops, this
        return (s, sprime)
    elif dist(q_0, q_1) < dist(r_0, r_1):
        return (q_0, q_1)
    else: 
        return (r_0, r_1)
    
def main():
    # Load the data from the file into stdin
    # sys.stdin = io.StringIO(open('5.in').read())

    n_points = int(input().strip())
    P = []
    for i in range(n_points):
        x, y = map(float, input().strip().split())
        p = Point(x, y)
        P.append(p)
    print(*closet_pair(P), sep='\n')



if __name__ == "__main__":
    # test_all(main)
    main()
