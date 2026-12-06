class Solution(object):
    def validArrangement(self, pairs):
        """
        :type pairs: List[List[int]]
        :rtype: List[List[int]]
        """
        graph = defaultdict(list)
        out_deg = defaultdict(int)
        in_deg = defaultdict(int)
        for u, v in pairs:
            graph[u].append(v)
            out_deg[u] += 1
            in_deg[v] += 1

        start = pairs[0][0]
        for u in out_deg:
            if out_deg[u] - in_deg[u] == 1:
                start = u
                break

        route = []
        stack = [start]

        while stack:
            u = stack[-1]
            if graph[u]:
                v = graph[u].pop()
                stack.append(v)

            else:
                route.append(stack.pop())
        route.reverse()

        return [[route[i], route[i + 1]] for i in range(len(route) - 1)]