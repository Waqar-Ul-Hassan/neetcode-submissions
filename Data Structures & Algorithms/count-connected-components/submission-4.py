class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        # this list is a list of the node values
        parent = list(range(n))
        self.rank = [1] * n
        result = n

        for n1, n2 in edges:
            result -= self.union(parent, n1, n2)
        
        return result
    
    def find(self, parent, n1):
        res = n1
        while res != parent[res]:
            parent[res] = parent[parent[res]] #path compression, if linked list, make it a smaller tree
            res = parent[res]
        return res
    
    def union(self, parent, n1, n2):
        parent_1, parent_2 = self.find(parent, n1), self.find(parent, n2)
        
        if parent_1 == parent_2:
            return 0

        if self.rank[parent_1] > self.rank[parent_2]:
            parent[parent_2] = parent_1
            self.rank[parent_1] += self.rank[parent_2]
        else:
            parent[parent_1] = parent_2
            self.rank[parent_2] += self.rank[parent_1]
        return 1