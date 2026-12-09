from collections import defaultdict

class Graph:
    def __init__(self, numberOfVertices):
        self.graph = defaultdict(list)
        self.numberOfvertices = numberOfVertices

    def addEdge(self, vertex1, vertex2):
        self.graph[vertex1].append(vertex2)
        self.graph[vertex2].append(vertex1)

    def topologicalSortUtil(self, vertex, recStack, visited, stack):
        visited.add(vertex)
        recStack.add(vertex)
        for v in self.graph[vertex]:
            if v in recStack:
                return False
            if v not in visited:
                if not self.topologicalSortUtil(v, recStack, visited, stack):
                    return False
        recStack.remove(vertex)
        stack.append(vertex)
        return True

    def topologicalSort(self):
        visited = set()
        recStack = set()
        stack = []
        for v in self.graph:
            if v not in visited:
                if not self.topologicalSortUtil(v, recStack, visited, stack):
                    return "Cycle detected"
                

    def printGraph(self):
        if not self.graph:
            print("Graph is empty")
            return
        else:
            for v in self.graph:
                print(v, ':', self.graph[v])

g = Graph(4)
g = Graph(6)
g.addEdge('A', 'B')
g.addEdge('C', 'D')
g.addEdge('E', 'F')
print(g.topologicalSort())