# Python program for implementation 
# of Ford Fulkerson algorithm
from collections import defaultdict

# This class represents a directed graph 
# using adjacency matrix representation
class Graph:

    def __init__(self, graph):
        self.graph = graph # residual graph
        self. ROW = len(graph)
        # self.COL = len(gr[0])     

    def display(self):
        """Displays the adjacency matrix."""
        print("Adjacency Matrix of the Graph:")
        for row in self.graph:
            print(" ".join(map(str, row)))  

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
    
    
def createGraph(n, m, p): 

    # read children, toys, categories 
    # n, m, p = map(int, input().strip().split()) 

    num_nodes = 2 + n + m + p  # n children, m toys, p categories, 1 source, 1 sink
    graph = [[0] * num_nodes for _ in range(num_nodes)]  # Adjacency matrix of size num_nodes x num_nodes

    source = 0
    sink = num_nodes - 1

    for i in range(1, n + 1):
        graph[source][i] = 1 

        line = list(map(int, input().strip().split()))
        num_toys = line[0]

        for toy in line[1:]:
            toy_idx = n + toy  # Toy index in the graph
            graph[i][toy_idx] = 1  # Edge from child to toy

    # Step 3: Connect toys to categories
    used_toys = set()
    
    # Toys to categories and categories to sink
    for i in range(1, p + 1):
        line = list(map(int, input().strip().split()))
        capacity = line[-1]  # Last value is the capacity (most)
        group_id = n + m + i  # Category index in the graph
        
        for toy in line[1:-1]:
            toy_idx = n + toy  # Toy index in the graph
            used_toys.add(toy)
            graph[toy_idx][group_id] = 1  # Edge from toy to category
        
        graph[group_id][sink] = capacity  # Edge from category to sink

    # Toys without categories to sink
    for i in range(1, m + 1):
        if i not in used_toys:
            toy_idx = n + i  # Toy index in the graph
            graph[toy_idx][sink] = 1  # Edge from toy to sink

    return graph

def test(): 

    graph_kattis = [ 
    [0, 1, 1, 1, 1, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 1, 1, 0, 0, 0],
    [0, 0, 0, 0, 0, 1, 1, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 1, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 1, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 1, 0], 
    [0, 0, 0, 0, 0, 0, 0, 0, 1, 0], 
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 1], 
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 1], 
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    ]

    g1 = Graph(graph_kattis)
    source1 = 0; sink1 = 9
    print("1: The maximum possible flow is %d " % g1.FordFulkerson(source1, sink1))

    graph_example = [
        [0, 16, 13, 0, 0, 0],
        [0, 0, 10, 12, 0, 0],
        [0, 4, 0, 0, 14, 0],
        [0, 0, 9, 0, 0, 20],
        [0, 0, 0, 7, 0, 4],
        [0, 0, 0, 0, 0, 0]]
    
    
    g2 = Graph(graph_example)
    source2 = 0; sink2 = 5
    print("2: The maximum possible flow is %d " % g2.FordFulkerson(source2, sink2))

if __name__ == "__main__":
    # read children, toys, categories 
    n, m, p = map(int, input().strip().split()) 
    graph_input = createGraph(n, m, p)
    g3 = Graph(graph_input)
    # g3.display()
    source3 = 0; sink3 = n + m + p + 1
    print(g3.FordFulkerson(source3, sink3))

    