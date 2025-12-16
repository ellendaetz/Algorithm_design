from collections import deque
import io
import sys
# Code by https://github.com/bigbighd604/Python/blob/master/graph/Ford-Fulkerson.py
# updated to python 3x by chatgpt
# visualization code by chatgpt
# https://chatgpt.com/c/66fcf9c7-ece0-800d-9d43-939d99ba9ff9

try:
    import networkx as nx
    import matplotlib.pyplot as plt
    import matplotlib
except:
    pass

DEBUG = False

class FlowNetwork:
    def __init__(self):
        self.adj = {}
        self.flow = {}

    def AddVertex(self, vertex):
        self.adj[vertex] = []

    def AddEdge(self, u, v, w):
        edge = Edge(u, v, w)
        redge = Edge(v, u, 0)  # Reverse edge
        edge.redge = redge
        redge.redge = edge
        self.adj[u].append(edge)
        self.adj[v].append(redge)
        # Initialize all flows to zero
        self.flow[edge] = 0
        self.flow[redge] = 0

    def GetEdges(self, vertex):
        return self.adj[vertex]

    # def FindPath(self, source, target, path):
    #     """Find a path from source to target using depth first search"""
    #     if source == target:
    #         return path
    #     for edge in self.GetEdges(source):
    #         residual = edge.capacity - self.flow[edge]
    #         if residual > 0 and not (edge, residual) in path:
    #             result = self.FindPath(edge.target, target, path + [(edge, residual)])
    #             if result is not None:
    #                 return result
    def FindPath(self, source, target, path):
      """Find a path from source to target using breadth first search"""
      queue = deque([(source, path)])
      while queue:
          current_node, current_path = queue.popleft()
          if current_node == target:
              return current_path
          for edge in self.GetEdges(current_node):
              residual = edge.capacity - self.flow[edge]
              if residual > 0 and not (edge, residual) in current_path:
                  queue.append((edge.target, current_path + [(edge, residual)]))
      return None

    def MaxFlow(self, source, target):
        path = self.FindPath(source, target, [])
        if DEBUG: print("path after enter MaxFlow: {}".format(path))
        for key in self.flow:
            if DEBUG: print("{}:{}".format(key, self.flow[key]))
        if DEBUG: print("-" * 20)
        while path is not None:
            flow = min(res for edge, res in path)
            for edge, res in path:
                self.flow[edge] += flow
                self.flow[edge.redge] -= flow
            for key in self.flow:
                if DEBUG: print("{}:{}".format(key, self.flow[key]))
            path = self.FindPath(source, target, [])
            if DEBUG: print("path inside of while loop: {}".format(path))
        for key in self.flow:
            if DEBUG: print("{}:{}".format(key, self.flow[key]))
        return sum(self.flow[edge] for edge in self.GetEdges(source))


class Edge:
    def __init__(self, u, v, w):
        self.source = u
        self.target = v
        self.capacity = w
        self.redge = None

    def __repr__(self):
        return "{}->{}:{}".format(self.source, self.target, self.capacity)

def create_graph_from_flow_network(flow_network):
    G = nx.DiGraph()
    for vertex in flow_network.adj:
        G.add_node(vertex)
    for vertex in flow_network.adj:
        for edge in flow_network.adj[vertex]:
            if edge.capacity > 0:  # Only add forward edges since above data structure has both forward and reverse edges
                G.add_edge(edge.source, edge.target, capacity=edge.capacity)
    return G

