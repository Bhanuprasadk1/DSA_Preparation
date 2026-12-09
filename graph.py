from collections import deque, defaultdict

class Graph:
    def __init__(self):
        self.dict = defaultdict(list)

    def addVertex(self, vertex):
        if vertex in self.dict:
            print("vertex is already exist")
            return
        else:
            self.dict[vertex] = []

    def addEdge(self, v1, v2):
        if v1 not in self.dict or v2 not in self.dict:
            print("vertex is missing")
            return
        else:
            self.dict[v1].append(v2)
            self.dict[v2].append(v1)

    def removeVertex(self, v):
        if v not in self.dict:
            print("vertex is not exist")
            return
        else:
            for i in self.dict[v]:
                self.dict[i].remove(v)
            del self.dict[v]

    def removeEdge(self, v1, v2):
        if v1 not in self.dict or v2 not in self.dict:
            print("Vertices are missing")
            return
        else:
            if v1 in self.dict[v2] and v2 in self.dict[v1]:
                self.dict[v1].remove(v2)
                self.dict[v2].remove(v1)
                return
    def printGraph(self):
        for i in self.dict:
            print(i, ':', self.dict[i])

    def bfs(self, v):
        if not self.dict:
            print("Graph is Empty")
            return

        if v not in self.dict:
            print("Vertex does not exist")
            return

        visited = set()
        queue = deque([v])
        visited.add(v)

        result = []

        while queue:
            current = queue.popleft()
            result.append(current)

            for neighbour in self.dict[current]:
                if neighbour not in visited:
                    visited.add(neighbour)
                    queue.append(neighbour)

        print(result)

    def dfs(self, v):
        if not self.dict:
            print("Graph is empty")
            return
        if v not in self.dict:
            print("Vertex is not exist")
            return
        visited = set()
        visited.add(v)
        stack = []
        result = []
        stack.append(v)
        while stack:
            current = stack.pop()
            result.append(current)
            for neighbour in self.dict[current]:
                if neighbour not in visited:
                    visited.add(neighbour)
                    stack.append(neighbour)
        print(result)

    def topologicalSortUtil(self, vertex, recStack, visited, stack):
        recStack.add(vertex)
        visited.add(vertex)

        for v in self.dict[vertex]:
            if v in recStack:
                return False
            if v not in visited:
                if not self.topologicalSortUtil(v, recStack, visited, stack):
                    return False
        stack.append(vertex)
        recStack.remove(vertex)
        return True

    def topologicalSort(self):
        if not self.dict:
            print("Empty graph")
            return
        visited = set()
        recStack = ()
        stack = []
        for v in list(self.dict):
            if v not in visited:
                if not self.topologicalSortUtil(v, recStack, visited, stack):
                    return "Cycle detected"
        print(stack)
        return

    

g = Graph()
g.addVertex('A')
g.addVertex('B')
g.addEdge('A', 'B')
g.bfs('A')
g.printGraph()
