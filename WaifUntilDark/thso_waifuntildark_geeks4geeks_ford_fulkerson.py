# https://www.geeksforgeeks.org/ford-fulkerson-algorithm-for-maximum-flow-problem/
# Python program for implementation 

# This code is contributed by Neelam Yadav
# of Ford Fulkerson algorithm
from collections import defaultdict

# This class represents a directed graph 
# using adjacency matrix representation
class Graph:

    def __init__(self, n): # n is the number of vertices
        self.graph = [[0 for column in range(n)] for row in range(n)] # residual graph
        self. ROW = len(self.graph)
        # self.COL = len(gr[0])
    
    def addEdge(self, u, v, w):
        self.graph[u][v] = w

    '''Returns true if there is a path from source 's' to sink 't' in
    residual graph. Also fills parent[] to store the path '''
    def BFS(self, s, t, parent):

        # Mark all the vertices as not visited
        visited = [False]*(self.ROW)

        # Create a queue for BFS
        queue = []

        # Mark the source node as visited and enqueue it
        queue.append(s)
        visited[s] = True

        # Standard BFS Loop
        while queue:

            # Dequeue a vertex from queue and print it
            u = queue.pop(0)

            # Get all adjacent vertices of the dequeued vertex u
            # If a adjacent has not been visited, then mark it
            # visited and enqueue it
            for ind, val in enumerate(self.graph[u]):
                if visited[ind] == False and val > 0:
                    # If we find a connection to the sink node, 
                    # then there is no point in BFS anymore
                    # We just have to set its parent and can return true
                    queue.append(ind)
                    visited[ind] = True
                    parent[ind] = u
                    if ind == t:
                        return True

        # We didn't reach sink in BFS starting 
        # from source, so return false
        return False
            
    
    # Returns the maximum flow from s to t in the given graph
    def FordFulkerson(self, source, sink):

        # This array is filled by BFS and to store path
        parent = [-1]*(self.ROW)

        max_flow = 0 # There is no flow initially

        # Augment the flow while there is path from source to sink
        while self.BFS(source, sink, parent) :

            # Find minimum residual capacity of the edges along the
            # path filled by BFS. Or we can say find the maximum flow
            # through the path found.
            path_flow = float("Inf")
            s = sink
            while(s != source):
                path_flow = min (path_flow, self.graph[parent[s]][s])
                s = parent[s]

            # Add path flow to overall flow
            max_flow += path_flow

            # update residual capacities of the edges and reverse edges
            # along the path
            v = sink
            while(v != source):
                u = parent[v]
                self.graph[u][v] -= path_flow
                self.graph[v][u] += path_flow
                v = parent[v]

        return max_flow


def example():
    # Create a graph given in the above diagram

    graph = [[0, 16, 13, 0, 0, 0], 
            [0, 0, 10, 12, 0, 0],
            [0, 4, 0, 0, 14, 0],
            [0, 0, 9, 0, 0, 20],
            [0, 0, 0, 7, 0, 4],
            [0, 0, 0, 0, 0, 0]]

    g = Graph(graph)

    source = 0; sink = 5

    print ("The maximum possible flow is %d " % g.FordFulkerson(source, sink))



def create_graph():
    n_children, m_toys, p_categories = map(int, input().strip().split(" "))

    # add child, toy vertices, p_categories, source and terminal vertices
    CHILD_VERTRICES = [f"child{i}" for i in range(n_children)]
    TOY_VERTICES = [f"toy{i}" for i in range(m_toys)]
    CATEGORY_VERTICES = [f"category{i}" for i in range(p_categories)]  # groups
    BORDER_VERTICES = ["s", "t"]
    CATEGORIZED_TOYS = []
    

    V = 0
    global name2idx
    name2idx = {}
    VERTICES = CHILD_VERTRICES + TOY_VERTICES + CATEGORY_VERTICES + BORDER_VERTICES
    for name in VERTICES:
        name2idx[name] = V
        V += 1

    g = Graph(V)

    # add edges for children to toys
    for v_child in CHILD_VERTRICES:  # eg c1 c2 etc
        line = input().strip().split(" ")
        line = list(map(int, line))

        for toy_idx in line[1:]:
            toy_idx = toy_idx - 1  # eg 1 or 2. Substract 1 to use 0 indexing
            v_toy = TOY_VERTICES[toy_idx]  # eg t1 or t2
            g.addEdge(name2idx[v_child], name2idx[v_toy], 1)

    # add special edges for categories
    category_capacity = {}  # eg {"c1": 1} meaning category 1 only has capacity 1
    for category_idx in range(p_categories):
        v_category = CATEGORY_VERTICES[category_idx]
        line = input().strip().split(" ")  # form: l, t1, t2 ... tl r
        line = list(map(int, line))
        category_capacity[v_category] = int(line[-1])  # set capacity for group

        for toy_idx in line[1:-1]:  # eg 2 toys to group
            toy_idx -= 1  # use 0 indexing
            v_toy = TOY_VERTICES[toy_idx]  # eg 0 becomes t0
            CATEGORIZED_TOYS.append(v_toy)
            g.addEdge(
                name2idx[v_toy], name2idx[v_category], 1
            )  # weight is 1 since each toy has eqaul chance of being taken

    for v_child in CHILD_VERTRICES:
        g.addEdge(name2idx["s"], name2idx[v_child], 1)  # weight is 1 by convention

    for v_category in CATEGORY_VERTICES:
        weight = category_capacity[v_category]
        g.addEdge(name2idx[v_category], name2idx["t"], weight)

    for vertex in TOY_VERTICES:
        if vertex not in CATEGORIZED_TOYS:
            g.addEdge(name2idx[vertex], name2idx["t"], 1)

    return g


if __name__ == "__main__":
    g = create_graph()
    print(g.FordFulkerson(name2idx["s"], name2idx["t"]))