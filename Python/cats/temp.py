
from typing import TypeVar, Generic, Union, TypeAlias

A = TypeVar('A')

class Tree(Generic[A]):
    def size(self):
        match self:
            case Leaf(): return 1
            case Node(left,right): return left.size() + right.size()

class Leaf(Tree[A]):
    def __init__(self, value: A):
        self.value = value
        
    def __repr__(self):
        return "Empty()"

class Node(Tree[A]):
    __match_args__ = ("left", "right")
    def __init__(self, left: Tree[A], right: Tree[A]):
        self.left = left
        self.right = right

    def __repr__(self):
        return f"Pair({self.left}, {self.right})"

# Type alias for easier type hints
MyListType: TypeAlias = Union[Leaf, Node[A]]
MyListInt: TypeAlias = Tree[int]

if __name__ == '__main__':
    a = Node(Node(Leaf(0), Leaf(4)), Leaf(1))
    print(a.size())