# Example usage in the visualize_graph function
def visualize_graph(G):

    # Identify the three sets of nodes
    source = ["s"]
    children = [vertex for vertex in G.nodes if vertex.startswith("child")]
    toys = [vertex for vertex in G.nodes if vertex.startswith("toy")]
    categories = [vertex for vertex in G.nodes if vertex.startswith("category")]
    sink = ["t"]

    # Create a custom layout
    pos = {}
    layer_gap = 3
    node_gap = 1

    # Position source node
    for i, node in enumerate(source, start=len(children)//2):
        pos[node] = (i * node_gap, layer_gap * 3)

    # Position children nodes
    for i, node in enumerate(children):
        pos[node] = (i * node_gap, layer_gap * 2)

    # Position toy nodes
    for i, node in enumerate(toys,):
        pos[node] = (i * node_gap, layer_gap)

    # Position category nodes
    for i, node in enumerate(categories):
        pos[node] = (i * node_gap, 0)

    # Position sink node
    for i, node in enumerate(sink, len(children)//2):
        pos[node] = (i * node_gap, -layer_gap)

    edge_labels = {(u, v): d["capacity"] for u, v, d in G.edges(data=True)}
    plt.figure(figsize=(12, 8))

    nx.draw(
        G,
        pos,
        with_labels=True,
        node_size=2000,
        node_color="lightblue",
        font_size=10,
        font_weight="bold",
    )
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)
    plt.title("Flow Network Graph")
    plt.savefig("flow_network_graph.png")


def create_graph():
    n_children, m_toys, p_categories = map(int, input().strip().split(" "))

    g = FlowNetwork()
    # add child, toy vertices, p_categories, source and terminal vertices
    CHILD_VERTRICES = [f"child{i}" for i in range(n_children)]
    TOY_VERTICES = [f"toy{i}" for i in range(m_toys)]
    CATEGORY_VERTICES = [f"category{i}" for i in range(p_categories)]  # groups
    BORDER_VERTICES = ["s", "t"]
    CATEGORIZED_TOYS = []
    for vertex in CHILD_VERTRICES:  # c = children
        g.AddVertex(vertex)
    for vertex in TOY_VERTICES:  # t = toy
        g.AddVertex(vertex)
    for vertex in CATEGORY_VERTICES:  # c = category
        g.AddVertex(vertex)
    for vertex in BORDER_VERTICES:  # s = source t = terminal
        g.AddVertex(vertex)

    # add edges for children to toys
    for v_child in CHILD_VERTRICES:  # eg c1 c2 etc
        line = input().strip().split(" ")
        line = list(map(int, line))

        for toy_idx in line[1:]:
            toy_idx = toy_idx - 1  # eg 1 or 2. Substract 1 to use 0 indexing
            v_toy = TOY_VERTICES[toy_idx]  # eg t1 or t2
            g.AddEdge(v_child, v_toy, float("inf"))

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
            g.AddEdge(
                v_toy, v_category, 1
            )  # weight is 1 since each toy has eqaul chance of being taken

    for v_child in CHILD_VERTRICES:
        g.AddEdge("s", v_child, 1)  # weight is 1 by convention

    for v_category in CATEGORY_VERTICES:
        weight = category_capacity[v_category]
        g.AddEdge(v_category, "t", weight)

    for vertex in TOY_VERTICES:
        if vertex not in CATEGORIZED_TOYS:
            g.AddEdge(vertex, "t", 1)

    return g


def example():
    g = FlowNetwork()
    for vertex in ["s", "o", "p", "q", "r", "t"]:
        g.AddVertex(vertex)
    g.AddEdge("s", "o", 5)
    g.AddEdge("s", "p", 3)
    g.AddEdge("o", "p", 2)
    g.AddEdge("o", "q", 3)
    g.AddEdge("p", "r", 4)
    g.AddEdge("r", "t", 3)
    g.AddEdge("q", "r", 4)
    g.AddEdge("q", "t", 2)
    print(g.MaxFlow("s", "t"))
    
    nx_g = create_graph_from_flow_network(g) 
    visualize_graph(nx_g)


def kattis():
    g = create_graph()
    visualize_graph(g)
    print(g.MaxFlow("s", "t"))

def kattis_networkx():
    g = create_graph()
    nx_g = create_graph_from_flow_network(g)
    visualize_graph(nx_g)
    print(nx.maximum_flow_value(nx_g, "s", "t"))

def test_one_case():
    # filename = f"waif_kattis_secret/data/secret/012"
    filename = f"001"
    with open(filename + ".in") as f:
        print(f"testing {filename}")
        sys.stdin = io.StringIO(f.read())
    kattis()

def test_all_cases():
    for i in range(25, 25):
      if i < 10:
          i = f"00{i}"  
      elif i < 100:
          i = f"0{i}"
      filename = f"waif_kattis_secret/data/secret/{i}"
      with open(filename + ".in") as f:
          print(f"testing {filename}")
          sys.stdin = io.StringIO(f.read())
          
          # Redirect stdout to capture the output
          old_stdout = sys.stdout
          sys.stdout = io.StringIO()
          
          try:
              kattis()
              # Get the captured output
              output = sys.stdout.getvalue()
          finally:
              # Restore the original stdout
              sys.stdout = old_stdout
          
          # Extract the last printed line
          last_line = output.strip().split('\n')[-1]

      with open(filename + ".ans") as f:
          facit = f.readline().strip()
      
      if facit == last_line:
          print("CORRECT")
      else:
          print(f"INCORRECT: expected {facit}, got {last_line}")


if __name__ == "__main__":
    # example()
    # kattis()
    kattis_networkx()
    # test_all_cases()
    # test_one_case()