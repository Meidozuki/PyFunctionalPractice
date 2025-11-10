import typing
import asyncio
import enum
from dataclasses import dataclass
from typing import Generic, TypeVar, TypeAlias
from typing import Dict, Any, Callable, Awaitable, Iterable, Union, final

import os, sys
path = os.path.dirname(__file__)
sys.path.append(path)

import FPLibrary

A = TypeVar('A')
B = TypeVar('B')

Predicate: TypeAlias = Callable[[], bool]
PredicateNoParam: TypeAlias = Callable[[], bool]


class WatchingWorldType(enum.Enum):
    Unknown = 0
    Server = 1
    Client_0 = 2
    Client_1 = 3


class Framework:
    def __init__(self):
        self.threads: Dict[WatchingWorldType, Any] = {}

    def register_thread(self, thread_name):
        raise NotImplementedError

    def start(self):
        raise NotImplementedError


class TestProgress:
    def __init__(self):
        self.tasks = []


class TestTaskDefine:
    def __init__(self, context: Any):
        self.context = context
        self.seed = []

    def start(self):
        return self

    def start_when(self, predicate: Callable[[], bool]):
        return self.wait_until(predicate)

    def then(self, fn: Callable[[], None]):
        self.seed.append(fn)
        return self

    def wait_until(self, predicate: Callable[[], bool]):
        async def inner():
            while not predicate():
                await asyncio.sleep(0)

        self.seed.append(inner)
        return self

    def build(self):
        async def runner():
            for step in self.seed:
                if asyncio.iscoroutinefunction(step):
                    await step()
                else:
                    step()

        return runner()



@dataclass()
class Stream(Generic[A]):
    head: A
    tail: 'Stream[A]'

    def map(self, fn: Callable[[A], B]) -> 'Stream[B]':
        return Stream(
            head=fn(self.head),
            tail=self.tail.map(fn)
        )


global_var = 0
global_var2 = 0


async def worker():
    global global_var, global_var2
    for i in range(10):
        global_var = i
        global_var2 = global_var
        print(f"global var = {global_var}")
        await asyncio.sleep(1)


async def main():
    def f1():
        assert global_var is not None

    def f2():
        assert global_var2 == global_var
        print("var is ", global_var2)

    define = TestTaskDefine(context=None)
    hacker = define.start().\
        then(f1).\
        wait_until(lambda: global_var == 2).\
        then(f2).\
        wait_until(lambda: global_var2 > 2).\
        then(f2).\
        build()


    # turn coroutine into task
    w = asyncio.create_task(worker())
    h = asyncio.create_task(hacker)
    done, pending = await asyncio.wait([w, h], timeout=5)
    print(f"done = {len(done)}, pending = {len(pending)}")


def test_main():
    asyncio.run(main())


if __name__ == '__main__':
    # test_main()
    asyncio.run(main())
