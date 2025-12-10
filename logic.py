class ResourceGraph:
    def __init__(self):
        self.nodes = {}
        self.edges = []

    def add_process(self, pid, pos):
        self.nodes[pid] = pos

    def add_resource(self, rid, pos):
        self.nodes[rid] = pos

    def add_request(self, process, resource):
        self.edges.append((process, resource))

    def add_allocation(self, resource, process):
        self.edges.append((resource, process))

    # Deadlock detection using DFS
    def detect_deadlock(self):
        graph = {}

        for a, b in self.edges:
            graph.setdefault(a, []).append(b)

        visited = set()
        stack = set()

        def dfs(node):
            if node not in visited:
                visited.add(node)
                stack.add(node)

                for nxt in graph.get(node, []):
                    if nxt not in visited and dfs(nxt):
                        return True
                    elif nxt in stack:
                        return True

            stack.remove(node)
            return False

        for node in graph:
            if dfs(node):
                return True

        return False
