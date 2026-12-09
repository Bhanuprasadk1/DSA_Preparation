import heapq
class Edge:
    def __init__(self, weight, v2):
        self.weight = weight
        self.v2 = v2

class Node:
    def __init__(self, name):
        self.name = name
        self.visited = False
        self.minimum = float("Inf")
        self.neighbours = []
        self.predecessor = None

    def __lt__(self, other_node):
        return self.minimum < other_node.minimum

    def add_edge(self, weight, v):
        edge = Edge(weight, v)
        self.neighbours.append(edge)

class Digkstra:
    def __init__(self):
        self.heap = []

    def calculate(self, source, target):
        source.minimum = 0
        heapq.heappush(self.heap, source)
        while self.heap:
            actual_vertex = heapq.heappop(self.heap)
            if actual_vertex.visited:
                continue
            if actual_vertex == target:
                return actual_vertex.minimum
            for neighbour in actual_vertex.neighbours:
                new_dist = actual_vertex.minimum + neighbour.weight
                if new_dist < neighbour.v2.minimum:
                    neighbour.v2.minimum = new_dist
                    neighbour.v2.predecessor = actual_vertex
                    heapq.heappush(self.heap, neighbour.v2)
            actual_vertex.visited = True
    def getPath(self, source, target):
        if source != target and target.predecessor is None:
            print("No path exist")
            return
        current = target
        path = []
        while current:
            path = path.append(current)
            print(current.name,end="->")
            current = current.predecessor
        return path.reverse() 


                

                
                
