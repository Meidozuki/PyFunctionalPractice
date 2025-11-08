import typing
import asyncio
import enum
from typing import Dict, Any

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
    def peek(self):
        pass

    def wait_until(self):
        pass

    def then(self):
        pass

global_var = 0
global_var2 = 0
async def worker():
    global global_var
    for i in range(10):
        global_var = i
        global_var2 = global_var
        print(f"global var = {global_var}")
        await asyncio.sleep(1)

async def hacker():
    global global_var
    while global_var != 2:
        await asyncio.sleep(0)
    assert global_var2 == global_var
    print("var is 2!")

async def main():
    # turn coroutine into task
    w = asyncio.create_task(worker())
    h = asyncio.create_task(hacker())
    done, pending = await asyncio.wait([w,h], timeout=5)
    print(f"done = {done}, pending = {pending}")

def test_main():
    asyncio.run(main())

if __name__ == '__main__':
    test_main()


