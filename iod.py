

class DAGNode:
    def __init__(self, op=None, left=None, right=None, value=None):
        self.op = op         
        self.left = left      
        self.right = right    
        self.value = value    
        self.labels = []     


class DAG:
    def __init__(self):
        self.nodes = []

    def find_node(self, op, left, right):
        for node in self.nodes:
            if node.op == op and node.left == left and node.right == right:
                return node
        return None

    def find_leaf(self, value):
        for node in self.nodes:
            if node.value == value:
                return node
        return None

    def get_leaf(self, value):
        node = self.find_leaf(value)
        if node:
            return node

        new_node = DAGNode(value=value)
        new_node.labels.append(value)
        self.nodes.append(new_node)
        return new_node

    def create_node(self, op, left, right):
        existing = self.find_node(op, left, right)
        if existing:
            return existing

        new_node = DAGNode(op, left, right)
        self.nodes.append(new_node)
        return new_node

    def build_from_expressions(self, expressions):
        for expr in expressions:
            # Example: a = b + c
            lhs, rhs = expr.split('=')
            lhs = lhs.strip()
            parts = rhs.strip().split()

            if len(parts) == 1:
                node = self.get_leaf(parts[0])
            else:
                left = self.get_leaf(parts[0])
                op = parts[1]
                right = self.get_leaf(parts[2])

                node = self.create_node(op, left, right)

            node.labels.append(lhs)

    def print_dag(self):
        print("\nDAG Nodes:")
        for i, node in enumerate(self.nodes):
            if node.op:
                print(f"Node {i}: ({node.op}) -> [{node.left.value if node.left else ''}, {node.right.value if node.right else ''}] Labels: {node.labels}")
            else:
                print(f"Node {i}: (Leaf: {node.value}) Labels: {node.labels}")



expressions = [
    "a = b + c",
    "d = b + c",
    "e = a + d",
    "f = b * c"
]

dag = DAG()
dag.build_from_expressions(expressions)

print("Input Expressions:")
for exp in expressions:
    print(exp)

dag.print_dag()