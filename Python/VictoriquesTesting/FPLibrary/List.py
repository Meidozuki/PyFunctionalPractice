
from __future__ import annotations
from dataclasses import dataclass
from typing import Generic, TypeVar, TypeAlias, Callable

A = TypeVar('A')
B = TypeVar('B')


class ListBase(Generic[A]):
    @classmethod
    def unfold(cls, seed: B, stop: Callable[[B], bool], fn: Callable[[B], A], next_: Callable[[B], B]) -> 'ListType[A]':
        if stop(seed):
            return Nil()
        else:
            return Pair(fn(seed), cls.unfold(next_(seed), stop, fn, next_))


@dataclass(frozen=True)
class Nil(ListBase[A]):
    pass

@dataclass()
class Pair(ListBase[A]):
    head: A
    tail: 'ListType'

ListType: TypeAlias = Nil[A] | Pair[A]
List = ListBase
