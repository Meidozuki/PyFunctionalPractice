
from __future__ import annotations
from dataclasses import dataclass
from typing import TypeVar, Generic, Union, TypeAlias, Callable

A = TypeVar('A')
B = TypeVar('B')

class MyList(Generic[A]):
    pass


@dataclass(frozen=True)
class Empty(MyList[A]):
    pass

@dataclass()
class Pair(MyList[A]):
    head: A
    tail: 'MyListType'

MyListType: TypeAlias = Empty[A] | Pair[A]

def fold_right(list: MyListType[A], empty: B, fn: Callable[[A, B], B]) -> B:
    match list:
        case Empty():
            return empty
        case Pair(head, tail):
            return fn(head, fold_right(tail, empty, fn))

def fold_left(list: MyListType[A], empty: B, fn: Callable[[A, B], B]) -> B:
    match list:
        case Empty():
            return empty
        case Pair(head, tail):
            return fold_left(tail, fn(head, empty), fn)

def unfold(seed: B, stop: Callable[[B], bool], fn: Callable[[B], A], next: Callable[[B], B]) -> MyListType[A]:
    if stop(seed):
        return Empty()
    else:
        return Pair(fn(seed), unfold(next(seed), stop, fn, next))

class Tree(Generic[A]):
    def size(self):
        match self:
            case Leaf(): return 1
            case Node(left,right): return left.size() + right.size()

@dataclass()
class Leaf(Tree[A]):
    value: A

    def __repr__(self):
        return f'Leaf({self.value})'

@dataclass(match_args=True)
class Node(Tree[A]):
    left: Tree[A]
    right: Tree[A]


if __name__ == '__main__':
    # a = Node(Node(Leaf(0), Leaf(4)), Leaf(1))
    # print(a)
    # print(a.size())
    a = Pair(2,Pair(1, Empty()))
    print(a)
